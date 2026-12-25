"""Research agent: decides whether a team fits an offer, and writes what it learned, with its source, to memory.

Fit is matched in code against each product's `fits` entry, so a second product
is picked up from its registry entry alone, with no change here.
"""
from .base import Agent


def _words(x):
    return {w.strip(".,;:()").lower() for w in str(x or "").split() if len(w) > 3}


class ResearchAgent(Agent):
    id = "research"

    def handle(self, task):
        d, pid = task["payload"], task["prospect"]
        src = d.get("source", "market profile")
        scope = f"prospect:{pid}"
        for key in ("company", "role", "need", "budget", "team_size", "stack", "decides"):
            if d.get(key) not in (None, ""):
                self.m.remember(scope, key, d[key], source=src)
        best, best_score, why = None, 0, ""
        for p in self.r.all("product"):
            if p.get("status", "active") != "active":
                continue
            fits = p.get("fits", {})
            text = " ".join(str(d.get(k, "")) for k in ("need", "stack", "role", "company_about"))
            score = len(_words(text) & _words(" ".join(fits.get("keywords", []))))
            budget = d.get("budget_usd")
            if budget is not None and fits.get("min_budget_usd") and float(budget) < float(fits["min_budget_usd"]):
                score = 0
            if score > best_score:
                best, best_score, why = p, score, f"{score} matching need words"
        if not best and not d.get("need"):
            # nothing stated to match on: the brief's offer, and the conversation finds out more
            dp = self.e.default_product()
            prod = self.r.get("product", dp) if dp else None
            budget = d.get("budget_usd")
            mn = (prod or {}).get("fits", {}).get("min_budget_usd")
            if prod and not (budget is not None and mn and float(budget) < float(mn)):
                best, why = prod, "no stated need to match; the main offer, to be confirmed in conversation"
        if not best:
            self.m.remember(scope, "fit", "none", source="research-agent")
            self.e.set_stage(pid, "not_a_fit", "no registered product matches the stated need or budget")
            self.log(task, "no_fit", "no product matches")
            return
        self.m.remember(scope, "fit_product", best["id"], source=f"research-agent ({why})")
        self.log(task, f"fit:{best['id']}", why)
        self.e.add_task({"event_id": task["event_id"], "agent": "outreach", "prospect": pid,
                         "payload": {"kind": "first_touch", "product": best["id"]}, "trigger": task.get("trigger")})
