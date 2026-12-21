#!/usr/bin/env python3
"""Test the skill and pack it as a zip ready to upload to Claude.

    python3 package.py --note "added Aave Base cbBTC position" --out /mnt/user-data/outputs

1. Runs check_runbook.py and backtest/check_corpus.py. If either fails, nothing is packed.
2. Stamps runbook.json: skill_version gets the update time and the note, and the note is added
   to changelog. Every plan prints that stamp at the bottom, so you can see which upload is live.
3. Writes <out>/"Liquidity Fund Emergency Top-up Instructions.zip" (always that name) with the
   folder liquidity-emergency/ inside.
"""
import argparse, datetime, json, os, subprocess, sys, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ["SKILL.md", "runbook.json", "plan.py", "kl_to_state.py", "live_onchain.py", "check_runbook.py",
         "package.py", "backtest/check_corpus.py", "backtest/report.py"]
DIRS = ["backtest/corpus", "backtest/live", "backtest/alerts", "backtest/states", "backtest/latest"]

ap = argparse.ArgumentParser()
ap.add_argument("--note", required=True, help="what changed, one line (goes in the changelog)")
ap.add_argument("--out", default=os.path.join(HERE, "dist"), help="folder for the zip")
args = ap.parse_args()

for cmd in (["check_runbook.py"], ["backtest/check_corpus.py"]):
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, *cmd[0].split("/"))], capture_output=True, text=True)
    last = (r.stdout.strip().splitlines() or ["?"])[-1]
    print(f"{cmd[0]}: {last}")
    if r.returncode:
        print(r.stdout[-3000:], r.stderr[-1000:])
        sys.exit("Tests failed: nothing packed. Fix runbook.json and run again.")

now = datetime.datetime.now(datetime.timezone.utc)
p = os.path.join(HERE, "runbook.json")
rb = json.load(open(p))
base = rb["skill_version"].split(" (")[0]          # "liquidity-emergency v3.2"
rb["skill_version"] = f"{base} (updated {now:%Y-%m-%d %H:%M} UTC: {args.note})"
rb.setdefault("changelog", []).append({"when": f"{now:%Y-%m-%d %H:%M} UTC", "what": args.note})
json.dump(rb, open(p, "w"), indent=2, ensure_ascii=False)
open(p, "a").write("\n")

os.makedirs(args.out, exist_ok=True)
ZIP_NAME = "Liquidity Fund Emergency Top-up Instructions.zip"  # always the same name; the date is inside
zp = os.path.join(args.out, ZIP_NAME)
if os.path.exists(zp):
    os.remove(zp)
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    for f in FILES:
        z.write(os.path.join(HERE, f), "liquidity-emergency/" + f)
    for d in DIRS:
        for root, _, names in os.walk(os.path.join(HERE, d)):
            for n in sorted(names):
                full = os.path.join(root, n)
                z.write(full, "liquidity-emergency/" + os.path.relpath(full, HERE))
print(f"version: {rb['skill_version']}")
print(f"zip: {zp}")
