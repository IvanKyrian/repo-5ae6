# Liquidity Fund emergency skill — backtest

Each line: the last real alert of each position, run against the balances of that day
(PMS snapshot 00:00 UTC). `S*` lines are simulated alerts that exercise the harder paths.

| Test | Type | Level | What the plan says | Money from |
|---|---|---|---|---|
| 1_aave_2026-12-21 | real alert | INFO | Repay **77,000 USDC** on Aave v3 (Ethereum Core market) | 77,000 idle USDC in ForDefi 2 (no move needed) |
| 2_spark_2026-09-24 | real alert | INFO | **No action.** Only $948 away from HF 1.25 — not worth moving money. If the next alert is worse, paste it here. | — |
| 2b_spark_2026-09-23 | real alert | INFO | Repay **92,000** of the USDS debt (pay with USDC) on SparkLend (Ethereum) | 92,000 idle USDC in ForDefi 3 |
| 3_midnight_2026-12-15 | real alert | INFO | Add **106 wstETH** (≈ $180,942) of collateral to Midnight | Take it from wstETH Levered Basis Spark: no repay needed; it stays at HF ≈ 1.40 after the withdrawal. |
| 4_wld_2026-12-04 | real alert | WARNING | Repay **53,000 USDC.e** on Morpho (World Chain) | 53,000 idle USDC in ForDefi 1 |
| 5_hyperliquid_2026-09-01 | real alert | INFO | Deposit **302,000 USDC** on Hyperliquid | 302,000 idle USDC in ForDefi 1 |
| 6_binance_2026-12-07 | real alert | INFO | **No action.** The bot is not asking for money (send 0). Keep watching the channel. | — |
| 6b_binance_2026-10-01 | real alert | WARNING | Deposit **139,000 USDC** on Binance | 139,000 idle USDC in ForDefi 1 (no move needed) |
| 7_lighter_2026-08-30 | real alert | INFO | Deposit **14,000 USDC** on Lighter | 14,000 idle USDC in ForDefi 1 (no move needed) |
| S1_SIMULATED_midnight_eth-12pct_2026-12-21 | simulated | WARNING | Add **249 wstETH** (≈ $406,119) of collateral to Midnight | 200,000 idle USDC in ForDefi 2 (no move needed) + 54,249 idle USDC in ForDefi Inflows + 75,000 from Aerie x Plume USDC Core (ForDefi 2) |
| S2_SIMULATED_hyperliquid_crash_2026-12-21 | simulated | CRITICAL | Deposit **3,500,000 USDC** on Hyperliquid | 200,000 idle USDC in ForDefi 2 + 54,249 idle USDC in ForDefi Inflows + 1,001,058 from Morpho Lend Re7 VVV Vault (ForDefi 1) + 1,961,595 from Morpho Lend Re7 VVV Vault (ForDefi Inflows) + 284,000 from Aerie x Plume USDC Core (ForDefi 2) |
| S3_SIMULATED_aave_rseth_loop_FD1_2026-12-21 | simulated | WARNING | ⚠️ This position is not in the runbook (protocol/wallet not recognised). Do not improvise: call Royce / Ivan. | — |

---

<!-- 1_aave_2026-12-21 -->
# 🟡 Act — wstETH Levered Basis AAVE
_Aave v3 (Ethereum Core market) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [INFO] [Aave v3 Mainnet] [Ethereum Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568] ForDefi Class AB: Liquidity Fund Backup

**Now:** HF 1.223 · 18.2% from liquidation · collateral $5,282,415 · debt $3,541,576  
**Target:** HF 1.25 (20% from liquidation) = LTV 65.6% (liquidation threshold 82%)

### ➡️ Repay **77,000 USDC** on Aave v3 (Ethereum Core market)
_The bot says “supply $116,329 collateral”. Ignore that number: repaying 77,000 gets you to the same place._

**Money from:** 77,000 idle USDC in ForDefi 2 (no move needed)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T17:48Z. If a step fails because the money is not there, use the next line in **Backups**._

#### Step 1 — Get 77,000 to ForDefi 2 (0x95e1…9568) on Ethereum
**1.1 Use the 77,000 USDC already in ForDefi 2 (0x95e1…9568) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

#### Step 2 — Repay on Aave v3 (Ethereum Core market)
**2.1 Repay 77,000**
   - Open https://app.aave.com/?marketName=proto_mainnet_v3
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Under **Your borrows** → USDC → **Repay**
   - Amount **77,000 USDC** → Repay → sign in ForDefi

#### Step 3 — Check
- https://app.aave.com/?marketName=proto_mainnet_v3 → health factor **≥ 1.25**. If the bot alerts again, paste the new alert here.

#### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi Inflows (0x3613…2734) on Ethereum: up to **54,249** → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **573,041** → https://app.plume.org/lend/aerie
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **517,957** → https://app.lighter.xyz/portfolio
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **1,132,791** → https://app.hyperliquid.xyz/portfolio

#### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 20:12 UTC: zip always named Liquidity Fund Emergency Top-up Instructions.zip)_


---

<!-- 2_spark_2026-09-24 -->
# ✅ No action — wstETH Levered Basis Spark
_SparkLend (Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [INFO] [SparkLend Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

**Now:** HF 1.250 · 20.0% from liquidation · collateral $10,386,889 · debt $6,980,937  
**Target:** HF 1.25 (20% from liquidation) = LTV 67.2% (liquidation threshold 84%)

✅ **No action.** Only $948 away from HF 1.25 — not worth moving money. If the next alert is worse, paste it here.
_liquidity-emergency v3.2 (updated 2026-12-21 20:12 UTC: zip always named Liquidity Fund Emergency Top-up Instructions.zip)_


---

<!-- 2b_spark_2026-09-23 -->
# 🟡 Act — wstETH Levered Basis Spark
_SparkLend (Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [INFO] [SparkLend Mainnet] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

**Now:** HF 1.234 · 19.0% from liquidation · collateral $10,486,762 · debt $7,138,827  
**Target:** HF 1.25 (20% from liquidation) = LTV 67.2% (liquidation threshold 84%)

### ➡️ Repay **92,000** of the USDS debt (pay with USDC) on SparkLend (Ethereum)
_The bot says “supply $136,492 collateral”. Ignore that number: repaying 92,000 gets you to the same place._

**Money from:** 92,000 idle USDC in ForDefi 3

_Balances used: wallets/vaults PMS snapshot 2026-09-23 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

#### Step 1 — Get 92,000 to ForDefi 2 (0x95e1…9568) on Ethereum
**1.1 Take 92,000 idle USDC from ForDefi 3 (0x3279…0b4d) on Ethereum**
   - Check the balance: https://debank.com/profile/0x3279b8bdc7e345872a98ac2ae3780f692c930b4d

**1.2 Move 92,000 USDC from ForDefi 3 (0x3279…0b4d) to ForDefi 2 (0x95e1…9568)**
   - Open https://app.fordefi.com → wallet **ForDefi 3 (0x3279…0b4d)**
   - **Send** 92,000 USDC on **Ethereum** to **ForDefi 2** `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → sign

#### Step 2 — Repay on SparkLend (Ethereum)
**2.1 Repay 92,000**
   - Open https://app.spark.finance/my-portfolio (scroll down to your borrow)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Borrow USDS → **Repay** → choose **USDC** as the token you pay with (the app swaps it to USDS)
   - Amount **92,000** → Repay → sign in ForDefi

#### Step 3 — Check
- https://app.spark.finance/my-portfolio → health factor **≥ 1.25**. If the bot alerts again, paste the new alert here.

#### Backups (only if a step above fails, in this order)
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **300,041** → https://app.plume.org/lend/aerie

#### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568
- **ForDefi 3**: `0x3279b8bdc7e345872a98ac2ae3780f692c930b4d` → https://debank.com/profile/0x3279b8bdc7e345872a98ac2ae3780f692c930b4d

_liquidity-emergency v3.2 (updated 2026-12-21 20:12 UTC: zip always named Liquidity Fund Emergency Top-up Instructions.zip)_


---

<!-- 3_midnight_2026-12-15 -->
# 🟡 Act — wstETH Levered Basis Morpho Midnight
_Morpho Midnight (Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [INFO] [Morpho Midnight] [Liquidity Fund] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

**Now:** HF 1.208 · 17.2% from liquidation · collateral $5,159,312 · debt $3,673,417 · wstETH $1,707  
**Target:** HF 1.25 (20% from liquidation) = LTV 68.8% (liquidation threshold 86%)

### ➡️ Add **106 wstETH** (≈ $180,942) of collateral to Midnight
**Do not buy ETH**: move wstETH out of Aave or Spark.

**Take it from wstETH Levered Basis Spark**: no repay needed; it stays at HF ≈ 1.40 after the withdrawal.
_(Backup: wstETH Levered Basis AAVE — no repay needed, HF ≈ 1.30 after.)_

_Balances used: wallets/vaults PMS snapshot 2026-12-15 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

#### Step 1 — Withdraw 106 wstETH from SparkLend (Ethereum)
**1.1 Withdraw 106 wstETH**
   - Open https://app.spark.finance/my-portfolio
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Your supplies → wstETH → **Withdraw**
   - Amount **106 wstETH** → Withdraw → sign in ForDefi

#### Step 2 — Add it to Midnight
**2.1 Supply 106 wstETH**
   - Open https://markets.morpho.org/portfolio
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Open the **wstETH/USDC** position (maturity 2026-12-25 15:00 UTC)
   - **Supply** collateral → **106 wstETH** → sign in ForDefi

#### Step 3 — Check
- https://markets.morpho.org/portfolio → Midnight health factor **≥ 1.25**
- https://app.spark.finance/my-portfolio → wstETH Levered Basis Spark health factor **≥ 1.25**

#### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

_liquidity-emergency v3.2 (updated 2026-12-21 20:12 UTC: zip always named Liquidity Fund Emergency Top-up Instructions.zip)_


---

<!-- 4_wld_2026-12-04 -->
# 🟠 Act now — WBTC Levered Basis Morpho WLD
_Morpho (World Chain) · World Chain · ForDefi 1 (0xBa5d…a352)_

> [WARNING] [Morpho World Chain] [Liquidity Fund] [WBTC/USDC World Chain] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352]

**Now:** HF 1.174 · 14.8% from liquidation · collateral $1,305,721 · debt $950,814  
**Target:** HF 1.25 (20% from liquidation) = LTV 68.8% (liquidation threshold 86%)

### ➡️ Repay **53,000 USDC.e** on Morpho (World Chain)
_The bot says “supply $76,276 collateral”. Ignore that number: repaying 53,000 gets you to the same place._

**Money from:** 53,000 idle USDC in ForDefi 1

_Balances used: wallets/vaults PMS snapshot 2026-12-04 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

#### Step 1 — Get 53,000 to ForDefi 1 (0xBa5d…a352) on World Chain
**1.1 Take 53,000 idle USDC from ForDefi 1 (0xBa5d…a352) on Ethereum**
   - Check the balance: https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

**1.2 Bridge 53,000 USDC from Ethereum to World Chain**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - From **Ethereum** · USDC · **53,000** → To **World Chain** · **USDC.e**
   - Recipient = the same wallet → Bridge → sign in ForDefi (usually 1–5 min)
   - The debt is **USDC.e** on World Chain (0x79A02482A880bCE3F13e09Da970dC34db4CD24d1). When you bridge, choose USDC.e on World Chain as the token you receive.

#### Step 2 — Repay on Morpho (World Chain)
**2.1 Repay 53,000**
   - Open https://app.morpho.org/world-chain/variable/0x787c5ff694f04e20cc6b3932cd662425161109bb0d63b189c48d99e714a3bd69/usdc-wbtc#market
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension (World Chain)
   - **Repay** → amount **53,000 USDC.e** → sign in ForDefi

#### Step 3 — Check
- https://app.morpho.org/world-chain/variable/0x787c5ff694f04e20cc6b3932cd662425161109bb0d63b189c48d99e714a3bd69/usdc-wbtc#market → health factor **≥ 1.25**. If the bot alerts again, paste the new alert here.

#### Backups (only if a step above fails, in this order)
- Idle USDT in ForDefi 1 (0xBa5d…a352) on Ethereum: up to **400,254** → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- Withdraw from USDC/USDG Uniswap Pool (ForDefi 1 (0xBa5d…a352), Ethereum): up to **251,017** → https://app.uniswap.org/portfolio/pools
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,502,906** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **1,020,540** → https://app.plume.org/lend/aerie

#### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

_liquidity-emergency v3.2 (updated 2026-12-21 20:12 UTC: zip always named Liquidity Fund Emergency Top-up Instructions.zip)_


---

<!-- 5_hyperliquid_2026-09-01 -->
# 🟡 Act — Hyperliquid margin
_Hyperliquid · Liquidity Fund · ForDefi 1 (0xBa5d…a352)_

> [INFO] [Hyperliquid] [Liquidity Fund (ForDefi)] Margin ratio 30.04%. Send 302,000 USDC.

### ➡️ Deposit **302,000 USDC** on Hyperliquid
_Margin ratio 30.04%; the bot asks for 302,000 (rounded up)._

**Money from:** 302,000 idle USDC in ForDefi 1

_Balances used: wallets/vaults PMS snapshot 2026-09-01 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

#### Step 1 — Get 302,000 USDC to ForDefi 1 (0xBa5d…a352) on Arbitrum
**1.1 Take 302,000 idle USDC from ForDefi 1 (0xBa5d…a352) on Ethereum**
   - Check the balance: https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

**1.2 Bridge 302,000 USDC from Ethereum to Arbitrum**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - From **Ethereum** · USDC · **302,000** → To **Arbitrum** · **USDC**
   - Recipient = the same wallet → Bridge → sign in ForDefi (usually 1–5 min)

#### Step 2 — Deposit on Hyperliquid
**2.1 Deposit 302,000**
   - Open https://app.hyperliquid.xyz/portfolio
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - **Deposit** → USDC from **Arbitrum** → **302,000** → sign in ForDefi (arrives in ~1 min)

#### Step 3 — Check
- https://app.hyperliquid.xyz/portfolio → margin ratio back under the alert level; the bot stops alerting within the hour.

#### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

_liquidity-emergency v3.2 (updated 2026-12-21 20:12 UTC: zip always named Liquidity Fund Emergency Top-up Instructions.zip)_


---

<!-- 6_binance_2026-12-07 -->
# ✅ No action — Binance margin
_Binance · Liquidity Fund · any ForDefi wallet_

> [INFO] [Binance] [Liquidity Fund] Margin ratio: 12.44% Send 0 USDT/USDC to your Binance account now!

✅ **No action.** The bot is not asking for money (send 0). Keep watching the channel.
_liquidity-emergency v3.2 (updated 2026-12-21 20:12 UTC: zip always named Liquidity Fund Emergency Top-up Instructions.zip)_


---

<!-- 6b_binance_2026-10-01 -->
# 🟠 Act now — Binance margin
_Binance · Liquidity Fund · any ForDefi wallet_

> [WARNING] [Binance] [Liquidity Fund] Margin ratio: 30.87% Send 138,025.64 USDT/USDC to your Binance account now!

### ➡️ Deposit **139,000 USDC** on Binance
_Margin ratio 30.87%; the bot asks for 138,026 (rounded up)._

**Money from:** 139,000 idle USDC in ForDefi 1 (no move needed)

_Balances used: wallets/vaults PMS snapshot 2026-10-01 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

#### Step 1 — Have 139,000 USDC on Ethereum in a ForDefi wallet
**1.1 Use the 139,000 USDC already in ForDefi 1 (0xBa5d…a352) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

#### Step 2 — Deposit on Binance
**2.1 Deposit 139,000**
   - Open https://app.fordefi.com → select the wallet that holds the funds (ForDefi 1 (0xBa5d…a352))
   - **Send** **139,000 USDC** on **Ethereum** to the Binance deposit address **0x74b89d59cda41426f4593d0c9cb5a6c1d5fa0827** → sign
   - When it lands (~3 min), open https://www.binance.com/en/my/wallet/account/main → **Transfer** → from **Spot** to **USDⓈ-M Futures** → 139,000

#### Step 3 — Check
- https://www.binance.com/en/my/wallet/account/main → margin ratio back under the alert level; the bot stops alerting within the hour.

#### Backups (only if a step above fails, in this order)
- Withdraw from Aerie x Plume USDC Core (ForDefi 2 (0x95e1…9568), Ethereum): up to **300,245** → https://app.plume.org/lend/aerie
- Borrow USDC on wstETH Levered Basis Spark (stays at the target): up to **200,737** → https://app.spark.finance/my-portfolio
- Borrow USDC on wstETH Levered Basis AAVE (stays at the target): up to **98,330** → https://app.aave.com/?marketName=proto_mainnet_v3

#### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

_liquidity-emergency v3.2 (updated 2026-12-21 20:12 UTC: zip always named Liquidity Fund Emergency Top-up Instructions.zip)_


---

<!-- 7_lighter_2026-08-30 -->
# 🟡 Act — Lighter margin
_Lighter · Liquidity Fund · ForDefi 1 (0xBa5d…a352)_

> [INFO] [Lighter] [Liquidity Fund (ForDefi)] Margin ratio 44.05%. Send 14,000 USDC.

### ➡️ Deposit **14,000 USDC** on Lighter
_Margin ratio 44.05%; the bot asks for 14,000 (rounded up)._

**Money from:** 14,000 idle USDC in ForDefi 1 (no move needed)

_Balances used: wallets/vaults PMS snapshot 2026-08-30 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

#### Step 1 — Get 14,000 USDC to ForDefi 1 (0xBa5d…a352) on Ethereum
**1.1 Use the 14,000 USDC already in ForDefi 1 (0xBa5d…a352) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

#### Step 2 — Deposit on Lighter
**2.1 Deposit 14,000**
   - Open https://app.lighter.xyz/portfolio
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - **Deposit** → destination token **USDC (Perps)** → method **Wallet**
   - Select USDC (Ethereum) → **14,000** → sign in ForDefi

#### Step 3 — Check
- https://app.lighter.xyz/portfolio → margin ratio back under the alert level; the bot stops alerting within the hour.

#### Backups (only if a step above fails, in this order)
- Idle USDC in ForDefi 1 (0xBa5d…a352) on Arbitrum: up to **668,230** → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- Idle USDT in ForDefi 2 (0x95e1…9568) on Ethereum: up to **294,783** → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

#### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

_liquidity-emergency v3.2 (updated 2026-12-21 20:12 UTC: zip always named Liquidity Fund Emergency Top-up Instructions.zip)_


---

<!-- S1_SIMULATED_midnight_eth-12pct_2026-12-21 -->
# 🟠 Act now — wstETH Levered Basis Morpho Midnight
_Morpho Midnight (Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [WARNING] [Morpho Midnight] [Liquidity Fund] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

**Now:** HF 1.155 · 13.4% from liquidation · collateral $4,930,767 · debt $3,671,637 · wstETH $1,631  
**Target:** HF 1.25 (20% from liquidation) = LTV 68.8% (liquidation threshold 86%)

### ➡️ Add **249 wstETH** (≈ $406,119) of collateral to Midnight
**Do not buy ETH**: move wstETH out of Aave or Spark.

**Take it from wstETH Levered Basis Spark**: repay 329,000 USDC there first; it stays at HF ≈ 1.25 after the withdrawal.
_(Backup: wstETH Levered Basis AAVE — 760,000 USDC repay, HF ≈ 1.25 after.)_

**Money from:** 200,000 idle USDC in ForDefi 2 (no move needed) + 54,249 idle USDC in ForDefi Inflows + 75,000 from Aerie x Plume USDC Core (ForDefi 2)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T17:48Z. If a step fails because the money is not there, use the next line in **Backups**._

#### Step 1 — Get 329,000 USDC to ForDefi 2 (0x95e1…9568) on Ethereum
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

#### Step 2 — Repay 329,000 on SparkLend (Ethereum) (so it stays at HF 1.25 after the withdrawal)
**2.1 Repay 329,000**
   - Open https://app.spark.finance/my-portfolio (scroll down to your borrow)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Borrow USDS → **Repay** → choose **USDC** as the token you pay with (the app swaps it to USDS)
   - Amount **329,000** → Repay → sign in ForDefi

#### Step 3 — Withdraw 249 wstETH from SparkLend (Ethereum)
**3.1 Withdraw 249 wstETH**
   - Open https://app.spark.finance/my-portfolio
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Your supplies → wstETH → **Withdraw**
   - Amount **249 wstETH** → Withdraw → sign in ForDefi

#### Step 4 — Add it to Midnight
**4.1 Supply 249 wstETH**
   - Open https://markets.morpho.org/portfolio
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Open the **wstETH/USDC** position (maturity 2026-12-25 15:00 UTC)
   - **Supply** collateral → **249 wstETH** → sign in ForDefi

#### Step 5 — Check
- https://markets.morpho.org/portfolio → Midnight health factor **≥ 1.25**
- https://app.spark.finance/my-portfolio → wstETH Levered Basis Spark health factor **≥ 1.25**

#### Backups (only if a step above fails, in this order)
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Morpho Lend Re7 VVV Vault (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **517,957** → https://app.lighter.xyz/portfolio
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **1,132,791** → https://app.hyperliquid.xyz/portfolio

#### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568
- **ForDefi Inflows**: `0x36139F642BeF1df67d7b2818FAf10BE181012734` → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

_liquidity-emergency v3.2 (updated 2026-12-21 20:12 UTC: zip always named Liquidity Fund Emergency Top-up Instructions.zip)_


---

<!-- S2_SIMULATED_hyperliquid_crash_2026-12-21 -->
# 🔴 ACT NOW — Hyperliquid margin
_Hyperliquid · Liquidity Fund · ForDefi 1 (0xBa5d…a352)_

> [CRITICAL] [Hyperliquid] [Liquidity Fund (ForDefi)] Margin ratio 71.20%. Send 3,500,000 USDC.

### ➡️ Deposit **3,500,000 USDC** on Hyperliquid
_Margin ratio 71.20%; the bot asks for 3,500,000 (rounded up)._

**Money from:** 200,000 idle USDC in ForDefi 2 + 54,249 idle USDC in ForDefi Inflows + 1,001,058 from Morpho Lend Re7 VVV Vault (ForDefi 1) + 1,961,595 from Morpho Lend Re7 VVV Vault (ForDefi Inflows) + 284,000 from Aerie x Plume USDC Core (ForDefi 2)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T17:48Z. If a step fails because the money is not there, use the next line in **Backups**._

#### Step 1 — Get 3,500,000 USDC to ForDefi 1 (0xBa5d…a352) on Arbitrum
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

#### Step 2 — Deposit on Hyperliquid
**2.1 Deposit 3,500,000**
   - Open https://app.hyperliquid.xyz/portfolio
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - **Deposit** → USDC from **Arbitrum** → **3,500,000** → sign in ForDefi (arrives in ~1 min)

#### Step 3 — Check
- https://app.hyperliquid.xyz/portfolio → margin ratio back under the alert level; the bot stops alerting within the hour.

#### Backups (only if a step above fails, in this order)
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **517,957** → https://app.lighter.xyz/portfolio
- Borrow USDC on wstETH Levered Basis Spark (stays at the target): up to **119,912** → https://app.spark.finance/my-portfolio

#### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568
- **ForDefi Inflows**: `0x36139F642BeF1df67d7b2818FAf10BE181012734` → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

_liquidity-emergency v3.2 (updated 2026-12-21 20:12 UTC: zip always named Liquidity Fund Emergency Top-up Instructions.zip)_


---

<!-- S3_SIMULATED_aave_rseth_loop_FD1_2026-12-21 -->
# ⚠️ This position is not in the runbook (protocol/wallet not recognised). Do not improvise: call Royce / Ivan.

> [WARNING] [Aave v3 Mainnet] [Ethereum Mainnet] [0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352] ForDefi Class AB: Liquidity Fund

