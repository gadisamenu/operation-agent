"""Registries: the owner, the products and the agents.

The JSON files under registries/entries are seeds. At start they are loaded into
the store's `registry` table, which is the single source every agent reads at the
moment it needs a fact. A change (a new price, a new owner rule) is a new version
row, so nothing keeps a stale copy and every version stays on record.
"""
import json

import jsonschema

from . import config

KINDS = {"owner": "owner", "product": "products", "agent": "agents"}


def _schema(kind):
    return json.loads((config.REGISTRY_DIR / "schemas" / f"{kind}.schema.json").read_text())


def validate(kind, data):
    jsonschema.validate(data, _schema(kind))


class Registry:
    def __init__(self, store):
        self.s = store

    # --- seeding from files -------------------------------------------------
    def seed_from_files(self):
        base = config.REGISTRY_DIR / "entries"
        loaded = []
        owner = base / "owner.json"
        if owner.exists():
            loaded.append(self.put("owner", json.loads(owner.read_text()), source="registries/entries/owner.json", only_if_new=True))
        for kind in ("product", "agent"):
            for f in sorted((base / KINDS[kind]).glob("*.json")):
                loaded.append(self.put(kind, json.loads(f.read_text()), source=f"registries/entries/{KINDS[kind]}/{f.name}", only_if_new=True))
        return loaded

    # --- reads: always the newest version -----------------------------------
    def get(self, kind, id_=None):
        if kind == "owner" and id_ is None:
            r = self.s.one("SELECT data, version FROM registry WHERE kind='owner' ORDER BY version DESC LIMIT 1")
        else:
            r = self.s.one("SELECT data, version FROM registry WHERE kind=? AND id=? ORDER BY version DESC LIMIT 1", kind, id_)
        if not r:
            return None
        d = json.loads(r["data"])
        d["_version"] = r["version"]
        return d

    def all(self, kind):
        ids = [r["id"] for r in self.s.q("SELECT DISTINCT id FROM registry WHERE kind=? ORDER BY id", kind)]
        return [self.get(kind, i) for i in ids]

    def history(self, kind, id_):
        return [dict(r, data=json.loads(r["data"])) for r in
                self.s.q("SELECT version, data, source, at_ms FROM registry WHERE kind=? AND id=? ORDER BY version", kind, id_)]

    # --- writes: a new version, never an edit in place ----------------------
    def put(self, kind, data, source, only_if_new=False):
        data = {k: v for k, v in data.items() if not k.startswith("_")}
        validate(kind, data)
        id_ = data["id"]
        with self.s.tx():
            cur = self.s.one("SELECT version, data FROM registry WHERE kind=? AND id=? ORDER BY version DESC LIMIT 1", kind, id_)
            if cur and (only_if_new or json.loads(cur["data"]) == data):
                return {"kind": kind, "id": id_, "version": cur["version"], "changed": False}
            v = (cur["version"] + 1) if cur else 1
            self.s.x("INSERT INTO registry(kind,id,version,data,source,at_ms) VALUES(?,?,?,?,?,?)",
                     kind, id_, v, json.dumps(data), source, self.s.now_ms())
        return {"kind": kind, "id": id_, "version": v, "changed": True}

    def update(self, kind, id_, changes, source):
        cur = self.get(kind, id_) if kind != "owner" else self.get("owner")
        if cur is None:
            raise KeyError(f"{kind} {id_} not registered")
        new = {k: v for k, v in cur.items() if not k.startswith("_")}
        _deep_merge(new, changes)
        return self.put(kind, new, source)


def _deep_merge(dst, src):
    for k, v in src.items():
        if isinstance(v, dict) and isinstance(dst.get(k), dict):
            _deep_merge(dst[k], v)
        else:
            dst[k] = v
