# Latest alert of every position → what the skill answers

For each Liquidity Fund position: the last real alert margin_bot posted in #bf_bot_alerts, and the reply
liquidity-emergency v3 gives for it. Where the last alert needs no action, the last alert that did need
action is shown too. Each plan uses the balances of that day (PMS snapshot 00:00 UTC); the Aave one uses
live balances. Rebuild: `bash backtest/latest/build.sh`.

| Position | Alert (UTC) | Level | Which alert | What v3 says | Money from | Balances used |
|---|---|---|---|---|---|---|
| Aave v3 (wstETH) | 2026-12-21 19:01 | INFO | latest alert; live balances read 19:12 UTC | Repay 87,000 USDC on Aave v3 (Ethereum Core market) | 87,000 idle USDC in ForDefi 2 (no move needed) | wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T19:11:57Z |
| SparkLend (wstETH) | 2026-12-05 13:13 | WARNING | latest alert (none since) | Repay 79,000 of the USDS debt (pay with USDC) on SparkLend (Ethereum) | 79,000 idle USDC in ForDefi 1 | wallets/vaults PMS snapshot 2026-12-05 00:00 UTC; exchanges: no data |
| Morpho Midnight (wstETH) | 2026-12-19 08:19 | INFO | latest alert | No action. Not an emergency. | — | wallets/vaults PMS snapshot 2026-12-20 00:00 UTC; exchanges: no data |
| Morpho Midnight (wstETH) | 2026-12-15 08:38 | INFO | last alert that needed action | Add 106 wstETH (≈ $180,942) of collateral to Midnight | Take it from wstETH Levered Basis Spark: no repay needed; it stays at HF ≈ 1.40 after the withdrawal. | wallets/vaults PMS snapshot 2026-12-15 00:00 UTC; exchanges: no data |
| Morpho World Chain (WBTC) | 2026-12-20 01:31 | INFO | latest alert | No action. Not an emergency. | — | wallets/vaults PMS snapshot 2026-12-20 00:00 UTC; exchanges: no data |
| Morpho World Chain (WBTC) | 2026-12-04 20:44 | WARNING | last alert that needed action | Repay 53,000 USDC.e on Morpho (World Chain) | 53,000 idle USDC in ForDefi 1 | wallets/vaults PMS snapshot 2026-12-04 00:00 UTC; exchanges: no data |
| Hyperliquid | 2026-12-20 13:26 | INFO | latest alert | Deposit 31,000 USDC on Hyperliquid | 31,000 idle USDC in ForDefi Inflows | wallets/vaults PMS snapshot 2026-12-20 00:00 UTC; exchanges: no data |
| Lighter | 2026-12-20 13:26 | INFO | latest alert | Deposit 9,000 USDC on Lighter | 9,000 idle USDC in ForDefi Inflows | wallets/vaults PMS snapshot 2026-12-20 00:00 UTC; exchanges: no data |
| Binance | 2026-12-14 23:22 | WARNING | latest alert | Deposit 51,000 USDT on Binance | 51,000 idle USDT in ForDefi 1 (no move needed) | wallets/vaults PMS snapshot 2026-12-14 00:00 UTC; exchanges: no data |

---

## Aave v3 (wstETH) — alert 2026-12-21 19:01 UTC (latest alert; live balances read 19:12 UTC)

**Alert exactly as posted in #bf_bot_alerts:**

```
[INFO] [Aave v3 Mainnet] [Ethereum Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568] ForDefi Class AB: Liquidity Fund Backup
Health factor 1.219 (alert &lt; 1.261)
Distance to liquidation: 18.0% collateral price drop
Liquidation price: wstETH $1,515 (now $1,848, -18.0%)
Supply ~$132,434 collateral to restore HF &gt;= 1.25
Collateral $5,266,366 | Debt $3,541,612 | LTV 79.00% (liq threshold 82.00%)
```

**What liquidity-emergency v3 replies** (balances: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T19:11:57Z):

# 🟡 Act — wstETH Levered Basis AAVE
_Aave v3 (Ethereum Core market) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [INFO] [Aave v3 Mainnet] [Ethereum Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568] ForDefi Class AB: Liquidity Fund Backup

**Now:** HF 1.219 · 18.0% from liquidation · collateral $5,266,366 · debt $3,541,612  
**Target:** HF 1.25 (20% from liquidation) = LTV 65.6% (liquidation threshold 82%)

#### ➡️ Repay **87,000 USDC** on Aave v3 (Ethereum Core market)
_The bot says “supply $132,434 collateral”. Ignore that number: repaying 87,000 gets you to the same place._

**Money from:** 87,000 idle USDC in ForDefi 2 (no move needed)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T19:11:57Z. If a step fails because the money is not there, use the next line in **Backups**._

##### Step 1 — Get 87,000 to ForDefi 2 (0x95e1…9568) on Ethereum
**1.1 Use the 87,000 USDC already in ForDefi 2 (0x95e1…9568) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

##### Step 2 — Repay on Aave v3 (Ethereum Core market)
**2.1 Repay 87,000**
   - Open https://app.aave.com/?marketName=proto_mainnet_v3
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Under **Your borrows** → USDC → **Repay**
   - Amount **87,000 USDC** → Repay → sign in ForDefi

##### Step 3 — Check
- https://app.aave.com/?marketName=proto_mainnet_v3 → health factor **≥ 1.25**. If the bot alerts again, paste the new alert here.

##### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi Inflows (0x3613…2734) on Ethereum: up to **54,249** → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734
- Withdraw from Aerie x Plume USDC Core (Morpho vault) (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw from Re7 Venice ecosystem USDC (Morpho vault) (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Re7 Venice ecosystem USDC (Morpho vault) (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **503,733** → https://app.lighter.xyz/portfolio
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **939,741** → https://app.hyperliquid.xyz/portfolio

##### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 19:27 UTC: positions and money sources can be added by message)_


---

## SparkLend (wstETH) — alert 2026-12-05 13:13 UTC (latest alert (none since))

**Alert exactly as posted in #bf_bot_alerts:**

```
[WARNING] [SparkLend Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568] ForDefi Class AB: Liquidity Fund Backup
Health factor 1.188 (alert &lt; 1.2)
Distance to liquidation: 15.8% collateral price drop
Liquidation price: wstETH $1,326 (now $1,576, -15.8%)
Supply ~$116,328 collateral to restore HF &gt;= 1.25
Collateral $2,238,314 | Debt $1,582,319 | LTV 83.00% (liq threshold 84.00%)
```

**What liquidity-emergency v3 replies** (balances: wallets/vaults PMS snapshot 2026-12-05 00:00 UTC; exchanges: no data):

# 🟠 Act now — wstETH Levered Basis Spark
_SparkLend (Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [WARNING] [SparkLend Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568] ForDefi Class AB: Liquidity Fund Backup

**Now:** HF 1.188 · 15.8% from liquidation · collateral $2,238,314 · debt $1,582,319  
**Target:** HF 1.25 (20% from liquidation) = LTV 67.2% (liquidation threshold 84%)

#### ➡️ Repay **79,000** of the USDS debt (pay with USDC) on SparkLend (Ethereum)
_The bot says “supply $116,328 collateral”. Ignore that number: repaying 79,000 gets you to the same place._

**Money from:** 79,000 idle USDC in ForDefi 1

_Balances used: wallets/vaults PMS snapshot 2026-12-05 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

##### Step 1 — Get 79,000 to ForDefi 2 (0x95e1…9568) on Ethereum
**1.1 Take 79,000 idle USDC from ForDefi 1 (0xBa5d…a352) on Ethereum**
   - Check the balance: https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

**1.2 Move 79,000 USDC from ForDefi 1 (0xBa5d…a352) to ForDefi 2 (0x95e1…9568)**
   - Open https://app.fordefi.com → wallet **ForDefi 1 (0xBa5d…a352)**
   - **Send** 79,000 USDC on **Ethereum** to **ForDefi 2** `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → sign

##### Step 2 — Repay on SparkLend (Ethereum)
**2.1 Repay 79,000**
   - Open https://app.spark.finance/my-portfolio (scroll down to your borrow)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Borrow USDS → **Repay** → choose **USDC** as the token you pay with (the app swaps it to USDS)
   - Amount **79,000** → Repay → sign in ForDefi

##### Step 3 — Check
- https://app.spark.finance/my-portfolio → health factor **≥ 1.25**. If the bot alerts again, paste the new alert here.

##### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi 1 (0xBa5d…a352) on Arbitrum: up to **1,500,000** → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- Idle USDT in ForDefi 1 (0xBa5d…a352) on Ethereum: up to **400,254** → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- Withdraw from Aerie x Plume USDC Core (Morpho vault) (ForDefi 2 (0x95e1…9568), Ethereum): up to **1,020,611** → https://app.plume.org/lend/aerie
- Withdraw from USDC/USDG Uniswap pool (ForDefi 1 (0xBa5d…a352), Ethereum): up to **251,017** → https://app.uniswap.org/portfolio/pools
- Withdraw from Re7 Venice ecosystem USDC (Morpho vault) (ForDefi Inflows (0x3613…2734), Base): up to **1,502,906** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc

##### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 19:27 UTC: positions and money sources can be added by message)_


---

## Morpho Midnight (wstETH) — alert 2026-12-19 08:19 UTC (latest alert)

**Alert exactly as posted in #bf_bot_alerts:**

```
[INFO] [Morpho Midnight] [Liquidity Fund] [Ethereum Mainnet] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]
Health factor 1.544 is above the pull-collateral level (1.5385)
Excess collateral: withdraw ~$1,255,481 to return to target HF 1.25
Collateral $6,594,749 | Debt $3,673,417 | LTV 55.70% (liq threshold 86.00%)
```

**What liquidity-emergency v3 replies** (balances: wallets/vaults PMS snapshot 2026-12-20 00:00 UTC; exchanges: no data):

# ✅ No action — wstETH Levered Basis Morpho Midnight
_Morpho Midnight (fixed term, Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [INFO] [Morpho Midnight] [Liquidity Fund] [Ethereum Mainnet] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

✅ **No action. Not an emergency.** HF 1.544 is *above* the target 1.25: the position has more collateral than it needs.

The bot says ~$1,255,481 of collateral could be taken out and it would still be at HF 1.25. That is optional rebalancing, not a top-up: only do it if Royce / Ivan ask.
Position: https://markets.morpho.org/portfolio
_liquidity-emergency v3.2 (updated 2026-12-21 19:27 UTC: positions and money sources can be added by message)_


---

## Morpho Midnight (wstETH) — alert 2026-12-15 08:38 UTC (last alert that needed action)

**Alert exactly as posted in #bf_bot_alerts:**

```
[INFO] [Morpho Midnight] [Liquidity Fund] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]
Health factor 1.208 (alert &lt; 1.25)
Distance to liquidation: 17.2% collateral price drop
Liquidation price: wstETH $1,413 (now $1,707, -17.2%)
Supply ~$179,956 collateral to restore HF &gt;= 1.25
Collateral $5,159,312 | Debt $3,673,417 | LTV 71.20% (liq threshold 86.00%)
```

**What liquidity-emergency v3 replies** (balances: wallets/vaults PMS snapshot 2026-12-15 00:00 UTC; exchanges: no data):

# 🟡 Act — wstETH Levered Basis Morpho Midnight
_Morpho Midnight (fixed term, Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [INFO] [Morpho Midnight] [Liquidity Fund] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

**Now:** HF 1.208 · 17.2% from liquidation · collateral $5,159,312 · debt $3,673,417 · wstETH $1,707  
**Target:** HF 1.25 (20% from liquidation) = LTV 68.8% (liquidation threshold 86%)

#### ➡️ Add **106 wstETH** (≈ $180,942) of collateral to Midnight
**Do not repay the Midnight debt** (fixed term) and **do not buy ETH**: move wstETH out of Aave or Spark.

**Take it from wstETH Levered Basis Spark**: no repay needed; it stays at HF ≈ 1.40 after the withdrawal.
_(Backup: wstETH Levered Basis AAVE — no repay needed, HF ≈ 1.30 after.)_

_Balances used: wallets/vaults PMS snapshot 2026-12-15 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

##### Step 1 — Withdraw 106 wstETH from SparkLend (Ethereum)
**1.1 Withdraw 106 wstETH**
   - Open https://app.spark.finance/my-portfolio
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Your supplies → wstETH → **Withdraw**
   - Amount **106 wstETH** → Withdraw → sign in ForDefi

##### Step 2 — Add it to Midnight
**2.1 Supply 106 wstETH**
   - Open https://markets.morpho.org/portfolio
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Open the **wstETH/USDC** position (maturity 2026-12-25 15:00 UTC)
   - **Supply** collateral → **106 wstETH** → sign in ForDefi

##### Step 3 — Check
- https://markets.morpho.org/portfolio → Midnight health factor **≥ 1.25**
- https://app.spark.finance/my-portfolio → wstETH Levered Basis Spark health factor **≥ 1.25**

##### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 19:27 UTC: positions and money sources can be added by message)_


---

## Morpho World Chain (WBTC) — alert 2026-12-20 01:31 UTC (latest alert)

**Alert exactly as posted in #bf_bot_alerts:**

```
[INFO] [Morpho World Chain] [Liquidity Fund] [World Chain] [WBTC/USDC World Chain] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352]
Health factor 1.555 is above the pull-collateral level (1.5385)
Excess collateral: withdraw ~$250,142 to return to target HF 1.25
Collateral $1,269,179 | Debt $701,098 | LTV 55.24% (liq threshold 86.00%)
```

**What liquidity-emergency v3 replies** (balances: wallets/vaults PMS snapshot 2026-12-20 00:00 UTC; exchanges: no data):

# ✅ No action — WBTC Levered Basis Morpho WLD
_Morpho (World Chain) · World Chain · ForDefi 1 (0xBa5d…a352)_

> [INFO] [Morpho World Chain] [Liquidity Fund] [World Chain] [WBTC/USDC World Chain] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352]

✅ **No action. Not an emergency.** HF 1.555 is *above* the target 1.25: the position has more collateral than it needs.

The bot says ~$250,142 of collateral could be taken out and it would still be at HF 1.25. That is optional rebalancing, not a top-up: only do it if Royce / Ivan ask.
Position: https://app.morpho.org/world-chain/variable/0x787c5ff694f04e20cc6b3932cd662425161109bb0d63b189c48d99e714a3bd69/usdc-wbtc#market
_liquidity-emergency v3.2 (updated 2026-12-21 19:27 UTC: positions and money sources can be added by message)_


---

## Morpho World Chain (WBTC) — alert 2026-12-04 20:44 UTC (last alert that needed action)

**Alert exactly as posted in #bf_bot_alerts:**

```
[WARNING] [Morpho World Chain] [Liquidity Fund] [WBTC/USDC World Chain] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352]
Health factor 1.174 (alert &lt; 1.1765)
Distance to liquidation: 14.8% collateral price drop
Liquidation price: WBTC $41,164 (now $48,318, -14.8%)
Supply ~$76,276 collateral to restore HF &gt;= 1.25
Collateral $1,305,721 | Debt $950,814 | LTV 72.82% (liq threshold 86.00%)
```

**What liquidity-emergency v3 replies** (balances: wallets/vaults PMS snapshot 2026-12-04 00:00 UTC; exchanges: no data):

# 🟠 Act now — WBTC Levered Basis Morpho WLD
_Morpho (World Chain) · World Chain · ForDefi 1 (0xBa5d…a352)_

> [WARNING] [Morpho World Chain] [Liquidity Fund] [WBTC/USDC World Chain] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352]

**Now:** HF 1.174 · 14.8% from liquidation · collateral $1,305,721 · debt $950,814  
**Target:** HF 1.25 (20% from liquidation) = LTV 68.8% (liquidation threshold 86%)

#### ➡️ Repay **53,000 USDC.e** on Morpho (World Chain)
_The bot says “supply $76,276 collateral”. Ignore that number: repaying 53,000 gets you to the same place._

**Money from:** 53,000 idle USDC in ForDefi 1

_Balances used: wallets/vaults PMS snapshot 2026-12-04 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

##### Step 1 — Get 53,000 to ForDefi 1 (0xBa5d…a352) on World Chain
**1.1 Take 53,000 idle USDC from ForDefi 1 (0xBa5d…a352) on Ethereum**
   - Check the balance: https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

**1.2 Bridge 53,000 USDC from Ethereum to World Chain**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - From **Ethereum** · USDC · **53,000** → To **World Chain** · **USDC.e**
   - Recipient = the same wallet → Bridge → sign in ForDefi (usually 1–5 min)
   - The debt is **USDC.e** on World Chain (0x79A02482A880bCE3F13e09Da970dC34db4CD24d1). When you bridge, choose USDC.e on World Chain as the token you receive.

##### Step 2 — Repay on Morpho (World Chain)
**2.1 Repay 53,000**
   - Open https://app.morpho.org/world-chain/variable/0x787c5ff694f04e20cc6b3932cd662425161109bb0d63b189c48d99e714a3bd69/usdc-wbtc#market
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension (World Chain)
   - **Repay** → amount **53,000 USDC.e** → sign in ForDefi

##### Step 3 — Check
- https://app.morpho.org/world-chain/variable/0x787c5ff694f04e20cc6b3932cd662425161109bb0d63b189c48d99e714a3bd69/usdc-wbtc#market → health factor **≥ 1.25**. If the bot alerts again, paste the new alert here.

##### Backups (only if a step above fails, in this order)
- Idle USDT in ForDefi 1 (0xBa5d…a352) on Ethereum: up to **400,254** → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- Withdraw from USDC/USDG Uniswap pool (ForDefi 1 (0xBa5d…a352), Ethereum): up to **251,017** → https://app.uniswap.org/portfolio/pools
- Withdraw from Re7 Venice ecosystem USDC (Morpho vault) (ForDefi Inflows (0x3613…2734), Base): up to **1,502,906** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Aerie x Plume USDC Core (Morpho vault) (ForDefi 2 (0x95e1…9568), Ethereum): up to **1,020,540** → https://app.plume.org/lend/aerie

##### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

_liquidity-emergency v3.2 (updated 2026-12-21 19:27 UTC: positions and money sources can be added by message)_


---

## Hyperliquid — alert 2026-12-20 13:26 UTC (latest alert)

**Alert exactly as posted in #bf_bot_alerts:**

```
[INFO] [Hyperliquid] [Liquidity Fund (ForDefi Backup Wallet)] Margin ratio 20.79%. Send 31,000 USDC.
```

**What liquidity-emergency v3 replies** (balances: wallets/vaults PMS snapshot 2026-12-20 00:00 UTC; exchanges: no data):

# 🟡 Act — Hyperliquid margin
_Hyperliquid · Liquidity Fund · ForDefi 1 (0xBa5d…a352)_

> [INFO] [Hyperliquid] [Liquidity Fund (ForDefi Backup Wallet)] Margin ratio 20.79%. Send 31,000 USDC.

#### ➡️ Deposit **31,000 USDC** on Hyperliquid
_Margin ratio 20.79%; the bot asks for 31,000 (rounded up)._

**Money from:** 31,000 idle USDC in ForDefi Inflows

_Balances used: wallets/vaults PMS snapshot 2026-12-20 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

##### Step 1 — Get 31,000 USDC to ForDefi 1 (0xBa5d…a352) on Arbitrum
**1.1 Take 31,000 idle USDC from ForDefi Inflows (0x3613…2734) on Ethereum**
   - Check the balance: https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

**1.2 Bridge 31,000 USDC from Ethereum to Arbitrum, into ForDefi 1 (0xBa5d…a352)**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi Inflows (0x3613…2734)** with the ForDefi extension
   - From **Ethereum** · USDC · **31,000** → To **Arbitrum** · **USDC**
   - Recipient → **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` (paste it, check the first and last 4) → Bridge → sign in ForDefi (usually 1–5 min)

##### Step 2 — Deposit on Hyperliquid
**2.1 Deposit 31,000**
   - Open https://app.hyperliquid.xyz/portfolio
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - **Deposit** → USDC from **Arbitrum** → **31,000** → sign in ForDefi (arrives in ~1 min)

##### Step 3 — Check
- https://app.hyperliquid.xyz/portfolio → margin ratio back under the alert level; the bot stops alerting within the hour.

##### Backups (only if a step above fails, in this order)
- Withdraw from Re7 Venice ecosystem USDC (Morpho vault) (ForDefi 1 (0xBa5d…a352), Base): up to **1,000,878** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Re7 Venice ecosystem USDC (Morpho vault) (ForDefi Inflows (0x3613…2734), Base): up to **1,961,212** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Aerie x Plume USDC Core (Morpho vault) (ForDefi 2 (0x95e1…9568), Ethereum): up to **572,840** → https://app.plume.org/lend/aerie
- Borrow USDC on wstETH Levered Basis AAVE (stays at the target): up to **308,316** → https://app.aave.com/?marketName=proto_mainnet_v3
- Borrow USDC on wstETH Levered Basis Spark (stays at the target): up to **197,467** → https://app.spark.finance/my-portfolio

##### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- **ForDefi Inflows**: `0x36139F642BeF1df67d7b2818FAf10BE181012734` → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

_liquidity-emergency v3.2 (updated 2026-12-21 19:27 UTC: positions and money sources can be added by message)_


---

## Lighter — alert 2026-12-20 13:26 UTC (latest alert)

**Alert exactly as posted in #bf_bot_alerts:**

```
[INFO] [Lighter] [Liquidity Fund (ForDefi Backup Wallet)] Margin ratio 11.97%. Send 9,000 USDC.
```

**What liquidity-emergency v3 replies** (balances: wallets/vaults PMS snapshot 2026-12-20 00:00 UTC; exchanges: no data):

# 🟡 Act — Lighter margin
_Lighter · Liquidity Fund · ForDefi 1 (0xBa5d…a352)_

> [INFO] [Lighter] [Liquidity Fund (ForDefi Backup Wallet)] Margin ratio 11.97%. Send 9,000 USDC.

#### ➡️ Deposit **9,000 USDC** on Lighter
_Margin ratio 11.97%; the bot asks for 9,000 (rounded up)._

**Money from:** 9,000 idle USDC in ForDefi Inflows

_Balances used: wallets/vaults PMS snapshot 2026-12-20 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

##### Step 1 — Get 9,000 USDC to ForDefi 1 (0xBa5d…a352) on Ethereum
**1.1 Take 9,000 idle USDC from ForDefi Inflows (0x3613…2734) on Ethereum**
   - Check the balance: https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

**1.2 Move 9,000 USDC from ForDefi Inflows (0x3613…2734) to ForDefi 1 (0xBa5d…a352)**
   - Open https://app.fordefi.com → wallet **ForDefi Inflows (0x3613…2734)**
   - **Send** 9,000 USDC on **Ethereum** to **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → sign

##### Step 2 — Deposit on Lighter
**2.1 Deposit 9,000**
   - Open https://app.lighter.xyz/portfolio
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - **Deposit** → destination token **USDC (Perps)** → method **Wallet**
   - Select USDC (Ethereum) → **9,000** → sign in ForDefi

##### Step 3 — Check
- https://app.lighter.xyz/portfolio → margin ratio back under the alert level; the bot stops alerting within the hour.

##### Backups (only if a step above fails, in this order)
- Withdraw from Re7 Venice ecosystem USDC (Morpho vault) (ForDefi 1 (0xBa5d…a352), Base): up to **1,000,878** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Aerie x Plume USDC Core (Morpho vault) (ForDefi 2 (0x95e1…9568), Ethereum): up to **572,840** → https://app.plume.org/lend/aerie
- Withdraw from Re7 Venice ecosystem USDC (Morpho vault) (ForDefi Inflows (0x3613…2734), Base): up to **1,961,212** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Borrow USDC on wstETH Levered Basis AAVE (stays at the target): up to **308,316** → https://app.aave.com/?marketName=proto_mainnet_v3
- Borrow USDC on wstETH Levered Basis Spark (stays at the target): up to **197,467** → https://app.spark.finance/my-portfolio

##### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- **ForDefi Inflows**: `0x36139F642BeF1df67d7b2818FAf10BE181012734` → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

_liquidity-emergency v3.2 (updated 2026-12-21 19:27 UTC: positions and money sources can be added by message)_


---

## Binance — alert 2026-12-14 23:22 UTC (latest alert)

**Alert exactly as posted in #bf_bot_alerts:**

```
[WARNING] [Binance] [Liquidity Fund] Margin ratio 15.34%. Send 51,000 USDT/USDC.
```

**What liquidity-emergency v3 replies** (balances: wallets/vaults PMS snapshot 2026-12-14 00:00 UTC; exchanges: no data):

# 🟠 Act now — Binance margin
_Binance · Liquidity Fund · any ForDefi wallet_

> [WARNING] [Binance] [Liquidity Fund] Margin ratio 15.34%. Send 51,000 USDT/USDC.

#### ➡️ Deposit **51,000 USDT** on Binance
_Margin ratio 15.34%; the bot asks for 51,000 (rounded up)._

**Money from:** 51,000 idle USDT in ForDefi 1 (no move needed)

_Balances used: wallets/vaults PMS snapshot 2026-12-14 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

##### Step 1 — Have 51,000 USDT on Ethereum in a ForDefi wallet
**1.1 Use the 51,000 USDT already in ForDefi 1 (0xBa5d…a352) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

##### Step 2 — Deposit on Binance
**2.1 Deposit 51,000**
   - Open https://app.fordefi.com → select the wallet that holds the funds (ForDefi 1 (0xBa5d…a352))
   - **Send** **51,000 USDT** on **Ethereum** to the Binance deposit address **0x74b89d59cda41426f4593d0c9cb5a6c1d5fa0827** → sign
   - When it lands (~3 min), open https://www.binance.com/en/my/wallet/account/main → **Transfer** → from **Spot** to **USDⓈ-M Futures** → 51,000

##### Step 3 — Check
- https://www.binance.com/en/my/wallet/account/main → margin ratio back under the alert level; the bot stops alerting within the hour.

##### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi Inflows (0x3613…2734) on Ethereum: up to **54,249** → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734
- Withdraw from Aerie x Plume USDC Core (Morpho vault) (ForDefi 2 (0x95e1…9568), Ethereum): up to **572,377** → https://app.plume.org/lend/aerie
- Withdraw from Re7 Venice ecosystem USDC (Morpho vault) (ForDefi Inflows (0x3613…2734), Base): up to **1,956,198** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Sky Savings (Savings USDS) (ForDefi 1 (0xBa5d…a352), Ethereum): up to **503,661** → https://app.sky.money/earn/savings
- Borrow USDC on wstETH Levered Basis AAVE (stays at the target): up to **297,841** → https://app.aave.com/?marketName=proto_mainnet_v3
- Borrow USDC on wstETH Levered Basis Spark (stays at the target): up to **141,738** → https://app.spark.finance/my-portfolio

##### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

_liquidity-emergency v3.2 (updated 2026-12-21 19:27 UTC: positions and money sources can be added by message)_

