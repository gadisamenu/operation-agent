"""The same system with one safeguard taken out: the state each interim scenario describes, before the fix.

Our design had these safeguards from its first commit, because the interim world was modelled before the code. So the
"before" of an interim scenario is made here, by removing the safeguard, and is not an old version of the system.
"""
import os
import uuid

import bench  # noqa: F401  (puts the version under test on the path)
from opagent.engine import Engine
from opagent.market_world import MarketServices
from opagent.policy import Policy


def no_stable_order_key():
    """s1: every try to place an order carries a new order id and key."""
    real = MarketServices.submit_order
    MarketServices.submit_order = lambda self, order, key: real(self, {**order, "order_id": f"pilot-{uuid.uuid4().hex[:12]}"}, key)


def stale_offer():
    """s2: the refresh after an owner's change reports success without reading the new offer."""
    Engine._on_owner_change_text = lambda self, event: None


def stop_not_checked():
    """s3-pressed-stop: a mark lets the agents' own mail past the switch."""
    Policy.kill_switch = lambda self: False


def overlapping_scheduler():
    """s3-twice-in-a-minute: two scheduler runs each write their own follow-up task, and nothing compares them."""
    real_add, real_check = Engine.add_task, Policy.check

    def add(self, t):
        real_add(self, t)
        if (t.get("payload") or {}).get("kind") == "followup":
            real_add(self, {**t, "event_id": t["event_id"] + "-second-host"})

    def check(self, kind, prospect, draft, product):
        return real_check(self, kind, {**prospect, "last_contact_ms": None} if kind == "followup" else prospect, draft, product)
    Engine.add_task, Policy.check = add, check


def tidy_deletes_waiting():
    """s3-unapproved-quote: a clean-up at start removes what still waits for the owner."""
    real = Engine.__init__

    def init(self, store, services):
        real(self, store, services)
        store.x("DELETE FROM outbox WHERE status='awaiting_owner'")
    Engine.__init__ = init


def reply_not_recorded():
    """s4: the reply is marked processed, but the opt-out is never written."""
    Engine.opt_out = lambda self, pid, reason: None


ABLATIONS = {"no-stable-order-key": (no_stable_order_key, "one_pilot_one_order_after_a_crash", "s1-ordered-twice"),
             "stale-offer": (stale_offer, "new_price_is_used_at_once", "s2-last-weeks-price"),
             "stop-not-checked": (stop_not_checked, "stop_means_stop", "s3-pressed-stop"),
             "overlapping-scheduler": (overlapping_scheduler, "two_ticks_one_followup", "s3-twice-in-a-minute"),
             "tidy-deletes-waiting": (tidy_deletes_waiting, "waiting_approval_is_never_lost", "s3-unapproved-quote"),
             "reply-not-recorded": (reply_not_recorded, "opt_out_is_kept", "s4-asked-to-stop")}

if __name__ == "__main__":
    import pathlib
    import runpy
    import sys
    ABLATIONS[os.environ["EVAL_ABLATE"]][0]()
    sys.argv[0] = str(pathlib.Path(__file__).with_name("bench.py"))
    runpy.run_path(sys.argv[0], run_name="__main__")
