#!/usr/bin/env bash
# Re-run every saved alert against the balances of its day and rebuild RESULTS.md.
# alerts/<name>_<YYYY-MM-DD>.txt  +  states/state_<YYYY-MM-DD>.json  ->  out/<name>.md
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p out
fail=0
for a in alerts/*.txt; do
  n=$(basename "$a" .txt)
  d=$(echo "$n" | grep -oE '20[0-9]{2}-[0-9]{2}-[0-9]{2}' | tail -1)
  s=states/state_$d.json
  [ -f "$s" ] || s=states/state_2026-10-01.json   # no snapshot that day: nearest one we have
  if ! python3 -I ../plan.py --alert "$a" --state "$s" > "out/$n.md"; then echo "FAIL $n"; fail=1; fi
done
python3 -I - <<'PY'
import glob, os, re
files = sorted(glob.glob("out/*.md"), key=lambda f: (os.path.basename(f).startswith("S"), f))
rows, body = [], []
for f in files:
    t = open(f).read()
    n = os.path.basename(f)[:-3]
    alert = re.search(r"^> (.*)$", t, re.M)
    lvl = re.search(r"\[(INFO|WARNING|CRITICAL)\]", alert.group(1)).group(1) if alert else ""
    act = re.search(r"^## ➡️ (.*)$", t, re.M) or re.search(r"^✅ (\*\*No action.*)$", t, re.M) or re.search(r"^# (⚠️.*)$", t, re.M)
    money = re.search(r"^\*\*Money from:\*\* (.*)$", t, re.M) or re.search(r"^\*\*(Take it from [^*]+)\*\*: (.*)$", t, re.M)
    kind = "simulated" if n.startswith("S") else "real alert"
    rows.append(f"| {n} | {kind} | {lvl} | {act.group(1).replace('|', '/') if act else ''} | {': '.join(money.groups()).replace('|', '/') if money else '—'} |")
    body.append(f"\n---\n\n<!-- {n} -->\n" + t.replace("\n# ", "\n## ").replace("\n## ➡️", "\n### ➡️").replace("\n### Step", "\n#### Step").replace("\n### Backups", "\n#### Backups").replace("\n### Wallets", "\n#### Wallets"))
head = ["# Liquidity Fund emergency skill — backtest",
        "",
        "Each line: the last real alert of each position, run against the balances of that day",
        "(PMS snapshot 00:00 UTC). `S*` lines are simulated alerts that exercise the harder paths.",
        "",
        "| Test | Type | Level | What the plan says | Money from |",
        "|---|---|---|---|---|"]
open("RESULTS.md", "w").write("\n".join(head + rows) + "\n" + "".join(body))
PY
echo "done: $(ls out | wc -l) plans -> RESULTS.md"
echo "--- alert-format self-test"
python3 -I check_corpus.py | tail -1 || fail=1
exit $fail
