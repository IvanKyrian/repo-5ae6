#!/usr/bin/env python3
"""Run every real alert variant in corpus/ and check the planner's verdict.

    python3 check_corpus.py [--state states/...json]

Verdicts: plan (a top-up plan), noaction (✅), escalate (⚠️ not covered / not an alert).
A crash or a different verdict is a failure. Exit code 1 if anything fails.
"""
import argparse, glob, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument("--state", default=os.path.join(HERE, "live", "state_2026-12-21T18Z.json"))
args = ap.parse_args()
exp = json.load(open(os.path.join(HERE, "corpus", "expected.json")))
bad = 0
for f in sorted(glob.glob(os.path.join(HERE, "corpus", "*.txt"))):
    n = os.path.basename(f)[:-4]
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "..", "plan.py"), "--alert", f, "--state", args.state],
                       capture_output=True, text=True)
    first = (r.stdout.splitlines() or [""])[0]
    if r.returncode != 0:
        got = "CRASH: " + (r.stderr.strip().splitlines() or ["?"])[-1]
    elif first.startswith("# ✅"):
        got = "noaction"
    elif first.startswith("# ⚠️"):
        got = "escalate"
    elif first[:3] in ("# 🔴", "# 🟠", "# 🟡") or first.startswith(("# 🔴", "# 🟠", "# 🟡")):
        got = "plan"
    else:
        got = "?? " + first
    ok = got == exp.get(n)
    bad += not ok
    action = next((l for l in r.stdout.splitlines() if l.startswith("## ➡️")), first)
    print(f"{'ok  ' if ok else 'FAIL'} {n:42} {got:9} {action[:110]}")
print(f"\n{len(exp) - bad}/{len(exp)} passed")
sys.exit(1 if bad else 0)
