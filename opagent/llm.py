"""Model calls through OpenRouter, with a hard daily spending limit.

Every call is metered per agent and per day. When the day's budget is spent, or
no key is set, the agent falls back to its deterministic template and the trace
says so (model = "template"). The agents never depend on a model being there.
"""
import concurrent.futures
import json
import time

import requests

from . import config

URL = "https://openrouter.ai/api/v1/chat/completions"
# Fallback estimate per million tokens when the provider does not report cost.
EST_IN_PER_M, EST_OUT_PER_M = 0.15, 0.60


# requests' timeout counts silence, not the whole call: final run 1 waited 138 s on one answer. This limit is total.
TOTAL_S = 20
_POOL = concurrent.futures.ThreadPoolExecutor(max_workers=12, thread_name_prefix="llm")
# Some new connections stall in the TLS handshake (measured 25 Dec: 14 of 24), so connections are kept open and
# a stalled one is given up early and tried again. A call that did connect is not repeated.
CONNECT_S, CONNECT_TRIES = 2.5, 6
_HTTP = requests.Session()
_HTTP.mount("https://", requests.adapters.HTTPAdapter(pool_connections=1, pool_maxsize=12))


def _post(body, key):
    end = time.time() + TOTAL_S
    for attempt in range(CONNECT_TRIES):
        try:
            return _HTTP.post(URL, json=body, timeout=(CONNECT_S, TOTAL_S),
                              headers={"Authorization": f"Bearer {key}", "X-Title": "operator-agent"})
        except (requests.ConnectionError, requests.Timeout) as e:
            # a stalled handshake is reported as a read timeout, but with the connect limit in its text
            waited_for_answer = isinstance(e, requests.ReadTimeout) and f"timeout={CONNECT_S}" not in str(e)
            if waited_for_answer or time.time() + CONNECT_S > end or attempt == CONNECT_TRIES - 1:
                raise


class Budget:
    def __init__(self, store, daily_usd=None):
        self.s = store
        self.daily = config.DAILY_BUDGET_USD if daily_usd is None else daily_usd

    def day(self):
        # A simulated day when the clock is virtual, else the wall-clock day.
        v = self.s.now_ms()
        return f"v{v // 86_400_000}" if v else time.strftime("%Y-%m-%d", time.gmtime())

    def spent(self, day=None):
        r = self.s.one("SELECT COALESCE(SUM(usd),0) AS u FROM cost WHERE day=?", day or self.day())
        return r["u"]

    def can_spend(self):
        return self.spent() < self.daily

    def add(self, agent, usd):
        self.s.x("INSERT INTO cost(day,agent,usd,calls) VALUES(?,?,?,1) ON CONFLICT(day,agent) "
                 "DO UPDATE SET usd=usd+excluded.usd, calls=calls+1", self.day(), agent, usd)


class LLM:
    def __init__(self, store):
        self.budget = Budget(store)
        self.key = config.get("OPENROUTER_API_KEY")

    def available(self):
        return bool(self.key) and self.budget.can_spend()

    def json_call(self, agent, system, user, model=None, max_tokens=500):
        """Returns (parsed_json_or_None, meta). meta carries model, tokens and cost."""
        model = model or config.MODEL_CHEAP
        meta = {"model": "template", "tokens_in": 0, "tokens_out": 0, "cost_usd": 0.0}
        if not self.available():
            meta["why"] = "no key" if not self.key else "daily budget spent"
            return None, meta
        body = {"model": model, "max_tokens": max_tokens, "temperature": 0.2,
                "response_format": {"type": "json_object"}, "usage": {"include": True},
                "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
        try:
            r = _POOL.submit(_post, body, self.key).result(TOTAL_S)
            r.raise_for_status()
            d = r.json()
        except Exception as e:  # network or provider failure: fall back, never crash the run
            meta["why"] = f"provider error: {type(e).__name__} {str(e)[:120]}"
            return None, meta
        u = d.get("usage") or {}
        tin, tout = u.get("prompt_tokens", 0), u.get("completion_tokens", 0)
        cost = u.get("cost")
        if cost is None:
            cost = tin / 1e6 * EST_IN_PER_M + tout / 1e6 * EST_OUT_PER_M
        self.budget.add(agent, float(cost))
        meta.update(model=d.get("model", model), tokens_in=tin, tokens_out=tout, cost_usd=float(cost))
        text = (d.get("choices") or [{}])[0].get("message", {}).get("content") or ""
        try:
            return json.loads(text[text.find("{"): text.rfind("}") + 1]), meta
        except Exception:
            meta["why"] = "unparseable answer"
            return None, meta
