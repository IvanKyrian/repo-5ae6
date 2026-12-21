#!/usr/bin/env python3
"""Liquidity Fund emergency planner.

Reads a margin_bot alert and a state file (balances), and prints step-by-step
instructions with a link in every step. All maths and ordering happen here so
the agent never computes amounts by hand.

    python3 plan.py --alert alert.txt --state state.json [--target 20]

Logic (see SKILL.md):
  * DeFi health alert (market falling): repay debt to get back to the target
    distance to liquidation. Midnight: add wstETH collateral taken out of Aave or
    Spark (never buy ETH).
  * Exchange margin alert (market rising): deposit the USDC the bot asks for.
  * Where the money comes from, in this order:
      1. idle stablecoins in our wallets
      2. vaults with no liquidation risk (withdraw)
      3. free margin on another exchange (never Binance: withdrawals need Falcon)
      4. only for exchange top-ups: borrow on Aave / Spark up to the target
    Inside each group, fewest moves first (same wallet and chain needs no move).
"""
import argparse
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIND_RANK = {"cash": 0, "vault": 1, "exchange": 2, "borrow": 3}


# --------------------------------------------------------------------------- utils
def num(s):
    """'5,282,415' / '4.4E+4' / '138,025.64' -> float."""
    return float(str(s).replace(",", "").replace("$", "").strip())


def usd(x):
    return f"{x:,.0f}"


def ceil_to(x, step):
    return math.ceil(x / step - 1e-9) * step


def short(addr):
    return f"{addr[:6]}…{addr[-4:]}"


class RB:
    def __init__(self, path):
        with open(path) as f:
            self.d = json.load(f)
        self.wallets = self.d["wallets"]
        self.chains = self.d["chains"]
        self.links = self.d["links"]
        self.levered = self.d["levered_positions"]
        self.exchanges = self.d["exchanges"]
        self.vaults = {v["id"]: v for v in self.d["vaults"]}
        self.min_src = self.d.get("min_source_usd", 1000)

    def wname(self, key):
        if key == "ANY":
            return "any ForDefi wallet"
        w = self.wallets[key]
        return f"{w['name']} ({short(w['address'])})"

    def wkey_by_addr(self, addr):
        for k, w in self.wallets.items():
            if w["address"].lower() == (addr or "").lower():
                return k
        return None

    def chain(self, c):
        return self.chains.get(c, c)


# --------------------------------------------------------------------------- alert parsing
def parse_alert(text):
    t = text.replace("&lt;", "<").replace("&gt;", ">").strip()
    first = t.splitlines()[0] if t else ""
    tags = re.findall(r"\[([^\]]+)\]", first)
    a = {"raw": t, "first_line": first, "tags": tags}
    a["level"] = tags[0] if tags and tags[0] in ("INFO", "WARNING", "CRITICAL") else "INFO"
    m = re.search(r"0x[a-fA-F0-9]{40}", t)
    a["wallet_addr"] = m.group(0) if m else None
    P = r"([\d,]+(?:\.\d+)?(?:[eE][+]?\d+)?)"  # 1,571.41 / 4.4E+4 / 144918.11
    if re.search(r"Health factor\s+[\d.]+", t):
        a["kind"] = "health"
        g = lambda p: (re.search(p, t) or [None, None])[1]
        a["hf"] = float(g(r"Health factor\s+([\d.]+)"))
        thr = g(r"alert\s*<\s*([\d.]+)")
        a["alert_threshold"] = float(thr) if thr else None
        d = g(r"Distance to liquidation:\s*([\d.]+)%")
        a["distance"] = float(d) / 100 if d else (1 - 1 / a["hf"] if a["hf"] > 0 else 0)
        # "Health factor 1.555 is above the pull-collateral level (1.5385) / Excess collateral: withdraw ~$X"
        a["excess"] = "pull-collateral" in t or "Excess collateral" in t
        exc = g(r"withdraw ~\$([\d,\.]+)")
        a["excess_usd"] = num(exc) if exc else None
        m = re.search(r"Liquidation price:\s*(\w+)\s*\$([\d,\.]+)\s*\(now\s*\$([\d,\.]+)", t)
        if m:
            a["asset"], a["liq_price"], a["price"] = m.group(1), num(m.group(2)), num(m.group(3))
        m = re.search(r"Collateral \$([\d,\.]+)\s*\|\s*Debt \$([\d,\.]+)", t)
        if m:
            a["collateral_usd"], a["debt_usd"] = num(m.group(1)), num(m.group(2))
        lt = g(r"liq threshold\s*([\d.]+)%")
        a["lt"] = float(lt) / 100 if lt else None
        sup = g(r"Supply ~\$([\d,\.]+) collateral")
        a["bot_supply_usd"] = num(sup) if sup else None
        mat = g(r"maturity\s+(\d{4}-\d{2}-\d{2}(?: \d{2}:\d{2} UTC)?)")
        a["maturity"] = mat
    elif re.search(r"[Ss]end\s+" + P + r"\s+(?:USDT/USDC|USDC|USDT)", t):
        a["kind"] = "margin"
        m = re.search(r"\[(xyz:[A-Za-z0-9]+)\]", t)
        a["isolated_market"] = m.group(1) if (m and "isolated margin" in t) else None
        m = re.search(r"[Ss]end\s+" + P + r"\s+(?:USDT/USDC|USDC|USDT)", t)
        a["amount"] = num(m.group(1)) if m else None
        m = re.search(r"Margin ratio:?\s*([\d.]+)%", t)
        a["margin_ratio"] = float(m.group(1)) / 100 if m else None
        m = re.search(r"market price:\s*" + P + r",\s*liquidation price:\s*" + P, t)
        if m:
            a["mark"], a["liq_price"] = num(m.group(1)), num(m.group(2))
        a["account"] = tags[2] if len(tags) > 2 and tags[0] in ("INFO", "WARNING", "CRITICAL") else ""
    else:
        a["kind"] = "unknown"
    return a


def identify(rb, a):
    tags_l = [x.lower() for x in a["tags"]]
    raw_l = a["raw"].lower()
    if a["kind"] == "unknown":
        return None, ("This is not a top-up alert (no health factor and no amount to send). "
                      "Nothing to do with it here: paste the margin_bot alert from #bf_bot_alerts.")
    if any(x in raw_l for x in ("btc fund", "eth fund")) and "liquidity fund" not in raw_l:
        return None, "This alert is for another fund (not the Liquidity Fund). This runbook does not cover it."
    wkey = rb.wkey_by_addr(a["wallet_addr"]) if a["wallet_addr"] else None
    if a["wallet_addr"] and not wkey:
        return None, f"Wallet {a['wallet_addr']} is not a Liquidity Fund wallet in this runbook."
    if a["kind"] == "health":
        for key, lp in rb.levered.items():
            if lp["alert_tag"].lower() in tags_l and (wkey is None or wkey == lp["wallet"]):
                return ("levered", key), None
        return None, ("This position is not in the runbook (protocol/wallet not recognised). "
                      f"Do not improvise: call {rb.d['escalate_to']}.")
    for key, ex in rb.exchanges.items():
        if ex["alert_tag"].lower() in tags_l:
            acct = a.get("account", "")
            ok = ex.get("account_contains", [])
            if ok and not any(s.lower() in acct.lower() for s in ok):
                return None, (f"This {ex['name']} account (“{acct}”) is not the Liquidity Fund account in this "
                              f"runbook. Do not improvise: call {rb.d['escalate_to']}.")
            return ("exchange", key), None
    return None, f"Exchange not in the runbook. Call {rb.d['escalate_to']}."


# --------------------------------------------------------------------------- sourcing
class Piece:
    def __init__(self, kind, label, wallet, chain, token, available, pull_steps, ref=None):
        self.kind, self.label, self.wallet, self.chain = kind, label, wallet, chain
        self.token, self.available, self.pull_steps, self.ref = token, available, pull_steps, ref
        self.take = 0.0


def fmt_steps(steps, **kw):
    out = []
    for s in steps:
        try:
            out.append(s.format(**kw))
        except (KeyError, IndexError):
            out.append(s)
    return out


def candidates(rb, st, mode, dest_wallet, dest_chain, accepts, exclude_exchange=None, tltv=None, levered_used=None):
    c = []
    for row in st.get("cash", []):
        if row["amount"] >= rb.min_src and row["symbol"] in rb.d["stablecoins"]:
            c.append(Piece("cash", f"Idle {row['symbol']} in {rb.wname(row['wallet'])} on {rb.chain(row['chain'])}",
                           row["wallet"], row["chain"], row["symbol"], row["amount"], [
                               f"Check the balance: {rb.links['debank'].format(address=rb.wallets[row['wallet']]['address'])}"]))
    for row in st.get("vaults", []):
        v = rb.vaults.get(row["id"])
        if not v or row["usd"] < rb.min_src:
            continue
        c.append(Piece("vault", f"Withdraw from {v['name']} ({rb.wname(row['wallet'])}, {rb.chain(v['chain'])})",
                       row["wallet"], v["chain"], v["token"], row["usd"], v["steps"], ref=v))
    for key, ex in rb.exchanges.items():
        if key == exclude_exchange:
            continue
        e = st.get("exchanges", {}).get(key)
        if not e or ex.get("never_source"):
            continue
        if (e.get("can_pull") or 0) < rb.min_src:
            continue
        land = ex.get("withdraw_lands_on") or (dest_chain if dest_chain in ("eth", "arb") else "eth")
        c.append(Piece("exchange", f"Withdraw free margin from {ex['name']} ({rb.wname(ex['wallet'])})",
                       ex["wallet"], land, "USDC", e["can_pull"], ex["steps"]["withdraw"], ref=ex))
    if mode == "pump":
        for key, lp in rb.levered.items():
            s = st.get("levered", {}).get(key)
            if not s or not lp.get("can_borrow_for_margin"):
                continue
            t = lp["lt"] * (1 - tltv)
            head = s["collateral_usd"] * t - s["debt_usd"]
            if head >= rb.min_src:
                c.append(Piece("borrow", f"Borrow USDC on {lp['name']} (stays at the target)", lp["wallet"],
                               lp["chain"], "USDC", head, lp["steps"]["borrow"], ref=lp))

    def cost(p):
        k = 0
        if dest_wallet not in ("ANY", p.wallet):
            k += 1
        if p.chain != dest_chain:
            k += 1
        if p.token not in accepts:
            k += 1
        return k

    c.sort(key=lambda p: (KIND_RANK[p.kind], cost(p), -p.available))
    return c


def source_cash(rb, st, need, mode, dest_wallet, dest_chain, accepts, **kw):
    cands = candidates(rb, st, mode, dest_wallet, dest_chain, accepts, **kw)
    left = need
    used = []
    for p in cands:
        if left <= 0:
            break
        p.take = min(p.available, left)
        if p.kind != "cash":
            p.take = min(p.available, ceil_to(p.take, 1000))
        left -= p.take
        used.append(p)
    backups = [p for p in cands if p not in used]
    return used, max(0.0, left), backups


def piece_steps(rb, p, dest_wallet, dest_chain, accepts, dest_token_note=None):
    """Steps to bring one piece of money to (dest_wallet, dest_chain) in an accepted token."""
    out = []
    amt = usd(p.take)
    w = rb.wname(p.wallet)
    if p.kind != "cash":
        link = p.ref.get("link", "") if p.ref else ""
        # emptying the source: say "Max" so nobody types a number that is a few dollars too high
        pull_amt = f"Max (≈ {amt})" if p.kind == "vault" and p.take >= p.available * 0.995 else amt
        title = {"vault": f"Withdraw {amt} {p.token} from {p.ref['name'] if p.ref else ''}",
                 "exchange": f"Withdraw {amt} USDC from {p.ref['name'] if p.ref else ''}",
                 "borrow": f"Borrow {amt} USDC on {p.ref['name'] if p.ref else ''}"}[p.kind]
        out.append((title, fmt_steps(p.pull_steps, link=link, wallet=w, amount=pull_amt, chain=rb.chain(p.chain))))
    else:
        if dest_wallet in ("ANY", p.wallet) and p.chain == dest_chain and p.token in accepts:
            out.append((f"Use the {amt} {p.token} already in {w} on {rb.chain(p.chain)} — nothing to move",
                        p.pull_steps))
        else:
            out.append((f"Take {amt} idle {p.token} from {w} on {rb.chain(p.chain)}", p.pull_steps))
    token = p.token
    delivered = False
    if p.chain != dest_chain:
        recv = "USDC.e" if dest_chain == "world" else (accepts[0] if accepts else "USDC")
        other = dest_wallet not in ("ANY", p.wallet)
        if other:  # one transaction: bridge straight into the destination wallet
            dw = rb.wallets[dest_wallet]
            rcpt = f"Recipient → **{dw['name']}** `{dw['address']}` (paste it, check the first and last 4)"
            title = f"Bridge {amt} {token} from {rb.chain(p.chain)} to {rb.chain(dest_chain)}, into {rb.wname(dest_wallet)}"
        else:
            rcpt = "Recipient = the same wallet"
            title = f"Bridge {amt} {token} from {rb.chain(p.chain)} to {rb.chain(dest_chain)}"
        steps = [f"Open {rb.links['bungee']} (backup: {rb.links['transporter']})",
                 f"Connect **{w}** with the ForDefi extension",
                 f"From **{rb.chain(p.chain)}** · {token} · **{amt}** → To **{rb.chain(dest_chain)}** · **{recv}**",
                 f"{rcpt} → Bridge → sign in ForDefi (usually 1–5 min)"]
        if dest_token_note:
            steps.append(dest_token_note)
        out.append((title, steps))
        token = recv
        delivered = other
    elif token not in accepts:
        tk = rb.d["tokens"].get(dest_chain, {})
        to = accepts[0]
        if dest_chain == "eth" and token in tk and to in tk:
            link = rb.links["swap_eth"].format(**{"from": tk[token], "to": tk[to]})
        else:
            link = "https://swap.defillama.com"
        out.append((f"Swap {amt} {token} → {to}", [f"Open {link}", f"Connect **{w}** with the ForDefi extension",
                                                   f"Swap **{amt} {token}** to **{to}** → sign in ForDefi"]))
        token = to
    if dest_wallet not in ("ANY", p.wallet) and not delivered:
        dw = rb.wallets[dest_wallet]
        out.append((f"Move {amt} {token} from {w} to {rb.wname(dest_wallet)}",
                    [f"Open {rb.links['fordefi']} → wallet **{w}**",
                     f"**Send** {amt} {token} on **{rb.chain(dest_chain)}** to **{dw['name']}** `{dw['address']}` → sign"]))
    return out


# --------------------------------------------------------------------------- rendering
class Out:
    def __init__(self):
        self.lines = []
        self.sec = 0
        self.sub = 0

    def __call__(self, s=""):
        self.lines.append(s)

    def section(self, title):
        self.sec += 1
        self.sub = 0
        self(f"### Step {self.sec} — {title}")

    def steps(self, title, steps):
        self.sub += 1
        self(f"**{self.sec}.{self.sub} {title}**")
        for s in steps:
            self(f"   - {s}")
        self()

    def text(self):
        return "\n".join(self.lines).rstrip() + "\n"


def header(o, rb, a, title, where):
    urgency = {"CRITICAL": "🔴 ACT NOW", "WARNING": "🟠 Act now", "INFO": "🟡 Act"}.get(a["level"], "🟡 Act")
    o(f"# {urgency} — {title}")
    o(f"_{where}_")
    o()
    o(f"> {a['first_line']}")
    o()


def piece_link(rb, p):
    if p.kind == "cash":
        return rb.links["debank"].format(address=rb.wallets[p.wallet]["address"])
    return p.ref.get("link", "") if p.ref else ""


def money_from(o, rb, used, dest_wallet, dest_chain, accepts):
    parts = []
    for p in used:
        if p.kind == "cash":
            moved = not (dest_wallet in ("ANY", p.wallet) and p.chain == dest_chain and p.token in accepts)
            parts.append(f"{usd(p.take)} idle {p.token} in {rb.wallets[p.wallet]['name']}"
                         + ("" if moved else " (no move needed)"))
        elif p.kind == "vault":
            parts.append(f"{usd(p.take)} from {p.ref['name']} ({rb.wallets[p.wallet]['name']})")
        elif p.kind == "exchange":
            parts.append(f"{usd(p.take)} of free margin on {p.ref['name']}")
        else:
            parts.append(f"{usd(p.take)} borrowed on {p.ref['name']}")
    if parts:
        o("**Money from:** " + " + ".join(parts))
        o()


def state_note(o, st):
    o(f"_Balances used: {st.get('as_of', 'unknown')}. If a step fails because the money is not there, "
      "use the next line in **Backups**._")
    o()


def render_sources(o, rb, used, short_by, dest_wallet, dest_chain, accepts, note=None):
    for p in used:
        for title, steps in piece_steps(rb, p, dest_wallet, dest_chain, accepts, note):
            o.steps(title, steps)
    if short_by > 0:
        o(f"⚠️ **Short by {usd(short_by)} USD** after all sources. Do the steps above anyway, then call "
          f"{rb.d['escalate_to']}.")
        o()


def render_backups(o, rb, backups):
    if not backups:
        return
    o("### Backups (only if a step above fails, in this order)")
    for p in backups[:6]:
        o(f"- {p.label}: up to **{usd(p.available)}** → {piece_link(rb, p)}")
    o()


def render_wallets(o, rb, keys):
    o("### Wallets")
    for k in keys:
        if k in rb.wallets:
            w = rb.wallets[k]
            o(f"- **{w['name']}**: `{w['address']}` → {rb.links['debank'].format(address=w['address'])}")
    o()


def target_ltv(rb, lp, a, d):
    lt = (a.get("lt") if a else None) or lp["lt"]
    return lt, lt * (1 - d)


def retitle_no_action(o):
    """The header was printed before we knew: turn '# 🟡 Act — X' into '# ✅ No action — X'."""
    if o.lines and o.lines[0].startswith("# ") and " — " in o.lines[0]:
        o.lines[0] = "# ✅ No action — " + o.lines[0].split(" — ", 1)[1]


def no_action(o, rb, hf_t, gap=None):
    retitle_no_action(o)
    if gap:
        o(f"✅ **No action.** Only ${usd(gap)} away from HF {hf_t:.2f} — not worth moving money. "
          "If the next alert is worse, paste it here.")
    else:
        o(f"✅ **No action.** HF is already at or above {hf_t:.2f}. Keep watching the channel.")


def plan_excess(rb, st, a, key, d, o):
    """'Health factor is above the pull-collateral level': the position is SAFER than target."""
    lp = rb.levered[key]
    hf_t = 1 / (1 - d)
    header(o, rb, a, lp["name"], f"{lp['protocol']} · {rb.chain(lp['chain'])} · {rb.wname(lp['wallet'])}")
    retitle_no_action(o)
    o(f"✅ **No action. Not an emergency.** HF {a['hf']:.3f} is *above* the target {hf_t:.2f}: the position "
      "has more collateral than it needs.")
    o()
    if a.get("excess_usd"):
        o(f"The bot says ~${usd(a['excess_usd'])} of collateral could be taken out and it would still be at HF "
          f"{hf_t:.2f}. That is optional rebalancing, not a top-up: only do it if {rb.d['escalate_to']} ask.")
    o(f"Position: {lp['link']}")


def plan_repay(rb, st, a, key, d, o):
    lp = rb.levered[key]
    lt, tltv = target_ltv(rb, lp, a, d)
    C, D = a["collateral_usd"], a["debt_usd"]
    hf_t = 1 / (1 - d)
    R_exact = D - C * tltv
    header(o, rb, a, f"{lp['name']}", f"{lp['protocol']} · {rb.chain(lp['chain'])} · {rb.wname(lp['wallet'])}")
    o(f"**Now:** HF {a['hf']:.3f} · {a['distance']:.1%} from liquidation · collateral ${usd(C)} · debt ${usd(D)}  ")
    o(f"**Target:** HF {hf_t:.2f} ({d:.0%} from liquidation) = LTV {tltv:.1%} (liquidation threshold {lt:.0%})")
    o()
    if R_exact <= 0:
        return no_action(o, rb, hf_t)
    if R_exact < rb.min_src:
        return no_action(o, rb, hf_t, R_exact)
    R = ceil_to(R_exact, 1000)
    what = (f"**{usd(R)}** of the {lp['debt']} debt (pay with {lp['pay_debt_with']})" if lp.get("pay_debt_with")
            else f"**{usd(R)} {lp['debt']}**")
    o(f"## ➡️ Repay {what} on {lp['protocol']}")
    if a.get("bot_supply_usd"):
        o(f"_The bot says “supply ${usd(a['bot_supply_usd'])} collateral”. Ignore that number: repaying "
          f"{usd(R)} gets you to the same place._")
    o()
    used, short_by, backups = source_cash(rb, st, R, "crash", lp["wallet"], lp["chain"], lp["repay_accepts"])
    money_from(o, rb, used, lp["wallet"], lp["chain"], lp["repay_accepts"])
    state_note(o, st)
    o.section(f"Get {usd(R)} to {rb.wname(lp['wallet'])} on {rb.chain(lp['chain'])}")
    render_sources(o, rb, used, short_by, lp["wallet"], lp["chain"], lp["repay_accepts"], lp.get("repay_token_note"))
    o.section(f"Repay on {lp['protocol']}")
    o.steps(f"Repay {usd(R)}", fmt_steps(lp["steps"]["repay"], link=lp["link"], wallet=rb.wname(lp["wallet"]),
                                          amount=usd(R)))
    o.section("Check")
    o(f"- {lp['link']} → health factor **≥ {hf_t:.2f}**. If the bot alerts again, paste the new alert here.")
    o()
    render_backups(o, rb, backups)
    render_wallets(o, rb, sorted({lp["wallet"]} | {p.wallet for p in used}))


def plan_midnight(rb, st, a, key, d, o):
    lp = rb.levered[key]
    lt, tltv = target_ltv(rb, lp, a, d)
    C, D, px = a["collateral_usd"], a["debt_usd"], a["price"]
    hf_t = 1 / (1 - d)
    X_usd = D / tltv - C
    header(o, rb, a, lp["name"], f"{lp['protocol']} · {rb.chain(lp['chain'])} · {rb.wname(lp['wallet'])}")
    o(f"**Now:** HF {a['hf']:.3f} · {a['distance']:.1%} from liquidation · collateral ${usd(C)} · debt ${usd(D)} · "
      f"wstETH ${px:,.0f}  ")
    o(f"**Target:** HF {hf_t:.2f} ({d:.0%} from liquidation) = LTV {tltv:.1%} (liquidation threshold {lt:.0%})")
    o()
    if X_usd <= 0:
        return no_action(o, rb, hf_t)
    if X_usd < rb.min_src:
        return no_action(o, rb, hf_t, X_usd)
    units = math.ceil(X_usd / px)
    o(f"## ➡️ Add **{units} wstETH** (≈ ${usd(units * px)}) of collateral to Midnight")
    o("**Do not buy ETH**: move wstETH out of Aave or Spark.")
    o()
    idle = sum(r["amount"] for r in st.get("wsteth_idle", []) if r["wallet"] == lp["wallet"])
    need = max(0, units - math.floor(idle))
    options, skipped, hfs = [], [], []
    for sk in lp["wsteth_sources"]:
        s = st.get("levered", {}).get(sk)
        if not s:
            continue
        slp = rb.levered[sk]
        s_t = slp["lt"] * (1 - d)
        cu, du = s["collateral_units"], s["debt_usd"]
        hf_now = cu * px * slp["lt"] / du if du > 0 else float("inf")
        hfs.append((hf_now, slp["name"]))
        if hf_now < 1:  # already liquidatable: never take wstETH from it
            skipped.append(f"{slp['name']} is at HF {hf_now:.2f}, it can be liquidated")
            continue
        if cu < need:
            skipped.append(f"{slp['name']} only has {cu:,.0f} wstETH")
            continue
        R = max(0.0, du - (cu - need) * px * s_t)
        left = du - (ceil_to(R, 1000) if R > 0 else 0)
        hf_after = (cu - need) * px * slp["lt"] / left if left > 0 else float("inf")
        options.append({"R": ceil_to(R, 1000) if R > 0 else 0, "key": sk, "hf_after": hf_after})
    options.sort(key=lambda x: (x["R"], -x["hf_after"]))
    if need > 0 and not options:
        first = (f"Repay first the position with the highest health factor: {max(hfs)[1]} (HF {max(hfs)[0]:.2f}); "
                 f"paste its alert here for the steps. " if hfs else "")
        o(f"⚠️ Neither AAVE nor Spark can give {need} wstETH ({'; '.join(skipped) or 'no balances'}). "
          f"{first}Call {rb.d['escalate_to']}.")
        return
    used, backups = [], []
    if need > 0:
        best = options[0]
        slp = rb.levered[best["key"]]
        why = ("no repay needed" if best["R"] == 0 else f"repay {usd(best['R'])} USDC there first")
        after = ("it has no debt left, so it stays safe" if best["hf_after"] == float("inf")
                 else f"it stays at HF ≈ {best['hf_after']:.2f} after the withdrawal")
        o(f"**Take it from {slp['name']}**: {why}; {after}.")
        if len(options) > 1:
            alt = options[1]
            alt_why = "no repay needed" if alt["R"] == 0 else f"{usd(alt['R'])} USDC repay"
            alt_after = "no debt left" if alt["hf_after"] == float("inf") else f"HF ≈ {alt['hf_after']:.2f} after"
            o(f"_(Backup: {rb.levered[alt['key']]['name']} — {alt_why}, {alt_after}.)_")
        o()
        if best["R"] > 0:
            used, short_by, backups = source_cash(rb, st, best["R"], "crash", slp["wallet"], slp["chain"],
                                                  slp["repay_accepts"])
            money_from(o, rb, used, slp["wallet"], slp["chain"], slp["repay_accepts"])
        state_note(o, st)
        if idle >= 1:
            o.section(f"Use the {idle:,.1f} wstETH already in {rb.wname(lp['wallet'])}")
            o()
        if best["R"] > 0:
            o.section(f"Get {usd(best['R'])} USDC to {rb.wname(slp['wallet'])} on {rb.chain(slp['chain'])}")
            render_sources(o, rb, used, short_by, slp["wallet"], slp["chain"], slp["repay_accepts"])
            o.section(f"Repay {usd(best['R'])} on {slp['protocol']} (so it stays at HF {hf_t:.2f} after the withdrawal)")
            o.steps(f"Repay {usd(best['R'])}", fmt_steps(slp["steps"]["repay"], link=slp["link"],
                                                         wallet=rb.wname(slp["wallet"]), amount=usd(best["R"])))
        o.section(f"Withdraw {need} wstETH from {slp['protocol']}")
        o.steps(f"Withdraw {need} wstETH", fmt_steps(slp["steps"]["withdraw"], link=slp["link"],
                                                     wallet=rb.wname(slp["wallet"]), amount=need))
    o.section("Add it to Midnight")
    o.steps(f"Supply {units} wstETH", fmt_steps(lp["steps"]["add_collateral"], link=lp["link"],
                                                wallet=rb.wname(lp["wallet"]), amount=units,
                                                maturity=a.get("maturity") or "see position"))
    o.section("Check")
    o(f"- {lp['link']} → Midnight health factor **≥ {hf_t:.2f}**")
    if need > 0:
        slp = rb.levered[options[0]["key"]]
        o(f"- {slp['link']} → {slp['name']} health factor **≥ {hf_t:.2f}**")
    o()
    render_backups(o, rb, backups)
    render_wallets(o, rb, sorted({lp["wallet"]} | {p.wallet for p in used}))


def plan_exchange(rb, st, a, key, d, o):
    ex = rb.exchanges[key]
    A_exact = a.get("amount")
    header(o, rb, a, f"{ex['name']} margin", f"{ex['name']} · Liquidity Fund · {rb.wname(ex['wallet'])}")
    if not A_exact:
        retitle_no_action(o)
        o("✅ **No action.** The bot is not asking for money (send 0). Keep watching the channel.")
        return
    A = ceil_to(A_exact, 1000)
    where = f" into the **isolated margin of {a['isolated_market']}**" if a.get("isolated_market") else ""
    accepts = ex.get("accepts") or ["USDC"]
    used, short_by, backups = source_cash(rb, st, A, "pump", ex["wallet"], ex["deposit_chain"], accepts,
                                          exclude_exchange=key, tltv=d)
    # Name the token that actually gets sent (Binance takes USDC or USDT; anything else arrives as USDC).
    token = "/".join(sorted({p.token if p.token in accepts else "USDC" for p in used if p.take > 0})) or "USDC"
    o(f"## ➡️ Deposit **{usd(A)} {token}** on {ex['name']}{where}")
    if a.get("margin_ratio"):
        o(f"_Margin ratio {a['margin_ratio']:.2%}; the bot asks for {usd(A_exact)} (rounded up)._")
    if a.get("liq_price"):
        o(f"_Mark {a['mark']} · liquidation {a['liq_price']}._")
    o()
    money_from(o, rb, used, ex["wallet"], ex["deposit_chain"], accepts)
    state_note(o, st)
    if ex["wallet"] == "ANY":
        o.section(f"Have {usd(A)} {token} on {rb.chain(ex['deposit_chain'])} in a ForDefi wallet")
    else:
        o.section(f"Get {usd(A)} USDC to {rb.wname(ex['wallet'])} on {rb.chain(ex['deposit_chain'])}")
    render_sources(o, rb, used, short_by, ex["wallet"], ex["deposit_chain"], accepts)
    o.section(f"Deposit on {ex['name']}")
    holder = (rb.wname(ex["wallet"]) if ex["wallet"] != "ANY"
              else (" / ".join(sorted({rb.wname(p.wallet) for p in used})) or "the wallet that holds it"))
    o.steps(f"Deposit {usd(A)}", fmt_steps(ex["steps"]["deposit"], link=ex["link"], wallet=holder, amount=usd(A),
                                           fordefi=rb.links["fordefi"], token=token))
    if a.get("isolated_market"):
        o.steps(f"Move it into the isolated margin of {a['isolated_market']}",
                fmt_steps(ex["steps"]["isolated"], market=a["isolated_market"], amount=usd(A)))
    o.section("Check")
    o(f"- {ex['link']} → margin ratio back under the alert level; the bot stops alerting within the hour.")
    o()
    render_backups(o, rb, backups)
    render_wallets(o, rb, sorted(({ex["wallet"]} - {"ANY"}) | {p.wallet for p in used}))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--alert", required=True, help="file with the alert text, or - for stdin")
    ap.add_argument("--state", required=True, help="state.json (see kl_to_state.py)")
    ap.add_argument("--runbook", default=os.path.join(HERE, "runbook.json"))
    ap.add_argument("--target", type=float, help="target distance to liquidation in %% (default from runbook)")
    args = ap.parse_args()
    rb = RB(args.runbook)
    text = sys.stdin.read() if args.alert == "-" else open(args.alert).read()
    with open(args.state) as f:
        st = json.load(f)
    d = (args.target / 100) if args.target else rb.d["target_distance_to_liquidation"]
    a = parse_alert(text)
    o = Out()
    ident, err = identify(rb, a)
    if err:
        o(f"# ⚠️ {err}")
        o()
        o(f"> {a['first_line']}")
        print(o.text())
        return
    kind, key = ident
    if kind == "levered":
        if a.get("excess"):
            plan_excess(rb, st, a, key, d, o)
        elif rb.levered[key].get("fix_by") == "add_collateral":
            plan_midnight(rb, st, a, key, d, o)
        else:
            plan_repay(rb, st, a, key, d, o)
    else:
        plan_exchange(rb, st, a, key, d, o)
    o(f"_{rb.d.get('skill_version', '')}_")
    print(o.text())


if __name__ == "__main__":
    main()
