"""Settings from .env (never committed) and the environment."""
import os
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _load_env():
    p = ROOT / ".env"
    if not p.exists():
        return
    for line in p.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip())


_load_env()


def get(key, default=None):
    v = os.environ.get(key)
    return v if v not in (None, "") else default


STATE_DIR = pathlib.Path(get("OPERATOR_STATE", str(ROOT / "state")))
REGISTRY_DIR = ROOT / "registries"
DAILY_BUDGET_USD = float(get("DAILY_BUDGET_USD", "1.00"))
MODEL_CHEAP = get("OPENROUTER_MODEL_CHEAP", "openai/gpt-4o-mini")
MODEL_STRONG = get("OPENROUTER_MODEL_STRONG", MODEL_CHEAP)
