"""Scores versions of the system on the same cases, k times each: pass^k is the share of cases passed in all k runs.

    python3 evals/run.py --k 3                        the working tree, no model
    python3 evals/run.py --k 3 --model                with the real model (costs a few cents)
    python3 evals/run.py --k 3 --rev 9990e4a          an earlier commit, from a temporary checkout
    python3 evals/run.py --ablate no-event-dedup      the working tree with one safeguard taken out (evals/ablate.py)

Writes evals/results/<version>[-model].json.
"""
import argparse
import concurrent.futures
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from cases import CASES  # noqa: E402


def one(root, name, model, ablate):
    env = {**os.environ, "EVAL_ROOT": str(root), "EVAL_ABLATE": ablate or ""}
    if not model:
        env["OPENROUTER_API_KEY"] = ""
    try:
        p = subprocess.run([sys.executable, str(HERE / ("ablate.py" if ablate else "bench.py")), name], capture_output=True, text=True,
                           timeout=170, env=env, cwd=root)
        line = next((ln for ln in p.stdout.splitlines() if ln.startswith("RESULT ")), None)
        return json.loads(line[7:]) if line else {"case": name, "pass": False, "why": "no result: " + (p.stderr or "")[-250:]}
    except subprocess.TimeoutExpired:
        return {"case": name, "pass": False, "why": "timed out"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, default=3)
    ap.add_argument("--rev")
    ap.add_argument("--model", action="store_true")
    ap.add_argument("--ablate")
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--jobs", type=int, default=6)
    a = ap.parse_args()
    root, tmp = ROOT, None
    git = lambda *x: subprocess.run(["git", *x], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    version = git("rev-parse", "--short", a.rev or "HEAD")
    dirty = not a.rev and bool(git("status", "--porcelain", "--", "opagent", "registries"))
    if a.rev:
        tmp = pathlib.Path(tempfile.mkdtemp(prefix="eval-rev-"))
        subprocess.run(f"git archive {version} | tar -x -C {tmp}", shell=True, cwd=ROOT, check=True)
        if a.model and (ROOT / ".env").exists():
            shutil.copy(ROOT / ".env", tmp / ".env")
        root = tmp
    names = a.only or list(CASES)
    t0 = time.time()
    try:
        with concurrent.futures.ThreadPoolExecutor(a.jobs) as pool:
            res = list(pool.map(lambda n: one(root, n, a.model, a.ablate), [n for n in names for _ in range(a.k)]))
    finally:
        if tmp:
            shutil.rmtree(tmp)
    rows = []
    for n in names:
        rs = [r for r in res if r["case"] == n]
        rows.append({"case": n, "source": CASES[n]["source"], "about": CASES[n]["about"], "passed": sum(r["pass"] for r in rs), "k": a.k,
                     "all_k": all(r["pass"] for r in rs), "why": next((r["why"] for r in rs if not r["pass"]), "")})
    out = {"version": version + ("+uncommitted" if dirty else ""), "ablated": a.ablate, "model": a.model, "k": a.k, "cases": len(rows),
           "pass_k": round(sum(r["all_k"] for r in rows) / len(rows), 3), "pass_1": round(sum(r["pass"] for r in res) / len(res), 3),
           "cost_usd": round(sum(r.get("cost_usd", 0) for r in res), 5), "model_calls": sum(r.get("model_calls", 0) for r in res),
           "run_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "wall_seconds": round(time.time() - t0), "results": rows}
    (HERE / "results").mkdir(exist_ok=True)
    name = version + (f"-{a.ablate}" if a.ablate else "") + ("-model" if a.model else "")
    if not a.only:
        (HERE / "results" / f"{name}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(f"{out['version']} {a.ablate or ''} pass^{a.k} {out['pass_k']:.0%} ({sum(r['all_k'] for r in rows)}/{len(rows)}), "
          f"USD {out['cost_usd']}, {out['wall_seconds']} s")
    for r in rows:
        if not r["all_k"]:
            print(f"  {r['passed']}/{a.k} {r['case']}: {r['why'][:200]}")


if __name__ == "__main__":
    main()
