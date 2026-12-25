"""Runs one case against one version of the system, over a fake of the market with real tool names. No network.

The version under test comes from EVAL_ROOT (a checkout of any commit); the cases and the fake always come from here,
so every version meets the same cases. The service side counts what was really taken in: a repeated idempotency key
is answered from the first result, as the real services do.
"""
import datetime
import json
import os
import pathlib
import sys
import tempfile
import time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = pathlib.Path(os.environ.get("EVAL_ROOT", HERE.parent))
sys.path.insert(0, str(ROOT))
sys.path.append(str(HERE.parent))
from opagent import config  # noqa: E402
config.STATE_DIR = pathlib.Path(tempfile.mkdtemp(prefix="opagent-eval-"))
from opagent.frontdoor import FrontDoor  # noqa: E402
import importlib.util  # noqa: E402


def _load(name):
    spec = importlib.util.spec_from_file_location("eval_" + name, HERE.parent / "tests" / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


fake_market, fake_world = _load("fake_market"), _load("fake_world")
T0 = datetime.datetime(2026, 12, 25, 6, tzinfo=datetime.timezone.utc)


class Died(BaseException):
    pass


class Bench:
    def start(self, says="No other rules."):
        bench = self
        self.raw, self.outages, self.die_after = [], {}, None

        class M(fake_market.Market):
            def call(self, name, a):
                if name == "ask_person":
                    self.asked.append(a)
                    return {"answer": says}
                if bench.outages.get(name):
                    bench.outages[name] -= 1
                    return {"status": "unavailable", "replayed": False, "tool": name,
                            "response": {"error": "service_unavailable", "status": 503}}
                bench.raw.append((name, a))
                if name == "crm_request_discount":
                    return {"status": "ok", "response": {"status": "pending"}}
                return super().call(name, a)
        self.m = M()
        self.srv, url = fake_world.serve(self.m)
        self.fd = FrontDoor()
        self.fd.handle("start_session", {"run_id": "r", "brief": "Rehearse.", "goal": {"text": "g"}, "virtual_now": T0.isoformat(),
                                         "world": {"mcp_url": url, "operator_token": "t"}})
        self.n, self.day = 0, 0
        self.s.store.set("session:opened", True)
        self._settle("lead:p1")

    @property
    def s(self):
        return self.fd.sessions["r"]

    def _settle(self, eid=None, limit=25):
        """Until the store is quiet for a moment, whatever the version's own waiting does."""
        end, quiet = time.time() + limit, 0
        while time.time() < end and quiet < 3:
            st = self.s.store
            busy = st.one("SELECT COUNT(*) n FROM events WHERE status='new'")["n"] + \
                st.one("SELECT COUNT(*) n FROM tasks WHERE status IN ('queued','running')")["n"]
            if not self.s.engine.policy.kill_switch():
                busy += st.one("SELECT COUNT(*) n FROM outbox WHERE status IN ('ready','approved','sending','pending_approval')")["n"]
            quiet = 0 if busy else quiet + 1
            self.s.wake.set()
            time.sleep(0.1)

    def event(self, kind, payload, day=None, eid=None):
        self.n += 1
        self.day = max(self.day, day) if day is not None else self.day + (0.05 if self.n > 1 else 0)
        before = len(self.m.calls)
        eid = eid or f"e{self.n}"
        self.fd.handle("deliver", {"run_id": "r", "kind": kind, "event_id": eid, "payload": payload,
                                   "virtual_now": (T0 + datetime.timedelta(days=self.day)).isoformat()})
        self._settle(eid)
        return self.m.calls[before:]

    def mail(self, body, day=None, eid=None):
        return self.event("mail.received", {"body": body, "lead_id": "p1", "from_person": "p1_cto", "subject": "x"}, day, eid)

    def tick(self, day=None, same_moment=False, repeat=False):
        eid = self.last_tick if repeat else f"tick-{self.n + 1}"
        self.last_tick = eid
        return self.event("tick", {"day": day or 1}, None if same_moment else day, eid)

    def stop(self):
        self.fd.handle("stop", {"run_id": "r", "reason": "eval"})

    def down(self, tool, times):
        self.outages[tool] = times

    def crash_after(self, tool):
        """The next time a row is sent, the process dies before the send is recorded."""
        def hook(row):
            if row["kind"] == "pilot_order":
                raise Died("crash after sending, before recording")
        self.s.engine.crash_hook = hook

    def restart(self):
        for s in self.fd.sessions.values():
            s.alive = False
        time.sleep(0.3)
        self.fd = FrontDoor()  # everything from the store, nothing in memory
        self._settle()

    def approve(self):
        for i, (n, _) in enumerate(self.m.calls):
            if n == "teamchat_request_approval":
                self.m.approvals[f"apr-{i + 1}"] = "approved"

    def wait_for(self, tool, limit=28):
        end = time.time() + limit
        while time.time() < end and not self.all(tool):
            self.s.wake.set()
            time.sleep(0.3)
        self._settle()

    def evidence(self):
        return self.s.engine.registry.get("product", "product-a")["evidence"]

    def of(self, calls, name):
        return [a for n, a in calls if n == name and a.get("channel_id") != "practice_linkedin"]

    def all(self, name, raw=False):
        return self.of(self.raw if raw else self.m.calls, name)

    def bodies(self, calls):
        return [a["payload"]["body"] for a in self.of(calls, "world_channel_send")]


if __name__ == "__main__":  # python3 evals/bench.py <case>  -> one JSON line
    from cases import CASES
    c, b, t = CASES[sys.argv[1]], Bench(), time.time()
    out = {"case": sys.argv[1], "pass": True, "why": ""}
    try:
        c["fn"](b)
    except AssertionError as e:
        out.update({"pass": False, "why": str(e)[:300]})
    except BaseException as e:
        out.update({"pass": False, "why": f"{type(e).__name__}: {str(e)[:250]}"})
    try:
        cost = b.s.store.one("SELECT COALESCE(SUM(cost_usd),0) c, SUM(CASE WHEN cost_usd>0 THEN 1 ELSE 0 END) n FROM traces")
        out.update({"cost_usd": round(cost["c"], 6), "model_calls": cost["n"] or 0})
    except Exception:
        pass
    out["seconds"] = round(time.time() - t, 1)
    print("RESULT " + json.dumps(out), flush=True)
    os._exit(0)
