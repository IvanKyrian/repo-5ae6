# 🟡 Act — Hyperliquid margin
_Hyperliquid · Liquidity Fund · ForDefi 1 (0xBa5d…a352)_

> [INFO] [Hyperliquid] [Liquidity Fund (ForDefi)] Margin ratio 30.04%. Send 302,000 USDC.

## ➡️ Deposit **302,000 USDC** on Hyperliquid
_Margin ratio 30.04%; the bot asks for 302,000 (rounded up)._

**Money from:** 302,000 idle USDC in ForDefi 1

_Balances used: wallets/vaults PMS snapshot 2026-09-01 00:00 UTC; exchanges: no data. If a step fails because the money is not there, use the next line in **Backups**._

### Step 1 — Get 302,000 USDC to ForDefi 1 (0xBa5d…a352) on Arbitrum
**1.1 Take 302,000 idle USDC from ForDefi 1 (0xBa5d…a352) on Ethereum**
   - Check the balance: https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

**1.2 Bridge 302,000 USDC from Ethereum to Arbitrum**
   - Open https://www.bungee.exchange (backup: https://app.transporter.io)
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - From **Ethereum** · USDC · **302,000** → To **Arbitrum** · **USDC**
   - Recipient = the same wallet → Bridge → sign in ForDefi (usually 1–5 min)

### Step 2 — Deposit on Hyperliquid
**2.1 Deposit 302,000**
   - Open https://app.hyperliquid.xyz/portfolio
   - Connect **ForDefi 1 (0xBa5d…a352)** with the ForDefi extension
   - **Deposit** → USDC from **Arbitrum** → **302,000** → sign in ForDefi (arrives in ~1 min)

### Step 3 — Check
- https://app.hyperliquid.xyz/portfolio → margin ratio back under the alert level; the bot stops alerting within the hour.

### Wallets
- **ForDefi 1**: `0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352` → https://debank.com/profile/0xBa5d9CC840745AeeeEEDaC5712e32F13AB8ea352

_liquidity-emergency v3.2 (updated 2026-12-21 20:12 UTC: zip always named Liquidity Fund Emergency Top-up Instructions.zip)_

