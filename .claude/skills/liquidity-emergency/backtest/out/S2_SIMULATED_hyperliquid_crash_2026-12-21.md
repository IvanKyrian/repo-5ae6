# 🔴 ACT NOW — Hyperliquid margin
_Hyperliquid · Liquidity Fund · ForDefi 1 (0xBa5d…a352)_

> [CRITICAL] [Hyperliquid] [Liquidity Fund (ForDefi)] Margin ratio 71.20%. Send 3,500,000 USDC.

## ➡️ Deposit **3,500,000 USDC** on Hyperliquid
_Margin ratio 71.20%; the bot asks for 3,500,000 (rounded up)._

**Money from:** 200,000 idle USDC in ForDefi 2 + 54,249 idle USDC in ForDefi Inflows + 1,001,058 from Re7 Venice ecosystem USDC (Morpho vault) (ForDefi 1) + 1,961,595 from Re7 Venice ecosystem USDC (Morpho vault) (ForDefi Inflows) + 284,000 from Aerie x Plume USDC Core (Morpho vault) (ForDefi 2)

_Balances used: wallets/vaults PMS snapshot 2026-12-21 00:00 UTC; exchanges 2026-12-21T17:48Z. If a step fails because the money is not there, use the next line in **Backups**._

### Step 1 — Get 3,500,000 USDC to ForDefi 1 (0xBa5d…a352) on Arbitrum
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

**1.5 Withdraw 1,001,058 USDC from Re7 Venice ecosystem USDC (Morpho vault)**
   - Open https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension (Base)
   - **Withdraw** → **Max (≈ 1,001,058) USDC** → sign in ForDefi

**1.6 Bridge 1,001,058 USDC from Base to Arbitrum**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - From **Base** · USDC · **1,001,058** → To **Arbitrum** · **USDC**
   - Recipient = the same wallet → Bridge → sign in ForDefi (usually 1–5 min)

**1.7 Withdraw 1,961,595 USDC from Re7 Venice ecosystem USDC (Morpho vault)**
   - Open https://app.morpho.org/base/vault/0xcC4e96a59599A121014CB3351eaAc44020ACeD29/re7-venice-ecosystem-usdc
   - Connect **ForDefi Inflows (0x3613…2734)** with the ForDefi extension (Base)
   - **Withdraw** → **Max (≈ 1,961,595) USDC** → sign in ForDefi

**1.8 Bridge 1,961,595 USDC from Base to Arbitrum, into ForDefi 1 (0xBa5d…a352)**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi Inflows (0x3613…2734)** with the ForDefi extension
   - From **Base** · USDC · **1,961,595** → To **Arbitrum** · **USDC**
   - Recipient → **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` (paste it, check the first and last 4) → Bridge → sign in ForDefi (usually 1–5 min)

**1.9 Withdraw 284,000 USDC from Aerie x Plume USDC Core (Morpho vault)**
   - Open https://app.plume.org/lend/aerie
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension (Ethereum)
   - **Withdraw** → **284,000 USDC** → sign in ForDefi

**1.10 Bridge 284,000 USDC from Ethereum to Arbitrum, into ForDefi 1 (0xBa5d…a352)**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 2 (0x95e1…9568)** with the ForDefi extension
   - From **Ethereum** · USDC · **284,000** → To **Arbitrum** · **USDC**
   - Recipient → **ForDefi 1** `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` (paste it, check the first and last 4) → Bridge → sign in ForDefi (usually 1–5 min)

### Step 2 — Deposit on Hyperliquid
**2.1 Deposit 3,500,000**
   - Open https://app.hyperliquid.xyz/portfolio
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - **Deposit** → USDC from **Arbitrum** → **3,500,000** → sign in ForDefi (arrives in ~1 min)

### Step 3 — Check
- https://app.hyperliquid.xyz/portfolio → margin ratio back under the alert level; the bot stops alerting within the hour.

### Backups (only if a step above fails, in this order)
- Withdraw free margin from Lighter (ForDefi 1 (0xBa5d…a352)): up to **517,957** → https://app.lighter.xyz/portfolio
- Borrow USDC on wstETH Levered Basis Spark (stays at the target): up to **119,912** → https://app.spark.finance/my-portfolio

### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352
- **ForDefi 2**: `0x95e153C9677A2241868D80cD01E43B0B7AB39568` → https://debank.com/profile/0x95e153C9677A2241868D80cD01E43B0B7AB39568
- **ForDefi Inflows**: `0x36139F642BeF1df67d7b2818FAf10BE181012734` → https://debank.com/profile/0x36139F642BeF1df67d7b2818FAf10BE181012734

_liquidity-emergency v3.1 (2026-12-21)_

