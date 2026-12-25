"""Weekly forecast, its score, and what changes when it was wrong; and the report against the owner's goal.

Before each week the system writes down what share of its follow-ups it expects to be answered. At the end of the week
the forecast is scored against the outbox and the replies. A share that falls short by more than MISS changes the angle
of later follow-ups: from a second fact to the owner's own discovery question, or back. The next forecast starts from
what was observed. Only wording the owner already registered is used, so nothing here can touch a price, a claim or a tier.
"""
from . import trace

PRIOR, MISS, WEEK_MS = 0.20, 0.05, 7 * 24 * 3_600_000
ANGLES = ("fact", "question")


def _followups(store, since, until):
    """(sent, answered): people followed up in the window, and those who wrote back after it, inside the window."""
    sent = store.q("SELECT prospect, MIN(sent_ms) t FROM outbox WHERE kind='followup' AND status='sent' AND sent_ms>=? AND sent_ms<? "
                   "GROUP BY prospect", since, until)
    back = [r for r in sent if store.one("SELECT 1 FROM events WHERE kind='mail.reply' AND virtual_ms>? AND virtual_ms<? "
                                         "AND json_extract(payload,'$.prospect')=?", r["t"], until, r["prospect"])]
    return len(sent), len(back)


def predict(engine, week):
    s = engine.store
    seen = s.get("learning:seen") or {"sent": 0, "back": 0}
    share = round((seen["back"] + PRIOR * 5) / (seen["sent"] + 5), 3)  # the prior weighs as much as five follow-ups
    f = {"week": week, "from_ms": s.now_ms(), "share": share, "angle": s.get("learning:angle") or ANGLES[0]}
    s.set("learning:forecast", f)
    engine.memory.remember("work", f"forecast:week-{week}", f"{share:.0%} of people followed up will reply; angle: {f['angle']}",
                           source="forecast before the week")
    trace.record(s, f"week:{week}", "lead", "forecast", f"{share:.0%} of follow-ups answered, angle {f['angle']}")


def score(engine, week):
    s, f = engine.store, engine.store.get("learning:forecast")
    if not f:
        return None
    sent, back = _followups(s, f["from_ms"], s.now_ms() + 1)
    got = round(back / sent, 3) if sent else None
    seen = s.get("learning:seen") or {"sent": 0, "back": 0}
    s.set("learning:seen", {"sent": seen["sent"] + sent, "back": seen["back"] + back})
    change = "none"
    if sent >= 3 and got < f["share"] - MISS:
        new = ANGLES[1 - ANGLES.index(f["angle"])]
        s.set("learning:angle", new)
        change = f"follow-up angle {f['angle']} -> {new}"
    out = {"week": week, "forecast": f["share"], "observed": got, "followed_up": sent, "answered": back, "change": change}
    engine.memory.remember("work", f"forecast-score:week-{week}", str(out), source="outbox and replies of the week")
    trace.record(s, f"week:{week}", "lead", "forecast_scored", str(out))
    return out


def goal_report(engine, week, weeks):
    g = engine.agents["lead"].goal()
    due = (g["target"] or 0) * week / weeks
    g.update(week=week, expected_by_now=round(due, 1), at_risk=g["value"] < due)
    trace.record(engine.store, f"week:{week}", "lead", "goal_at_risk" if g["at_risk"] else "goal_on_track",
                 f"{g['value']} of {g['target']} after week {week} of {weeks}; {due:.1f} expected by now")
    return g
