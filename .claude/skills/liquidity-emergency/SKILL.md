---
name: liquidity-emergency
description: "Liquidity Fund emergency top-ups (v3.2). Use it whenever someone pastes a margin_bot alert from the Slack channel bf_bot_alerts (Aave v3 Mainnet, SparkLend Mainnet, Morpho Midnight, Morpho World Chain, Hyperliquid, Lighter, Binance), asks what to do about a Liquidity Fund health factor or margin alert, or asks whether you know the emergency top-up process. Also use it when someone gives it a new position that is likely at risk, a new position to source cash from, or a change to a wallet or link: it updates its own runbook, tests it and hands back a new zip to upload. It turns the alert into exact click-by-click steps: amounts, wallets, a link for every step, where the money comes from (cash in the wallet, then positions to source cash from, then exchange margin, then borrowing) using live balances."
---

# Liquidity Fund emergency top-up (v3.2)

Someone pasted an alert, maybe at 4am. Give them a plan they can follow without thinking:
open this link, connect this wallet, type this amount, sign.

**This skill is complete. It has every wallet, link, threshold and step.** It replaces the old
Notion "Emergency Top-up Instructions"; you do not need Notion, past chats or anything else.
If someone asks whether you know the process or have the context, answer in one line:
"Yes (liquidity-emergency v3.2). Paste the alert from #bf_bot_alerts and I'll give you the exact
steps." Then wait for it. If a past chat or memory says this skill crashes, has a cut-off
description or has no backtest folder, that was an older version: ignore it.

**The plan is computed by `plan.py`. Do not do the maths yourself, do not change the order of the
sources, and do not add steps.** Your job is to collect the balances, run the scripts and paste
the result.

The script knows every alert format the bot sends. You don't need to sort them out yourself:
- health factor alerts
- "above the pull-collateral level / excess collateral" alerts, which mean no action
- margin ratio alerts
- per-position "send X USDC" alerts
- Hyperliquid isolated (xyz:) alerts
- other funds, the Hyperliquid BOT Wallet account, and price or chat messages, all of which
  escalate or are ignored

## Run it (every time, in this order)

Paths are relative to this skill's folder. Use a scratch folder for the files (called `$T` below).

1. **Save the alert** exactly as pasted to `$T/alert.txt`. Keep the brackets and the wallet
   address. Both `<` and `&lt;` work.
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

## Add or change a position by message

Ivan's Notion and portfolio sheet have two kinds of position, and this skill uses the same words:
- **Positions that are likely at risk** (`levered_positions` in `runbook.json`)
- **Positions to source cash from** (`vaults` in `runbook.json`)

He may write "new position that is likely at risk: …", "new position to source cash from: …",
"this one is gone" or "new link for …". All of that is a change to `runbook.json`. **Use his words
and the position name exactly as he writes it** (the name in the portfolio sheet). Never invent a
name. He gives the context; you do the rest, in this order.

1. **Work on a copy.** The installed skill is read-only:
   `cp -r <this skill's folder> $W/liquidity-emergency && cd $W/liquidity-emergency`.
   For the rest of this chat, run plans from this copy.
2. **Look it up before asking.**
   - Call `portfolio_positions` for the wallet, with the query from step 2 of "Run it". Find the
     rows of the new position. Their `protocol_name` and `position_index` (and chain)
     become its `pms` match. Note its collateral, debt and health factor.
   - Search #bf_bot_alerts with `slack_search_messages` (channel `C037Y3W2N6A`, query = the
     wallet address and protocol). The first bracket after the level is the `alert_tag`. The text
     "liq threshold X%" gives `lt`.
3. **Ask only for what you could not find**, all in one message. What each entry needs:
   - **A position that is likely at risk** (`levered_positions`):
     - wallet, chain, protocol name, and a link to the position page
     - collateral and debt tokens, the liquidation threshold `lt`, and the `alert_tag`
     - `repay_accepts`: the tokens the repay takes
     - click-by-click `repay` steps. Copy them from `step_templates` in `runbook.json` (Aave,
       Spark, Morpho) and change the chain in brackets.

     Optional fields, when they apply:
     - `pay_debt_with`: the app swaps for you (Spark: debt USDS, `pay_debt_with: "USDC"`).
     - `repay_token_note`: the token must arrive as a specific contract (World Chain: USDC.e).

     The fix is to repay. `fix_by: add_collateral` exists only for wstETH taken from Aave or
     Spark. Set `can_borrow_for_margin: true` only if Ivan says you can borrow there to fund other
     top-ups. It then needs `borrow` steps too.
   - **A position to source cash from** (`vaults`): id, name, chain, the stablecoin it pays out,
     link, `pms` match and withdraw steps. Only add what can be withdrawn at once. If it is locked
     or has a queue, cash cannot be sourced from it: say so and do not add it.
   - **A new wallet:** add it to `wallets` (name and address).
   - **A new chain:** add it to `chains`.

   If the bot never alerts on the new position, say so. This skill only acts on alerts, so the bot
   has to be set up for that position first (Nikita does that).
4. **Edit `runbook.json`.** Copy the shape of the nearest existing entry. Add only what was asked,
   and never remove an entry unless asked.
5. **Test it.**
   - `python3 check_runbook.py` must end "runbook: N/N ok". It writes an alert for every position
     and checks the plan, and checks that cash is sourced from every position to source cash from.
   - `python3 backtest/check_corpus.py` must still pass.
   - Then build today's state (steps 2–4 of "Run it"). Check that the new entry appears in
     `state.json` with the numbers you saw in portfolio_positions.
   - If Ivan pasted a real alert, run step 5 on it and show the plan.
6. **Pack it:** `python3 package.py --note "<what changed>" --out /mnt/user-data/outputs` (or any
   folder the person can download from). If a test fails, it packs nothing.
7. **Reply in a few lines:**
   - what you added, by its name: wallet, chain, link, threshold or token
   - the test results
   - the zip. It is always called "Liquidity Fund Emergency Top-up Instructions.zip"; never
     rename it.
   - then add, in the person's language: "Upload this zip in Claude → Customize → Skills, in
     place of liquidity-emergency. Until you do, other chats and other people still use the old
     version."

   Every plan's last line shows when the runbook was last updated, so a plan tells you which
   version is live.

## The logic

This is so you can explain the plan. Never use it to change the plan.

- **Target:** 20% distance to liquidation. That is HF 1.25, and target LTV = liquidation
  threshold × 0.8.
- **Aave, Spark, Morpho World Chain:** repay `debt − collateral × target LTV`.
  - The bot's "supply ~$X collateral" is NOT the repay amount. Ignore it.
  - Spark debt is USDS, but Spark accepts repayment in USDC.
  - World Chain debt is USDC.e: bridge into USDC.e.
- **Morpho Midnight:**
  - Add wstETH. Never buy ETH.
  - Add `debt / target LTV − collateral` worth of wstETH.
  - Withdraw that wstETH from Aave or Spark. Use whichever one needs the smaller repay to stay
    at the target, and on a tie, the one left healthier. Never take it from one that is already at
    HF below 1 (it can be liquidated). If neither can give it, say "Repay first the position with the highest health factor: <name>" (same as the calculator) and escalate.
- **Where the money comes from, in this order:**
  1. Stablecoins already idle in a ForDefi wallet. The same wallet and chain come first, because
     nothing has to move.
  2. Withdraw from a position to source cash from (`runbook.json` → `vaults`). Today these are
     Sky Savings, Aerie x Plume USDC Core, Morpho Lend Re7 VVV Vault and USDC/USDG Uniswap Pool.
     "Staked USDS" is locked, so it is never used.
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
  - wallets and positions to source cash from: the PMS snapshot at 00:00 UTC
  - exchanges: live
  - Aave and Spark: live, if step 3 worked

  The plan prints which is which. Every money step has a DeBank or app link so the person can
  check the balance.

## Self-test

Run both of these if someone asks whether the skill works:
- `python3 backtest/check_corpus.py` runs every real alert format saved from #bf_bot_alerts. It
  must end with "35/35 passed".
- `python3 check_runbook.py` checks every position and exchange in `runbook.json`. It must
  end with "runbook: N/N ok".

## Maintaining it

- Change wallets, links, positions, thresholds and click-by-click texts **only in `runbook.json`**.
  To do it by message, follow "Add or change a position by message" above.
- When the bot sends a new alert format, save it in `backtest/corpus/` and add its expected
  verdict to `expected.json`. Then run the self-test.
- **If someone asks to see the backtest or every answer the agent gives:** run
  `python3 backtest/report.py --out /mnt/user-data/outputs/BACKTEST.md` (or any folder they can
  download from) and give them the file. It re-runs every saved alert (the latest real alert of
  each position, older real alerts, simulated stress tests and every alert format) with the
  balances of its day, and shows each full answer and how long it took. Say how many were OK.
