#!/usr/bin/env bash
# Latest real alert of every Liquidity Fund position -> what liquidity-emergency v3 answers.
# map.tsv: alert name, position, Slack time (UTC), balances file, note.  Output: out/*.md + LATEST.md
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p latest/out
grep -v '^#' latest/map.tsv | while IFS=$'\t' read -r n pos ts st note; do
  python3 -I ../plan.py --alert "latest/alerts/$n.txt" --state "$st" > "latest/out/$n.md"
done
python3 -I - <<'PY'
import json, re
rows, body = [], []
for line in open("latest/map.tsv"):
    if line.startswith("#") or not line.strip():
        continue
    n, pos, ts, st, note = line.rstrip("\n").split("\t")
    t = open(f"latest/out/{n}.md").read()
    alert = open(f"latest/alerts/{n}.txt").read().strip()
    lvl = re.search(r"\[(INFO|WARNING|CRITICAL)\]", alert).group(1)
    act = (re.search(r"^## ➡️ (.*)$", t, re.M) or re.search(r"^✅ \*\*(No action[^*]*)\*\*", t, re.M)
           or re.search(r"^# (⚠️.*)$", t, re.M))
    money = (re.search(r"^\*\*Money from:\*\* (.*)$", t, re.M)
             or re.search(r"^\*\*(Take it from [^*]+)\*\*: (.*)$", t, re.M))
    s = json.load(open(st))
    bal = s.get("as_of", "")
    a = act.group(1).replace("**", "").replace("|", "/") if act else ""
    m = ": ".join(money.groups()).replace("|", "/") if money else "—"
    rows.append(f"| {pos} | {ts} | {lvl} | {note} | {a} | {m} | {bal} |")
    body.append(f"\n---\n\n## {pos} — alert {ts} UTC ({note})\n\n**Alert exactly as posted in #bf_bot_alerts:**\n\n```\n{alert}\n```\n\n"
                f"**What liquidity-emergency v3 replies** (balances: {bal}):\n\n"
                + t.replace("\n# ", "\n### ").replace("\n## ➡️", "\n#### ➡️").replace("\n### Step", "\n##### Step")
                   .replace("\n### Backups", "\n##### Backups").replace("\n### Wallets", "\n##### Wallets")
                   .replace("\n### Check", "\n##### Check"))
head = ["# Latest alert of every position → what the skill answers",
        "",
        "For each Liquidity Fund position: the last real alert margin_bot posted in #bf_bot_alerts, and the reply",
        "liquidity-emergency v3 gives for it. Where the last alert needs no action, the last alert that did need",
        "action is shown too. Each plan uses the balances of that day (PMS snapshot 00:00 UTC); the Aave one uses",
        "live balances. Rebuild: `bash backtest/latest/build.sh`.",
        "",
        "| Position | Alert (UTC) | Level | Which alert | What v3 says | Money from | Balances used |",
        "|---|---|---|---|---|---|---|"]
open("latest/LATEST.md", "w").write("\n".join(head + rows) + "\n" + "".join(body))
print("\n".join(rows))
PY
