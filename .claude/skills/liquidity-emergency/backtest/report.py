#!/usr/bin/env python3
"""Every backtest in one file: each alert, what the agent answers, and how long the plan took.

    python3 backtest/report.py [--out backtest/BACKTEST.md]

Three groups, all run through plan.py again right now:
  A. latest/       the latest real alert of each position, with the balances of that day
  B. alerts/       older real alerts and simulated stress tests, with the balances of that day
  C. corpus/       every alert format the bot has sent, with the 2026-12-21 18:00 UTC balances,
                   checked against corpus/expected.json
"""
import argparse, glob, json, os, re, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
PLAN = os.path.join(HERE, "..", "plan.py")
ap = argparse.ArgumentParser()
ap.add_argument("--out", default=os.path.join(HERE, "BACKTEST.md"))
args = ap.parse_args()


def run(alert, state):
    t0 = time.perf_counter()
    r = subprocess.run([sys.executable, "-I", PLAN, "--alert", alert, "--state", state], capture_output=True, text=True)
    secs = time.perf_counter() - t0
    out = r.stdout if r.returncode == 0 else "CRASH\n\n```\n" + r.stderr + "\n```\n"
    return out, secs, r.returncode == 0


def verdict(t):
    first = (t.splitlines() or [""])[0]
    if first.startswith("# ✅"):
        return "noaction"
    if first.startswith("# ⚠️"):
        return "escalate"
    if first.startswith(("# 🔴", "# 🟠", "# 🟡")):
        return "plan"
    return "?"


def summary(t):
    first = (t.splitlines() or [""])[0]
    pos = first.split(" — ", 1)[1] if " — " in first else "— (not covered)"
    act = (re.search(r"^## ➡️ (.*)$", t, re.M) or re.search(r"^✅ \*\*(No action[^*]*)\*\*", t, re.M)
           or re.search(r"^# (⚠️.*)$", t, re.M))
    cash = re.search(r"^\*\*Money from:\*\* (.*)$", t, re.M)
    weth = re.search(r"^\*\*Take it from ([^*]+)\*\*: (.*)$", t, re.M)  # Midnight: wstETH from Spark/Aave
    neither = re.search(r"^⚠️ (Neither .*)$", t, re.M)  # Midnight: no source can give the wstETH
    a = act.group(1).replace("**", "").replace("|", "/") if act else ""
    parts = []
    if weth:
        parts.append(f"wstETH from {weth.group(1)} ({weth.group(2).rstrip('.')})")
    if neither:
        parts.append(neither.group(1))
    if cash:
        parts.append(("USDC for that repay: " if weth else "") + cash.group(1))
    m = "; ".join(parts).replace("**", "").replace("|", "/") or "—"
    return pos, a, m


def level(alert):
    m = re.search(r"\[(INFO|WARNING|CRITICAL)\]", alert)
    return m.group(1) if m else "—"


def demote(t):
    """Plan headings (#, ##, ###) go under the test's own ### heading."""
    return re.sub(r"^(#{1,3}) ", lambda m: "#" * (len(m.group(1)) + 3) + " ", t, flags=re.M)


cases = []  # (group, id, alert_file, state_file, when, note, expected)
for line in open(os.path.join(HERE, "latest", "map.tsv")):
    if line.startswith("#") or not line.strip():
        continue
    n, _pos, ts, st, note = line.rstrip("\n").split("\t")
    cases.append(("A", n, os.path.join(HERE, "latest", "alerts", n + ".txt"), os.path.join(HERE, st), ts, note, None))
for a in sorted(glob.glob(os.path.join(HERE, "alerts", "*.txt")), key=lambda f: (os.path.basename(f).startswith("S"), f)):
    n = os.path.basename(a)[:-4]
    d = re.findall(r"20\d\d-\d\d-\d\d", n)[-1]
    st = os.path.join(HERE, "states", f"state_{n}.json")  # a simulated alert can bring its own balances
    if not os.path.exists(st):
        st = os.path.join(HERE, "states", f"state_{d}.json")
    if not os.path.exists(st):
        st = os.path.join(HERE, "states", "state_2026-10-01.json")
    note = "simulated" if n.startswith("S") else "real alert"
    cases.append(("B", n, a, st, d, note, None))
exp = json.load(open(os.path.join(HERE, "corpus", "expected.json")))
for a in sorted(glob.glob(os.path.join(HERE, "corpus", "*.txt"))):
    n = os.path.basename(a)[:-4]
    d = (re.findall(r"20\d\d-\d\d-\d\d", n) or ["—"])[-1]
    cases.append(("C", n, a, os.path.join(HERE, "live", "state_2026-12-21T18Z.json"), d, "alert format", exp.get(n)))

rows = {"A": [], "B": [], "C": []}
body = {"A": [], "B": [], "C": []}
times, bad = [], []
for g, n, a, st, when, note, want in cases:
    alert = open(a).read().strip()
    t, secs, ok = run(a, st)
    times.append(secs)
    got = verdict(t)
    if not ok or (want and got != want):
        bad.append(n)
    pos, act, money = summary(t)
    bal = json.load(open(st)).get("as_of", "")
    i = len(rows[g]) + 1
    anchor = f"{g.lower()}{i}"
    check = "" if want is None else (" ✅" if got == want else f" ❌ expected {want}")
    rows[g].append(f"| [{g}{i}](#{anchor}) | {pos} | {when} | {level(alert)} | {note} | {act}{check} | {money} | {secs:.2f} s |")
    body[g].append(f"\n---\n\n<a id=\"{anchor}\"></a>\n### {g}{i} · {pos} · {when} · {note}\n\n"
                   f"**Alert as posted in #bf_bot_alerts:**\n\n```\n{alert}\n```\n\n"
                   f"**What the agent replies** (balances: {bal}; computed in {secs:.2f} s):\n\n{demote(t)}\n")

titles = {
    "A": ("A. Latest real alert of each position",
          "The last alert margin_bot posted for each position. Where the last one needs no action, the last one that did "
          "need action is shown too. Balances of that day (PMS snapshot 00:00 UTC; the AAVE one uses live balances)."),
    "B": ("B. Older real alerts and simulated stress tests",
          "Older real alerts with the balances of their day, plus simulated alerts for the hard cases: "
          "a big ETH drop on Midnight, a big Hyperliquid deposit that empties the cash and the positions to source cash "
          "from, a position the agent does not know (it must escalate), an ETH crash where AAVE and Spark are both "
          "below HF 1 (neither can give wstETH to Midnight), and Spark below HF 1 (it must take the wstETH from AAVE)."),
    "C": ("C. Every alert format the bot has sent",
          "Every different way margin_bot has written an alert, run against the 2026-12-21 18:00 UTC balances. "
          "✅ means the agent gave the expected kind of answer (a plan, No action, or escalate)."),
}
head = ["# Liquidity Fund Emergency Top-up — backtest",
        "",
        f"Built {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())} by `python3 backtest/report.py`. "
        f"**{len(cases)} alerts, {len(cases) - len(bad)} OK**{' — FAILED: ' + ', '.join(bad) if bad else ''}.",
        "",
        f"Time to compute one plan (the script, once the balances are in): average {sum(times) / len(times):.2f} s, "
        f"slowest {max(times):.2f} s. In Claude.ai, reading the balances and writing the answer comes on top of that.",
        "",
        "Click a test number to see the full answer."]
out = head
for g in "ABC":
    out += ["", f"## {titles[g][0]}", "", titles[g][1], "",
            "| Test | Position | Alert date (UTC) | Level | Type | What the agent says | Money from | Time |",
            "|---|---|---|---|---|---|---|---|"] + rows[g]
out.append("\n# Full answers")
for g in "ABC":
    out.append(f"\n## {titles[g][0]}")
    out += body[g]
open(args.out, "w").write("\n".join(out) + "\n")
print(f"{len(cases)} alerts, {len(cases) - len(bad)} OK; avg {sum(times) / len(times):.2f} s, max {max(times):.2f} s -> {args.out}")
sys.exit(1 if bad else 0)
