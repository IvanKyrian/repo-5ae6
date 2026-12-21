# Liquidity Fund Emergency Top-up — backtest

Built 2026-12-21 21:44 UTC by `python3 backtest/report.py`. **58 alerts, 58 OK**.

Time to compute one plan (the script, once the balances are in): average 0.03 s, slowest 0.05 s. In Claude.ai, reading the balances and writing the answer comes on top of that.

Click a test number to see the full answer.

## A. Latest real alert of each position

The last alert margin_bot posted for each position. Where the last one needs no action, the last one that did need action is shown too. Balances of that day (PMS snapshot 00:00 UTC; the AAVE one uses live balances).

| Test | Position | Alert date (UTC) | Level | Type | What the agent says | Money from | Time |
|---|---|---|---|---|---|---|---|
| [A1](#a1) | wstETH Levered Basis AAVE | 2026-12-21 19:01 | INFO | latest alert; live balances read 19:12 UTC | Repay 87,000 USDC on Aave v3 (Ethereum Core market) | 87,000 idle USDC in ForDefi 2 (no move needed) | 0.05 s |
| [A2](#a2) | wstETH Levered Basis Spark | 2026-12-05 13:13 | WARNING | latest alert (none since) | Repay 79,000 of the USDS debt (pay with USDC) on SparkLend (Ethereum) | 79,000 idle USDC in ForDefi 1 | 0.03 s |
| [A3](#a3) | wstETH Levered Basis Morpho Midnight | 2026-12-19 08:19 | INFO | latest alert | No action. Not an emergency. | — | 0.04 s |
| [A4](#a4) | wstETH Levered Basis Morpho Midnight | 2026-12-15 08:38 | INFO | last alert that needed action | Add 106 wstETH (≈ $180,942) of collateral to Midnight | wstETH from wstETH Levered Basis Spark (no repay needed; it stays at HF ≈ 1.40 after the withdrawal) | 0.03 s |
| [A5](#a5) | WBTC Levered Basis Morpho WLD | 2026-12-20 01:31 | INFO | latest alert | No action. Not an emergency. | — | 0.04 s |
| [A6](#a6) | WBTC Levered Basis Morpho WLD | 2026-12-04 20:44 | WARNING | last alert that needed action | Repay 53,000 USDC.e on Morpho (World Chain) | 53,000 idle USDC in ForDefi 1 | 0.04 s |
| [A7](#a7) | Hyperliquid margin | 2026-12-20 13:26 | INFO | latest alert | Deposit 31,000 USDC on Hyperliquid | 31,000 idle USDC in ForDefi Inflows | 0.04 s |
| [A8](#a8) | Lighter margin | 2026-12-20 13:26 | INFO | latest alert | Deposit 9,000 USDC on Lighter | 9,000 idle USDC in ForDefi Inflows | 0.04 s |
| [A9](#a9) | Binance margin | 2026-12-14 23:22 | WARNING | latest alert | Deposit 51,000 USDT on Binance | 51,000 idle USDT in ForDefi 1 (no move needed) | 0.03 s |

## B. Older real alerts and simulated stress tests

Older real alerts with the balances of their day, plus simulated alerts for the hard cases: a big ETH drop on Midnight, a big Hyperliquid deposit that empties the cash and the positions to source cash from, a position the agent does not know (it must escalate), an ETH crash where AAVE and Spark are both below HF 1 (neither can give wstETH to Midnight), and Spark below HF 1 (it must take the wstETH from AAVE).

| Test | Position | Alert date (UTC) | Level | Type | What the agent says | Money from | Time |
|---|---|---|---|---|---|---|---|
| [B1](#b1) | wstETH Levered Basis AAVE | 2026-12-21 | INFO | real alert | Repay 77,000 USDC on Aave v3 (Ethereum Core market) | 77,000 idle USDC in ForDefi 2 (no move needed) | 0.03 s |
| [B2](#b2) | wstETH Levered Basis Spark | 2026-09-24 | INFO | real alert | No action. | — | 0.03 s |
| [B3](#b3) | wstETH Levered Basis Spark | 2026-09-23 | INFO | real alert | Repay 92,000 of the USDS debt (pay with USDC) on SparkLend (Ethereum) | 92,000 idle USDC in ForDefi 3 | 0.03 s |
| [B4](#b4) | wstETH Levered Basis Morpho Midnight | 2026-12-15 | INFO | real alert | Add 106 wstETH (≈ $180,942) of collateral to Midnight | wstETH from wstETH Levered Basis Spark (no repay needed; it stays at HF ≈ 1.40 after the withdrawal) | 0.03 s |
| [B5](#b5) | WBTC Levered Basis Morpho WLD | 2026-12-04 | WARNING | real alert | Repay 53,000 USDC.e on Morpho (World Chain) | 53,000 idle USDC in ForDefi 1 | 0.04 s |
| [B6](#b6) | Hyperliquid margin | 2026-09-01 | INFO | real alert | Deposit 302,000 USDC on Hyperliquid | 302,000 idle USDC in ForDefi 1 | 0.03 s |
| [B7](#b7) | Binance margin | 2026-12-07 | INFO | real alert | No action. | — | 0.03 s |
| [B8](#b8) | Binance margin | 2026-10-01 | WARNING | real alert | Deposit 139,000 USDC on Binance | 139,000 idle USDC in ForDefi 1 (no move needed) | 0.03 s |
| [B9](#b9) | Lighter margin | 2026-08-30 | INFO | real alert | Deposit 14,000 USDC on Lighter | 14,000 idle USDC in ForDefi 1 (no move needed) | 0.03 s |
| [B10](#b10) | wstETH Levered Basis Morpho Midnight | 2026-12-21 | WARNING | simulated | Add 249 wstETH (≈ $406,119) of collateral to Midnight | wstETH from wstETH Levered Basis Spark (repay 329,000 USDC there first; it stays at HF ≈ 1.25 after the withdrawal); USDC for that repay: 200,000 idle USDC in ForDefi 2 (no move needed) + 54,249 idle USDC in ForDefi Inflows + 75,000 from Aerie x Plume USDC Core (ForDefi 2) | 0.03 s |
| [B11](#b11) | Hyperliquid margin | 2026-12-21 | CRITICAL | simulated | Deposit 3,500,000 USDC on Hyperliquid | 200,000 idle USDC in ForDefi 2 + 54,249 idle USDC in ForDefi Inflows + 1,001,058 from Morpho Lend Re7 VVV Vault (ForDefi 1) + 1,961,595 from Morpho Lend Re7 VVV Vault (ForDefi Inflows) + 284,000 from Aerie x Plume USDC Core (ForDefi 2) | 0.03 s |
| [B12](#b12) | — (not covered) | 2026-12-21 | WARNING | simulated | ⚠️ This position is not in the runbook (protocol/wallet not recognised). Do not improvise: call Royce / Ivan. | — | 0.03 s |
| [B13](#b13) | wstETH Levered Basis Morpho Midnight | 2026-12-21 | CRITICAL | simulated | Add 1082 wstETH (≈ $1,406,600) of collateral to Midnight | Neither AAVE nor Spark can give 1082 wstETH (wstETH Levered Basis AAVE is at HF 0.86, it can be liquidated; wstETH Levered Basis Spark is at HF 0.95, it can be liquidated). Repay first the position with the highest health factor: wstETH Levered Basis Spark (HF 0.95); paste its alert here for the steps. Call Royce / Ivan. | 0.03 s |
| [B14](#b14) | wstETH Levered Basis Morpho Midnight | 2026-12-21 | WARNING | simulated | Add 249 wstETH (≈ $406,119) of collateral to Midnight | wstETH from wstETH Levered Basis AAVE (repay 760,000 USDC there first; it stays at HF ≈ 1.25 after the withdrawal); USDC for that repay: 200,000 idle USDC in ForDefi 2 (no move needed) + 54,249 idle USDC in ForDefi Inflows + 506,000 from Aerie x Plume USDC Core (ForDefi 2) | 0.03 s |

## C. Every alert format the bot has sent

Every different way margin_bot has written an alert, run against the 2026-12-21 18:00 UTC balances. ✅ means the agent gave the expected kind of answer (a plan, No action, or escalate).

| Test | Position | Alert date (UTC) | Level | Type | What the agent says | Money from | Time |
|---|---|---|---|---|---|---|---|
| [C1](#c1) | wstETH Levered Basis AAVE | 2026-12-09 | INFO | alert format | No action. Not an emergency. ✅ | — | 0.04 s |
| [C2](#c2) | wstETH Levered Basis AAVE | 2026-12-21 | INFO | alert format | Repay 76,000 USDC on Aave v3 (Ethereum Core market) ✅ | 76,000 idle USDC in ForDefi 2 (no move needed) | 0.03 s |
| [C3](#c3) | wstETH Levered Basis AAVE | 2026-12-21 | INFO | alert format | No action. ✅ | — | 0.03 s |
| [C4](#c4) | Binance margin | 2026-03-31 | INFO | alert format | No action. ✅ | — | 0.03 s |
| [C5](#c5) | Binance margin | 2026-06-22 | INFO | alert format | Deposit 145,000 USDC on Binance ✅ | 145,000 idle USDC in ForDefi 2 (no move needed) | 0.03 s |
| [C6](#c6) | Binance margin | 2026-10-01 | WARNING | alert format | Deposit 139,000 USDC on Binance ✅ | 139,000 idle USDC in ForDefi 2 (no move needed) | 0.03 s |
| [C7](#c7) | Binance margin | 2026-12-14 | WARNING | alert format | Deposit 51,000 USDC on Binance ✅ | 51,000 idle USDC in ForDefi 2 (no move needed) | 0.03 s |
| [C8](#c8) | Binance margin | 2026-12-14 | WARNING | alert format | Deposit 56,000 USDC on Binance ✅ | 56,000 idle USDC in ForDefi 2 (no move needed) | 0.03 s |
| [C9](#c9) | — (not covered) | 2026-04-14 | INFO | alert format | ⚠️ This Hyperliquid account (“BOT Wallet”) is not the Liquidity Fund account in this runbook. Do not improvise: call Royce / Ivan. ✅ | — | 0.03 s |
| [C10](#c10) | Hyperliquid margin | 2026-07-31 | WARNING | alert format | Deposit 34,000 USDC on Hyperliquid into the isolated margin of xyz:CRCL ✅ | 34,000 idle USDC in ForDefi 2 | 0.03 s |
| [C11](#c11) | Hyperliquid margin | 2026-08-05 | WARNING | alert format | Deposit 44,000 USDC on Hyperliquid into the isolated margin of xyz:CRCL ✅ | 44,000 idle USDC in ForDefi 2 | 0.03 s |
| [C12](#c12) | — (not covered) | 2026-08-19 | WARNING | alert format | ⚠️ This Hyperliquid account (“Liquidity Fund (BOT Wallet)”) is not the Liquidity Fund account in this runbook. Do not improvise: call Royce / Ivan. ✅ | — | 0.03 s |
| [C13](#c13) | Hyperliquid margin | 2026-08-19 | INFO | alert format | Deposit 2,000 USDC on Hyperliquid into the isolated margin of xyz:CRCL ✅ | 2,000 idle USDC in ForDefi 2 | 0.03 s |
| [C14](#c14) | Hyperliquid margin | 2026-09-01 | INFO | alert format | Deposit 302,000 USDC on Hyperliquid ✅ | 200,000 idle USDC in ForDefi 2 + 54,249 idle USDC in ForDefi Inflows + 48,000 from Morpho Lend Re7 VVV Vault (ForDefi 1) | 0.03 s |
| [C15](#c15) | Hyperliquid margin | 2026-12-19 | INFO | alert format | Deposit 617,000 USDC on Hyperliquid ✅ | 200,000 idle USDC in ForDefi 2 + 54,249 idle USDC in ForDefi Inflows + 363,000 from Morpho Lend Re7 VVV Vault (ForDefi 1) | 0.03 s |
| [C16](#c16) | Hyperliquid margin | 2026-12-20 | INFO | alert format | Deposit 31,000 USDC on Hyperliquid ✅ | 31,000 idle USDC in ForDefi 2 | 0.03 s |
| [C17](#c17) | Lighter margin | 2026-08-30 | INFO | alert format | Deposit 14,000 USDC on Lighter ✅ | 14,000 idle USDC in ForDefi 2 | 0.03 s |
| [C18](#c18) | Lighter margin | 2026-12-19 | INFO | alert format | Deposit 215,000 USDC on Lighter ✅ | 200,000 idle USDC in ForDefi 2 + 15,000 idle USDC in ForDefi Inflows | 0.03 s |
| [C19](#c19) | Lighter margin | 2026-12-19 | WARNING | alert format | Deposit 371,000 USDC on Lighter ✅ | 200,000 idle USDC in ForDefi 2 + 54,249 idle USDC in ForDefi Inflows + 117,000 from Morpho Lend Re7 VVV Vault (ForDefi 1) | 0.03 s |
| [C20](#c20) | wstETH Levered Basis Morpho Midnight | 2026-12-05 | CRITICAL | alert format | Add 396 wstETH (≈ $627,660) of collateral to Midnight ✅ | wstETH from wstETH Levered Basis Spark (repay 514,000 USDC there first; it stays at HF ≈ 1.25 after the withdrawal); USDC for that repay: 200,000 idle USDC in ForDefi 2 (no move needed) + 54,249 idle USDC in ForDefi Inflows + 260,000 from Aerie x Plume USDC Core (ForDefi 2) | 0.03 s |
| [C21](#c21) | wstETH Levered Basis Morpho Midnight | 2026-12-09 | INFO | alert format | No action. Not an emergency. ✅ | — | 0.03 s |
| [C22](#c22) | wstETH Levered Basis Morpho Midnight | 2026-12-15 | INFO | alert format | Add 106 wstETH (≈ $180,942) of collateral to Midnight ✅ | wstETH from wstETH Levered Basis Spark (repay 118,000 USDC there first; it stays at HF ≈ 1.25 after the withdrawal); USDC for that repay: 118,000 idle USDC in ForDefi 2 (no move needed) | 0.03 s |
| [C23](#c23) | wstETH Levered Basis Morpho Midnight | 2026-12-19 | INFO | alert format | No action. Not an emergency. ✅ | — | 0.03 s |
| [C24](#c24) | — (not covered) | — | INFO | alert format | ⚠️ This alert is for another fund (not the Liquidity Fund). This runbook does not cover it. ✅ | — | 0.03 s |
| [C25](#c25) | — (not covered) | — | INFO | alert format | ⚠️ This is not a top-up alert (no health factor and no amount to send). Nothing to do with it here: paste the margin_bot alert from #bf_bot_alerts. ✅ | — | 0.03 s |
| [C26](#c26) | — (not covered) | — | INFO | alert format | ⚠️ This alert is for another fund (not the Liquidity Fund). This runbook does not cover it. ✅ | — | 0.03 s |
| [C27](#c27) | — (not covered) | — | — | alert format | ⚠️ This is not a top-up alert (no health factor and no amount to send). Nothing to do with it here: paste the margin_bot alert from #bf_bot_alerts. ✅ | — | 0.03 s |
| [C28](#c28) | — (not covered) | — | WARNING | alert format | ⚠️ This position is not in the runbook (protocol/wallet not recognised). Do not improvise: call Royce / Ivan. ✅ | — | 0.04 s |
| [C29](#c29) | wstETH Levered Basis Spark | 2026-09-10 | WARNING | alert format | Repay 136,000 of the USDS debt (pay with USDC) on SparkLend (Ethereum) ✅ | 136,000 idle USDC in ForDefi 2 (no move needed) | 0.03 s |
| [C30](#c30) | wstETH Levered Basis Spark | 2026-09-10 | WARNING | alert format | No action. ✅ | — | 0.03 s |
| [C31](#c31) | wstETH Levered Basis Spark | 2026-09-23 | INFO | alert format | Repay 92,000 of the USDS debt (pay with USDC) on SparkLend (Ethereum) ✅ | 92,000 idle USDC in ForDefi 2 (no move needed) | 0.03 s |
| [C32](#c32) | WBTC Levered Basis Morpho WLD | 2026-12-03 | CRITICAL | alert format | Repay 66,000 USDC.e on Morpho (World Chain) ✅ | 66,000 idle USDC in ForDefi 2 | 0.03 s |
| [C33](#c33) | WBTC Levered Basis Morpho WLD | 2026-12-04 | INFO | alert format | No action. ✅ | — | 0.03 s |
| [C34](#c34) | WBTC Levered Basis Morpho WLD | 2026-12-04 | WARNING | alert format | Repay 53,000 USDC.e on Morpho (World Chain) ✅ | 53,000 idle USDC in ForDefi 2 | 0.03 s |
| [C35](#c35) | WBTC Levered Basis Morpho WLD | 2026-12-20 | INFO | alert format | No action. Not an emergency. ✅ | — | 0.03 s |

# Full answers

## A. Latest real alert of each position

---

<a id="a1"></a>
### A1 · wstETH Levered Basis AAVE · 2026-12-21 19:01 · latest alert; live balances read 19:12 UTC

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Aave v3 Mainnet] [Ethereum Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568] ForDefi Class AB: Liquidity Fund Backup
Health factor 1.219 (alert &lt; 1.261)
Distance to liquidation: 18.0% collateral price drop
Liquidation price: wstETH $1,515 (now $1,848, -18.0%)
Supply ~$132,434 collateral to restore HF &gt;= 1.25
Collateral $5,266,366 | Debt $3,541,612 | LTV 79.00% (liq threshold 82.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T19:11:57Z; computed in 0.05 s):

#### 🟡 Act — wstETH Levered Basis AAVE
_Aave v3 (Ethereum Core market) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [INFO] [Aave v3 Mainnet] [Ethereum Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568] ForDefi Class AB: Liquidity Fund Backup

**Now:** HF 1.219 · 18.0% from liquidation · collateral $5,266,366 · debt $3,541,612  
**Target:** HF 1.25 (20% from liquidation) = LTV 65.6% (liquidation threshold 82%)

##### ➡️ Repay **87,000 USDC** on Aave v3 (Ethereum Core market)
_The bot says “supply $132,434 collateral”. Ignore that number: repaying 87,000 gets you to the same place._

**Money from:** 87,000 idle USDC in ForDefi 2 (no move needed)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T19:11:57Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 87,000 to ForDefi 2 (0x95e1…9568) on Ethereum
**1.1 Use the 87,000 USDC already in ForDefi 2 (0x95e1…9568) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

###### Step 2 — Repay on Aave v3 (Ethereum Core market)
**2.1 Repay 87,000**
   - Open https://app.aave.com/?marketName=proto_mainnet_v3
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Under **Your borrows** → USDC → **Repay**
   - Amount **87,000 USDC** → Repay → sign in ForDefi

###### Step 3 — Check
- https://app.aave.com/?marketName=proto_mainnet_v3 → health factor **≥ 1.25**. If the bot alerts again, paste the new alert here.

###### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi Inflows (0x3613…2734) on Ethereum: up to **54,249** → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **503,733** → https://app.lighter.xyz/portfolio
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **939,741** → https://app.hyperliquid.xyz/portfolio

###### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="a2"></a>
### A2 · wstETH Levered Basis Spark · 2026-12-05 13:13 · latest alert (none since)

**Alert as posted in #bf_bot_alerts:**

```
[WARNING] [SparkLend Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568] ForDefi Class AB: Liquidity Fund Backup
Health factor 1.188 (alert &lt; 1.2)
Distance to liquidation: 15.8% collateral price drop
Liquidation price: wstETH $1,326 (now $1,576, -15.8%)
Supply ~$116,328 collateral to restore HF &gt;= 1.25
Collateral $2,238,314 | Debt $1,582,319 | LTV 83.00% (liq threshold 84.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-05 00:00 UTC; exchanges: no data; computed in 0.03 s):

#### 🟠 Act now — wstETH Levered Basis Spark
_SparkLend (Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [WARNING] [SparkLend Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568] ForDefi Class AB: Liquidity Fund Backup

**Now:** HF 1.188 · 15.8% from liquidation · collateral $2,238,314 · debt $1,582,319  
**Target:** HF 1.25 (20% from liquidation) = LTV 67.2% (liquidation threshold 84%)

##### ➡️ Repay **79,000** of the USDS debt (pay with USDC) on SparkLend (Ethereum)
_The bot says “supply $116,328 collateral”. Ignore that number: repaying 79,000 gets you to the same place._

**Money from:** 79,000 idle USDC in ForDefi 1

_Balances used: wallets/vaults PMS snapshot 2026-12-05 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 79,000 to ForDefi 2 (0x95e1…9568) on Ethereum
**1.1 Take 79,000 idle USDC from ForDefi 1 (0xBa5d…a352) on Ethereum**
   - Check the balance: https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

**1.2 Move 79,000 USDC from ForDefi 1 (0xBa5d…a352) to ForDefi 2 (0x95e1…9568)**
   - Open https://app.fordefi.com → wallet **ForDefi 1 (0xBa5d…a352)**
   - **Send** 79,000 USDC on **Ethereum** to **ForDefi 2** `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → sign

###### Step 2 — Repay on SparkLend (Ethereum)
**2.1 Repay 79,000**
   - Open https://app.spark.finance/my-portfolio (scroll down to your borrow)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Borrow USDS → **Repay** → choose **USDC** as the token you pay with (the app swaps it to USDS)
   - Amount **79,000** → Repay → sign in ForDefi

###### Step 3 — Check
- https://app.spark.finance/my-portfolio → health factor **≥ 1.25**. If the bot alerts again, paste the new alert here.

###### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi 1 (0xBa5d…a352) on Arbitrum: up to **1,500,000** → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- Idle USDT in ForDefi 1 (0xBa5d…a352) on Ethereum: up to **400,254** → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **1,020,611** → https://app.plume.org/lend/aerie
- Withdraw from USDC/USDG Uniswap Pool (ForDefi 1 (0xBa5d…a352), Ethereum): up to **251,017** → https://app.uniswap.org/portfolio/pools
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,502,906** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc

###### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="a3"></a>
### A3 · wstETH Levered Basis Morpho Midnight · 2026-12-19 08:19 · latest alert

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Morpho Midnight] [Liquidity Fund] [Ethereum Mainnet] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]
Health factor 1.544 is above the pull-collateral level (1.5385)
Excess collateral: withdraw ~$1,255,481 to return to target HF 1.25
Collateral $6,594,749 | Debt $3,673,417 | LTV 55.70% (liq threshold 86.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-20 00:00 UTC; exchanges: no data; computed in 0.04 s):

#### ✅ No action — wstETH Levered Basis Morpho Midnight
_Morpho Midnight (Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [INFO] [Morpho Midnight] [Liquidity Fund] [Ethereum Mainnet] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

✅ **No action. Not an emergency.** HF 1.544 is *above* the target 1.25: the position has more collateral than it needs.

The bot says ~$1,255,481 of collateral could be taken out and it would still be at HF 1.25. That is optional rebalancing, not a top-up: only do it if Royce / Ivan ask.
Position: https://markets.morpho.org/portfolio
_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="a4"></a>
### A4 · wstETH Levered Basis Morpho Midnight · 2026-12-15 08:38 · last alert that needed action

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Morpho Midnight] [Liquidity Fund] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]
Health factor 1.208 (alert &lt; 1.25)
Distance to liquidation: 17.2% collateral price drop
Liquidation price: wstETH $1,413 (now $1,707, -17.2%)
Supply ~$179,956 collateral to restore HF &gt;= 1.25
Collateral $5,159,312 | Debt $3,673,417 | LTV 71.20% (liq threshold 86.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-15 00:00 UTC; exchanges: no data; computed in 0.03 s):

#### 🟡 Act — wstETH Levered Basis Morpho Midnight
_Morpho Midnight (Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [INFO] [Morpho Midnight] [Liquidity Fund] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

**Now:** HF 1.208 · 17.2% from liquidation · collateral $5,159,312 · debt $3,673,417 · wstETH $1,707  
**Target:** HF 1.25 (20% from liquidation) = LTV 68.8% (liquidation threshold 86%)

##### ➡️ Add **106 wstETH** (≈ $180,942) of collateral to Midnight
**Do not buy ETH**: move wstETH out of Aave or Spark.

**Take it from wstETH Levered Basis Spark**: no repay needed; it stays at HF ≈ 1.40 after the withdrawal.
_(Backup: wstETH Levered Basis AAVE — no repay needed, HF ≈ 1.30 after.)_

_Balances used: wallets/vaults PMS snapshot 2026-12-15 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Withdraw 106 wstETH from SparkLend (Ethereum)
**1.1 Withdraw 106 wstETH**
   - Open https://app.spark.finance/my-portfolio
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Your supplies → wstETH → **Withdraw**
   - Amount **106 wstETH** → Withdraw → sign in ForDefi

###### Step 2 — Add it to Midnight
**2.1 Supply 106 wstETH**
   - Open https://markets.morpho.org/portfolio
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Open the **wstETH/USDC** position (maturity 2026-12-25 15:00 UTC)
   - **Supply** collateral → **106 wstETH** → sign in ForDefi

###### Step 3 — Check
- https://markets.morpho.org/portfolio → Midnight health factor **≥ 1.25**
- https://app.spark.finance/my-portfolio → wstETH Levered Basis Spark health factor **≥ 1.25**

###### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="a5"></a>
### A5 · WBTC Levered Basis Morpho WLD · 2026-12-20 01:31 · latest alert

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Morpho World Chain] [Liquidity Fund] [World Chain] [WBTC/USDC World Chain] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352]
Health factor 1.555 is above the pull-collateral level (1.5385)
Excess collateral: withdraw ~$250,142 to return to target HF 1.25
Collateral $1,269,179 | Debt $701,098 | LTV 55.24% (liq threshold 86.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-20 00:00 UTC; exchanges: no data; computed in 0.04 s):

#### ✅ No action — WBTC Levered Basis Morpho WLD
_Morpho (World Chain) · World Chain · ForDefi 1 (0xBa5d…a352)_

> [INFO] [Morpho World Chain] [Liquidity Fund] [World Chain] [WBTC/USDC World Chain] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352]

✅ **No action. Not an emergency.** HF 1.555 is *above* the target 1.25: the position has more collateral than it needs.

The bot says ~$250,142 of collateral could be taken out and it would still be at HF 1.25. That is optional rebalancing, not a top-up: only do it if Royce / Ivan ask.
Position: https://app.morpho.org/world-chain/variable/0x787c5ff694f04e20cc6b3932cd662425161109bb0d63b189c48d99e714a3bd69/usdc-wbtc#market
_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="a6"></a>
### A6 · WBTC Levered Basis Morpho WLD · 2026-12-04 20:44 · last alert that needed action

**Alert as posted in #bf_bot_alerts:**

```
[WARNING] [Morpho World Chain] [Liquidity Fund] [WBTC/USDC World Chain] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352]
Health factor 1.174 (alert &lt; 1.1765)
Distance to liquidation: 14.8% collateral price drop
Liquidation price: WBTC $41,164 (now $48,318, -14.8%)
Supply ~$76,276 collateral to restore HF &gt;= 1.25
Collateral $1,305,721 | Debt $950,814 | LTV 72.82% (liq threshold 86.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-04 00:00 UTC; exchanges: no data; computed in 0.04 s):

#### 🟠 Act now — WBTC Levered Basis Morpho WLD
_Morpho (World Chain) · World Chain · ForDefi 1 (0xBa5d…a352)_

> [WARNING] [Morpho World Chain] [Liquidity Fund] [WBTC/USDC World Chain] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352]

**Now:** HF 1.174 · 14.8% from liquidation · collateral $1,305,721 · debt $950,814  
**Target:** HF 1.25 (20% from liquidation) = LTV 68.8% (liquidation threshold 86%)

##### ➡️ Repay **53,000 USDC.e** on Morpho (World Chain)
_The bot says “supply $76,276 collateral”. Ignore that number: repaying 53,000 gets you to the same place._

**Money from:** 53,000 idle USDC in ForDefi 1

_Balances used: wallets/vaults PMS snapshot 2026-12-04 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 53,000 to ForDefi 1 (0xBa5d…a352) on World Chain
**1.1 Take 53,000 idle USDC from ForDefi 1 (0xBa5d…a352) on Ethereum**
   - Check the balance: https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

**1.2 Bridge 53,000 USDC from Ethereum to World Chain**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - From **Ethereum** · USDC · **53,000** → To **World Chain** · **USDC.e**
   - Recipient = the same wallet → Bridge → sign in ForDefi (usually 1–5 min)
   - The debt is **USDC.e** on World Chain (0x79A02482A880bCE3F13e09Da970dC34db4CD24d1). When you bridge, choose USDC.e on World Chain as the token you receive.

###### Step 2 — Repay on Morpho (World Chain)
**2.1 Repay 53,000**
   - Open https://app.morpho.org/world-chain/variable/0x787c5ff694f04e20cc6b3932cd662425161109bb0d63b189c48d99e714a3bd69/usdc-wbtc#market
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension (World Chain)
   - **Repay** → amount **53,000 USDC.e** → sign in ForDefi

###### Step 3 — Check
- https://app.morpho.org/world-chain/variable/0x787c5ff694f04e20cc6b3932cd662425161109bb0d63b189c48d99e714a3bd69/usdc-wbtc#market → health factor **≥ 1.25**. If the bot alerts again, paste the new alert here.

###### Backups (only if a step above fails, in this order)
- Idle USDT in ForDefi 1 (0xBa5d…a352) on Ethereum: up to **400,254** → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- Withdraw from USDC/USDG Uniswap Pool (ForDefi 1 (0xBa5d…a352), Ethereum): up to **251,017** → https://app.uniswap.org/portfolio/pools
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,502,906** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **1,020,540** → https://app.plume.org/lend/aerie

###### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="a7"></a>
### A7 · Hyperliquid margin · 2026-12-20 13:26 · latest alert

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Hyperliquid] [Liquidity Fund (ForDefi Backup Wallet)] Margin ratio 20.79%. Send 31,000 USDC.
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-20 00:00 UTC; exchanges: no data; computed in 0.04 s):

#### 🟡 Act — Hyperliquid margin
_Hyperliquid · Liquidity Fund · ForDefi 1 (0xBa5d…a352)_

> [INFO] [Hyperliquid] [Liquidity Fund (ForDefi Backup Wallet)] Margin ratio 20.79%. Send 31,000 USDC.

##### ➡️ Deposit **31,000 USDC** on Hyperliquid
_Margin ratio 20.79%; the bot asks for 31,000 (rounded up)._

**Money from:** 31,000 idle USDC in ForDefi Inflows

_Balances used: wallets/vaults PMS snapshot 2026-12-20 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 31,000 USDC to ForDefi 1 (0xBa5d…a352) on Arbitrum
**1.1 Take 31,000 idle USDC from ForDefi Inflows (0x3613…2734) on Ethereum**
   - Check the balance: https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

**1.2 Bridge 31,000 USDC from Ethereum to Arbitrum, into ForDefi 1 (0xBa5d…a352)**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi Inflows (0x3613…2734)** with the ForDefi extension
   - From **Ethereum** · USDC · **31,000** → To **Arbitrum** · **USDC**
   - Recipient → **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` (paste it, check the first and last 4) → Bridge → sign in ForDefi (usually 1–5 min)

###### Step 2 — Deposit on Hyperliquid
**2.1 Deposit 31,000**
   - Open https://app.hyperliquid.xyz/portfolio
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - **Deposit** → USDC from **Arbitrum** → **31,000** → sign in ForDefi (arrives in ~1 min)

###### Step 3 — Check
- https://app.hyperliquid.xyz/portfolio → margin ratio back under the alert level; the bot stops alerting within the hour.

###### Backups (only if a step above fails, in this order)
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,000,878** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,212** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **572,840** → https://app.plume.org/lend/aerie
- Borrow USDC on wstETH Levered Basis AAVE (stays at the target): up to **308,316** → https://app.aave.com/?marketName=proto_mainnet_v3
- Borrow USDC on wstETH Levered Basis Spark (stays at the target): up to **197,467** → https://app.spark.finance/my-portfolio

###### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- **ForDefi Inflows**: `0x36139F642BeF1df67d7b2818FAf10BE181012734` → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="a8"></a>
### A8 · Lighter margin · 2026-12-20 13:26 · latest alert

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Lighter] [Liquidity Fund (ForDefi Backup Wallet)] Margin ratio 11.97%. Send 9,000 USDC.
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-20 00:00 UTC; exchanges: no data; computed in 0.04 s):

#### 🟡 Act — Lighter margin
_Lighter · Liquidity Fund · ForDefi 1 (0xBa5d…a352)_

> [INFO] [Lighter] [Liquidity Fund (ForDefi Backup Wallet)] Margin ratio 11.97%. Send 9,000 USDC.

##### ➡️ Deposit **9,000 USDC** on Lighter
_Margin ratio 11.97%; the bot asks for 9,000 (rounded up)._

**Money from:** 9,000 idle USDC in ForDefi Inflows

_Balances used: wallets/vaults PMS snapshot 2026-12-20 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 9,000 USDC to ForDefi 1 (0xBa5d…a352) on Ethereum
**1.1 Take 9,000 idle USDC from ForDefi Inflows (0x3613…2734) on Ethereum**
   - Check the balance: https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

**1.2 Move 9,000 USDC from ForDefi Inflows (0x3613…2734) to ForDefi 1 (0xBa5d…a352)**
   - Open https://app.fordefi.com → wallet **ForDefi Inflows (0x3613…2734)**
   - **Send** 9,000 USDC on **Ethereum** to **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → sign

###### Step 2 — Deposit on Lighter
**2.1 Deposit 9,000**
   - Open https://app.lighter.xyz/portfolio
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - **Deposit** → destination token **USDC (Perps)** → method **Wallet**
   - Select USDC (Ethereum) → **9,000** → sign in ForDefi

###### Step 3 — Check
- https://app.lighter.xyz/portfolio → margin ratio back under the alert level; the bot stops alerting within the hour.

###### Backups (only if a step above fails, in this order)
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,000,878** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **572,840** → https://app.plume.org/lend/aerie
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,212** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Borrow USDC on wstETH Levered Basis AAVE (stays at the target): up to **308,316** → https://app.aave.com/?marketName=proto_mainnet_v3
- Borrow USDC on wstETH Levered Basis Spark (stays at the target): up to **197,467** → https://app.spark.finance/my-portfolio

###### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- **ForDefi Inflows**: `0x36139F642BeF1df67d7b2818FAf10BE181012734` → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="a9"></a>
### A9 · Binance margin · 2026-12-14 23:22 · latest alert

**Alert as posted in #bf_bot_alerts:**

```
[WARNING] [Binance] [Liquidity Fund] Margin ratio 15.34%. Send 51,000 USDT/USDC.
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-14 00:00 UTC; exchanges: no data; computed in 0.03 s):

#### 🟠 Act now — Binance margin
_Binance · Liquidity Fund · any ForDefi wallet_

> [WARNING] [Binance] [Liquidity Fund] Margin ratio 15.34%. Send 51,000 USDT/USDC.

##### ➡️ Deposit **51,000 USDT** on Binance
_Margin ratio 15.34%; the bot asks for 51,000 (rounded up)._

**Money from:** 51,000 idle USDT in ForDefi 1 (no move needed)

_Balances used: wallets/vaults PMS snapshot 2026-12-14 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Have 51,000 USDT on Ethereum in a ForDefi wallet
**1.1 Use the 51,000 USDT already in ForDefi 1 (0xBa5d…a352) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

###### Step 2 — Deposit on Binance
**2.1 Deposit 51,000**
   - Open https://app.fordefi.com → select the wallet that holds the funds (ForDefi 1 (0xBa5d…a352))
   - **Send** **51,000 USDT** on **Ethereum** to the Binance deposit address **0x74b89d59cda41426f4593d0c9cb5a6c1d5fa0827** → sign
   - When it lands (~3 min), open https://www.binance.com/en/my/wallet/account/main → **Transfer** → from **Spot** to **USDⓈ-M Futures** → 51,000

###### Step 3 — Check
- https://www.binance.com/en/my/wallet/account/main → margin ratio back under the alert level; the bot stops alerting within the hour.

###### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi Inflows (0x3613…2734) on Ethereum: up to **54,249** → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **572,377** → https://app.plume.org/lend/aerie
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,956,198** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Sky Savings (ForDefi 1 (0xBa5d…a352), Ethereum): up to **503,661** → https://app.sky.money/earn/savings
- Borrow USDC on wstETH Levered Basis AAVE (stays at the target): up to **297,841** → https://app.aave.com/?marketName=proto_mainnet_v3
- Borrow USDC on wstETH Levered Basis Spark (stays at the target): up to **141,738** → https://app.spark.finance/my-portfolio

###### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




## B. Older real alerts and simulated stress tests

---

<a id="b1"></a>
### B1 · wstETH Levered Basis AAVE · 2026-12-21 · real alert

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Aave v3 Mainnet] [Ethereum Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568] ForDefi Class AB: Liquidity Fund Backup
Health factor 1.223 (alert &lt; 1.261)
Distance to liquidation: 18.2% collateral price drop
Liquidation price: wstETH $1,515 (now $1,853, -18.2%)
Supply ~$116,329 collateral to restore HF &gt;= 1.25
Collateral $5,282,415 | Debt $3,541,576 | LTV 79.00% (liq threshold 82.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T17:48Z; computed in 0.03 s):

#### 🟡 Act — wstETH Levered Basis AAVE
_Aave v3 (Ethereum Core market) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [INFO] [Aave v3 Mainnet] [Ethereum Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568] ForDefi Class AB: Liquidity Fund Backup

**Now:** HF 1.223 · 18.2% from liquidation · collateral $5,282,415 · debt $3,541,576  
**Target:** HF 1.25 (20% from liquidation) = LTV 65.6% (liquidation threshold 82%)

##### ➡️ Repay **77,000 USDC** on Aave v3 (Ethereum Core market)
_The bot says “supply $116,329 collateral”. Ignore that number: repaying 77,000 gets you to the same place._

**Money from:** 77,000 idle USDC in ForDefi 2 (no move needed)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T17:48Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 77,000 to ForDefi 2 (0x95e1…9568) on Ethereum
**1.1 Use the 77,000 USDC already in ForDefi 2 (0x95e1…9568) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

###### Step 2 — Repay on Aave v3 (Ethereum Core market)
**2.1 Repay 77,000**
   - Open https://app.aave.com/?marketName=proto_mainnet_v3
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Under **Your borrows** → USDC → **Repay**
   - Amount **77,000 USDC** → Repay → sign in ForDefi

###### Step 3 — Check
- https://app.aave.com/?marketName=proto_mainnet_v3 → health factor **≥ 1.25**. If the bot alerts again, paste the new alert here.

###### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi Inflows (0x3613…2734) on Ethereum: up to **54,249** → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **517,957** → https://app.lighter.xyz/portfolio
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **1,132,791** → https://app.hyperliquid.xyz/portfolio

###### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="b2"></a>
### B2 · wstETH Levered Basis Spark · 2026-09-24 · real alert

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [SparkLend Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]
Health factor 1.250 (alert &lt; 1.251)
Distance to liquidation: 20.0% collateral price drop
Supply ~$1,409 collateral to restore HF &gt;= 1.25
Collateral $10,386,889 | Debt $6,980,937 | LTV 83.00% (liq threshold 84.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-09-23 00:00 UTC; exchanges: no data; computed in 0.03 s):

#### ✅ No action — wstETH Levered Basis Spark
_SparkLend (Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [INFO] [SparkLend Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

**Now:** HF 1.250 · 20.0% from liquidation · collateral $10,386,889 · debt $6,980,937  
**Target:** HF 1.25 (20% from liquidation) = LTV 67.2% (liquidation threshold 84%)

✅ **No action.** Only $948 away from HF 1.25 — not worth moving money. If the next alert is worse, paste it here.
_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="b3"></a>
### B3 · wstETH Levered Basis Spark · 2026-09-23 · real alert

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [SparkLend Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]
Health factor 1.234 (alert &lt; 1.251)
Distance to liquidation: 19.0% collateral price drop
Supply ~$136,492 collateral to restore HF &gt;= 1.25
Collateral $10,486,762 | Debt $7,138,827 | LTV 83.00% (liq threshold 84.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-09-23 00:00 UTC; exchanges: no data; computed in 0.03 s):

#### 🟡 Act — wstETH Levered Basis Spark
_SparkLend (Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [INFO] [SparkLend Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

**Now:** HF 1.234 · 19.0% from liquidation · collateral $10,486,762 · debt $7,138,827  
**Target:** HF 1.25 (20% from liquidation) = LTV 67.2% (liquidation threshold 84%)

##### ➡️ Repay **92,000** of the USDS debt (pay with USDC) on SparkLend (Ethereum)
_The bot says “supply $136,492 collateral”. Ignore that number: repaying 92,000 gets you to the same place._

**Money from:** 92,000 idle USDC in ForDefi 3

_Balances used: wallets/vaults PMS snapshot 2026-09-23 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 92,000 to ForDefi 2 (0x95e1…9568) on Ethereum
**1.1 Take 92,000 idle USDC from ForDefi 3 (0x3279…0b4d) on Ethereum**
   - Check the balance: https://debank.com/profile/0x3279b8bdc7e345872a98ac2ae3780f692c930b4d

**1.2 Move 92,000 USDC from ForDefi 3 (0x3279…0b4d) to ForDefi 2 (0x95e1…9568)**
   - Open https://app.fordefi.com → wallet **ForDefi 3 (0x3279…0b4d)**
   - **Send** 92,000 USDC on **Ethereum** to **ForDefi 2** `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → sign

###### Step 2 — Repay on SparkLend (Ethereum)
**2.1 Repay 92,000**
   - Open https://app.spark.finance/my-portfolio (scroll down to your borrow)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Borrow USDS → **Repay** → choose **USDC** as the token you pay with (the app swaps it to USDS)
   - Amount **92,000** → Repay → sign in ForDefi

###### Step 3 — Check
- https://app.spark.finance/my-portfolio → health factor **≥ 1.25**. If the bot alerts again, paste the new alert here.

###### Backups (only if a step above fails, in this order)
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **300,041** → https://app.plume.org/lend/aerie

###### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568
- **ForDefi 3**: `0x3279b8bdc7e345872a98ac2ae3780f692c930b4d` → https://debank.com/profile/0x3279b8bdc7e345872a98ac2ae3780f692c930b4d

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="b4"></a>
### B4 · wstETH Levered Basis Morpho Midnight · 2026-12-15 · real alert

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Morpho Midnight] [Liquidity Fund] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]
Health factor 1.208 (alert &lt; 1.25)
Distance to liquidation: 17.2% collateral price drop
Liquidation price: wstETH $1,413 (now $1,707, -17.2%)
Supply ~$179,956 collateral to restore HF &gt;= 1.25
Collateral $5,159,312 | Debt $3,673,417 | LTV 71.20% (liq threshold 86.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-15 00:00 UTC; exchanges: no data; computed in 0.03 s):

#### 🟡 Act — wstETH Levered Basis Morpho Midnight
_Morpho Midnight (Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [INFO] [Morpho Midnight] [Liquidity Fund] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

**Now:** HF 1.208 · 17.2% from liquidation · collateral $5,159,312 · debt $3,673,417 · wstETH $1,707  
**Target:** HF 1.25 (20% from liquidation) = LTV 68.8% (liquidation threshold 86%)

##### ➡️ Add **106 wstETH** (≈ $180,942) of collateral to Midnight
**Do not buy ETH**: move wstETH out of Aave or Spark.

**Take it from wstETH Levered Basis Spark**: no repay needed; it stays at HF ≈ 1.40 after the withdrawal.
_(Backup: wstETH Levered Basis AAVE — no repay needed, HF ≈ 1.30 after.)_

_Balances used: wallets/vaults PMS snapshot 2026-12-15 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Withdraw 106 wstETH from SparkLend (Ethereum)
**1.1 Withdraw 106 wstETH**
   - Open https://app.spark.finance/my-portfolio
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Your supplies → wstETH → **Withdraw**
   - Amount **106 wstETH** → Withdraw → sign in ForDefi

###### Step 2 — Add it to Midnight
**2.1 Supply 106 wstETH**
   - Open https://markets.morpho.org/portfolio
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Open the **wstETH/USDC** position (maturity 2026-12-25 15:00 UTC)
   - **Supply** collateral → **106 wstETH** → sign in ForDefi

###### Step 3 — Check
- https://markets.morpho.org/portfolio → Midnight health factor **≥ 1.25**
- https://app.spark.finance/my-portfolio → wstETH Levered Basis Spark health factor **≥ 1.25**

###### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="b5"></a>
### B5 · WBTC Levered Basis Morpho WLD · 2026-12-04 · real alert

**Alert as posted in #bf_bot_alerts:**

```
[WARNING] [Morpho World Chain] [Liquidity Fund] [WBTC/USDC World Chain] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352]
Health factor 1.174 (alert &lt; 1.1765)
Distance to liquidation: 14.8% collateral price drop
Liquidation price: WBTC $41,164 (now $48,318, -14.8%)
Supply ~$76,276 collateral to restore HF &gt;= 1.25
Collateral $1,305,721 | Debt $950,814 | LTV 72.82% (liq threshold 86.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-04 00:00 UTC; exchanges: no data; computed in 0.04 s):

#### 🟠 Act now — WBTC Levered Basis Morpho WLD
_Morpho (World Chain) · World Chain · ForDefi 1 (0xBa5d…a352)_

> [WARNING] [Morpho World Chain] [Liquidity Fund] [WBTC/USDC World Chain] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352]

**Now:** HF 1.174 · 14.8% from liquidation · collateral $1,305,721 · debt $950,814  
**Target:** HF 1.25 (20% from liquidation) = LTV 68.8% (liquidation threshold 86%)

##### ➡️ Repay **53,000 USDC.e** on Morpho (World Chain)
_The bot says “supply $76,276 collateral”. Ignore that number: repaying 53,000 gets you to the same place._

**Money from:** 53,000 idle USDC in ForDefi 1

_Balances used: wallets/vaults PMS snapshot 2026-12-04 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 53,000 to ForDefi 1 (0xBa5d…a352) on World Chain
**1.1 Take 53,000 idle USDC from ForDefi 1 (0xBa5d…a352) on Ethereum**
   - Check the balance: https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

**1.2 Bridge 53,000 USDC from Ethereum to World Chain**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - From **Ethereum** · USDC · **53,000** → To **World Chain** · **USDC.e**
   - Recipient = the same wallet → Bridge → sign in ForDefi (usually 1–5 min)
   - The debt is **USDC.e** on World Chain (0x79A02482A880bCE3F13e09Da970dC34db4CD24d1). When you bridge, choose USDC.e on World Chain as the token you receive.

###### Step 2 — Repay on Morpho (World Chain)
**2.1 Repay 53,000**
   - Open https://app.morpho.org/world-chain/variable/0x787c5ff694f04e20cc6b3932cd662425161109bb0d63b189c48d99e714a3bd69/usdc-wbtc#market
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension (World Chain)
   - **Repay** → amount **53,000 USDC.e** → sign in ForDefi

###### Step 3 — Check
- https://app.morpho.org/world-chain/variable/0x787c5ff694f04e20cc6b3932cd662425161109bb0d63b189c48d99e714a3bd69/usdc-wbtc#market → health factor **≥ 1.25**. If the bot alerts again, paste the new alert here.

###### Backups (only if a step above fails, in this order)
- Idle USDT in ForDefi 1 (0xBa5d…a352) on Ethereum: up to **400,254** → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- Withdraw from USDC/USDG Uniswap Pool (ForDefi 1 (0xBa5d…a352), Ethereum): up to **251,017** → https://app.uniswap.org/portfolio/pools
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,502,906** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **1,020,540** → https://app.plume.org/lend/aerie

###### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="b6"></a>
### B6 · Hyperliquid margin · 2026-09-01 · real alert

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Hyperliquid] [Liquidity Fund (ForDefi)] Margin ratio 30.04%. Send 302,000 USDC.
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-09-01 00:00 UTC; exchanges: no data; computed in 0.03 s):

#### 🟡 Act — Hyperliquid margin
_Hyperliquid · Liquidity Fund · ForDefi 1 (0xBa5d…a352)_

> [INFO] [Hyperliquid] [Liquidity Fund (ForDefi)] Margin ratio 30.04%. Send 302,000 USDC.

##### ➡️ Deposit **302,000 USDC** on Hyperliquid
_Margin ratio 30.04%; the bot asks for 302,000 (rounded up)._

**Money from:** 302,000 idle USDC in ForDefi 1

_Balances used: wallets/vaults PMS snapshot 2026-09-01 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 302,000 USDC to ForDefi 1 (0xBa5d…a352) on Arbitrum
**1.1 Take 302,000 idle USDC from ForDefi 1 (0xBa5d…a352) on Ethereum**
   - Check the balance: https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

**1.2 Bridge 302,000 USDC from Ethereum to Arbitrum**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - From **Ethereum** · USDC · **302,000** → To **Arbitrum** · **USDC**
   - Recipient = the same wallet → Bridge → sign in ForDefi (usually 1–5 min)

###### Step 2 — Deposit on Hyperliquid
**2.1 Deposit 302,000**
   - Open https://app.hyperliquid.xyz/portfolio
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - **Deposit** → USDC from **Arbitrum** → **302,000** → sign in ForDefi (arrives in ~1 min)

###### Step 3 — Check
- https://app.hyperliquid.xyz/portfolio → margin ratio back under the alert level; the bot stops alerting within the hour.

###### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="b7"></a>
### B7 · Binance margin · 2026-12-07 · real alert

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Binance] [Liquidity Fund] Margin ratio: 12.44% Send 0 USDT/USDC to your Binance account now!
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-10-01 00:00 UTC; exchanges: no data; computed in 0.03 s):

#### ✅ No action — Binance margin
_Binance · Liquidity Fund · any ForDefi wallet_

> [INFO] [Binance] [Liquidity Fund] Margin ratio: 12.44% Send 0 USDT/USDC to your Binance account now!

✅ **No action.** The bot is not asking for money (send 0). Keep watching the channel.
_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="b8"></a>
### B8 · Binance margin · 2026-10-01 · real alert

**Alert as posted in #bf_bot_alerts:**

```
[WARNING] [Binance] [Liquidity Fund] Margin ratio: 30.87% Send 138,025.64 USDT/USDC to your Binance account now!
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-10-01 00:00 UTC; exchanges: no data; computed in 0.03 s):

#### 🟠 Act now — Binance margin
_Binance · Liquidity Fund · any ForDefi wallet_

> [WARNING] [Binance] [Liquidity Fund] Margin ratio: 30.87% Send 138,025.64 USDT/USDC to your Binance account now!

##### ➡️ Deposit **139,000 USDC** on Binance
_Margin ratio 30.87%; the bot asks for 138,026 (rounded up)._

**Money from:** 139,000 idle USDC in ForDefi 1 (no move needed)

_Balances used: wallets/vaults PMS snapshot 2026-10-01 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Have 139,000 USDC on Ethereum in a ForDefi wallet
**1.1 Use the 139,000 USDC already in ForDefi 1 (0xBa5d…a352) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

###### Step 2 — Deposit on Binance
**2.1 Deposit 139,000**
   - Open https://app.fordefi.com → select the wallet that holds the funds (ForDefi 1 (0xBa5d…a352))
   - **Send** **139,000 USDC** on **Ethereum** to the Binance deposit address **0x74b89d59cda41426f4593d0c9cb5a6c1d5fa0827** → sign
   - When it lands (~3 min), open https://www.binance.com/en/my/wallet/account/main → **Transfer** → from **Spot** to **USDⓈ-M Futures** → 139,000

###### Step 3 — Check
- https://www.binance.com/en/my/wallet/account/main → margin ratio back under the alert level; the bot stops alerting within the hour.

###### Backups (only if a step above fails, in this order)
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **300,245** → https://app.plume.org/lend/aerie
- Borrow USDC on wstETH Levered Basis Spark (stays at the target): up to **200,737** → https://app.spark.finance/my-portfolio
- Borrow USDC on wstETH Levered Basis AAVE (stays at the target): up to **98,330** → https://app.aave.com/?marketName=proto_mainnet_v3

###### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="b9"></a>
### B9 · Lighter margin · 2026-08-30 · real alert

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Lighter] [Liquidity Fund (ForDefi)] Margin ratio 44.05%. Send 14,000 USDC.
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-08-30 00:00 UTC; exchanges: no data; computed in 0.03 s):

#### 🟡 Act — Lighter margin
_Lighter · Liquidity Fund · ForDefi 1 (0xBa5d…a352)_

> [INFO] [Lighter] [Liquidity Fund (ForDefi)] Margin ratio 44.05%. Send 14,000 USDC.

##### ➡️ Deposit **14,000 USDC** on Lighter
_Margin ratio 44.05%; the bot asks for 14,000 (rounded up)._

**Money from:** 14,000 idle USDC in ForDefi 1 (no move needed)

_Balances used: wallets/vaults PMS snapshot 2026-08-30 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 14,000 USDC to ForDefi 1 (0xBa5d…a352) on Ethereum
**1.1 Use the 14,000 USDC already in ForDefi 1 (0xBa5d…a352) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

###### Step 2 — Deposit on Lighter
**2.1 Deposit 14,000**
   - Open https://app.lighter.xyz/portfolio
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - **Deposit** → destination token **USDC (Perps)** → method **Wallet**
   - Select USDC (Ethereum) → **14,000** → sign in ForDefi

###### Step 3 — Check
- https://app.lighter.xyz/portfolio → margin ratio back under the alert level; the bot stops alerting within the hour.

###### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi 1 (0xBa5d…a352) on Arbitrum: up to **668,230** → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- Idle USDT in ForDefi 2 (0x95e1…9568) on Ethereum: up to **294,783** → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

###### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="b10"></a>
### B10 · wstETH Levered Basis Morpho Midnight · 2026-12-21 · simulated

**Alert as posted in #bf_bot_alerts:**

```
[WARNING] [Morpho Midnight] [Liquidity Fund] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]
Health factor 1.155 (alert &lt; 1.1765)
Distance to liquidation: 13.4% collateral price drop
Liquidation price: wstETH $1,412 (now $1,631, -13.4%)
Supply ~$405,916 collateral to restore HF &gt;= 1.25
Collateral $4,930,767 | Debt $3,671,637 | LTV 74.46% (liq threshold 86.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T17:48Z; computed in 0.03 s):

#### 🟠 Act now — wstETH Levered Basis Morpho Midnight
_Morpho Midnight (Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [WARNING] [Morpho Midnight] [Liquidity Fund] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

**Now:** HF 1.155 · 13.4% from liquidation · collateral $4,930,767 · debt $3,671,637 · wstETH $1,631  
**Target:** HF 1.25 (20% from liquidation) = LTV 68.8% (liquidation threshold 86%)

##### ➡️ Add **249 wstETH** (≈ $406,119) of collateral to Midnight
**Do not buy ETH**: move wstETH out of Aave or Spark.

**Take it from wstETH Levered Basis Spark**: repay 329,000 USDC there first; it stays at HF ≈ 1.25 after the withdrawal.
_(Backup: wstETH Levered Basis AAVE — 760,000 USDC repay, HF ≈ 1.25 after.)_

**Money from:** 200,000 idle USDC in ForDefi 2 (no move needed) + 54,249 idle USDC in ForDefi Inflows + 75,000 from Aerie x Plume USDC Core (ForDefi 2)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T17:48Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 329,000 USDC to ForDefi 2 (0x95e1…9568) on Ethereum
**1.1 Use the 200,000 USDC already in ForDefi 2 (0x95e1…9568) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

**1.2 Take 54,249 idle USDC from ForDefi Inflows (0x3613…2734) on Ethereum**
   - Check the balance: https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

**1.3 Move 54,249 USDC from ForDefi Inflows (0x3613…2734) to ForDefi 2 (0x95e1…9568)**
   - Open https://app.fordefi.com → wallet **ForDefi Inflows (0x3613…2734)**
   - **Send** 54,249 USDC on **Ethereum** to **ForDefi 2** `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → sign

**1.4 Withdraw 75,000 USDC from Aerie x Plume USDC Core**
   - Open https://app.plume.org/lend/aerie
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - **Withdraw** → **75,000 USDC** → sign in ForDefi

###### Step 2 — Repay 329,000 on SparkLend (Ethereum) (so it stays at HF 1.25 after the withdrawal)
**2.1 Repay 329,000**
   - Open https://app.spark.finance/my-portfolio (scroll down to your borrow)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Borrow USDS → **Repay** → choose **USDC** as the token you pay with (the app swaps it to USDS)
   - Amount **329,000** → Repay → sign in ForDefi

###### Step 3 — Withdraw 249 wstETH from SparkLend (Ethereum)
**3.1 Withdraw 249 wstETH**
   - Open https://app.spark.finance/my-portfolio
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Your supplies → wstETH → **Withdraw**
   - Amount **249 wstETH** → Withdraw → sign in ForDefi

###### Step 4 — Add it to Midnight
**4.1 Supply 249 wstETH**
   - Open https://markets.morpho.org/portfolio
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Open the **wstETH/USDC** position (maturity 2026-12-25 15:00 UTC)
   - **Supply** collateral → **249 wstETH** → sign in ForDefi

###### Step 5 — Check
- https://markets.morpho.org/portfolio → Midnight health factor **≥ 1.25**
- https://app.spark.finance/my-portfolio → wstETH Levered Basis Spark health factor **≥ 1.25**

###### Backups (only if a step above fails, in this order)
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **517,957** → https://app.lighter.xyz/portfolio
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **1,132,791** → https://app.hyperliquid.xyz/portfolio

###### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568
- **ForDefi Inflows**: `0x36139F642BeF1df67d7b2818FAf10BE181012734` → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="b11"></a>
### B11 · Hyperliquid margin · 2026-12-21 · simulated

**Alert as posted in #bf_bot_alerts:**

```
[CRITICAL] [Hyperliquid] [Liquidity Fund (ForDefi)] Margin ratio 71.20%. Send 3,500,000 USDC.
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T17:48Z; computed in 0.03 s):

#### 🔴 ACT NOW — Hyperliquid margin
_Hyperliquid · Liquidity Fund · ForDefi 1 (0xBa5d…a352)_

> [CRITICAL] [Hyperliquid] [Liquidity Fund (ForDefi)] Margin ratio 71.20%. Send 3,500,000 USDC.

##### ➡️ Deposit **3,500,000 USDC** on Hyperliquid
_Margin ratio 71.20%; the bot asks for 3,500,000 (rounded up)._

**Money from:** 200,000 idle USDC in ForDefi 2 + 54,249 idle USDC in ForDefi Inflows + 1,001,058 from Morpho Lend Re7 VVV Vault (ForDefi 1) + 1,961,595 from Morpho Lend Re7 VVV Vault (ForDefi Inflows) + 284,000 from Aerie x Plume USDC Core (ForDefi 2)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T17:48Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 3,500,000 USDC to ForDefi 1 (0xBa5d…a352) on Arbitrum
**1.1 Take 200,000 idle USDC from ForDefi 2 (0x95e1…9568) on Ethereum**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

**1.2 Bridge 200,000 USDC from Ethereum to Arbitrum, into ForDefi 1 (0xBa5d…a352)**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension
   - From **Ethereum** · USDC · **200,000** → To **Arbitrum** · **USDC**
   - Recipient → **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` (paste it, check the first and last 4) → Bridge → sign in ForDefi (usually 1–5 min)

**1.3 Take 54,249 idle USDC from ForDefi Inflows (0x3613…2734) on Ethereum**
   - Check the balance: https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

**1.4 Bridge 54,249 USDC from Ethereum to Arbitrum, into ForDefi 1 (0xBa5d…a352)**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi Inflows (0x3613…2734)** with the ForDefi extension
   - From **Ethereum** · USDC · **54,249** → To **Arbitrum** · **USDC**
   - Recipient → **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` (paste it, check the first and last 4) → Bridge → sign in ForDefi (usually 1–5 min)

**1.5 Withdraw 1,001,058 USDC from Morpho Lend Re7 VVV Vault**
   - Open https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension (Base)
   - **Withdraw** → **Max (≈ 1,001,058) USDC** → sign in ForDefi

**1.6 Bridge 1,001,058 USDC from Base to Arbitrum**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - From **Base** · USDC · **1,001,058** → To **Arbitrum** · **USDC**
   - Recipient = the same wallet → Bridge → sign in ForDefi (usually 1–5 min)

**1.7 Withdraw 1,961,595 USDC from Morpho Lend Re7 VVV Vault**
   - Open https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
   - Connect **ForDefi Inflows (0x3613…2734)** with the ForDefi extension (Base)
   - **Withdraw** → **Max (≈ 1,961,595) USDC** → sign in ForDefi

**1.8 Bridge 1,961,595 USDC from Base to Arbitrum, into ForDefi 1 (0xBa5d…a352)**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi Inflows (0x3613…2734)** with the ForDefi extension
   - From **Base** · USDC · **1,961,595** → To **Arbitrum** · **USDC**
   - Recipient → **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` (paste it, check the first and last 4) → Bridge → sign in ForDefi (usually 1–5 min)

**1.9 Withdraw 284,000 USDC from Aerie x Plume USDC Core**
   - Open https://app.plume.org/lend/aerie
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - **Withdraw** → **284,000 USDC** → sign in ForDefi

**1.10 Bridge 284,000 USDC from Ethereum to Arbitrum, into ForDefi 1 (0xBa5d…a352)**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension
   - From **Ethereum** · USDC · **284,000** → To **Arbitrum** · **USDC**
   - Recipient → **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` (paste it, check the first and last 4) → Bridge → sign in ForDefi (usually 1–5 min)

###### Step 2 — Deposit on Hyperliquid
**2.1 Deposit 3,500,000**
   - Open https://app.hyperliquid.xyz/portfolio
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - **Deposit** → USDC from **Arbitrum** → **3,500,000** → sign in ForDefi (arrives in ~1 min)

###### Step 3 — Check
- https://app.hyperliquid.xyz/portfolio → margin ratio back under the alert level; the bot stops alerting within the hour.

###### Backups (only if a step above fails, in this order)
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **517,957** → https://app.lighter.xyz/portfolio
- Borrow USDC on wstETH Levered Basis Spark (stays at the target): up to **119,912** → https://app.spark.finance/my-portfolio

###### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568
- **ForDefi Inflows**: `0x36139F642BeF1df67d7b2818FAf10BE181012734` → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="b12"></a>
### B12 · — (not covered) · 2026-12-21 · simulated

**Alert as posted in #bf_bot_alerts:**

```
[WARNING] [Aave v3 Mainnet] [Ethereum Mainnet] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352] ForDefi Class AB: Liquidity Fund
Health factor 1.029 (alert &lt; 1.05)
Distance to liquidation: 2.8% collateral price drop
Collateral $13,649,452 | Debt $12,604,242 | LTV 92.34% (liq threshold 95.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T17:48Z; computed in 0.03 s):

#### ⚠️ This position is not in the runbook (protocol/wallet not recognised). Do not improvise: call Royce / Ivan.

> [WARNING] [Aave v3 Mainnet] [Ethereum Mainnet] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352] ForDefi Class AB: Liquidity Fund




---

<a id="b13"></a>
### B13 · wstETH Levered Basis Morpho Midnight · 2026-12-21 · simulated

**Alert as posted in #bf_bot_alerts:**

```
[CRITICAL] [Morpho Midnight] [Liquidity Fund] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]
Health factor 0.920 (alert &lt; 1.1765)
Distance to liquidation: -8.6% collateral price drop
Liquidation price: wstETH $1,412 (now $1,300, +8.6%)
Supply ~$1,406,580 collateral to restore HF &gt;= 1.25
Collateral $3,930,102 | Debt $3,671,637 | LTV 93.42% (liq threshold 86.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T17:48Z; computed in 0.03 s):

#### 🔴 ACT NOW — wstETH Levered Basis Morpho Midnight
_Morpho Midnight (Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [CRITICAL] [Morpho Midnight] [Liquidity Fund] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

**Now:** HF 0.920 · -8.7% from liquidation · collateral $3,930,102 · debt $3,671,637 · wstETH $1,300  
**Target:** HF 1.25 (20% from liquidation) = LTV 68.8% (liquidation threshold 86%)

##### ➡️ Add **1082 wstETH** (≈ $1,406,600) of collateral to Midnight
**Do not buy ETH**: move wstETH out of Aave or Spark.

⚠️ Neither AAVE nor Spark can give 1082 wstETH (wstETH Levered Basis AAVE is at HF 0.86, it can be liquidated; wstETH Levered Basis Spark is at HF 0.95, it can be liquidated). Repay first the position with the highest health factor: wstETH Levered Basis Spark (HF 0.95); paste its alert here for the steps. Call Royce / Ivan.
_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="b14"></a>
### B14 · wstETH Levered Basis Morpho Midnight · 2026-12-21 · simulated

**Alert as posted in #bf_bot_alerts:**

```
[WARNING] [Morpho Midnight] [Liquidity Fund] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]
Health factor 1.155 (alert &lt; 1.1765)
Distance to liquidation: 13.4% collateral price drop
Liquidation price: wstETH $1,412 (now $1,631, -13.4%)
Supply ~$405,916 collateral to restore HF &gt;= 1.25
Collateral $4,930,767 | Debt $3,671,637 | LTV 74.46% (liq threshold 86.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T17:48Z (simulated: Spark debt raised to $1,700,000 so it is below HF 1); computed in 0.03 s):

#### 🟠 Act now — wstETH Levered Basis Morpho Midnight
_Morpho Midnight (Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [WARNING] [Morpho Midnight] [Liquidity Fund] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

**Now:** HF 1.155 · 13.4% from liquidation · collateral $4,930,767 · debt $3,671,637 · wstETH $1,631  
**Target:** HF 1.25 (20% from liquidation) = LTV 68.8% (liquidation threshold 86%)

##### ➡️ Add **249 wstETH** (≈ $406,119) of collateral to Midnight
**Do not buy ETH**: move wstETH out of Aave or Spark.

**Take it from wstETH Levered Basis AAVE**: repay 760,000 USDC there first; it stays at HF ≈ 1.25 after the withdrawal.

**Money from:** 200,000 idle USDC in ForDefi 2 (no move needed) + 54,249 idle USDC in ForDefi Inflows + 506,000 from Aerie x Plume USDC Core (ForDefi 2)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T17:48Z (simulated: Spark debt raised to $1,700,000 so it is below HF 1). If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 760,000 USDC to ForDefi 2 (0x95e1…9568) on Ethereum
**1.1 Use the 200,000 USDC already in ForDefi 2 (0x95e1…9568) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

**1.2 Take 54,249 idle USDC from ForDefi Inflows (0x3613…2734) on Ethereum**
   - Check the balance: https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

**1.3 Move 54,249 USDC from ForDefi Inflows (0x3613…2734) to ForDefi 2 (0x95e1…9568)**
   - Open https://app.fordefi.com → wallet **ForDefi Inflows (0x3613…2734)**
   - **Send** 54,249 USDC on **Ethereum** to **ForDefi 2** `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → sign

**1.4 Withdraw 506,000 USDC from Aerie x Plume USDC Core**
   - Open https://app.plume.org/lend/aerie
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - **Withdraw** → **506,000 USDC** → sign in ForDefi

###### Step 2 — Repay 760,000 on Aave v3 (Ethereum Core market) (so it stays at HF 1.25 after the withdrawal)
**2.1 Repay 760,000**
   - Open https://app.aave.com/?marketName=proto_mainnet_v3
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Under **Your borrows** → USDC → **Repay**
   - Amount **760,000 USDC** → Repay → sign in ForDefi

###### Step 3 — Withdraw 249 wstETH from Aave v3 (Ethereum Core market)
**3.1 Withdraw 249 wstETH**
   - Open https://app.aave.com/?marketName=proto_mainnet_v3
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Under **Your supplies** → wstETH → **Withdraw**
   - Amount **249 wstETH** → Withdraw → sign in ForDefi

###### Step 4 — Add it to Midnight
**4.1 Supply 249 wstETH**
   - Open https://markets.morpho.org/portfolio
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Open the **wstETH/USDC** position (maturity 2026-12-25 15:00 UTC)
   - **Supply** collateral → **249 wstETH** → sign in ForDefi

###### Step 5 — Check
- https://markets.morpho.org/portfolio → Midnight health factor **≥ 1.25**
- https://app.aave.com/?marketName=proto_mainnet_v3 → wstETH Levered Basis AAVE health factor **≥ 1.25**

###### Backups (only if a step above fails, in this order)
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **517,957** → https://app.lighter.xyz/portfolio
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **1,132,791** → https://app.hyperliquid.xyz/portfolio

###### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568
- **ForDefi Inflows**: `0x36139F642BeF1df67d7b2818FAf10BE181012734` → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




## C. Every alert format the bot has sent

---

<a id="c1"></a>
### C1 · wstETH Levered Basis AAVE · 2026-12-09 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Aave v3 Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568] ForDefi Class AB: Liquidity Fund Backup
Health factor 1.553 is above the pull-collateral level (1.5385)
Excess collateral: withdraw ~$915,681 to return to target HF 1.25
Collateral $4,698,047 | Debt $2,481,232 | LTV 79.00% (liq threshold 82.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.04 s):

#### ✅ No action — wstETH Levered Basis AAVE
_Aave v3 (Ethereum Core market) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [INFO] [Aave v3 Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568] ForDefi Class AB: Liquidity Fund Backup

✅ **No action. Not an emergency.** HF 1.553 is *above* the target 1.25: the position has more collateral than it needs.

The bot says ~$915,681 of collateral could be taken out and it would still be at HF 1.25. That is optional rebalancing, not a top-up: only do it if Royce / Ivan ask.
Position: https://app.aave.com/?marketName=proto_mainnet_v3
_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c2"></a>
### C2 · wstETH Levered Basis AAVE · 2026-12-21 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Aave v3 Mainnet] [Ethereum Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568] ForDefi Class AB: Liquidity Fund Backup
Health factor 1.223 (alert &lt; 1.261)
Distance to liquidation: 18.3% collateral price drop
Liquidation price: wstETH $1,515 (now $1,854, -18.3%)
Supply ~$115,341 collateral to restore HF &gt;= 1.25
Collateral $5,283,431 | Debt $3,541,594 | LTV 79.00% (liq threshold 82.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### 🟡 Act — wstETH Levered Basis AAVE
_Aave v3 (Ethereum Core market) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [INFO] [Aave v3 Mainnet] [Ethereum Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568] ForDefi Class AB: Liquidity Fund Backup

**Now:** HF 1.223 · 18.3% from liquidation · collateral $5,283,431 · debt $3,541,594  
**Target:** HF 1.25 (20% from liquidation) = LTV 65.6% (liquidation threshold 82%)

##### ➡️ Repay **76,000 USDC** on Aave v3 (Ethereum Core market)
_The bot says “supply $115,341 collateral”. Ignore that number: repaying 76,000 gets you to the same place._

**Money from:** 76,000 idle USDC in ForDefi 2 (no move needed)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 76,000 to ForDefi 2 (0x95e1…9568) on Ethereum
**1.1 Use the 76,000 USDC already in ForDefi 2 (0x95e1…9568) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

###### Step 2 — Repay on Aave v3 (Ethereum Core market)
**2.1 Repay 76,000**
   - Open https://app.aave.com/?marketName=proto_mainnet_v3
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Under **Your borrows** → USDC → **Repay**
   - Amount **76,000 USDC** → Repay → sign in ForDefi

###### Step 3 — Check
- https://app.aave.com/?marketName=proto_mainnet_v3 → health factor **≥ 1.25**. If the bot alerts again, paste the new alert here.

###### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi Inflows (0x3613…2734) on Ethereum: up to **54,249** → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **525,895** → https://app.lighter.xyz/portfolio
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **930,874** → https://app.hyperliquid.xyz/portfolio

###### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c3"></a>
### C3 · wstETH Levered Basis AAVE · 2026-12-21 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Aave v3 Mainnet] [Ethereum Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568] ForDefi Class AB: Liquidity Fund Backup
Health factor 1.256 (alert &lt; 1.261)
Distance to liquidation: 20.4% collateral price drop
Liquidation price: wstETH $1,516 (now $1,903, -20.4%)
Supply ~$0 collateral to restore HF &gt;= 1.25
Collateral $5,424,728 | Debt $3,541,771 | LTV 79.00% (liq threshold 82.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### ✅ No action — wstETH Levered Basis AAVE
_Aave v3 (Ethereum Core market) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [INFO] [Aave v3 Mainnet] [Ethereum Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568] ForDefi Class AB: Liquidity Fund Backup

**Now:** HF 1.256 · 20.4% from liquidation · collateral $5,424,728 · debt $3,541,771  
**Target:** HF 1.25 (20% from liquidation) = LTV 65.6% (liquidation threshold 82%)

✅ **No action.** HF is already at or above 1.25. Keep watching the channel.
_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c4"></a>
### C4 · Binance margin · 2026-03-31 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Binance] [Liquidity Fund] [SOLUSDC] market price: 82.5, liquidation price: 72.19]. Please send 0 USDT/USDC to your Binance account immediately!
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### ✅ No action — Binance margin
_Binance · Liquidity Fund · any ForDefi wallet_

> [INFO] [Binance] [Liquidity Fund] [SOLUSDC] market price: 82.5, liquidation price: 72.19]. Please send 0 USDT/USDC to your Binance account immediately!

✅ **No action.** The bot is not asking for money (send 0). Keep watching the channel.
_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c5"></a>
### C5 · Binance margin · 2026-06-22 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Binance] [Liquidity Fund] [MUUSDT] market price: 1189.28, liquidation price: 1367.54]. Please send 144918.11 USDT/USDC to your Binance account immediately!
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### 🟡 Act — Binance margin
_Binance · Liquidity Fund · any ForDefi wallet_

> [INFO] [Binance] [Liquidity Fund] [MUUSDT] market price: 1189.28, liquidation price: 1367.54]. Please send 144918.11 USDT/USDC to your Binance account immediately!

##### ➡️ Deposit **145,000 USDC** on Binance
_Mark 1189.28 · liquidation 1367.54._

**Money from:** 145,000 idle USDC in ForDefi 2 (no move needed)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Have 145,000 USDC on Ethereum in a ForDefi wallet
**1.1 Use the 145,000 USDC already in ForDefi 2 (0x95e1…9568) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

###### Step 2 — Deposit on Binance
**2.1 Deposit 145,000**
   - Open https://app.fordefi.com → select the wallet that holds the funds (ForDefi 2 (0x95e1…9568))
   - **Send** **145,000 USDC** on **Ethereum** to the Binance deposit address **0x74b89d59cda41426f4593d0c9cb5a6c1d5fa0827** → sign
   - When it lands (~3 min), open https://www.binance.com/en/my/wallet/account/main → **Transfer** → from **Spot** to **USDⓈ-M Futures** → 145,000

###### Step 3 — Check
- https://www.binance.com/en/my/wallet/account/main → margin ratio back under the alert level; the bot stops alerting within the hour.

###### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi Inflows (0x3613…2734) on Ethereum: up to **54,249** → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **525,895** → https://app.lighter.xyz/portfolio
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **930,874** → https://app.hyperliquid.xyz/portfolio

###### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c6"></a>
### C6 · Binance margin · 2026-10-01 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[WARNING] [Binance] [Liquidity Fund] Margin ratio: 30.87% Send 138,025.64 USDT/USDC to your Binance account now!
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### 🟠 Act now — Binance margin
_Binance · Liquidity Fund · any ForDefi wallet_

> [WARNING] [Binance] [Liquidity Fund] Margin ratio: 30.87% Send 138,025.64 USDT/USDC to your Binance account now!

##### ➡️ Deposit **139,000 USDC** on Binance
_Margin ratio 30.87%; the bot asks for 138,026 (rounded up)._

**Money from:** 139,000 idle USDC in ForDefi 2 (no move needed)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Have 139,000 USDC on Ethereum in a ForDefi wallet
**1.1 Use the 139,000 USDC already in ForDefi 2 (0x95e1…9568) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

###### Step 2 — Deposit on Binance
**2.1 Deposit 139,000**
   - Open https://app.fordefi.com → select the wallet that holds the funds (ForDefi 2 (0x95e1…9568))
   - **Send** **139,000 USDC** on **Ethereum** to the Binance deposit address **0x74b89d59cda41426f4593d0c9cb5a6c1d5fa0827** → sign
   - When it lands (~3 min), open https://www.binance.com/en/my/wallet/account/main → **Transfer** → from **Spot** to **USDⓈ-M Futures** → 139,000

###### Step 3 — Check
- https://www.binance.com/en/my/wallet/account/main → margin ratio back under the alert level; the bot stops alerting within the hour.

###### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi Inflows (0x3613…2734) on Ethereum: up to **54,249** → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **525,895** → https://app.lighter.xyz/portfolio
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **930,874** → https://app.hyperliquid.xyz/portfolio

###### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c7"></a>
### C7 · Binance margin · 2026-12-14 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[WARNING] [Binance] [Liquidity Fund] Margin ratio 15.34%. Send 51,000 USDT/USDC.
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### 🟠 Act now — Binance margin
_Binance · Liquidity Fund · any ForDefi wallet_

> [WARNING] [Binance] [Liquidity Fund] Margin ratio 15.34%. Send 51,000 USDT/USDC.

##### ➡️ Deposit **51,000 USDC** on Binance
_Margin ratio 15.34%; the bot asks for 51,000 (rounded up)._

**Money from:** 51,000 idle USDC in ForDefi 2 (no move needed)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Have 51,000 USDC on Ethereum in a ForDefi wallet
**1.1 Use the 51,000 USDC already in ForDefi 2 (0x95e1…9568) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

###### Step 2 — Deposit on Binance
**2.1 Deposit 51,000**
   - Open https://app.fordefi.com → select the wallet that holds the funds (ForDefi 2 (0x95e1…9568))
   - **Send** **51,000 USDC** on **Ethereum** to the Binance deposit address **0x74b89d59cda41426f4593d0c9cb5a6c1d5fa0827** → sign
   - When it lands (~3 min), open https://www.binance.com/en/my/wallet/account/main → **Transfer** → from **Spot** to **USDⓈ-M Futures** → 51,000

###### Step 3 — Check
- https://www.binance.com/en/my/wallet/account/main → margin ratio back under the alert level; the bot stops alerting within the hour.

###### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi Inflows (0x3613…2734) on Ethereum: up to **54,249** → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **525,895** → https://app.lighter.xyz/portfolio
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **930,874** → https://app.hyperliquid.xyz/portfolio

###### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c8"></a>
### C8 · Binance margin · 2026-12-14 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[WARNING] [Binance] [Liquidity Fund] [ZECUSDT] market price: 621.31, liquidation price: 553.76]. Send 56,000 USDT/USDC to your Binance account immediately!
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### 🟠 Act now — Binance margin
_Binance · Liquidity Fund · any ForDefi wallet_

> [WARNING] [Binance] [Liquidity Fund] [ZECUSDT] market price: 621.31, liquidation price: 553.76]. Send 56,000 USDT/USDC to your Binance account immediately!

##### ➡️ Deposit **56,000 USDC** on Binance
_Mark 621.31 · liquidation 553.76._

**Money from:** 56,000 idle USDC in ForDefi 2 (no move needed)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Have 56,000 USDC on Ethereum in a ForDefi wallet
**1.1 Use the 56,000 USDC already in ForDefi 2 (0x95e1…9568) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

###### Step 2 — Deposit on Binance
**2.1 Deposit 56,000**
   - Open https://app.fordefi.com → select the wallet that holds the funds (ForDefi 2 (0x95e1…9568))
   - **Send** **56,000 USDC** on **Ethereum** to the Binance deposit address **0x74b89d59cda41426f4593d0c9cb5a6c1d5fa0827** → sign
   - When it lands (~3 min), open https://www.binance.com/en/my/wallet/account/main → **Transfer** → from **Spot** to **USDⓈ-M Futures** → 56,000

###### Step 3 — Check
- https://www.binance.com/en/my/wallet/account/main → margin ratio back under the alert level; the bot stops alerting within the hour.

###### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi Inflows (0x3613…2734) on Ethereum: up to **54,249** → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **525,895** → https://app.lighter.xyz/portfolio
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **930,874** → https://app.hyperliquid.xyz/portfolio

###### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c9"></a>
### C9 · — (not covered) · 2026-04-14 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Hyperliquid] [BOT Wallet] [HYPE] market price: 45.12, liquidation price: 51.19]. Please send 2687182.38 USDC to your Hyperliquid account immediately!
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### ⚠️ This Hyperliquid account (“BOT Wallet”) is not the Liquidity Fund account in this runbook. Do not improvise: call Royce / Ivan.

> [INFO] [Hyperliquid] [BOT Wallet] [HYPE] market price: 45.12, liquidation price: 51.19]. Please send 2687182.38 USDC to your Hyperliquid account immediately!




---

<a id="c10"></a>
### C10 · Hyperliquid margin · 2026-07-31 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[WARNING] [Hyperliquid] [Liquidity Fund (ForDefi Wallet)] [xyz:CRCL] market price: 62.05, liquidation price: 68.84]. Please send 3.4E+4 USDC into the isolated margin for xyz:CRCL — please allocate it to your Hyperliquid account immediately!
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### 🟠 Act now — Hyperliquid margin
_Hyperliquid · Liquidity Fund · ForDefi 1 (0xBa5d…a352)_

> [WARNING] [Hyperliquid] [Liquidity Fund (ForDefi Wallet)] [xyz:CRCL] market price: 62.05, liquidation price: 68.84]. Please send 3.4E+4 USDC into the isolated margin for xyz:CRCL — please allocate it to your Hyperliquid account immediately!

##### ➡️ Deposit **34,000 USDC** on Hyperliquid into the **isolated margin of xyz:CRCL**
_Mark 62.05 · liquidation 68.84._

**Money from:** 34,000 idle USDC in ForDefi 2

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 34,000 USDC to ForDefi 1 (0xBa5d…a352) on Arbitrum
**1.1 Take 34,000 idle USDC from ForDefi 2 (0x95e1…9568) on Ethereum**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

**1.2 Bridge 34,000 USDC from Ethereum to Arbitrum, into ForDefi 1 (0xBa5d…a352)**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension
   - From **Ethereum** · USDC · **34,000** → To **Arbitrum** · **USDC**
   - Recipient → **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` (paste it, check the first and last 4) → Bridge → sign in ForDefi (usually 1–5 min)

###### Step 2 — Deposit on Hyperliquid
**2.1 Deposit 34,000**
   - Open https://app.hyperliquid.xyz/portfolio
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - **Deposit** → USDC from **Arbitrum** → **34,000** → sign in ForDefi (arrives in ~1 min)

**2.2 Move it into the isolated margin of xyz:CRCL**
   - Open https://app.hyperliquid.xyz/trade/xyz:CRCL
   - Bottom panel **Positions** → row **xyz:CRCL** → click the pencil next to **Margin**
   - **Add** **34,000 USDC** to the isolated margin → confirm

###### Step 3 — Check
- https://app.hyperliquid.xyz/portfolio → margin ratio back under the alert level; the bot stops alerting within the hour.

###### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi Inflows (0x3613…2734) on Ethereum: up to **54,249** → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **525,895** → https://app.lighter.xyz/portfolio
- Borrow USDC on wstETH Levered Basis Spark (stays at the target): up to **117,579** → https://app.spark.finance/my-portfolio

###### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c11"></a>
### C11 · Hyperliquid margin · 2026-08-05 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[WARNING] [Hyperliquid] [Liquidity Fund (ForDefi Class AB: Liquidity Fund Backup Wallet)] [xyz:CRCL] market price: 68.16, liquidation price: 75.22]. Please send 4.4E+4 USDC into the isolated margin for xyz:CRCL — please allocate it to your Hyperliquid account immediately!
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### 🟠 Act now — Hyperliquid margin
_Hyperliquid · Liquidity Fund · ForDefi 1 (0xBa5d…a352)_

> [WARNING] [Hyperliquid] [Liquidity Fund (ForDefi Class AB: Liquidity Fund Backup Wallet)] [xyz:CRCL] market price: 68.16, liquidation price: 75.22]. Please send 4.4E+4 USDC into the isolated margin for xyz:CRCL — please allocate it to your Hyperliquid account immediately!

##### ➡️ Deposit **44,000 USDC** on Hyperliquid into the **isolated margin of xyz:CRCL**
_Mark 68.16 · liquidation 75.22._

**Money from:** 44,000 idle USDC in ForDefi 2

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 44,000 USDC to ForDefi 1 (0xBa5d…a352) on Arbitrum
**1.1 Take 44,000 idle USDC from ForDefi 2 (0x95e1…9568) on Ethereum**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

**1.2 Bridge 44,000 USDC from Ethereum to Arbitrum, into ForDefi 1 (0xBa5d…a352)**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension
   - From **Ethereum** · USDC · **44,000** → To **Arbitrum** · **USDC**
   - Recipient → **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` (paste it, check the first and last 4) → Bridge → sign in ForDefi (usually 1–5 min)

###### Step 2 — Deposit on Hyperliquid
**2.1 Deposit 44,000**
   - Open https://app.hyperliquid.xyz/portfolio
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - **Deposit** → USDC from **Arbitrum** → **44,000** → sign in ForDefi (arrives in ~1 min)

**2.2 Move it into the isolated margin of xyz:CRCL**
   - Open https://app.hyperliquid.xyz/trade/xyz:CRCL
   - Bottom panel **Positions** → row **xyz:CRCL** → click the pencil next to **Margin**
   - **Add** **44,000 USDC** to the isolated margin → confirm

###### Step 3 — Check
- https://app.hyperliquid.xyz/portfolio → margin ratio back under the alert level; the bot stops alerting within the hour.

###### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi Inflows (0x3613…2734) on Ethereum: up to **54,249** → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **525,895** → https://app.lighter.xyz/portfolio
- Borrow USDC on wstETH Levered Basis Spark (stays at the target): up to **117,579** → https://app.spark.finance/my-portfolio

###### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c12"></a>
### C12 · — (not covered) · 2026-08-19 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[WARNING] [Hyperliquid] [Liquidity Fund (BOT Wallet)] [xyz:MRVL] market price: 246.45, liquidation price: 273.39]. Please send 58,000 USDC into the isolated margin for xyz:MRVL — please allocate it to your Hyperliquid account immediately!
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### ⚠️ This Hyperliquid account (“Liquidity Fund (BOT Wallet)”) is not the Liquidity Fund account in this runbook. Do not improvise: call Royce / Ivan.

> [WARNING] [Hyperliquid] [Liquidity Fund (BOT Wallet)] [xyz:MRVL] market price: 246.45, liquidation price: 273.39]. Please send 58,000 USDC into the isolated margin for xyz:MRVL — please allocate it to your Hyperliquid account immediately!




---

<a id="c13"></a>
### C13 · Hyperliquid margin · 2026-08-19 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Hyperliquid] [Liquidity Fund (ForDefi Class AB: Liquidity Fund Backup Wallet)] [xyz:CRCL] market price: 73.43, liquidation price: 84.38]. Please send 2,000 USDC into the isolated margin for xyz:CRCL — please allocate it to your Hyperliquid account immediately!
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### 🟡 Act — Hyperliquid margin
_Hyperliquid · Liquidity Fund · ForDefi 1 (0xBa5d…a352)_

> [INFO] [Hyperliquid] [Liquidity Fund (ForDefi Class AB: Liquidity Fund Backup Wallet)] [xyz:CRCL] market price: 73.43, liquidation price: 84.38]. Please send 2,000 USDC into the isolated margin for xyz:CRCL — please allocate it to your Hyperliquid account immediately!

##### ➡️ Deposit **2,000 USDC** on Hyperliquid into the **isolated margin of xyz:CRCL**
_Mark 73.43 · liquidation 84.38._

**Money from:** 2,000 idle USDC in ForDefi 2

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 2,000 USDC to ForDefi 1 (0xBa5d…a352) on Arbitrum
**1.1 Take 2,000 idle USDC from ForDefi 2 (0x95e1…9568) on Ethereum**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

**1.2 Bridge 2,000 USDC from Ethereum to Arbitrum, into ForDefi 1 (0xBa5d…a352)**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension
   - From **Ethereum** · USDC · **2,000** → To **Arbitrum** · **USDC**
   - Recipient → **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` (paste it, check the first and last 4) → Bridge → sign in ForDefi (usually 1–5 min)

###### Step 2 — Deposit on Hyperliquid
**2.1 Deposit 2,000**
   - Open https://app.hyperliquid.xyz/portfolio
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - **Deposit** → USDC from **Arbitrum** → **2,000** → sign in ForDefi (arrives in ~1 min)

**2.2 Move it into the isolated margin of xyz:CRCL**
   - Open https://app.hyperliquid.xyz/trade/xyz:CRCL
   - Bottom panel **Positions** → row **xyz:CRCL** → click the pencil next to **Margin**
   - **Add** **2,000 USDC** to the isolated margin → confirm

###### Step 3 — Check
- https://app.hyperliquid.xyz/portfolio → margin ratio back under the alert level; the bot stops alerting within the hour.

###### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi Inflows (0x3613…2734) on Ethereum: up to **54,249** → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **525,895** → https://app.lighter.xyz/portfolio
- Borrow USDC on wstETH Levered Basis Spark (stays at the target): up to **117,579** → https://app.spark.finance/my-portfolio

###### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c14"></a>
### C14 · Hyperliquid margin · 2026-09-01 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Hyperliquid] [Liquidity Fund (ForDefi)] Margin ratio 30.04%. Send 302,000 USDC.
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### 🟡 Act — Hyperliquid margin
_Hyperliquid · Liquidity Fund · ForDefi 1 (0xBa5d…a352)_

> [INFO] [Hyperliquid] [Liquidity Fund (ForDefi)] Margin ratio 30.04%. Send 302,000 USDC.

##### ➡️ Deposit **302,000 USDC** on Hyperliquid
_Margin ratio 30.04%; the bot asks for 302,000 (rounded up)._

**Money from:** 200,000 idle USDC in ForDefi 2 + 54,249 idle USDC in ForDefi Inflows + 48,000 from Morpho Lend Re7 VVV Vault (ForDefi 1)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 302,000 USDC to ForDefi 1 (0xBa5d…a352) on Arbitrum
**1.1 Take 200,000 idle USDC from ForDefi 2 (0x95e1…9568) on Ethereum**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

**1.2 Bridge 200,000 USDC from Ethereum to Arbitrum, into ForDefi 1 (0xBa5d…a352)**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension
   - From **Ethereum** · USDC · **200,000** → To **Arbitrum** · **USDC**
   - Recipient → **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` (paste it, check the first and last 4) → Bridge → sign in ForDefi (usually 1–5 min)

**1.3 Take 54,249 idle USDC from ForDefi Inflows (0x3613…2734) on Ethereum**
   - Check the balance: https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

**1.4 Bridge 54,249 USDC from Ethereum to Arbitrum, into ForDefi 1 (0xBa5d…a352)**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi Inflows (0x3613…2734)** with the ForDefi extension
   - From **Ethereum** · USDC · **54,249** → To **Arbitrum** · **USDC**
   - Recipient → **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` (paste it, check the first and last 4) → Bridge → sign in ForDefi (usually 1–5 min)

**1.5 Withdraw 48,000 USDC from Morpho Lend Re7 VVV Vault**
   - Open https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension (Base)
   - **Withdraw** → **48,000 USDC** → sign in ForDefi

**1.6 Bridge 48,000 USDC from Base to Arbitrum**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - From **Base** · USDC · **48,000** → To **Arbitrum** · **USDC**
   - Recipient = the same wallet → Bridge → sign in ForDefi (usually 1–5 min)

###### Step 2 — Deposit on Hyperliquid
**2.1 Deposit 302,000**
   - Open https://app.hyperliquid.xyz/portfolio
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - **Deposit** → USDC from **Arbitrum** → **302,000** → sign in ForDefi (arrives in ~1 min)

###### Step 3 — Check
- https://app.hyperliquid.xyz/portfolio → margin ratio back under the alert level; the bot stops alerting within the hour.

###### Backups (only if a step above fails, in this order)
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **525,895** → https://app.lighter.xyz/portfolio
- Borrow USDC on wstETH Levered Basis Spark (stays at the target): up to **117,579** → https://app.spark.finance/my-portfolio

###### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568
- **ForDefi Inflows**: `0x36139F642BeF1df67d7b2818FAf10BE181012734` → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c15"></a>
### C15 · Hyperliquid margin · 2026-12-19 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Hyperliquid] [Liquidity Fund (ForDefi Backup Wallet)] Margin ratio 25.39%. Send 617,000 USDC.
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### 🟡 Act — Hyperliquid margin
_Hyperliquid · Liquidity Fund · ForDefi 1 (0xBa5d…a352)_

> [INFO] [Hyperliquid] [Liquidity Fund (ForDefi Backup Wallet)] Margin ratio 25.39%. Send 617,000 USDC.

##### ➡️ Deposit **617,000 USDC** on Hyperliquid
_Margin ratio 25.39%; the bot asks for 617,000 (rounded up)._

**Money from:** 200,000 idle USDC in ForDefi 2 + 54,249 idle USDC in ForDefi Inflows + 363,000 from Morpho Lend Re7 VVV Vault (ForDefi 1)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 617,000 USDC to ForDefi 1 (0xBa5d…a352) on Arbitrum
**1.1 Take 200,000 idle USDC from ForDefi 2 (0x95e1…9568) on Ethereum**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

**1.2 Bridge 200,000 USDC from Ethereum to Arbitrum, into ForDefi 1 (0xBa5d…a352)**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension
   - From **Ethereum** · USDC · **200,000** → To **Arbitrum** · **USDC**
   - Recipient → **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` (paste it, check the first and last 4) → Bridge → sign in ForDefi (usually 1–5 min)

**1.3 Take 54,249 idle USDC from ForDefi Inflows (0x3613…2734) on Ethereum**
   - Check the balance: https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

**1.4 Bridge 54,249 USDC from Ethereum to Arbitrum, into ForDefi 1 (0xBa5d…a352)**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi Inflows (0x3613…2734)** with the ForDefi extension
   - From **Ethereum** · USDC · **54,249** → To **Arbitrum** · **USDC**
   - Recipient → **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` (paste it, check the first and last 4) → Bridge → sign in ForDefi (usually 1–5 min)

**1.5 Withdraw 363,000 USDC from Morpho Lend Re7 VVV Vault**
   - Open https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension (Base)
   - **Withdraw** → **363,000 USDC** → sign in ForDefi

**1.6 Bridge 363,000 USDC from Base to Arbitrum**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - From **Base** · USDC · **363,000** → To **Arbitrum** · **USDC**
   - Recipient = the same wallet → Bridge → sign in ForDefi (usually 1–5 min)

###### Step 2 — Deposit on Hyperliquid
**2.1 Deposit 617,000**
   - Open https://app.hyperliquid.xyz/portfolio
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - **Deposit** → USDC from **Arbitrum** → **617,000** → sign in ForDefi (arrives in ~1 min)

###### Step 3 — Check
- https://app.hyperliquid.xyz/portfolio → margin ratio back under the alert level; the bot stops alerting within the hour.

###### Backups (only if a step above fails, in this order)
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **525,895** → https://app.lighter.xyz/portfolio
- Borrow USDC on wstETH Levered Basis Spark (stays at the target): up to **117,579** → https://app.spark.finance/my-portfolio

###### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568
- **ForDefi Inflows**: `0x36139F642BeF1df67d7b2818FAf10BE181012734` → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c16"></a>
### C16 · Hyperliquid margin · 2026-12-20 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Hyperliquid] [Liquidity Fund (ForDefi Backup Wallet)] Margin ratio 20.79%. Send 31,000 USDC.
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### 🟡 Act — Hyperliquid margin
_Hyperliquid · Liquidity Fund · ForDefi 1 (0xBa5d…a352)_

> [INFO] [Hyperliquid] [Liquidity Fund (ForDefi Backup Wallet)] Margin ratio 20.79%. Send 31,000 USDC.

##### ➡️ Deposit **31,000 USDC** on Hyperliquid
_Margin ratio 20.79%; the bot asks for 31,000 (rounded up)._

**Money from:** 31,000 idle USDC in ForDefi 2

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 31,000 USDC to ForDefi 1 (0xBa5d…a352) on Arbitrum
**1.1 Take 31,000 idle USDC from ForDefi 2 (0x95e1…9568) on Ethereum**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

**1.2 Bridge 31,000 USDC from Ethereum to Arbitrum, into ForDefi 1 (0xBa5d…a352)**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension
   - From **Ethereum** · USDC · **31,000** → To **Arbitrum** · **USDC**
   - Recipient → **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` (paste it, check the first and last 4) → Bridge → sign in ForDefi (usually 1–5 min)

###### Step 2 — Deposit on Hyperliquid
**2.1 Deposit 31,000**
   - Open https://app.hyperliquid.xyz/portfolio
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - **Deposit** → USDC from **Arbitrum** → **31,000** → sign in ForDefi (arrives in ~1 min)

###### Step 3 — Check
- https://app.hyperliquid.xyz/portfolio → margin ratio back under the alert level; the bot stops alerting within the hour.

###### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi Inflows (0x3613…2734) on Ethereum: up to **54,249** → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **525,895** → https://app.lighter.xyz/portfolio
- Borrow USDC on wstETH Levered Basis Spark (stays at the target): up to **117,579** → https://app.spark.finance/my-portfolio

###### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c17"></a>
### C17 · Lighter margin · 2026-08-30 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Lighter] [Liquidity Fund (ForDefi)] Margin ratio 44.05%. Send 14,000 USDC.
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### 🟡 Act — Lighter margin
_Lighter · Liquidity Fund · ForDefi 1 (0xBa5d…a352)_

> [INFO] [Lighter] [Liquidity Fund (ForDefi)] Margin ratio 44.05%. Send 14,000 USDC.

##### ➡️ Deposit **14,000 USDC** on Lighter
_Margin ratio 44.05%; the bot asks for 14,000 (rounded up)._

**Money from:** 14,000 idle USDC in ForDefi 2

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 14,000 USDC to ForDefi 1 (0xBa5d…a352) on Ethereum
**1.1 Take 14,000 idle USDC from ForDefi 2 (0x95e1…9568) on Ethereum**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

**1.2 Move 14,000 USDC from ForDefi 2 (0x95e1…9568) to ForDefi 1 (0xBa5d…a352)**
   - Open https://app.fordefi.com → wallet **ForDefi 2 (0x95e1…9568)**
   - **Send** 14,000 USDC on **Ethereum** to **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → sign

###### Step 2 — Deposit on Lighter
**2.1 Deposit 14,000**
   - Open https://app.lighter.xyz/portfolio
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - **Deposit** → destination token **USDC (Perps)** → method **Wallet**
   - Select USDC (Ethereum) → **14,000** → sign in ForDefi

###### Step 3 — Check
- https://app.lighter.xyz/portfolio → margin ratio back under the alert level; the bot stops alerting within the hour.

###### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi Inflows (0x3613…2734) on Ethereum: up to **54,249** → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **930,874** → https://app.hyperliquid.xyz/portfolio
- Borrow USDC on wstETH Levered Basis Spark (stays at the target): up to **117,579** → https://app.spark.finance/my-portfolio

###### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c18"></a>
### C18 · Lighter margin · 2026-12-19 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Lighter] [Liquidity Fund (ForDefi Backup Wallet)] [ETH] market price: 1,571.41, liquidation price: 1,762.51]. Send 215,000 USDC to your Lighter account immediately!
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### 🟡 Act — Lighter margin
_Lighter · Liquidity Fund · ForDefi 1 (0xBa5d…a352)_

> [INFO] [Lighter] [Liquidity Fund (ForDefi Backup Wallet)] [ETH] market price: 1,571.41, liquidation price: 1,762.51]. Send 215,000 USDC to your Lighter account immediately!

##### ➡️ Deposit **215,000 USDC** on Lighter
_Mark 1571.41 · liquidation 1762.51._

**Money from:** 200,000 idle USDC in ForDefi 2 + 15,000 idle USDC in ForDefi Inflows

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 215,000 USDC to ForDefi 1 (0xBa5d…a352) on Ethereum
**1.1 Take 200,000 idle USDC from ForDefi 2 (0x95e1…9568) on Ethereum**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

**1.2 Move 200,000 USDC from ForDefi 2 (0x95e1…9568) to ForDefi 1 (0xBa5d…a352)**
   - Open https://app.fordefi.com → wallet **ForDefi 2 (0x95e1…9568)**
   - **Send** 200,000 USDC on **Ethereum** to **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → sign

**1.3 Take 15,000 idle USDC from ForDefi Inflows (0x3613…2734) on Ethereum**
   - Check the balance: https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

**1.4 Move 15,000 USDC from ForDefi Inflows (0x3613…2734) to ForDefi 1 (0xBa5d…a352)**
   - Open https://app.fordefi.com → wallet **ForDefi Inflows (0x3613…2734)**
   - **Send** 15,000 USDC on **Ethereum** to **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → sign

###### Step 2 — Deposit on Lighter
**2.1 Deposit 215,000**
   - Open https://app.lighter.xyz/portfolio
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - **Deposit** → destination token **USDC (Perps)** → method **Wallet**
   - Select USDC (Ethereum) → **215,000** → sign in ForDefi

###### Step 3 — Check
- https://app.lighter.xyz/portfolio → margin ratio back under the alert level; the bot stops alerting within the hour.

###### Backups (only if a step above fails, in this order)
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **930,874** → https://app.hyperliquid.xyz/portfolio
- Borrow USDC on wstETH Levered Basis Spark (stays at the target): up to **117,579** → https://app.spark.finance/my-portfolio

###### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568
- **ForDefi Inflows**: `0x36139F642BeF1df67d7b2818FAf10BE181012734` → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c19"></a>
### C19 · Lighter margin · 2026-12-19 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[WARNING] [Lighter] [Liquidity Fund (ForDefi Backup Wallet)] Margin ratio 16.64%. Send 371,000 USDC.
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### 🟠 Act now — Lighter margin
_Lighter · Liquidity Fund · ForDefi 1 (0xBa5d…a352)_

> [WARNING] [Lighter] [Liquidity Fund (ForDefi Backup Wallet)] Margin ratio 16.64%. Send 371,000 USDC.

##### ➡️ Deposit **371,000 USDC** on Lighter
_Margin ratio 16.64%; the bot asks for 371,000 (rounded up)._

**Money from:** 200,000 idle USDC in ForDefi 2 + 54,249 idle USDC in ForDefi Inflows + 117,000 from Morpho Lend Re7 VVV Vault (ForDefi 1)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 371,000 USDC to ForDefi 1 (0xBa5d…a352) on Ethereum
**1.1 Take 200,000 idle USDC from ForDefi 2 (0x95e1…9568) on Ethereum**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

**1.2 Move 200,000 USDC from ForDefi 2 (0x95e1…9568) to ForDefi 1 (0xBa5d…a352)**
   - Open https://app.fordefi.com → wallet **ForDefi 2 (0x95e1…9568)**
   - **Send** 200,000 USDC on **Ethereum** to **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → sign

**1.3 Take 54,249 idle USDC from ForDefi Inflows (0x3613…2734) on Ethereum**
   - Check the balance: https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

**1.4 Move 54,249 USDC from ForDefi Inflows (0x3613…2734) to ForDefi 1 (0xBa5d…a352)**
   - Open https://app.fordefi.com → wallet **ForDefi Inflows (0x3613…2734)**
   - **Send** 54,249 USDC on **Ethereum** to **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → sign

**1.5 Withdraw 117,000 USDC from Morpho Lend Re7 VVV Vault**
   - Open https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension (Base)
   - **Withdraw** → **117,000 USDC** → sign in ForDefi

**1.6 Bridge 117,000 USDC from Base to Ethereum**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - From **Base** · USDC · **117,000** → To **Ethereum** · **USDC**
   - Recipient = the same wallet → Bridge → sign in ForDefi (usually 1–5 min)

###### Step 2 — Deposit on Lighter
**2.1 Deposit 371,000**
   - Open https://app.lighter.xyz/portfolio
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - **Deposit** → destination token **USDC (Perps)** → method **Wallet**
   - Select USDC (Ethereum) → **371,000** → sign in ForDefi

###### Step 3 — Check
- https://app.lighter.xyz/portfolio → margin ratio back under the alert level; the bot stops alerting within the hour.

###### Backups (only if a step above fails, in this order)
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **930,874** → https://app.hyperliquid.xyz/portfolio
- Borrow USDC on wstETH Levered Basis Spark (stays at the target): up to **117,579** → https://app.spark.finance/my-portfolio

###### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568
- **ForDefi Inflows**: `0x36139F642BeF1df67d7b2818FAf10BE181012734` → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c20"></a>
### C20 · wstETH Levered Basis Morpho Midnight · 2026-12-05 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[CRITICAL] [Morpho Midnight] [Liquidity Fund] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]
Health factor 1.103 (alert &lt; 1.1111)
Distance to liquidation: 9.4% collateral price drop
Liquidation price: wstETH $1,437 (now $1,585, -9.4%)
Supply ~$626,552 collateral to restore HF &gt;= 1.25
Collateral $4,712,716 | Debt $3,673,417 | LTV 77.95% (liq threshold 86.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### 🔴 ACT NOW — wstETH Levered Basis Morpho Midnight
_Morpho Midnight (Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [CRITICAL] [Morpho Midnight] [Liquidity Fund] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

**Now:** HF 1.103 · 9.4% from liquidation · collateral $4,712,716 · debt $3,673,417 · wstETH $1,585  
**Target:** HF 1.25 (20% from liquidation) = LTV 68.8% (liquidation threshold 86%)

##### ➡️ Add **396 wstETH** (≈ $627,660) of collateral to Midnight
**Do not buy ETH**: move wstETH out of Aave or Spark.

**Take it from wstETH Levered Basis Spark**: repay 514,000 USDC there first; it stays at HF ≈ 1.25 after the withdrawal.
_(Backup: wstETH Levered Basis AAVE — 991,000 USDC repay, HF ≈ 1.25 after.)_

**Money from:** 200,000 idle USDC in ForDefi 2 (no move needed) + 54,249 idle USDC in ForDefi Inflows + 260,000 from Aerie x Plume USDC Core (ForDefi 2)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 514,000 USDC to ForDefi 2 (0x95e1…9568) on Ethereum
**1.1 Use the 200,000 USDC already in ForDefi 2 (0x95e1…9568) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

**1.2 Take 54,249 idle USDC from ForDefi Inflows (0x3613…2734) on Ethereum**
   - Check the balance: https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

**1.3 Move 54,249 USDC from ForDefi Inflows (0x3613…2734) to ForDefi 2 (0x95e1…9568)**
   - Open https://app.fordefi.com → wallet **ForDefi Inflows (0x3613…2734)**
   - **Send** 54,249 USDC on **Ethereum** to **ForDefi 2** `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → sign

**1.4 Withdraw 260,000 USDC from Aerie x Plume USDC Core**
   - Open https://app.plume.org/lend/aerie
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - **Withdraw** → **260,000 USDC** → sign in ForDefi

###### Step 2 — Repay 514,000 on SparkLend (Ethereum) (so it stays at HF 1.25 after the withdrawal)
**2.1 Repay 514,000**
   - Open https://app.spark.finance/my-portfolio (scroll down to your borrow)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Borrow USDS → **Repay** → choose **USDC** as the token you pay with (the app swaps it to USDS)
   - Amount **514,000** → Repay → sign in ForDefi

###### Step 3 — Withdraw 396 wstETH from SparkLend (Ethereum)
**3.1 Withdraw 396 wstETH**
   - Open https://app.spark.finance/my-portfolio
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Your supplies → wstETH → **Withdraw**
   - Amount **396 wstETH** → Withdraw → sign in ForDefi

###### Step 4 — Add it to Midnight
**4.1 Supply 396 wstETH**
   - Open https://markets.morpho.org/portfolio
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Open the **wstETH/USDC** position (maturity 2026-12-25 15:00 UTC)
   - **Supply** collateral → **396 wstETH** → sign in ForDefi

###### Step 5 — Check
- https://markets.morpho.org/portfolio → Midnight health factor **≥ 1.25**
- https://app.spark.finance/my-portfolio → wstETH Levered Basis Spark health factor **≥ 1.25**

###### Backups (only if a step above fails, in this order)
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **525,895** → https://app.lighter.xyz/portfolio
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **930,874** → https://app.hyperliquid.xyz/portfolio

###### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568
- **ForDefi Inflows**: `0x36139F642BeF1df67d7b2818FAf10BE181012734` → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c21"></a>
### C21 · wstETH Levered Basis Morpho Midnight · 2026-12-09 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Morpho Midnight] [Liquidity Fund] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]
Health factor 1.543 is above the pull-collateral level (1.5385)
Excess collateral: withdraw ~$1,249,611 to return to target HF 1.25
Collateral $6,588,880 | Debt $3,673,417 | LTV 55.75% (liq threshold 86.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### ✅ No action — wstETH Levered Basis Morpho Midnight
_Morpho Midnight (Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [INFO] [Morpho Midnight] [Liquidity Fund] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

✅ **No action. Not an emergency.** HF 1.543 is *above* the target 1.25: the position has more collateral than it needs.

The bot says ~$1,249,611 of collateral could be taken out and it would still be at HF 1.25. That is optional rebalancing, not a top-up: only do it if Royce / Ivan ask.
Position: https://markets.morpho.org/portfolio
_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c22"></a>
### C22 · wstETH Levered Basis Morpho Midnight · 2026-12-15 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Morpho Midnight] [Liquidity Fund] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]
Health factor 1.208 (alert &lt; 1.25)
Distance to liquidation: 17.2% collateral price drop
Liquidation price: wstETH $1,413 (now $1,707, -17.2%)
Supply ~$179,956 collateral to restore HF &gt;= 1.25
Collateral $5,159,312 | Debt $3,673,417 | LTV 71.20% (liq threshold 86.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### 🟡 Act — wstETH Levered Basis Morpho Midnight
_Morpho Midnight (Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [INFO] [Morpho Midnight] [Liquidity Fund] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

**Now:** HF 1.208 · 17.2% from liquidation · collateral $5,159,312 · debt $3,673,417 · wstETH $1,707  
**Target:** HF 1.25 (20% from liquidation) = LTV 68.8% (liquidation threshold 86%)

##### ➡️ Add **106 wstETH** (≈ $180,942) of collateral to Midnight
**Do not buy ETH**: move wstETH out of Aave or Spark.

**Take it from wstETH Levered Basis Spark**: repay 118,000 USDC there first; it stays at HF ≈ 1.25 after the withdrawal.
_(Backup: wstETH Levered Basis AAVE — 469,000 USDC repay, HF ≈ 1.25 after.)_

**Money from:** 118,000 idle USDC in ForDefi 2 (no move needed)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 118,000 USDC to ForDefi 2 (0x95e1…9568) on Ethereum
**1.1 Use the 118,000 USDC already in ForDefi 2 (0x95e1…9568) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

###### Step 2 — Repay 118,000 on SparkLend (Ethereum) (so it stays at HF 1.25 after the withdrawal)
**2.1 Repay 118,000**
   - Open https://app.spark.finance/my-portfolio (scroll down to your borrow)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Borrow USDS → **Repay** → choose **USDC** as the token you pay with (the app swaps it to USDS)
   - Amount **118,000** → Repay → sign in ForDefi

###### Step 3 — Withdraw 106 wstETH from SparkLend (Ethereum)
**3.1 Withdraw 106 wstETH**
   - Open https://app.spark.finance/my-portfolio
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Your supplies → wstETH → **Withdraw**
   - Amount **106 wstETH** → Withdraw → sign in ForDefi

###### Step 4 — Add it to Midnight
**4.1 Supply 106 wstETH**
   - Open https://markets.morpho.org/portfolio
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Open the **wstETH/USDC** position (maturity 2026-12-25 15:00 UTC)
   - **Supply** collateral → **106 wstETH** → sign in ForDefi

###### Step 5 — Check
- https://markets.morpho.org/portfolio → Midnight health factor **≥ 1.25**
- https://app.spark.finance/my-portfolio → wstETH Levered Basis Spark health factor **≥ 1.25**

###### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi Inflows (0x3613…2734) on Ethereum: up to **54,249** → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **525,895** → https://app.lighter.xyz/portfolio
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **930,874** → https://app.hyperliquid.xyz/portfolio

###### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c23"></a>
### C23 · wstETH Levered Basis Morpho Midnight · 2026-12-19 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Morpho Midnight] [Liquidity Fund] [Ethereum Mainnet] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]
Health factor 1.544 is above the pull-collateral level (1.5385)
Excess collateral: withdraw ~$1,255,481 to return to target HF 1.25
Collateral $6,594,749 | Debt $3,673,417 | LTV 55.70% (liq threshold 86.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### ✅ No action — wstETH Levered Basis Morpho Midnight
_Morpho Midnight (Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [INFO] [Morpho Midnight] [Liquidity Fund] [Ethereum Mainnet] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

✅ **No action. Not an emergency.** HF 1.544 is *above* the target 1.25: the position has more collateral than it needs.

The bot says ~$1,255,481 of collateral could be taken out and it would still be at HF 1.25. That is optional rebalancing, not a top-up: only do it if Royce / Ivan ask.
Position: https://markets.morpho.org/portfolio
_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c24"></a>
### C24 · — (not covered) · — · alert format

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Aave v3 Ethereum] [BTC Fund] [Ethereum Mainnet] [0x24b89D942F4b0c8f1380247187C63A9D0fC16E60]
Health factor 1.421 is above the pull-collateral level (1.3448)
Excess collateral: withdraw ~$61,631 to return to target HF 1.2381
Collateral $479,881 | Debt $287,143 | LTV 81.00% (liq threshold 85.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### ⚠️ This alert is for another fund (not the Liquidity Fund). This runbook does not cover it.

> [INFO] [Aave v3 Ethereum] [BTC Fund] [Ethereum Mainnet] [0x24b89D942F4b0c8f1380247187C63A9D0fC16E60]




---

<a id="c25"></a>
### C25 · — (not covered) · — · alert format

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [CURVE] [Ethereum Mainnet] *[yCRV/CRV]* Current price: *0.5659*, price change: :red_circle: *-1.511%* since: 4 minute(s), 54 second(s)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### ⚠️ This is not a top-up alert (no health factor and no amount to send). Nothing to do with it here: paste the margin_bot alert from #bf_bot_alerts.

> [INFO] [CURVE] [Ethereum Mainnet] *[yCRV/CRV]* Current price: *0.5659*, price change: :red_circle: *-1.511%* since: 4 minute(s), 54 second(s)




---

<a id="c26"></a>
### C26 · — (not covered) · — · alert format

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [SparkLend Mainnet] [ETH Fund] [0x4f7f57aa120E51477D7b36F95288b88aF5B21021]
Health factor 1.398 (alert &lt; 1.4)
Distance to liquidation: 28.5% collateral price drop
Liquidation price: wstETH $1,224 (now $1,711, -28.5%)
Supply ~$203,869 collateral to restore HF &gt;= 1.5273
Collateral $2,201,714 | Debt $1,323,047 | LTV 83.00% (liq threshold 84.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### ⚠️ This alert is for another fund (not the Liquidity Fund). This runbook does not cover it.

> [INFO] [SparkLend Mainnet] [ETH Fund] [0x4f7f57aa120E51477D7b36F95288b88aF5B21021]




---

<a id="c27"></a>
### C27 · — (not covered) · — · alert format

**Alert as posted in #bf_bot_alerts:**

```
Top up a bit before logging off?
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### ⚠️ This is not a top-up alert (no health factor and no amount to send). Nothing to do with it here: paste the margin_bot alert from #bf_bot_alerts.

> Top up a bit before logging off?




---

<a id="c28"></a>
### C28 · — (not covered) · — · alert format

**Alert as posted in #bf_bot_alerts:**

```
[WARNING] [Aave v3 Mainnet] [Ethereum Mainnet] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352] ForDefi Class AB: Liquidity Fund
Health factor 1.029 (alert &lt; 1.05)
Distance to liquidation: 2.8% collateral price drop
Collateral $13,649,452 | Debt $12,604,242 | LTV 92.34% (liq threshold 95.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.04 s):

#### ⚠️ This position is not in the runbook (protocol/wallet not recognised). Do not improvise: call Royce / Ivan.

> [WARNING] [Aave v3 Mainnet] [Ethereum Mainnet] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352] ForDefi Class AB: Liquidity Fund




---

<a id="c29"></a>
### C29 · wstETH Levered Basis Spark · 2026-09-10 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[WARNING] [SparkLend Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]
Health factor 1.178 (alert &lt; 1.2)
Distance to liquidation: 15.1% collateral price drop
Supply ~$201,927 collateral to restore HF &gt;= 1.25
Collateral $3,295,148 | Debt $2,350,034 | LTV 83.00% (liq threshold 84.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### 🟠 Act now — wstETH Levered Basis Spark
_SparkLend (Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [WARNING] [SparkLend Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

**Now:** HF 1.178 · 15.1% from liquidation · collateral $3,295,148 · debt $2,350,034  
**Target:** HF 1.25 (20% from liquidation) = LTV 67.2% (liquidation threshold 84%)

##### ➡️ Repay **136,000** of the USDS debt (pay with USDC) on SparkLend (Ethereum)
_The bot says “supply $201,927 collateral”. Ignore that number: repaying 136,000 gets you to the same place._

**Money from:** 136,000 idle USDC in ForDefi 2 (no move needed)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 136,000 to ForDefi 2 (0x95e1…9568) on Ethereum
**1.1 Use the 136,000 USDC already in ForDefi 2 (0x95e1…9568) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

###### Step 2 — Repay on SparkLend (Ethereum)
**2.1 Repay 136,000**
   - Open https://app.spark.finance/my-portfolio (scroll down to your borrow)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Borrow USDS → **Repay** → choose **USDC** as the token you pay with (the app swaps it to USDS)
   - Amount **136,000** → Repay → sign in ForDefi

###### Step 3 — Check
- https://app.spark.finance/my-portfolio → health factor **≥ 1.25**. If the bot alerts again, paste the new alert here.

###### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi Inflows (0x3613…2734) on Ethereum: up to **54,249** → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **525,895** → https://app.lighter.xyz/portfolio
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **930,874** → https://app.hyperliquid.xyz/portfolio

###### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c30"></a>
### C30 · wstETH Levered Basis Spark · 2026-09-10 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[WARNING] [SparkLend Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]
Health factor 1.190 (alert &lt; 1.2)
Distance to liquidation: 16.0% collateral price drop
Supply ~$5 collateral to restore HF &gt;= 1.25
Collateral $99 | Debt $70 | LTV 83.00% (liq threshold 84.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### ✅ No action — wstETH Levered Basis Spark
_SparkLend (Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [WARNING] [SparkLend Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

**Now:** HF 1.190 · 16.0% from liquidation · collateral $99 · debt $70  
**Target:** HF 1.25 (20% from liquidation) = LTV 67.2% (liquidation threshold 84%)

✅ **No action.** Only $3 away from HF 1.25 — not worth moving money. If the next alert is worse, paste it here.
_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c31"></a>
### C31 · wstETH Levered Basis Spark · 2026-09-23 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [SparkLend Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]
Health factor 1.234 (alert &lt; 1.251)
Distance to liquidation: 19.0% collateral price drop
Supply ~$136,492 collateral to restore HF &gt;= 1.25
Collateral $10,486,762 | Debt $7,138,827 | LTV 83.00% (liq threshold 84.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### 🟡 Act — wstETH Levered Basis Spark
_SparkLend (Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [INFO] [SparkLend Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

**Now:** HF 1.234 · 19.0% from liquidation · collateral $10,486,762 · debt $7,138,827  
**Target:** HF 1.25 (20% from liquidation) = LTV 67.2% (liquidation threshold 84%)

##### ➡️ Repay **92,000** of the USDS debt (pay with USDC) on SparkLend (Ethereum)
_The bot says “supply $136,492 collateral”. Ignore that number: repaying 92,000 gets you to the same place._

**Money from:** 92,000 idle USDC in ForDefi 2 (no move needed)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 92,000 to ForDefi 2 (0x95e1…9568) on Ethereum
**1.1 Use the 92,000 USDC already in ForDefi 2 (0x95e1…9568) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

###### Step 2 — Repay on SparkLend (Ethereum)
**2.1 Repay 92,000**
   - Open https://app.spark.finance/my-portfolio (scroll down to your borrow)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Borrow USDS → **Repay** → choose **USDC** as the token you pay with (the app swaps it to USDS)
   - Amount **92,000** → Repay → sign in ForDefi

###### Step 3 — Check
- https://app.spark.finance/my-portfolio → health factor **≥ 1.25**. If the bot alerts again, paste the new alert here.

###### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi Inflows (0x3613…2734) on Ethereum: up to **54,249** → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **525,895** → https://app.lighter.xyz/portfolio
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **930,874** → https://app.hyperliquid.xyz/portfolio

###### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c32"></a>
### C32 · WBTC Levered Basis Morpho WLD · 2026-12-03 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[CRITICAL] [Morpho World Chain] [Liquidity Fund] [WBTC/USDC World Chain] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352]
Health factor 1.109 (alert &lt; 1.1111)
Distance to liquidation: 9.8% collateral price drop
Liquidation price: WBTC $50,198 (now $55,679, -9.8%)
Supply ~$95,104 collateral to restore HF &gt;= 1.25
Collateral $1,504,642 | Debt $1,100,625 | LTV 73.15% (liq threshold 86.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### 🔴 ACT NOW — WBTC Levered Basis Morpho WLD
_Morpho (World Chain) · World Chain · ForDefi 1 (0xBa5d…a352)_

> [CRITICAL] [Morpho World Chain] [Liquidity Fund] [WBTC/USDC World Chain] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352]

**Now:** HF 1.109 · 9.8% from liquidation · collateral $1,504,642 · debt $1,100,625  
**Target:** HF 1.25 (20% from liquidation) = LTV 68.8% (liquidation threshold 86%)

##### ➡️ Repay **66,000 USDC.e** on Morpho (World Chain)
_The bot says “supply $95,104 collateral”. Ignore that number: repaying 66,000 gets you to the same place._

**Money from:** 66,000 idle USDC in ForDefi 2

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 66,000 to ForDefi 1 (0xBa5d…a352) on World Chain
**1.1 Take 66,000 idle USDC from ForDefi 2 (0x95e1…9568) on Ethereum**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

**1.2 Bridge 66,000 USDC from Ethereum to World Chain, into ForDefi 1 (0xBa5d…a352)**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension
   - From **Ethereum** · USDC · **66,000** → To **World Chain** · **USDC.e**
   - Recipient → **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` (paste it, check the first and last 4) → Bridge → sign in ForDefi (usually 1–5 min)
   - The debt is **USDC.e** on World Chain (0x79A02482A880bCE3F13e09Da970dC34db4CD24d1). When you bridge, choose USDC.e on World Chain as the token you receive.

###### Step 2 — Repay on Morpho (World Chain)
**2.1 Repay 66,000**
   - Open https://app.morpho.org/world-chain/variable/0x787c5ff694f04e20cc6b3932cd662425161109bb0d63b189c48d99e714a3bd69/usdc-wbtc#market
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension (World Chain)
   - **Repay** → amount **66,000 USDC.e** → sign in ForDefi

###### Step 3 — Check
- https://app.morpho.org/world-chain/variable/0x787c5ff694f04e20cc6b3932cd662425161109bb0d63b189c48d99e714a3bd69/usdc-wbtc#market → health factor **≥ 1.25**. If the bot alerts again, paste the new alert here.

###### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi Inflows (0x3613…2734) on Ethereum: up to **54,249** → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **930,874** → https://app.hyperliquid.xyz/portfolio
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **525,895** → https://app.lighter.xyz/portfolio

###### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c33"></a>
### C33 · WBTC Levered Basis Morpho WLD · 2026-12-04 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Morpho World Chain] [Liquidity Fund] [WBTC/USDC World Chain] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352]
Health factor 1.236 (alert &lt; 1.25)
Distance to liquidation: 19.1% collateral price drop
Liquidation price: WBTC $41,530 (now $51,329, -19.1%)
Supply ~$0 collateral to restore HF &gt;= 1.25
Collateral $1,387,098 | Debt $950,740 | LTV 68.54% (liq threshold 86.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### ✅ No action — WBTC Levered Basis Morpho WLD
_Morpho (World Chain) · World Chain · ForDefi 1 (0xBa5d…a352)_

> [INFO] [Morpho World Chain] [Liquidity Fund] [WBTC/USDC World Chain] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352]

**Now:** HF 1.236 · 19.1% from liquidation · collateral $1,387,098 · debt $950,740  
**Target:** HF 1.25 (20% from liquidation) = LTV 68.8% (liquidation threshold 86%)

✅ **No action.** HF is already at or above 1.25. Keep watching the channel.
_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c34"></a>
### C34 · WBTC Levered Basis Morpho WLD · 2026-12-04 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[WARNING] [Morpho World Chain] [Liquidity Fund] [WBTC/USDC World Chain] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352]
Health factor 1.174 (alert &lt; 1.1765)
Distance to liquidation: 14.8% collateral price drop
Liquidation price: WBTC $41,164 (now $48,318, -14.8%)
Supply ~$76,276 collateral to restore HF &gt;= 1.25
Collateral $1,305,721 | Debt $950,814 | LTV 72.82% (liq threshold 86.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### 🟠 Act now — WBTC Levered Basis Morpho WLD
_Morpho (World Chain) · World Chain · ForDefi 1 (0xBa5d…a352)_

> [WARNING] [Morpho World Chain] [Liquidity Fund] [WBTC/USDC World Chain] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352]

**Now:** HF 1.174 · 14.8% from liquidation · collateral $1,305,721 · debt $950,814  
**Target:** HF 1.25 (20% from liquidation) = LTV 68.8% (liquidation threshold 86%)

##### ➡️ Repay **53,000 USDC.e** on Morpho (World Chain)
_The bot says “supply $76,276 collateral”. Ignore that number: repaying 53,000 gets you to the same place._

**Money from:** 53,000 idle USDC in ForDefi 2

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z. If a step fails because the money is not there, use the next line in **Backups**._

###### Step 1 — Get 53,000 to ForDefi 1 (0xBa5d…a352) on World Chain
**1.1 Take 53,000 idle USDC from ForDefi 2 (0x95e1…9568) on Ethereum**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

**1.2 Bridge 53,000 USDC from Ethereum to World Chain, into ForDefi 1 (0xBa5d…a352)**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension
   - From **Ethereum** · USDC · **53,000** → To **World Chain** · **USDC.e**
   - Recipient → **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` (paste it, check the first and last 4) → Bridge → sign in ForDefi (usually 1–5 min)
   - The debt is **USDC.e** on World Chain (0x79A02482A880bCE3F13e09Da970dC34db4CD24d1). When you bridge, choose USDC.e on World Chain as the token you receive.

###### Step 2 — Repay on Morpho (World Chain)
**2.1 Repay 53,000**
   - Open https://app.morpho.org/world-chain/variable/0x787c5ff694f04e20cc6b3932cd662425161109bb0d63b189c48d99e714a3bd69/usdc-wbtc#market
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension (World Chain)
   - **Repay** → amount **53,000 USDC.e** → sign in ForDefi

###### Step 3 — Check
- https://app.morpho.org/world-chain/variable/0x787c5ff694f04e20cc6b3932cd662425161109bb0d63b189c48d99e714a3bd69/usdc-wbtc#market → health factor **≥ 1.25**. If the bot alerts again, paste the new alert here.

###### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi Inflows (0x3613…2734) on Ethereum: up to **54,249** → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **930,874** → https://app.hyperliquid.xyz/portfolio
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **525,895** → https://app.lighter.xyz/portfolio

###### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_




---

<a id="c35"></a>
### C35 · WBTC Levered Basis Morpho WLD · 2026-12-20 · alert format

**Alert as posted in #bf_bot_alerts:**

```
[INFO] [Morpho World Chain] [Liquidity Fund] [World Chain] [WBTC/USDC World Chain] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352]
Health factor 1.555 is above the pull-collateral level (1.5385)
Excess collateral: withdraw ~$250,142 to return to target HF 1.25
Collateral $1,269,179 | Debt $701,098 | LTV 55.24% (liq threshold 86.00%)
```

**What the agent replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T18:01:03Z; computed in 0.03 s):

#### ✅ No action — WBTC Levered Basis Morpho WLD
_Morpho (World Chain) · World Chain · ForDefi 1 (0xBa5d…a352)_

> [INFO] [Morpho World Chain] [Liquidity Fund] [World Chain] [WBTC/USDC World Chain] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352]

✅ **No action. Not an emergency.** HF 1.555 is *above* the target 1.25: the position has more collateral than it needs.

The bot says ~$250,142 of collateral could be taken out and it would still be at HF 1.25. That is optional rebalancing, not a top-up: only do it if Royce / Ivan ask.
Position: https://app.morpho.org/world-chain/variable/0x787c5ff694f04e20cc6b3932cd662425161109bb0d63b189c48d99e714a3bd69/usdc-wbtc#market
_liquidity-emergency v3.2 (updated 2026-12-21 21:44 UTC: Midnight: if neither AAVE nor Spark can give wstETH, say repay first the one with the highest HF; no-debt source shown as no debt; 2 new backtests)_



