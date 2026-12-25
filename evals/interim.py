"""Each interim scenario before and after: its case with the safeguard out, then in, k times each.

    python3 evals/interim.py --k 5      writes evals/results/interim-before-after.json
"""
import argparse
import concurrent.futures
import json
import pathlib
import re
import subprocess

from run import HERE, ROOT, one

ap = argparse.ArgumentParser()
ap.add_argument("--k", type=int, default=5)
k = ap.parse_args().k
src = (HERE / "ablate.py").read_text()
ABL = re.findall(r'"([a-z-]+)": \((\w+), "(\w+)", "([\w-]+)"\)', src)
jobs = [(scn, case, ab, safeguard) for ab, _, case, scn in ABL for safeguard in (False, True) for _ in range(k)]
with concurrent.futures.ThreadPoolExecutor(5) as pool:
    res = list(pool.map(lambda j: one(ROOT, j[1], False, None if j[3] else j[2]), jobs))
rows = []
for ab, _, case, scn in ABL:
    pick = lambda sg: [r for r, j in zip(res, jobs) if j[0] == scn and j[3] == sg]
    rows.append({"scenario": scn, "case": case, "safeguard_removed": ab, "before": f"{sum(r['pass'] for r in pick(False))}/{k}",
                 "after": f"{sum(r['pass'] for r in pick(True))}/{k}", "before_failed_with": next((r["why"] for r in pick(False) if not r["pass"]), ""),
                 "after_failed_with": next((r["why"] for r in pick(True) if not r["pass"]), "")})
ver = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
(HERE / "results").mkdir(exist_ok=True)
(HERE / "results" / "interim-before-after.json").write_text(json.dumps({"version": ver, "k": k, "rows": rows}, indent=1) + "\n")
for r in rows:
    print(r["scenario"], "before", r["before"], "after", r["after"], "|", r["before_failed_with"][:110], "|", r["after_failed_with"][:110])
