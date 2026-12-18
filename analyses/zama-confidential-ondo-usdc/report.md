# Re7 Confidential Ondo USDC (Zama): mechanism and risk review

**Date: 18 Dec 2026**

**Strategy category: Stablecoin lending (Morpho Vault V2, entered through Zama's confidential-token stack)**

**Current yield: 12.7–12.9% net (≈2.2% base + ≈10.6% in ZAMA). It was 7–8% until a larger incentive campaign started on 17 Dec. That campaign is funded until 16 Jan 2027.**

**Protocol exposure: Morpho Vault V2 + Morpho Blue (cbBTC, SPYon, QQQon, STRCon markets), Zama Protocol (Zama DAO, ACL/KMS/coprocessors/Gateway/relayer), Zama ConfidentialWrapper (cUSDC, cre7coUSDC), Zama vault batchers, Merkl, ZAMA token**

**Size: TBD (suggested $1–2M, see section 4)**

---

#### **TL;DR**

- **The 12% is mostly ZAMA, and it shrinks with our size.** About 85% of it is ZAMA incentives. The vault earned no interest at all until 11 Dec, and the base yield is about 2% today. The rewards come from a fixed budget, so our own deposit dilutes them: about 9.9% at $2M and 7.5% at $5M, at today's ZAMA price. ZAMA is down 45% since the vault launched. The current campaign ends on 16 Jan, and there is a big team/VC unlock around 2 Feb.
- **Holding through Zama adds a lot of admin and infrastructure risk.** A 3-of-6 Zama multisig of plain EOAs, with no timelock, can upgrade the contract that holds 99.996% of the vault's shares. The same multisig can also block any address or pause everything. Any exit through Zama needs 7 of 13 KMS nodes to sign a decryption. The cUSDC pool has already been frozen for 2–3 days (May 2026, court order plus a Zama block).
- **Privacy is worth roughly nothing to us.** Wraps, unwraps and batch totals are public. A fund-sized deposit is visible on-chain, and 96–98% of depositors have been traced anyway.
- **If we go ahead, enter via Zama and unwrap straight away.** Holding plain `re7coUSDC` in Fordefi still earns the ZAMA rewards through Merkl, claimable on-chain. It exits directly through Morpho, which is how 88% of exits have happened so far. That cuts our Zama exposure to roughly one day at entry. A cleaner option is to whitelist our wallet on the deposit gate, which Re7 controls, if Zama agrees commercially.
- **Suggested size $1–2M, time-boxed to the current campaign.** Sell ZAMA as it arrives, waive the Re7 Labs performance fee on our own money, and review on 16 Jan.

---

#### **1. How the mechanism works**

The vault itself is a normal Morpho Vault V2 that Re7 curates: `re7coUSDC`, [`0x181E…0796`](https://etherscan.io/address/0x181E5738D593CE29CcDC91bC562D45da3c480796), created 12 Nov 2026. What is different is the way in. Deposits into the Morpho vault are whitelisted (`sendAssetsGate`), and **the only whitelisted depositor is Zama's deposit batcher**. Every confidential position sits inside Zama contracts.

**Deposit flow**

| Step | What happens on-chain | Contract | Public or private |
| --- | --- | --- | --- |
| 1. Wrap | USDC is `transferFrom`'d into the cUSDC wrapper, which mints the same amount of encrypted `cUSDC` (ERC-7984). | cUSDC [`0xe978…72B2`](https://etherscan.io/address/0xe978F22157048E5DB8E5d07971376e86671672B2) | **Public.** The USDC transfer and the `Wrap(to, amount)` event show who wrapped how much. |
| 2. Approve | The user makes the batcher an ERC-7984 *operator* (`setOperator(batcher, until)`). An operator can move **any amount** of the user's cUSDC until `until`. | cUSDC | Public |
| 3. Join | `join(beneficiary, encryptedAmount, proof)` pulls the encrypted amount into the current batch. The proof is signed by 3 of 5 coprocessors. | DepositVaultBatcherConfidential [`0xc6C2…a595`](https://etherscan.io/address/0xc6C2682Bb5424b0e717d59D13cAd6A24eD183595) | The address and the batch it joins are public; the amount is encrypted. |
| 4. Dispatch | Once the batch is `minBatchAge` old (86,280 s, about 24 h), `dispatchBatch()` asks cUSDC to unwrap the batch total and marks it publicly decryptable. | Batcher → cUSDC | **Batch total becomes public.** |
| 5. Callback | Anyone submits the cleartext total with a **KMS decryption proof (7 of 13 signers)**. cUSDC releases the USDC, the batcher deposits it into the Morpho vault, gets `re7coUSDC` shares and wraps them into `cre7coUSDC`. | Batcher → Morpho vault → cre7coUSDC | Public |
| 6. Claim | `claim(batchId, account)` sends each depositor their pro-rata encrypted `cre7coUSDC`. Anyone can call it for anyone; the tokens always go to the depositor. | cre7coUSDC [`0xeFA9…C0E0`](https://etherscan.io/address/0xeFA9c986810E848aB3284dE7D19884E3096CC0E0) | Amount encrypted |

**Exit flow: two routes**

- **(a) Confidential.** Join the RedeemVaultBatcherConfidential [`0xC00d…B522`](https://etherscan.io/address/0xC00dfeB2aC86128282947336FE81c4a924C6B522) with cre7coUSDC. The daily batch then:
  1. unwraps the batch total (KMS proof),
  2. redeems the shares from Morpho,
  3. wraps the USDC into cUSDC,
  4. which the user then unwraps to USDC (a second KMS proof, and that amount is public).
- **(b) Direct.** The user:
  1. unwraps cre7coUSDC into plain `re7coUSDC` (one KMS proof, amount public),
  2. calls `redeem`/`withdraw` on the Morpho vault directly. The vault's withdrawal-side gates are zero and **abdicated**, so anyone holding shares can always redeem.

  **About 88% of exits so far (12.7M of 14.4M) used route (b).**

**Operational track record (all batches since launch, decoded on-chain)**

| | Deposit batcher | Redeem batcher |
| --- | --- | --- |
| Batches opened | 73 | 70 |
| Finalized | 25 | 13 |
| Cancelled | 47, all empty | 56, all empty except one where the depositor quit |
| Volume | 21.6M USDC in | 1.68M shares in |
| First join → settled | median 11.0 h, max 24.3 h | median 8.5 h, max 23.6 h |
| Dispatch → settled | median 2 min, max 20 min | median 2 min |

- **Batch #44 ($3.59M) bounced six times** on the vault's `AbsoluteCapExceeded`. It went through about 20 minutes later, settled by an EIP-7702 account.
- **Zama runs the batches.** Dispatch and callback come from a Zama bot EOA (`0x3db0…`, nonce 17k+) through Multicall3. Both are permissionless, so anyone holding a valid KMS proof could run them.

**Where the shares are.** 7,203,215 of the 7,203,478 `re7coUSDC` shares (**99.996%**) belong to the `cre7coUSDC` wrapper. The rest is the Re7 Labs fee wallet (261), the dead address (1) and the deployer (1). In practice the whole vault sits inside one upgradeable Zama contract.

**How the ZAMA rewards are paid.** Two Merkl campaigns run in parallel, both created by Zama EOA `0xC239…f979`, with the same budget and dates:

| Campaign | Token | Dates | Budget |
| --- | --- | --- | --- |
| Previous | ZAMA | 17 Nov → 17 Dec | 1,129,944 |
| Current | ZAMA | **17 Dec → 16 Jan** | **1,904,762 (+69%)**, ≈$2.1k/day |

- **(i) Campaign on the vault shares (`ERC20LOGPROCESSOR`).** Public holders of `re7coUSDC` are paid normally and claim on-chain through Merkl. One address claimed 42,943 ZAMA from the last campaign. The part that belongs to the cre7coUSDC wrapper was mapped back to Zama's EOA: 1,082,731 ZAMA, or 95.8% of the previous campaign, still unclaimed.
- **(ii) Campaign for confidential holders (`ZAMA_ERC7984`).** In Merkl's own words: *"delegate balance viewing to Merkl… Delegation is required to be eligible. Zama distributes these rewards directly, so no claimable token appears on Merkl."*

**So a confidential depositor gets the ZAMA only if two things happen.** They must give Merkl decryption rights over their position, and Zama must then pay them off-chain from its own wallet. **A public holder can claim the ZAMA on-chain.**

---

#### **2. The yield: what the 12% actually is**

**Decomposition (Morpho API, 18 Dec):**

| Component | APR | Share of total |
| --- | --- | --- |
| Base lending yield, net of 10% perf fee | 2.2% | 17% |
| ZAMA incentives (Merkl: $2,089/day) | 10.5–10.7% | 83% |
| **Total** | **12.7–12.9%** | |

**The base yield has been close to zero for most of the vault's life.**

- **Share price.** `convertToAssets(1e18)` was exactly 1.000000 USDC on 11 Dec, three weeks after launch, and is 1.000371 today. So the vault earned **no interest until about a week ago**. Over the last 7 days it earned 1.95% annualized, net.
- **Allocation.** The vault is $5.0M in cbBTC/USDC (86% LLTV; that market is 90% utilized at 3.4%). The other $2.2M is in SPYon ($1.0M), QQQon ($1.0M) and STRCon ($0.2M), all at 62.5% LLTV. Those three markets are at their caps and almost unborrowed (borrow rate ≈0.03%), so **about 30% of the vault earns nothing**.

**Where the headline came from.** From the Vaults Morning Notes:

| Date | Headline net APY |
| --- | --- |
| 20 Nov (launch) | 22.2% |
| Late November | 9–10% |
| 4 Dec | 11.8% |
| 7–16 Dec | 7.0–8.4% |
| 18 Dec | 12.7% |

The jump to 12.7% is the new campaign, which starts on 17 Dec with 69% more tokens. **It is only funded until 16 Jan.** We found nothing about a renewal or the total programme budget.

**ZAMA price.**

- $0.0324 today, versus $0.0591 when the vault launched (19 Nov, **−45%**) and $0.101 at the 22 Sep peak (**−68%**).
- Market cap $80M, FDV $371M (21.5% circulating), spot volume about $4.5M a day.
- A team/VC/angel cliff of about 550M ZAMA, roughly +20% of circulating supply, falls **around 2 Feb 2027** (third-party estimate).
- The campaign pays a fixed number of tokens, so the USD APR moves one-for-one with the token price.

**Our own deposit dilutes the yield.** The reward budget is fixed in tokens, and new USDC would mostly sit idle or push down the cbBTC market's rate. Assumptions: the current ZAMA reward rate (≈$755k a year at today's price) and the current interest paid by borrowers (≈$177k a year) stay where they are, spread over a larger vault; no other new deposits; ZAMA price unchanged.

| Our deposit | Vault TVL | Base (net of fee) | ZAMA APR | **Total** |
| --- | --- | --- | --- | --- |
| $0 (today) | $7.2M | 2.2% | 10.5% | **12.7%** |
| $1M | $8.2M | 1.9% | 9.2% | **11.1%** |
| $2M | $9.2M | 1.7% | 8.2% | **9.9%** |
| $3M | $10.2M | 1.6% | 7.4% | **9.0%** |
| $5M | $12.2M | 1.3% | 6.2% | **7.5%** |

- **ZAMA sensitivity.** At a 30% lower ZAMA price, the $2M row falls from 9.9% to about 7.5%.
- **If the campaign isn't renewed** after 16 Jan, the yield drops to the base rate, about 1.5–2%.
- **What it's worth.** On $2M for the 29 days left in the campaign, 9.9% comes to about $16k. Against the ~8% we earn on our other USDC vaults, that is about $3k more.

---

#### **3. Additional risks vs. a plain Morpho USDC vault**

Everything in a normal Re7 Morpho vault still applies (3.6). On top of that, the Zama route adds the following. Most of 3.1–3.4 only applies while we hold cUSDC/cre7coUSDC; see section 4 for how to keep that window to about a day.

##### 3.1 Smart contract and admin risk (Zama side)

**One Zama DAO controls the whole stack.**

- **What it controls.** The DAO is [`0xB6D6…1Ef3`](https://etherscan.io/address/0xB6D69D5F334d8B97B194617B53c6aB62f8681Ef3) (Aragon OSx). It owns:
  - cUSDC and cre7coUSDC (UUPS upgradeable);
  - both batchers;
  - the protocol contracts: ACL, FHEVMExecutor, KMSVerifier, InputVerifier, HCULimit and PauserSet;
  - the admin role of the ZAMA token.
- **It can also choose our depositors.** The DAO was added as a **whitelister on our vault's deposit gate** on 25 Nov, so it can change who may deposit into Re7's vault.
- **Who can act for it.** Two plugins hold `EXECUTE_PERMISSION` on the DAO (verified with `hasPermission`), and **either one is enough on its own**:
  - **Multisig A** [`0xBc86…a38F`](https://etherscan.io/address/0xBc860b6a4C860C5424B84A056E53ACFb2C99a38F): **3-of-6, all six signers plain EOAs**. It has run 73 of the DAO's 78 proposals.
  - **Multisig B** [`0xE43c…E66f`](https://etherscan.io/address/0xE43c73aAb2b6aBBad6d0461997ce1cfea5ABe66f): 9-of-17, a mix of EOAs, Safes and a second DAO.
- **No timelock.** A proposal can be executed as soon as it has enough approvals. Across the 73 executed proposals, creation to execution took 3.4 h at the median and **6 minutes at the fastest**.

**What three Zama keys can do today, with no notice:**

- **Upgrade cre7coUSDC** to arbitrary code. That contract holds **all $7.2M of the vault's shares**. It has not been upgraded yet. cUSDC holds $5–6M of USDC and has been upgraded three times in 2026 (12 May, 1 Jun, 25 Aug).
- **Freeze any address**, or the whole wrapper. There are three ways to do it:
  - `ACL.blockAccount`, which works at protocol level and is how the May freeze was done;
  - the wrapper's `blockUser`;
  - setting a pauser and pausing.
- **Add an "observer"** with permanent decryption rights over every balance in the wrapper. There are none today.
- **Change the KMS signer set or threshold** by upgrading KMSVerifier. It has been upgraded five times since Nov 2025.

**Anyone on a list of 15 can stop everything.** **Any one of 15 pauser EOAs** can pause the ACL. That halts every confidential operation on Ethereum: transfers, unwraps and batches. Only the DAO can unpause. It has happened twice, both apparently drills: 6 Jan (84 min) and 10 Dec (54 min).

**Batchers (immutable).**

- **The owner (the DAO) can:**
  - pause joins and dispatch;
  - schedule a final close;
  - change `minBatchAge` (≤7 days) and the callback deadline (≤30 days) for new batches.
- **What stays open while paused:** `quit`, `recover` and `claim`. A dispatched batch that can't settle cancels itself after 12 h and is refunded in cUSDC.

**Solvency can't be checked from the chain.** cUSDC's and cre7coUSDC's real supplies are encrypted handles. We can see what the wrappers **hold** (cUSDC: 6.34M USDC; cre7coUSDC: 7.20M shares), but not what they **owe**. A bug in the FHE accounting that minted unbacked tokens would not show up on-chain until withdrawals failed.

**Audits.**

- **Covered.** OpenZeppelin audited the ERC-7984 token, the wrapper and the `BatcherConfidential` base (no critical or high in those reports), plus the v0.5 diff.
- **Not covered:**
  - We found **no public audit** of Zama's own `DepositVaultBatcherConfidential` / `RedeemVaultBatcherConfidential`, of the `ConfidentialWrapper` V3/V4 implementation used here, or of the KMS/coprocessor code.
  - The Immunefi bounty (up to $250k) only started on 8 Dec 2026, and the off-chain components are out of its scope.
  - A known OZ wrapper bug (CVE-2026-73645, a silent wrap failure, versions before 0.3.1) predates the code used here.

##### 3.2 Dependence on Zama's off-chain infrastructure (liveness)

- **Every move out of the confidential tokens needs the KMS.** That covers unwrapping cUSDC or cre7coUSDC and settling or cancelling a dispatched batch. Each needs a public-decryption proof signed by **7 of the 13 KMS nodes** (KMSVerifier, verified on-chain), relayed by Zama's relayer through Zama's Gateway chain (chainId 261131, an Arbitrum-based rollup that Zama runs).
- **If the KMS, Gateway or relayer is down:**
  - **(i)** a batch that has been dispatched is stuck. The callback needs a valid proof even to cancel, and there is no `quit` once a batch is dispatched.
  - **(ii)** no one can unwrap.

  We found **no escape hatch**. A relayer can be self-hosted, but the KMS can't be replaced.
- **Encrypted inputs need the coprocessors.** Every join or transfer needs a proof signed by 3 of 5 coprocessors (InputVerifier). L2BEAT flagged a "priority mode" in which Zama's own coprocessor alone finalized input proofs. We could not confirm whether it has been removed.
- **Confidentiality rests on the KMS operators.** The 13 operators, per L2BEAT, are Zama, Dfns, Figment, Fireblocks, InfStones, Unit410, LayerZero, Ledger, Omakase, Stake Capital, OpenZeppelin, Etherscan and Conduit. Per L2BEAT, **any 5 of 13 colluding** can decrypt every balance and transfer ever made. Each node runs in an AWS Nitro enclave, so this also rests on AWS. We found no evidence that a slashing or fraud-proof path is live.

##### 3.3 Confidentiality: what is and isn't private for us

For a depositor our size, **the privacy is close to nil**. We would be taking the extra risk for yield, not for confidentiality.

- **Entry and exit are public.** Wrapping USDC → cUSDC is a plain ERC-20 transfer, plus a `Wrap(to, amount)` event. Unwrapping makes the amount publicly decryptable and pays out to a visible address.
- **Batch totals and members are public.** Batches run about once a day. If we are the only joiner, or most of a batch, the decrypted total is our amount. Zama's own source code says so in `VaultBatcherConfidential.sol`: *"confidentiality is a best-effort property, not an on-chain guarantee … when a batch reaches minBatchAge with a single depositor the FHE unwrap publicly reveals that depositor's amount … Batch members and totals are public."*
- **It has already leaked in practice.** Single-depositor batches published exact amounts (deposit #65 = 100,000.00, #72 = 217,364.40; redeem #53 = 799,999.89). One deposit amount (#51, 338,428.94) matches a later public withdrawal to the cent.
- **Researchers trace almost everyone.** ethprivacy.tools traced **96–98% of depositors** back to their wrap across Zama's vaults. L2BEAT linked 95% of unwraps to a single wrap.
- **Collecting the incentives costs us some privacy.** To be eligible, a confidential depositor must give Merkl decryption rights over their balance.
- **What stays hidden** is the encrypted cre7coUSDC balance and transfers between confidential wallets. For us that is worth little: the vault is public, and a $2M+ entry would dominate it.

##### 3.4 OPSEC and operations

- **Blind signing.** Amounts are encrypted client-side by the Zama relayer SDK and sent as opaque handles. Neither Fordefi's simulation nor a human reviewer can check from calldata **how much** a `join`/`confidentialTransfer`/`unwrap` moves. Recipient addresses are still in plaintext. A compromised front-end (app.zama.org) or SDK could encrypt a different amount than the one shown.
- **Operator approvals are all-or-nothing.** `setOperator(spender, until)` lets the spender move **any amount** of our cUSDC/cre7coUSDC until `until`. The batchers only pull from `msg.sender`, so they are safe. But a malicious or mistaken `setOperator` has no amount cap. Use short `until` values and allowlist only the two batchers in Fordefi policy.
- **Failed transfers don't revert.** An ERC-7984 transfer above balance moves **0** and still succeeds (`FHE.select(success, amount, 0)`). A join with too little cUSDC joins with 0. The only way to confirm what happened is to decrypt the result. That needs an extra step in our ops checklist.
- **Balances need the relayer to read.** A cre7coUSDC position is an encrypted handle. Reading it requires an EIP-712 user-decryption signature and a round-trip through the relayer and KMS. Our PMS and the Re7 dashboard won't see it. The fund administrator and auditor can't verify it from the chain, so we'd need a decryption or attestation process for NAV. Holding plain `re7coUSDC` (section 4) avoids all of this.
- **Wallet compatibility.** The Zama app needs the browser SDK (WASM keygen, EIP-712 signing) and a relayer API key on Zama's side. Test end to end from a Fordefi vault with a small amount first.
- **Deposits wait up to a day and can bounce.** A batch bigger than the vault's cap headroom, or the markets' liquidity, retries until its deadline, then refunds. Batch #44 bounced six times on `AbsoluteCapExceeded`. Our batch would be easy to spot, and the code notes that a griefer can force cancellations by keeping the vault at its cap.

##### 3.5 Regulatory and compliance

- **Pooled-asset contagion has already happened.** Circle blacklisted the **entire cUSDC wrapper**, the same proxy this route uses, under a court order in the Overnight Finance litigation. One depositor had put about $12.5M into a pool of about $12.6M.
  - Circle's blacklist on cUSDC ran from block 25,204,803 (**30 May 2026 01:08 UTC**, tx `0x6e24a776…9566`) to block 25,224,471 (**1 Jun 18:59 UTC**, tx `0x138894c1…14d7`): **~66 hours**.
  - The Zama DAO also blocked cUSDC, cUSDT and cWETH at ACL level from about 10:24 UTC on 30 May until 1 Jun.
  - We found no post-mortem.
- **Zama's response creates a second freeze authority.** The wrapper now checks USDC's own blacklist (`getUnderlyingDenyListSelector` = `isBlacklisted`, verified), and Zama said it will mirror issuer freezes and set up a compliance council. That makes a whole-pool freeze less likely next time, because Circle can target a single user. But the DAO can also block any address at its discretion.
- **How this applies to us.** At rest a confidential position is vault shares in **cre7coUSDC**, not USDC in cUSDC, so a cUSDC freeze would trap only the money on its way in or out. An ACL-level block, the tool Zama used in May, can hit cre7coUSDC as well.
- **App terms and KYC.** The Zama app excludes sanctioned jurisdictions and reserves the right to KYC/KYB. Wallets are screened with Elliptic, and Hypernative monitors the contracts.
- **Optics.** A fund holding positions in a "privacy" wrapper may need explaining to LPs, the administrator and the auditor. Zama's pitch is "compliant confidentiality": addresses stay public, and holders can grant view access. That helps, but we found no regulator commentary specific to FHE tokens. The Tornado Cash precedent (sanctions lifted in Mar 2025, Roman Storm convicted on one count in Aug 2025) shows that the tooling around privacy, not just its use, can attract enforcement.

##### 3.6 The underlying Morpho vault

- **The credit risk is basically cbBTC/USDC.** 70% of the vault, and in practice all the cap headroom ($5M of $10M), is in cbBTC/USDC at 86% LLTV, a market Re7 knows well. A new deposit of ours would land there too.
- **Tokenized-stock collateral.** SPYon, QQQon and STRCon (Ondo Global Markets) are priced via Chainlink. Like any tokenized equity, the underlying market is closed on weekends and holidays, so prices gap at the open, and on-chain liquidation liquidity for the tokens is thin. Today this barely matters, because those markets are almost unborrowed. Risk already approved them at conservative LTVs (Business Case Review, 12 Nov).
- **Exit liquidity.** The Morpho API reports $5.0M of immediately withdrawable liquidity. Withdrawals are bounded by the liquidity in the cbBTC market (90% utilized) plus the idle Ondo allocations.
- **Withdrawals can't be blocked by the curator.** `receiveSharesGate`, `sendSharesGate` and `receiveAssetsGate` are set to 0 and **abdicated**. `adapterRegistry` is abdicated too. `forceDeallocatePenalty` is 0.
- **Timelocks.** Cap increases and adapter changes have 7 days. `setForceDeallocatePenalty` has 3 days. Allocator and fee changes have **none**.

##### 3.7 Related party and governance

- **We are the curator.** Re7 sets the markets, caps and allocations, and Re7 Labs receives the 10% performance fee (recipient `0x93db…923E` is the Labs wallet in PMS). A Re7 fund depositing here pays a fee to a Re7 entity on its base yield. The amount is small (about 0.25% a year at the current base rate), but it should go through the usual related-party process: disclosure and a rebate or fee waiver. Being one of the largest depositors in our own vault also creates a conflict whenever curator decisions affect exit liquidity.
- **The vault's owner and curator is a single EOA** (`0xa58f…0f0f`, nonce 6), not an on-chain multisig. The same key is the deposit gate's `roleSetter` and a whitelister. If it is a Fordefi MPC key, the control sits in Fordefi policies, not on-chain. Worth confirming. It can **raise the performance fee instantly** (no timelock, up to Morpho's 50% max) and **add allocators instantly**.
- **Incentive agreement.** The ZAMA incentives come from our commercial deal with Zama (Business Case Review, 12 Nov: ~3% on top of base, targeting 8–8.5%). If our own fund captures a large part of an incentive meant to attract outside TVL, check with Harry that this fits the agreement. The same goes for whitelisting our own wallet on the gate.

---

#### **4. Options and recommendation**

| Option | How | Zama exposure | Rewards | Verdict |
| --- | --- | --- | --- | --- |
| **A. Fully confidential** | Deposit through the Zama app and hold cre7coUSDC | Full and ongoing: the DAO's upgrade, block and pause powers, KMS liveness on exit, and the rewards depend on Zama paying off-chain | Merkl decryption delegation, then Zama pays directly | **Not for fund money** |
| **B. Enter via Zama, hold plain shares** | Deposit through the batcher, `claim`, then immediately unwrap cre7coUSDC → re7coUSDC into our Fordefi wallet. Exit later directly through Morpho (route b). | About one day at entry (cUSDC + batcher + one KMS unwrap). Nothing after that. | Merkl `ERC20LOGPROCESSOR` campaign on the vault shares, claimable on-chain like any Merkl reward | **Recommended, if we go** |
| **C. Direct deposit** | Re7 (`0xa58f`, the gate's roleSetter) whitelists a fund wallet, and we deposit USDC straight into the Morpho vault | None | Same as B | Cleanest technically. **Needs Zama's agreement** (it is their incentive budget, and their DAO is also a whitelister). |

**Suggested plan if we go ahead:**

1. **Option B, or C if Harry gets Zama's OK.** Run a $10k end-to-end test from Fordefi first: wrap, join, claim, unwrap, redeem and Merkl claim.
2. **$1–2M**, ≈11.1% to 9.9% at today's ZAMA price. Confirm cap headroom with Seb before the batch so it doesn't bounce like batch #44. Stay well inside the $5M of headroom on the cbBTC market.
3. **Sell ZAMA as it's claimed.** Don't carry it into the ~2 Feb unlock.
4. **Time-box it to the current campaign** (ends 16 Jan). Re-assess then: if there is no renewal, the yield drops to ~1.5–2%.
5. **Related party:** disclose the position, waive or rebate the Re7 Labs performance fee on our own deposit, and get IC sign-off.

---

#### **5. Open questions**

**For Zama**

1. Have the 17 Nov–17 Dec ZAMA rewards actually been paid to confidential cre7coUSDC holders? The wrapper's 1.08M ZAMA share is still unclaimed at Zama's address on Merkl.
2. Will the campaign be renewed after 16 Jan? What is the total budget for this vault?
3. Are they OK with option B (unwrapped holders earning via the ERC-20 campaign) and option C (whitelisting our wallet)? Will the ERC-20 campaign keep paying public holders?
4. Their docs say wrapper ownership "will then be transferred to the underlying token's owner". For cre7coUSDC that would be Re7. What is the timeline? Is a timelock planned on the DAO or Multisig A?
5. Can they share audit reports for `Deposit/RedeemVaultBatcherConfidential` and `ConfidentialWrapper` V3/V4, and the May freeze post-mortem? Has the coprocessor "priority mode" been removed?

**Internal**

6. Is `0xa58f` a Fordefi MPC key, and under which policy? Should we move vault ownership to a multisig, and add timelocks to `setPerformanceFee` / `setIsAllocator`?
7. Does Fordefi handle the Zama app flow (EIP-712 decryption, `setOperator`, encrypted inputs)?
8. Harry: does a fund deposit (and option C) fit the Zama incentive agreement?

---

#### **Appendix A: addresses and roles (verified on-chain, 18 Dec 2026)**

| Contract | Address | Type | Admin / notes |
| --- | --- | --- | --- |
| Morpho Vault V2 `re7coUSDC` | `0x181E5738D593CE29CcDC91bC562D45da3c480796` | Morpho V2 | Owner & curator `0xa58f41ddFD3E8e601349DbF5ac0213F614150f0f` (EOA). Allocator `0xE7fB2921…ef14` (EOA bot). Perf fee 10% → `0x93db2e90…923E` (Re7 Labs). Mgmt fee 0. |
| MorphoMarketV1 adapter | `0x47cf94dfb69bF7fd2FEDA78FF0A6a2AcD42fce76` | Adapter | Liquidity adapter; force-deallocate penalty 0 |
| Deposit gate | `0x41D105e98Ac63F19915d26Adb1160866f7A40D93` | WhitelistSendAssetsGate, immutable | roleSetter `0xa58f`. Whitelisters: `0xa58f`, Zama DAO. Whitelisted: deposit batcher only. |
| cUSDC | `0xe978F22157048E5DB8E5d07971376e86671672B2` | ConfidentialWrapper (UUPS), impl `0x2ABad220…87f8` | Owner Zama DAO. Pauser unset. USDC `isBlacklisted` check on. No observers. |
| cre7coUSDC | `0xeFA9c986810E848aB3284dE7D19884E3096CC0E0` | ConfidentialWrapper (UUPS), impl `0xc5FE47D6…ECEA` | Owner Zama DAO. Pauser unset. No observers. Rate 1e12 (6 dp). |
| Deposit batcher | `0xc6C2682Bb5424b0e717d59D13cAd6A24eD183595` | DepositVaultBatcherConfidential, immutable | Owner Zama DAO. minBatchAge 86,280 s. callbackDeadline 43,200 s. |
| Redeem batcher | `0xC00dfeB2aC86128282947336FE81c4a924C6B522` | RedeemVaultBatcherConfidential, immutable | Owner Zama DAO. Same timings. |
| Zama DAO | `0xB6D69D5F334d8B97B194617B53c6aB62f8681Ef3` | Aragon OSx | Executed by Multisig A `0xBc860b6a…a38F` (3-of-6 EOAs) or Multisig B `0xE43c73aA…E66f` (9-of-17). No timelock. |
| ACL | `0xcA2E8f1F656CD25C01F05d0b243Ab1ecd4a8ffb6` | UUPS | Owner DAO. Any one of 15 PauserSet EOAs can pause; only the DAO unpauses. |
| FHEVMExecutor | `0xD82385dADa1ae3E969447f20A3164F6213100e75` | UUPS | Owner DAO |
| KMSVerifier | `0x77627828a55156b04Ac0DC0eb30467f1a552BB03` | UUPS | Owner DAO. **7-of-13** signers. |
| ZAMA token | `0xA12CC123ba206d4031D1c7f6223D1C2Ec249f4f3` | ERC-20 | Admin role: DAO |
| Merkl campaign creator | `0xC2399197cF01546E94EbACAFb0f021423842f979` | EOA (Zama) | Funds both campaigns |

**Vault timelocks:**

| Timelock | Functions |
| --- | --- |
| **Abdicated** (fixed forever) | `setReceiveSharesGate`, `setSendSharesGate`, `setReceiveAssetsGate`, `setAdapterRegistry` |
| 7 days | `setSendAssetsGate`, `addAdapter`, `removeAdapter`, `increaseAbsoluteCap`, `increaseRelativeCap`, `increaseTimelock`, `abdicate` |
| 3 days | `setForceDeallocatePenalty` |
| None | `setIsAllocator`, `setPerformanceFee`, `setManagementFee`, the fee recipients |

`decreaseTimelock` reads 0, but in Vault V2 a decrease waits out the current timelock of the function it targets.

#### **Appendix B: method and sources**

- **Code.** Verified sources from Blockscout for the batcher (including the OZ `BatcherConfidential` base), `ConfidentialWrapper` and `WhitelistSendAssetsGate`. Quotes above are from those files.
- **On-chain reads.** Ethereum mainnet via publicnode and Blockscout (archive) on 18 Dec 2026: vault roles, gates, timelocks, share price history, wrapper and batcher state, the DAO's plugins and thresholds, the KMS threshold, USDC `Blacklisted`/`UnBlacklisted` logs, and decoded batcher and vault events.
- **APIs and internal data.** Morpho API (vault, allocations, rewards), Merkl API (campaigns and recipients), CoinGecko via Knowledge Layer (ZAMA), Slack Vaults Morning Notes (APY history), and Granola (Business Case Review 12 Nov, Research Call 20 Nov).
- **Web sources** (from search extracts; zama.org, l2beat.com and theblock.co could not be opened directly from this environment):
  - [L2BEAT: Zama confidential tokens](https://l2beat.com/privacy/projects/zama-confidential-tokens) for the KMS operators, the 5-of-13 confidentiality threshold, the pause history and priority mode
  - [Zama docs: KMS](https://docs.zama.org/protocol/protocol/overview/kms), [coprocessor](https://docs.zama.org/protocol/protocol/overview/coprocessor), [confidential wrapper](https://docs.zama.org/protocol/protocol-apps/confidential-tokens/confidential-wrapper)
  - [The Block: Circle freeze of cUSDC](https://www.theblock.co/news/markets/2026-05-30-court-ordered-circle-freeze-traps-12-6-million-in-zama-cusdc-contract-amid-overnight-finance-suit-403091), [Zama: freeze lifted](https://www.zama.org/post/the-freeze-on-zamas-cusdc-contract-has-been-lifted-and-all-systems-are-back-to-normal), [Cointelegraph: compliance changes](https://cointelegraph.com/news/zama-tightens-compliance-framework-after-court-ordered-usdc-freeze-reversed)
  - [Zama: confidential DeFi at scale (Merkl rewards)](https://www.zama.org/post/confidential-defi-at-scale), [Zama: confidential vault design](https://www.zama.org/post/private-deposits-into-public-defi-zamas-first-confidential-vault-design)
  - [OpenZeppelin: BatcherConfidential audit](https://www.openzeppelin.com/news/openzeppelin-confidential-contracts-batcherconfidential-and-diff-audit), [Confidential Fungible Token audit](https://www.openzeppelin.com/news/zama-confidential-fungible-token-audit), [Immunefi scope](https://immunefi.com/bug-bounty/zama/scope/)
  - [ethprivacy.tools research](https://ethprivacy.tools/research/), [Coindaro: Feb 2027 ZAMA unlock](https://www.coindaro.com/events/zama-token-unlock-february-2027/)
