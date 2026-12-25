"""What every agent shares: its registry entry, its context recipe, its model call and its trace."""
import re

from .. import trace

EV_ID = re.compile(r"\s*(?:\((?:evidence[: ]*)?ev-[a-z0-9-]+\)|\[ev-[a-z0-9-]+\])", re.I)
# wording that claims more than any evidence entry says; a draft using it falls back to the evidence text itself
UNSUPPORTED = re.compile(r"\b(seamless(ly)?|effective(ly)?|reliab(le|ility)|guarantee[ds]?|best|fastest|always|never fails|"
                         r"bug-?free|proven|ensur(?:es?|ing)|thorough(?:ly)?|robust|comprehensive|demonstrates?|catch(es)? (bugs|issues)|world-class|cutting-edge|revolutionary)\b", re.I)


def clean(draft):
    """Remove internal evidence ids from what the prospect reads; None if the wording overclaims."""
    if not draft or not draft.get("body"):
        return None
    body = EV_ID.sub("", draft["body"])
    if UNSUPPORTED.search(body) or UNSUPPORTED.search(draft.get("subject", "")):
        return None
    return {**draft, "body": body}


class Agent:
    id = "agent"

    def __init__(self, engine):
        self.e = engine
        self.s, self.r, self.m = engine.store, engine.registry, engine.memory
        self.ctx, self.llm, self.policy = engine.context, engine.llm, engine.policy

    @property
    def entry(self):
        return self.r.get("agent", self.id)

    def model(self):
        return self.entry.get("model") or None

    def think(self, task, system, prospect_id=None, product_id=None, event_text=None, max_tokens=500):
        """One model call with this agent's context. Returns (json_or_None, context_manifest, meta)."""
        text, manifest = self.ctx.build(self.id, prospect_id=prospect_id, product_id=product_id, event_text=event_text)
        out, meta = self.llm.json_call(self.id, system, text, model=self.model(), max_tokens=max_tokens)
        return out, manifest, meta

    def log(self, task, action, reason, manifest=None, meta=None):
        trace.record(self.s, task.get("trigger", task.get("event_id")), self.id, action, reason,
                     task_id=task.get("task_id"), context=manifest, meta=meta)

    def prospect(self, pid):
        return self.s.one("SELECT * FROM pipeline WHERE prospect=?", pid)
