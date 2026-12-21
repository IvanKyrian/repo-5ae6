#!/usr/bin/env python3
"""Live on-chain numbers for the Aave and Spark wstETH loops (public RPC, no key).

    python3 live_onchain.py > live.json      # then: kl_to_state.py ... --live live.json

The PMS snapshot is from 00:00 UTC; this reads getUserAccountData right now, so the
planner uses the real debt and health factor of the two wstETH sources. Morpho
(Midnight, World Chain) is not read here: the alert itself carries those numbers.
If the RPC fails, the script prints {} and the planner falls back to the snapshot.
"""
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
RPC = "https://ethereum-rpc.publicnode.com"
POOLS = {  # levered position key in runbook.json -> lending pool
    "aave_wsteth": "0x87870Bca3F3fD6335C3F4ce8392D69350B4fA4E2",   # Aave v3 Ethereum Core
    "spark_wsteth": "0xC13e21B648A5Ee794902342038FF3aDAB66BE987",  # SparkLend
}


def eth_call(to, data):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "eth_call",
                       "params": [{"to": to, "data": data}, "latest"]}).encode()
    req = urllib.request.Request(RPC, data=body, headers={"Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(req, timeout=20).read())["result"]


def main():
    rb = json.load(open(os.path.join(HERE, "runbook.json")))
    out = {"as_of": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "levered": {}}
    for key, pool in POOLS.items():
        wallet = rb["wallets"][rb["levered_positions"][key]["wallet"]]["address"]
        try:
            h = eth_call(pool, "0xbf92857c" + wallet[2:].lower().rjust(64, "0"))[2:]
            coll, debt, _, lt, _, hf = [int(h[i * 64:(i + 1) * 64], 16) for i in range(6)]
            out["levered"][key] = {"collateral_usd": coll / 1e8, "debt_usd": debt / 1e8,
                                   "health_rate": round(hf / 1e18, 4), "lt_live": lt / 1e4}
        except Exception as e:  # keep going: the snapshot is the fallback
            print(f"live read failed for {key}: {e}", file=sys.stderr)
    print(json.dumps(out if out["levered"] else {}, indent=1))


if __name__ == "__main__":
    main()
