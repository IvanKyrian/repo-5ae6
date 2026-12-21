#!/usr/bin/env python3
"""Check runbook.json and prove that every entry in it produces a plan.

    python3 check_runbook.py [--runbook runbook.json]

1. Structure: every wallet, position, vault and exchange has the fields plan.py needs, with
   known wallets and chains, https links and step texts that only use known placeholders.
2. Exercise: for every position it writes an alert in margin_bot's format, for every vault and
   exchange a margin alert, runs plan.py on a made-up balance sheet and checks the answer
   (amount, link, where the money comes from).

Ends with "runbook: N/N ok". Exit code 1 if anything fails. Run it after every runbook change.
"""
import argparse, json, math, os, re, string, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument("--runbook", default=os.path.join(HERE, "runbook.json"))
args = ap.parse_args()
rb = json.load(open(args.runbook))
W, CH = rb["wallets"], rb["chains"]
PLACEHOLDERS = {"link", "wallet", "amount", "maturity", "market", "fordefi", "token", "chain"}
results = []


def check(name, ok, why=""):
    results.append(ok)
    print(f"{'ok  ' if ok else 'FAIL'} {name}{'' if ok else '  -> ' + why}")


def steps_ok(steps):
    if not isinstance(steps, list) or not steps:
        return "no steps"
    for s in steps:
        for _, field, _, _ in string.Formatter().parse(s):
            if field and field not in PLACEHOLDERS:
                return f"unknown placeholder {{{field}}} in: {s}"
    return ""


def link_ok(u):
    return isinstance(u, str) and u.startswith("https://")


# ---------------------------------------------------------------- 1. structure
problems = []
addrs = set()
for k, w in W.items():
    if not re.fullmatch(r"0x[a-fA-F0-9]{40}", w.get("address", "")):
        problems.append(f"wallet {k}: bad address")
    if w.get("address", "").lower() in addrs:
        problems.append(f"wallet {k}: address used twice")
    addrs.add(w.get("address", "").lower())
    if not w.get("name"):
        problems.append(f"wallet {k}: no name")

seen_tags = set()
for k, p in rb["levered_positions"].items():
    pre = f"position {k}"
    for f in ("name", "protocol", "wallet", "chain", "alert_tag", "lt", "collateral", "debt", "link", "pms", "steps"):
        if f not in p:
            problems.append(f"{pre}: missing '{f}'")
    if p.get("wallet") not in W:
        problems.append(f"{pre}: wallet '{p.get('wallet')}' is not in wallets")
    if p.get("chain") not in CH:
        problems.append(f"{pre}: chain '{p.get('chain')}' is not in chains")
    if not (0 < float(p.get("lt", 0)) < 1):
        problems.append(f"{pre}: lt must be a fraction like 0.82")
    if not link_ok(p.get("link")):
        problems.append(f"{pre}: link must start with https://")
    if not p.get("pms"):
        problems.append(f"{pre}: pms (how to find it in portfolio_positions) is empty")
    tag = (p.get("alert_tag", "").lower(), p.get("wallet"))
    if tag in seen_tags:
        problems.append(f"{pre}: another position has the same alert_tag and wallet")
    seen_tags.add(tag)
    st = p.get("steps", {})
    if p.get("fix_by") == "add_collateral":
        need = ["add_collateral"]
        if p.get("collateral") != "wstETH":
            problems.append(f"{pre}: add_collateral positions only work with wstETH taken from Aave/Spark")
        for s in p.get("wsteth_sources", []):
            if s not in rb["levered_positions"] or "withdraw" not in rb["levered_positions"][s].get("steps", {}):
                problems.append(f"{pre}: wsteth_source '{s}' is not a position with withdraw steps")
    else:
        need = ["repay"]
        if not p.get("repay_accepts"):
            problems.append(f"{pre}: repay_accepts (tokens the repay takes) is empty")
    if p.get("can_borrow_for_margin"):
        need.append("borrow")
    for s in need:
        e = steps_ok(st.get(s))
        if e:
            problems.append(f"{pre}: steps.{s}: {e}")

ids = set()
for v in rb["vaults"]:
    pre = f"vault {v.get('id')}"
    for f in ("id", "name", "chain", "token", "link", "pms", "steps"):
        if f not in v:
            problems.append(f"{pre}: missing '{f}'")
    if v.get("id") in ids:
        problems.append(f"{pre}: id used twice")
    ids.add(v.get("id"))
    if v.get("chain") not in CH:
        problems.append(f"{pre}: chain '{v.get('chain')}' is not in chains")
    if v.get("token") not in rb["stablecoins"]:
        problems.append(f"{pre}: token '{v.get('token')}' is not in stablecoins")
    if not link_ok(v.get("link")):
        problems.append(f"{pre}: link must start with https://")
    e = steps_ok(v.get("steps"))
    if e:
        problems.append(f"{pre}: steps: {e}")

for k, x in rb["exchanges"].items():
    pre = f"exchange {k}"
    for f in ("name", "alert_tag", "wallet", "deposit_chain", "link", "kl_account_match", "steps", "account_contains"):
        if f not in x:
            problems.append(f"{pre}: missing '{f}'")
    if x.get("wallet") not in W and x.get("wallet") != "ANY":
        problems.append(f"{pre}: wallet '{x.get('wallet')}' is not in wallets")
    if x.get("deposit_chain") not in CH:
        problems.append(f"{pre}: deposit_chain is not in chains")
    for s in ["deposit"] + ([] if x.get("never_source") else ["withdraw"]):
        e = steps_ok(x.get("steps", {}).get(s))
        if e:
            problems.append(f"{pre}: steps.{s}: {e}")

check("structure", not problems, "; ".join(problems))
for pr in problems:
    print("     -", pr)

# ---------------------------------------------------------------- 2. exercise every entry
tmp = tempfile.mkdtemp()


def run(alert, state):
    fa, fs = os.path.join(tmp, "a.txt"), os.path.join(tmp, "s.json")
    open(fa, "w").write(alert)
    json.dump(state, open(fs, "w"))
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "plan.py"), "--alert", fa, "--state", fs,
                        "--runbook", args.runbook], capture_output=True, text=True)
    return r.returncode, r.stdout, (r.stderr.strip().splitlines() or [""])[-1]


def levered_state(cash_wallet="FD1"):
    lev = {}
    for k, p in rb["levered_positions"].items():
        lev[k] = {"collateral_usd": 10_000_000.0, "collateral_units": 5000.0, "debt_usd": 1_000_000.0, "health_rate": 8.0}
    return {"as_of": "made-up balances (check_runbook.py)", "prices": {"wstETH": 2000.0, "WBTC": 50000.0},
            "cash": [], "wsteth_idle": [], "vaults": [], "exchanges": {}, "levered": lev}


some_wallet = next(iter(W))
for k, p in rb["levered_positions"].items():
    if p.get("wallet") not in W:
        continue
    lt, C, hf = float(p["lt"]), 1_000_000.0, 1.15
    D = C * lt / hf
    d = rb["target_distance_to_liquidation"]
    tltv = lt * (1 - d)
    alert = (f"[WARNING] [{p['alert_tag']}] [{CH.get(p['chain'], p['chain'])}] [{W[p['wallet']]['address']}] Liquidity Fund\n"
             f"Health factor {hf:.3f} (alert < 1.2)\n"
             f"Distance to liquidation: {(1 - 1 / hf) * 100:.1f}% collateral price drop\n"
             f"Liquidation price: {p['collateral']} $1,739 (now $2,000, -13.0%)\n"
             f"Supply ~$100,000 collateral to restore HF >= 1.25\n"
             f"Collateral ${C:,.0f} | Debt ${D:,.0f} | LTV {D / C:.2%} (liq threshold {lt * 100:.2f}%)")
    st = levered_state()
    st["cash"] = [{"wallet": some_wallet, "chain": "eth", "symbol": "USDC", "amount": 10_000_000.0}]
    code, out, err = run(alert, st)
    if code:
        check(f"position {k}: plan", False, "crash: " + err)
        continue
    if p.get("fix_by") == "add_collateral":
        units = math.ceil((D / tltv - C) / 2000.0)
        ok = f"## ➡️ Add **{units} {p['collateral']}**" in out and p["link"] in out
        check(f"position {k}: alert -> add {units} {p['collateral']}", ok, out[:400])
    else:
        R = math.ceil((D - C * tltv) / 1000 - 1e-9) * 1000
        ok = out.splitlines()[0][:3] != "# ⚠" and f"{R:,.0f}" in out and "## ➡️ Repay" in out and p["link"] in out
        check(f"position {k}: alert -> repay {R:,.0f}", ok, out[:400])
    if p.get("can_borrow_for_margin"):
        pass  # exercised below as a source

ex_key = next((k for k, x in rb["exchanges"].items() if not x.get("never_source") and x.get("wallet") in W), None)


def margin_alert(x, amount=50_000):
    acct = x["account_contains"][0] if x.get("account_contains") else "Liquidity Fund"
    if acct != "Liquidity Fund":
        acct = f"Liquidity Fund ({acct})"
    return f"[INFO] [{x['alert_tag']}] [{acct}] Margin ratio 25.00%. Send {amount:,.0f} USDC."


for k, x in rb["exchanges"].items():
    st = levered_state()
    st["cash"] = [{"wallet": some_wallet, "chain": "eth", "symbol": "USDC", "amount": 10_000_000.0}]
    code, out, err = run(margin_alert(x), st)
    ok = not code and "## ➡️ Deposit **50,000" in out and x["link"] in out
    check(f"exchange {k}: alert -> deposit 50,000", ok, err if code else out[:400])

if ex_key:
    x = rb["exchanges"][ex_key]
    for v in rb["vaults"]:
        st = levered_state()
        st["levered"] = {}
        st["vaults"] = [{"id": v["id"], "wallet": x["wallet"], "usd": 5_000_000.0}]
        code, out, err = run(margin_alert(x), st)
        money = next((l for l in out.splitlines() if l.startswith("**Money from:**")), "")
        ok = not code and v["name"] in money and v["link"] in out
        check(f"vault {v['id']}: used as the money source", ok, err if code else (money or out[:400]))
    for k, p in rb["levered_positions"].items():
        if not p.get("can_borrow_for_margin"):
            continue
        st = levered_state()
        st["levered"] = {k: {"collateral_usd": 10_000_000.0, "collateral_units": 5000.0, "debt_usd": 1_000_000.0}}
        code, out, err = run(margin_alert(x), st)
        money = next((l for l in out.splitlines() if l.startswith("**Money from:**")), "")
        ok = not code and "orrow" in money and p["link"] in out
        check(f"position {k}: borrow used as the money source", ok, err if code else (money or out[:400]))

code, out, err = run("[WARNING] [Some Unknown Protocol] [Liquidity Fund]\nHealth factor 1.100 (alert < 1.2)\n"
                     "Collateral $1,000,000 | Debt $800,000 | LTV 80.00% (liq threshold 85.00%)", levered_state())
check("unknown position: escalates", not code and out.startswith("# ⚠️"), err if code else out[:200])

print(f"\nrunbook: {sum(results)}/{len(results)} ok")
sys.exit(0 if all(results) else 1)
