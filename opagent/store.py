"""Durable state in one SQLite file.

Everything that must survive a restart lives here: events (deduplicated by id),
tasks, checkpoints, the outbox, memory, the pipeline, the registries, traces and
cost. Agents hold no state of their own.
"""
import contextlib
import json
import sqlite3
import threading
import time

SCHEMA = """
CREATE TABLE IF NOT EXISTS kv (key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE IF NOT EXISTS events (
  event_id TEXT PRIMARY KEY, kind TEXT, payload TEXT, virtual_ms INTEGER,
  received_at REAL, status TEXT DEFAULT 'new', note TEXT);
CREATE TABLE IF NOT EXISTS tasks (
  task_id TEXT PRIMARY KEY, event_id TEXT, agent TEXT, prospect TEXT, payload TEXT,
  status TEXT DEFAULT 'queued', attempts INTEGER DEFAULT 0, created REAL, updated REAL,
  UNIQUE(event_id, agent, prospect));
CREATE TABLE IF NOT EXISTS checkpoints (
  task_id TEXT, step TEXT, data TEXT, at REAL, PRIMARY KEY(task_id, step));
CREATE TABLE IF NOT EXISTS outbox (
  msg_id TEXT PRIMARY KEY, task_id TEXT, kind TEXT, prospect TEXT, payload TEXT,
  tier TEXT, status TEXT, reason TEXT, approval_ref TEXT, external_ref TEXT,
  created_ms INTEGER, sent_ms INTEGER);
CREATE TABLE IF NOT EXISTS memory (
  id INTEGER PRIMARY KEY AUTOINCREMENT, scope TEXT, key TEXT, value TEXT,
  source TEXT, at_ms INTEGER, replaced_by INTEGER, forgotten_ms INTEGER, forget_reason TEXT);
CREATE INDEX IF NOT EXISTS memory_scope ON memory(scope, key);
CREATE TABLE IF NOT EXISTS pipeline (
  prospect TEXT PRIMARY KEY, company TEXT, name TEXT, email TEXT, role TEXT,
  stage TEXT, reason TEXT, last_contact_ms INTEGER, touches INTEGER DEFAULT 0,
  opted_out INTEGER DEFAULT 0, updated_ms INTEGER);
CREATE TABLE IF NOT EXISTS registry (
  kind TEXT, id TEXT, version INTEGER, data TEXT, source TEXT, at_ms INTEGER,
  PRIMARY KEY(kind, id, version));
CREATE TABLE IF NOT EXISTS traces (
  id INTEGER PRIMARY KEY AUTOINCREMENT, at REAL, virtual_ms INTEGER, trigger TEXT,
  agent TEXT, task_id TEXT, context TEXT, context_chars INTEGER, model TEXT,
  tokens_in INTEGER, tokens_out INTEGER, cost_usd REAL, action TEXT, reason TEXT);
CREATE TABLE IF NOT EXISTS cost (day TEXT, agent TEXT, usd REAL, calls INTEGER,
  PRIMARY KEY(day, agent));
"""


class Store:
    def __init__(self, path):
        path = __import__("pathlib").Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        self.path = path
        self.db = sqlite3.connect(str(path), check_same_thread=False, isolation_level=None)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("PRAGMA busy_timeout=5000")
        self.lock = threading.RLock()
        self.db.executescript(SCHEMA)

    @contextlib.contextmanager
    def tx(self):
        """One write transaction: everything inside commits together or not at all. Nested calls are savepoints."""
        with self.lock:
            depth = getattr(self, "_depth", 0)
            name = f"sp{depth}"
            self.db.execute("BEGIN IMMEDIATE" if depth == 0 else f"SAVEPOINT {name}")
            self._depth = depth + 1
            try:
                yield self
                self.db.execute("COMMIT" if depth == 0 else f"RELEASE {name}")
            except BaseException:
                self.db.execute("ROLLBACK" if depth == 0 else f"ROLLBACK TO {name}")
                if depth:
                    self.db.execute(f"RELEASE {name}")
                raise
            finally:
                self._depth = depth

    def x(self, sql, *args):
        with self.lock:
            return self.db.execute(sql, args)

    def q(self, sql, *args):
        with self.lock:
            return [dict(r) for r in self.db.execute(sql, args).fetchall()]

    def one(self, sql, *args):
        rows = self.q(sql, *args)
        return rows[0] if rows else None

    # --- small key/value settings (kill switch, session, virtual clock) ---
    def get(self, key, default=None):
        r = self.one("SELECT value FROM kv WHERE key=?", key)
        return json.loads(r["value"]) if r else default

    def set(self, key, value):
        self.x("INSERT INTO kv(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
               key, json.dumps(value))

    # --- virtual clock: the newest virtual time any event carried ---
    def now_ms(self):
        return int(self.get("virtual_ms", 0))

    def advance(self, virtual_ms):
        if virtual_ms is not None and int(virtual_ms) > self.now_ms():
            self.set("virtual_ms", int(virtual_ms))
