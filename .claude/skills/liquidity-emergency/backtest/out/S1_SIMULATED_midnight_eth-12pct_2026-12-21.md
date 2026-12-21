# 🟠 Act now — wstETH Levered Basis Morpho Midnight
_Morpho Midnight (fixed term, Ethereum) · Ethereum · ForDefi 2 (0x95e1…9568)_

> [WARNING] [Morpho Midnight] [Liquidity Fund] [wstETH/USDC maturity 2026-12-25 15:00 UTC] [0x95e153C9677A2241868D80cD01E43B0B7AB39568]

**Now:** HF 1.155 · 13.4% from liquidation · collateral $4,930,767 · debt $3,671,637 · wstETH $1,631  
**Target:** HF 1.25 (20% from liquidation) = LTV 68.8% (liquidation threshold 86%)

## ➡️ Add **249 wstETH** (≈ $406,119) of collateral to Midnight
**Do not repay the Midnight debt** (fixed term) and **do not buy ETH**: move wstETH out of Aave or Spark.

_Matures 2026-12-25 15:00 UTC. After that date this position no longer exists: if you get this alert after it, call Royce / Ivan._

**Take it from wstETH Levered Basis Spark**: repay 329,000 USDC there first; it stays at HF ≈ 1.25 after the withdrawal.
_(Backup: wstETH Levered Basis AAVE — 760,000 USDC repay, HF ≈ 1.25 after.)_

**Money from:** 200,000 idle USDC in ForDefi 2 (no move needed) + 54,249 idle USDC in ForDefi Inflows + 75,000 from Aerie x Plume USDC Core (Morpho vault) (ForDefi 2)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T17:48Z. If a step fails because the money is not there, use the next line in **Backups**._

### Step 1 — Get 329,000 USDC to ForDefi 2 (0x95e1…9568) on Ethereum
**1.1 Use the 200,000 USDC already in ForDefi 2 (0x95e1…9568) on Ethereum — nothing to move**
   - Check the balance: https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568

**1.2 Take 54,249 idle USDC from ForDefi Inflows (0x3613…2734) on Ethereum**
   - Check the balance: https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

**1.3 Move 54,249 USDC from ForDefi Inflows (0x3613…2734) to ForDefi 2 (0x95e1…9568)**
   - Open https://app.fordefi.com → wallet **ForDefi Inflows (0x3613…2734)**
   - **Send** 54,249 USDC on **Ethereum** to **ForDefi 2** `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → sign

**1.4 Withdraw 75,000 USDC from Aerie x Plume USDC Core (Morpho vault)**
   - Open https://app.plume.org/lend/aerie
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - **Withdraw** → **75,000 USDC** → sign in ForDefi

### Step 2 — Repay 329,000 on SparkLend (Ethereum) (so it stays at HF 1.25 after the withdrawal)
**2.1 Repay 329,000**
   - Open https://app.spark.finance/my-portfolio (scroll down to your borrow)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Borrow USDS → **Repay** → choose **USDC** as the token you pay with (the app swaps it to USDS)
   - Amount **329,000** → Repay → sign in ForDefi

### Step 3 — Withdraw 249 wstETH from SparkLend (Ethereum)
**3.1 Withdraw 249 wstETH**
   - Open https://app.spark.finance/my-portfolio
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Your supplies → wstETH → **Withdraw**
   - Amount **249 wstETH** → Withdraw → sign in ForDefi

### Step 4 — Add it to Midnight
**4.1 Supply 249 wstETH**
   - Open https://markets.morpho.org/portfolio
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - Open the **wstETH/USDC** position (maturity 2026-12-25 15:00 UTC)
   - **Supply** collateral → **249 wstETH** → sign in ForDefi

### Step 5 — Check
- https://markets.morpho.org/portfolio → Midnight health factor **≥ 1.25**
- https://app.spark.finance/my-portfolio → wstETH Levered Basis Spark health factor **≥ 1.25**

### Backups (only if a step above fails, in this order)
- Withdraw from Re7 Venice ecosystem USDC (Morpho vault) (ForDefi Inflows (0x3613…2734), Base): up to **1,961,595** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw from Re7 Venice ecosystem USDC (Morpho vault) (ForDefi 1 (0xBa5d…a352), Base): up to **1,001,058** → https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **517,957** → https://app.lighter.xyz/portfolio
- Withdraw free margin from Hyperliquid (ForDefi 1 (0xBa5d…a352)): up to **1,132,791** → https://app.hyperliquid.xyz/portfolio

### Wallets
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568
- **ForDefi Inflows**: `0x36139F642BeF1df67d7b2818FAf10BE181012734` → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

_liquidity-emergency v3.1 (2026-12-21)_

