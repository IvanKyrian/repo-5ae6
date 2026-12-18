# Re7 Confidential Ondo USDC via Zama: mechanism and risk review (Dec 2026)

- `report.md`: full write-up (Notion format). It covers how the Zama confidential route works, where the 12% comes from and how much our size dilutes it, the extra risks (Zama admin and upgrades, KMS liveness, privacy, OPSEC, compliance, related party), options and open questions.
- `slack.md`: TL;DR for the channel.

Everything was checked on 18 Dec 2026 against verified contract source code (Blockscout), on-chain reads on Ethereum mainnet, the Morpho and Merkl APIs, and internal Slack and Granola notes. Web claims were taken from search extracts and are cited in Appendix B of the report.

Key addresses:

| Contract | Address |
| --- | --- |
| Vault (`re7coUSDC`) | `0x181E5738D593CE29CcDC91bC562D45da3c480796` |
| cUSDC | `0xe978F22157048E5DB8E5d07971376e86671672B2` |
| cre7coUSDC | `0xeFA9c986810E848aB3284dE7D19884E3096CC0E0` |
| Deposit batcher | `0xc6C2682Bb5424b0e717d59D13cAd6A24eD183595` |
| Redeem batcher | `0xC00dfeB2aC86128282947336FE81c4a924C6B522` |
| Zama DAO | `0xB6D69D5F334d8B97B194617B53c6aB62f8681Ef3` |
