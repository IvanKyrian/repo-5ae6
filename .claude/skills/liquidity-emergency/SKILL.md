---
name: liquidity-emergency
description: Turns a Liquidity Fund margin_bot alert (Slack #bf_bot_alerts — Aave v3 Mainnet, SparkLend Mainnet, Morpho Midnight, Morpho World Chain, Hyperliquid, Lighter, Binance) into exact, click-by-click top-up instructions with a link in every step, using current balances of all Liquidity Fund wallets, vaults and exchanges. Use whenever someone pastes such an alert, or asks how to fix a Liquidity Fund health factor or margin alert.
---

# Liquidity Fund emergency top-up

Someone pasted an alert, maybe at 4am. Give them a plan they can follow without thinking:
open this link, connect this wallet, type this amount, sign.

**The plan is computed by `plan.py`. Do not do the maths yourself, do not change the order of the
sources, and do not add steps.** Your job is to collect the balances, run the scripts and paste
the result.

## Run it (every time, in this order)

Paths are relative to this skill's folder. Use a scratch folder for the files (called `$T` below).

1. **Save the alert** exactly as pasted to `$T/alert.txt`. Keep the brackets, the `&lt;` and the
   wallet address.
2. **Get balances.** Make these Knowledge Layer calls in parallel:
   - `portfolio_positions`, once per wallet in `runbook.json` → `wallets` (FD1, FD2, FD3, INFLOWS).
     Use the query `wallet=<address>&include_derivatives=false&min_abs_usd=1000&limit=500`.
     Save the response's `items` to `$T/pos_<KEY>.json` as `{"items": [...]}`.
     You may drop fields, but keep these: `wallet_address, chain_id, protocol_name, position_index,
     position_name, symbol, amount, usd_value, price, health_rate, is_derivative, snapshot_date`.
   - `exchanges_list_accounts`, with an empty query. Keep only the Liquidity Fund accounts:
     - binance "Liquidity Fund"
     - hyperliquid and lighter "Liquidity Fund (ForDefi Backup Wallet)"

     Save them to `$T/exchanges.json` as `{"accounts": [...]}`. Keep these fields: `venue, account,
     margin_cash_pull_usd, margin_cash_add_usd, withdrawable_usd, margin_ratio, observed_at`.
   - If a call fails, retry it once. If it fails again, go on without it, and say in one line
     which balances are missing.
3. **Live Aave/Spark:** `python3 live_onchain.py > $T/live.json`. If this fails, drop `--live` in
   the next step.
4. **Build the state:**

   ```bash
   python3 kl_to_state.py --positions $T/pos_*.json --exchanges $T/exchanges.json --live $T/live.json > $T/state.json
   ```
5. **Plan:** `python3 plan.py --alert $T/alert.txt --state $T/state.json`. Add `--target 25` only if
   the person asks for a different distance to liquidation, in %.
6. **Reply with the output exactly as printed.** Add at most one line above it, and only if
   something in step 2 or 3 failed. Add no commentary, no alternatives and no numbers of your own.

## When the person comes back

- **"Step X failed" or "the money isn't there":** do not tell them to add up Backups by hand.
  Make a new plan instead:
  1. In `$T/state.json`, set that source to 0. That source is its `cash` amount, its `vaults` usd
     or its `exchanges` can_pull. If they told you the real balance, use that number instead.
  2. Run step 5 again.
  3. Paste the new plan, and say in one line which source you set to 0.
- **A new alert arrives** (also after acting): run everything again with the new alert.
- **"Done":** ask them for the health factor or margin ratio they see now. If it is at or above
  the target, close.
- **The plan says "escalate":** tell them to call Royce / Ivan now, and that this skill does not
  cover the position.

## The logic

This is so you can explain the plan. Never use it to change the plan.

- **Target:** 20% distance to liquidation. That is HF 1.25, and target LTV = liquidation
  threshold × 0.8.
- **Aave, Spark, Morpho World Chain:** repay `debt − collateral × target LTV`.
  - The bot's "supply ~$X collateral" is NOT the repay amount. Ignore it.
  - Spark debt is USDS, but Spark accepts repayment in USDC.
  - World Chain debt is USDC.e: bridge into USDC.e.
- **Morpho Midnight** (fixed term):
  - Never repay it, and never buy ETH.
  - Add `debt / target LTV − collateral` worth of wstETH.
  - Withdraw that wstETH from Aave or Spark. Use whichever one needs the smaller repay to stay
    at the target, and on a tie, the one left healthier.
- **Where the money comes from, in this order:**
  1. Stablecoins already idle in a ForDefi wallet. The same wallet and chain come first, because
     nothing has to move.
  2. Withdraw from a USDC vault: Aerie, Venice, Sky Savings, Uniswap USDC/USDG.
     "Staked USDS" is locked, so it is never a source.
  3. Free margin on another exchange: Hyperliquid or Lighter. **Never Binance**, because its
     withdrawals need Falcon codes.
  4. Borrow USDC against wstETH on Aave or Spark, but only down to the target. **Never on
     Midnight.**

  Within one level, the cheapest source comes first: no wallet move, then no bridge, then no swap.
- **Gaps under $5k** get "No action".
- **Anything not in `runbook.json`** gets "escalate to Royce / Ivan". That includes:
  - other wallets and other funds
  - the rsETH loop and the HyperLend kHYPE loop on FD1
  - the sUSDe/PYUSD and Fira loops on FD3

## Rules

- Never sign, send or approve anything. Humans sign in ForDefi.
- Balances come from different times:
  - wallets and vaults: the PMS snapshot at 00:00 UTC
  - exchanges: live
  - Aave and Spark: live, if step 3 worked

  The plan prints which is which. Every money step has a DeBank or app link so the person can
  check the balance.
- **Morpho Midnight matures 2026-12-25 15:00 UTC.** After that date, the `midnight_wsteth` entry in
  `runbook.json` must be updated to the new market or removed.

## Maintaining it

- Change wallets, links, vaults, thresholds and click-by-click texts **only in `runbook.json`**.
- After any change, run `bash backtest/run.sh`. It re-runs every saved real alert. Then read
  `backtest/RESULTS.md`.
