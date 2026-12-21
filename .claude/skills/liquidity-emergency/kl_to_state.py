#!/usr/bin/env python3
"""Build state.json for plan.py from Knowledge Layer outputs saved as files.

    python3 kl_to_state.py --positions FD1.json FD2.json FD3.json INFLOWS.json \
        --exchanges exchanges.json [--live live.json] > state.json

--positions: raw responses of portfolio_positions (one per wallet), or a file
             {"rows": [...]} / a plain list of rows. Rows may use the raw field
             names (wallet_address, chain_id, protocol_name, usd_value) or the
             short ones (wallet, chain, protocol, usd).
--exchanges: raw response of exchanges_list_accounts ({"accounts": [...]}) or a
             list of account objects. margin_cash_pull_usd is the margin
             dashboard's "Can pull".
--live:      optional output of live_onchain.py; overrides Aave/Spark debt,
             collateral and HF with live on-chain numbers.
"""
import argparse
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def load_rows(path):
    with open(path) as f:
        d = json.load(f)
    if isinstance(d, list):
        return d
    return d.get("rows") or d.get("items") or []


def g(row, *names, default=None):
    for n in names:
        if n in row and row[n] is not None:
            return row[n]
    return default


def match(spec, row):
    prot = (g(row, "protocol", "protocol_name", default="") or "")
    if "protocol" in spec and prot != spec["protocol"]:
        return False
    if "protocol_contains" in spec and spec["protocol_contains"].lower() not in prot.lower():
        return False
    if "position_index" in spec and g(row, "position_index") != spec["position_index"]:
        return False
    if "chain" in spec and g(row, "chain", "chain_id") != spec["chain"]:
        return False
    if "position_name_prefix" in spec and not (g(row, "position_name", default="") or "").startswith(spec["position_name_prefix"]):
        return False
    if "symbol_in" in spec and g(row, "symbol") not in spec["symbol_in"]:
        return False
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--positions", nargs="+", required=True)
    ap.add_argument("--exchanges")
    ap.add_argument("--live")
    ap.add_argument("--runbook", default=os.path.join(HERE, "runbook.json"))
    ap.add_argument("--as-of", help="free text describing when the balances are from")
    args = ap.parse_args()
    rb = json.load(open(args.runbook))
    addr2key = {w["address"].lower(): k for k, w in rb["wallets"].items()}
    stables = set(rb["stablecoins"])

    rows = []
    for p in args.positions:
        rows += load_rows(p)

    cash, wst_idle, vaults, levered, prices, dates = {}, [], {}, {}, {}, set()
    for r in rows:
        if g(r, "is_derivative"):
            continue
        wk = g(r, "wallet")
        if wk not in rb["wallets"]:
            wk = addr2key.get(str(g(r, "wallet_address", "wallet", default="")).lower())
        if not wk:
            continue
        chain = g(r, "chain", "chain_id")
        sym = g(r, "symbol")
        amt = float(g(r, "amount", default=0) or 0)
        val = float(g(r, "usd", "usd_value", default=0) or 0)
        prot = g(r, "protocol", "protocol_name")
        sd = g(r, "snapshot_date")
        if g(r, "price") and sym in ("wstETH", "WBTC"):
            prices[sym] = float(g(r, "price"))
        # levered positions
        hit = False
        for key, lp in rb["levered_positions"].items():
            if wk == lp["wallet"] and match(lp["pms"], r):
                s = levered.setdefault(key, {"collateral_usd": 0.0, "collateral_units": 0.0, "debt_usd": 0.0})
                if val < 0:
                    s["debt_usd"] += -val
                else:
                    s["collateral_usd"] += val
                    if sym == lp["collateral"]:
                        s["collateral_units"] += amt
                if g(r, "health_rate") is not None:
                    s["health_rate"] = g(r, "health_rate")
                if g(r, "position_name"):
                    s["position_name"] = g(r, "position_name")
                hit = True
                dates.add(sd) if sd else None
                break
        if hit:
            continue
        # vaults
        for v in rb["vaults"]:
            if chain == v["chain"] and match(v["pms"], r) and val > 0:
                k = (v["id"], wk)
                vaults[k] = vaults.get(k, 0.0) + val
                hit = True
                dates.add(sd) if sd else None
                break
        if hit:
            continue
        # idle tokens in the wallet (no protocol)
        if prot in (None, "") and amt > 0:
            if sym in stables:
                k = (wk, chain, sym)
                cash[k] = cash.get(k, 0.0) + amt
                dates.add(sd) if sd else None
            elif sym == "wstETH":
                wst_idle.append({"wallet": wk, "chain": chain, "amount": amt})

    exchanges = {}
    if args.exchanges:
        d = json.load(open(args.exchanges))
        accts = d.get("accounts", d) if isinstance(d, dict) else d
        for a in accts:
            if not isinstance(a, dict) or "error" in a:
                continue
            venue = (a.get("venue") or "").lower()
            name = a.get("account") or ""
            if "liquidity fund" not in name.lower():
                continue
            for key, ex in rb["exchanges"].items():
                if ex["kl_account_match"] == venue:
                    # "Can pull" keeps the margin buffer; the venue may still allow less
                    pull = float(a.get("margin_cash_pull_usd") or 0)
                    if a.get("withdrawable_usd") is not None:
                        pull = min(pull, float(a["withdrawable_usd"]))
                    exchanges[key] = {
                        "can_pull": pull,
                        "can_add": float(a.get("margin_cash_add_usd") or 0),
                        "margin_ratio": a.get("margin_ratio"),
                        "as_of": a.get("observed_at") or a.get("snapshot_at") or a.get("timestamp"),
                    }

    if args.live:
        live = json.load(open(args.live))
        for key, s in live.get("levered", {}).items():
            levered.setdefault(key, {}).update(s)
            if live.get("as_of"):
                levered[key]["as_of"] = "live " + live["as_of"]
        prices.update(live.get("prices", {}))

    ex_time = ", ".join(sorted({str(v["as_of"]) for v in exchanges.values() if v.get("as_of")}))
    as_of = args.as_of or (f"wallets/vaults PMS snapshot {', '.join(sorted(dates)) or 'n/a'} 00:00 UTC"
                           + (f"; exchanges {ex_time}" if ex_time else "; exchanges: no data"))
    state = {
        "as_of": as_of,
        "prices": prices,
        "cash": [{"wallet": w, "chain": c, "symbol": s, "amount": round(a, 2)} for (w, c, s), a in sorted(cash.items())],
        "wsteth_idle": wst_idle,
        "vaults": [{"id": i, "wallet": w, "usd": round(u, 2)} for (i, w), u in sorted(vaults.items())],
        "exchanges": exchanges,
        "levered": levered,
    }
    print(json.dumps(state, indent=1))


if __name__ == "__main__":
    main()
