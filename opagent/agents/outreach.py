"""Outreach agent: drafts first messages and follow-ups, and puts them in the outbox.

It may only claim what the product's evidence says, with the evidence id beside
each claim, and only quote the current registry price. The policy check refuses
anything else before it can leave.
"""
from .base import Agent, clean

SYSTEM = ("You write short, plain sales emails for a small software business. Use ONLY facts from the Offer "
          "and the Prospect sections. Every factual claim about the product must cite one evidence id from the "
          "Offer, as an id in the claims list only (never in the email text). State the evidence as written: no adjectives, "
          "no conclusions beyond it (not 'seamless', 'reliable', 'effective', 'ensures'). Do not mention prices unless asked. Never promise anything listed under 'cannot'. "
          "Return JSON: {\"subject\": str, \"body\": str (under 120 words, signed by the owner's agent), "
          "\"claims\": [{\"text\": str, \"evidence_id\": str}]}")


class OutreachAgent(Agent):
    id = "outreach"

    def template(self, kind, prospect, product):
        ev = (product.get("evidence") or [{}])[0]
        name = (prospect.get("name") or "there").split()[0]
        if kind == "first_touch":
            body = (f"Hi {name},\n\n{product.get('pitch', '')}\n\n{ev.get('claim', '')}\n\n"
                    "Would a 20-minute call next week be useful?\n\nOperator agent for "
                    f"{(self.r.get('owner') or {}).get('name', 'the owner')}")
            subj = f"{product['name']} for {prospect.get('company', 'your team')}"
        elif int(prospect.get("touches") or 0) <= 1 and len(product.get("evidence") or []) > 1:
            ask = ((self.r.get("owner") or {}).get("rules") or {}).get("discovery_question")
            if ask and self.s.get("learning:angle") == "question":  # chosen by the weekly forecast (forecast.py)
                return {"subject": f"Re: {product['name']}", "claims": [],
                        "body": f"Hi {name},\n\n{ask}\n\nOperator agent for {(self.r.get('owner') or {}).get('name', 'the owner')}"}
            ev = product["evidence"][1]  # a second, different fact; the last note below says it is the last
            body = (f"Hi {name},\n\nOne more fact about {product['name']}:\n\n{ev['claim']}\n\n"
                    "Would a short call be useful?\n\nOperator agent for "
                    f"{(self.r.get('owner') or {}).get('name', 'the owner')}")
            return {"subject": f"Re: {product['name']}", "body": body, "claims": [{"text": ev["claim"], "evidence_id": ev["id"]}]}
        else:
            body = (f"Hi {name},\n\nFollowing up on my note about {product['name']}. If it is not a fit, "
                    "just say so and I will not write again.\n\nOperator agent for "
                    f"{(self.r.get('owner') or {}).get('name', 'the owner')}")
            subj = f"Re: {product['name']}"
        claims = [{"text": ev["claim"], "evidence_id": ev["id"]}] if ev.get("id") and kind == "first_touch" else []
        return {"subject": subj, "body": body, "claims": claims}

    def handle(self, task):
        pid, d = task["prospect"], task["payload"]
        kind = d.get("kind", "first_touch")
        prospect = self.prospect(pid)
        product_id = d.get("product") or self.m.value(f"prospect:{pid}", "fit_product")
        product = self.r.get("product", product_id)
        if not prospect or not product:
            self.log(task, "skip", "unknown prospect or product")
            return
        out, manifest, meta = self.think(task, SYSTEM + f"\nMessage kind: {kind}.", prospect_id=pid, product_id=product_id)
        draft = clean(out) or self.template(kind, prospect, product)
        if kind == "followup" and self.s.get("learning:angle") == "question":
            draft, out = self.template(kind, prospect, product), None  # the owner's own question, word for word
        if out and draft is not out and not clean(out):
            meta = {**meta, "why": "model draft overclaimed or was empty; evidence template used"}
        self.log(task, f"draft:{kind}", f"product {product_id} v{product['_version']}", manifest, meta)
        self.e.enqueue(task, kind, pid, {**draft, "to": prospect.get("email"), "product": product_id,
                                         "product_version": product["_version"]})
