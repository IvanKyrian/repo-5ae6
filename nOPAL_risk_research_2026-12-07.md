# nOPAL / BlackOpal: research on Evgeny's three risk points

Prepared 7 Dec 2026. Sources: the BlackOpal data room (LiquidStone II VDR, docs dated Nov 2025 to Jan 2026), our Granola notes (Oct 8 and Nov 26 syncs), Slack, and public press. Web pages could only be read through search summaries because direct page fetches are blocked in this environment, so check the key articles before quoting them externally.

---

## TL;DR

1. **The most likely match for the "issuer linked to a group under administration" is Wealth Money (WMoney).** It is one of the two originators BlackOpal's data room names for LS2. EntrePay (Grupo Entre) bought control of Wealth Money in 2023 for R$10m. On **27 Mar 2026 the BCB put EntrePay, Acqio (an acquirer) and Octa SCD into extrajudicial liquidation** (liquidator: Cassio Haig Vartanian). The Federal Police are investigating EntrePay's links to Banco Master and Vorcaro (Operação Compliance Zero), and changes to card-receivables FIDCs where EntrePay was the main originator (Garson, Garson Card, Rover, Moriah/Sinai). We missed this in our analysis. We have not yet confirmed that EntrePay still controlled Wealth Money in 2026, so we need to ask.
2. **The concentration point likely holds for LS2, whatever "first vehicle" means.** The data room describes the Brazil book as a "dual-platform approach" built on **Alinha + Wealth Money**. If one of those two sits inside a liquidated group, then the "90% in top 2" point and the administration point are the same issue. My earlier "first vehicle = LSI" read was too generous: LS1 was UAE-only and used a single partner (Klub/Noon).
3. **Point 3 is worse than I said in Slack.** Resolution 522 does make the schemes the settlement backstop of last resort. But I can't find any public court decision ordering Visa or Mastercard to pay. The only real tests, Will Bank (Master group, liquidated 21 Jan 2026) and Fictor (RJ filed 1 Feb 2026), have left roughly R$5bn unpaid. Mastercard paid the à-vista/D28 part and is disputing the instalment half (~R$2.5bn). Reports up to around Sep 2026 still show no ruling. **I need to re-check the source for the court order I cited before we rely on it.**
4. **Royce's question: yes.** When a link in the chain fails (issuer, acquirer or sub-acquirer), cash can be stuck for months. The Will Bank instalment flows have been unresolved for about 10 months. After EntrePay was liquidated, card FIDCs holding R$500m+ (Garson Crédito, Garson Card, Redwood CC) gated redemptions. That is a timing risk and possibly a loss risk, not just a headline risk.

---

## 1. Who BlackOpal is actually exposed to (from the data room)

The originator lists don't agree across documents:

| Document | Originators named |
|---|---|
| 2.d Securitization & Credit Originators Profiles | **Alinha, Wealth Money** ("dual-platform approach") |
| 1.g FAQs | Capital Empreendedor, Wealth Money, Alinha |
| 5.d Loan Origination Overview | Capital Empreendedor, Velo platform |
| Signed MOUs (Sept 2025, all non-binding) | WMoney (CNPJ 38.448.901/0001-13), Capital Empreendedor (21.261.858/0001-80), Mar Aberto Fomento Comercial (57.915.067/0001-73), Its Pay (54.150.395/0001-38, which also handles **FX/NDF hedging**) |

What stands out:
- **Wealth Money is misdescribed.** The data room calls it a "direct lending institution authorized by the Central Bank of Brazil". The MOU names it "Wealth Money Tecnologia e **Correspondente Bancário** Ltda". Public sources describe it as a P2P lending platform acting as a banking correspondent, controlled by EntrePay since 2023 and set up to "create FIDCs backed by card receivables". It is not a licensed lender.
- **Alinha has no MOU in the data room and no public footprint I could find.** Its merchant count is also inconsistent: "2,000+ restaurants and bars" in one place, "8,000+ active SME merchants" in the same document.
- **Mar Aberto is a factoring company (fomento comercial), not BCB-regulated.** Its CNPJ series suggests it was registered recently (around late 2024). It also acts as servicer under its MOU, so collections pass through its accounts.
- **Its Pay Ltda is listed at a residential apartment address (Apt 82, Vila Mariana).** No public footprint, and it is named to "execute and manage" the NDF hedges. A Ltda can't be an NDF counterparty, so we need the actual bank counterparties and ISDA/CGD documents.
- **The "Visa/Mastercard are the counterparty (AA+)" framing is misleading.** In Brazil the debtor on a merchant's card receivable is the acquirer or sub-acquirer. The scheme is only the backstop for settlement, which is exactly what is being contested in the Will Bank case. Wealth Money's model is financing **sub-acquirers**, and that is the weakest link in the chain.
- **The Brazil data sample (4.c) doesn't match the marketing.** It has a single lender ID, repayment schedules of 3 to 6 monthly instalments (out to Dec 2025/Jan 2026, not "45-day average"), and dates in Jun to Jul 2025, before the MOUs (Sep 2025) and before LS2 launched. Whose book is it?
- **The track record is UAE-only.** LS1 ran Jan to Aug 2025 with one partner (Klub/Noon) and about 150 transactions. The 0% default and Baa3 claims carry no Brazil history.

Governance points from our own notes:
- The fund manager was replaced in October.
- The administrator changed.
- There is still no audit; it has moved to a full-year audit.
- The first administrator attestation was only "targeted for next week" on 26 Nov.
- The FAQ states capacity of US$50m against AUM that peaked at $123m and is now about $105m.
- Plume flagged slow DD responses in April.

Our exposure: 87.7% of the limit base on a look-through basis (Kamino net, Aerie, nALPHA), 1.66% above the 3% limit as of 1 Dec (#portfolio-liquidity).

## 2. "Group under administration / card securitization investigations": candidates

**EntrePay group (Grupo Entre), strongest match**
- BCB extrajudicial liquidation of EntrePay IP, Acqio Adquirência IP and Octa SCD on 27 Mar 2026. The legal reference date is 26 Jan 2026. Controllers' assets are frozen, and there is no FGC cover.
- Merchant payout delays (atraso de repasses) predated the liquidation; reports put them around R$2.5bn. Banco do Nordeste terminated its contract in March.
- The PF is investigating links to Banco Master. Vorcaro (in custody since 4 Mar under Compliance Zero) is suspected of being a hidden owner. The CVM is reviewing suspected fraud involving Entre, Master and Viking Participações. The BCB rejected a R$21.3m settlement offer.
- Card FIDCs with EntrePay as the main originator (Garson, Garson Card, Redwood CC; R$500m+) suspended redemptions. Mercado Bitcoin's fixed-income products were also hit.
- **Link to BlackOpal: Wealth Money, acquired by EntrePay in 2023.**

**Fictor group, possible alternative**
- Filed for judicial recovery (RJ) on 1 Feb 2026 with about R$4.2bn declared debt. The court-appointed administrator has since asked for bankruptcy after a R$4.3bn asset freeze. Fictor tried to buy Banco Master.
- Fictor Pay issued business cards. Amex and Mastercard stopped passing funds to acquirers after the filing.
- I found no link to BlackOpal, but it is an "issuer" in the literal sense. Ask BlackOpal for any issuer exposure to Will/Fictor-type names.

**Will Bank (Master group).** A card issuer liquidated on 21 Jan 2026, and the test case for Resolution 522 (see below).

## 3. Resolution BCB 522 and "one precedent"

- **What it does.** Published 10 Nov 2025, amending Res. 150/2021. The scheme (instituidor) is responsible for settling every transaction through to the recipient, using **its own resources** in a "situação extrema", meaning when risk mechanisms fail on a participant's default. Chargebacks are excepted. Sub-acquirers must join centralized settlement, and schemes can't push sub-acquirer risk monitoring onto acquirers. There was a 180-day adaptation period, during which Res. 150 applied, so it took full effect around May 2026. That supports "mid-2026".
- **In practice.** For Will Bank, Mastercard paid the D28/à-vista flows (about half) and argues it only owed bills due in the month after the liquidation. Acquirers argue that under 522 Mastercard owes the full amount. Mastercard offered a 50/50 split, which acquirers rejected. Roughly R$2.5bn remains disputed. Searches up to about Sep 2026 found **no court ruling**, only expectations that the dispute would end up in court and a request for the BCB to weigh in. Separately, the TJ-SP froze Fictor assets for Orbitall's R$150m guarantee claim, which is not a scheme payment order.
- **Implication.** The guarantee is real on paper but untested in court, and slow in practice. A failure in the chain can mean months of trapped cash even if we are made whole in the end.

## 4. Suggested questions for BlackOpal (citing public news, not "someone told us")

1. Current and 12-month history of outstanding receivables by **originator**, by **acquirer/sub-acquirer (the paying entity)** and by **issuer/scheme**, with top-5 concentrations.
2. Is Wealth Money still controlled by EntrePay/Grupo Entre? What was your exposure to WMoney-originated receivables, and to any receivable payable by EntrePay, Acqio or Octa, on 26 Jan 2026 and 27 Mar 2026 (BCB liquidation)? Were any payments delayed or written down, and how was NAV treated?
3. Any exposure to receivables tied to Will Bank or Fictor/Fictor Pay transactions, especially unpaid instalment flows? How was it marked?
4. Under Res. 522 and the Will Bank precedent, how do you value receivables where the scheme backstop is disputed? Is there a reserve?
5. Who exactly is the NDF counterparty (bank names)? What is Its Pay's role and licence? Please share the hedge confirmations.
6. Alinha: legal entity, CNPJ, contract (no MOU in the VDR), and share of the book.
7. Reconcile the 4.c Brazil sample (6-month instalment schedules, a single lender, pre-launch dates) with the "45-day average tenor" claim.
8. Audit timeline, the new administrator's attestation, and the name of the replacement fund manager.

## 5. Corrections to my 8:33 Slack reply

- Points 1 and 2 are more likely about LS2's Brazil originators than about LS1. Wealth Money and EntrePay look like a real hit.
- Point 3: I can't verify the court order I described. Publicly, the Will Bank case still looks unresolved.

## Sources

- Data room: 2.d Securitization & Credit Originators Profiles; 1.c Investment Memo; 1.g FAQs; 5.d Loan Origination; 4.a/4.b/4.c track record and data; MOUs (WMoney, Mar Aberto, Capital Empreendedor, Its Pay).
- [EntrePay compra Wealth Money (Finsiders)](https://finsidersbrasil.com.br/negocios-em-fintechs/entrepay-compra-wealth-money-fintech-de-emprestimos-p2p/) · [TI Inside](https://tiinside.com.br/21/07/2023/entrepay-compra-a-wealth-money-por-r-10-milhoes/) · [Wealth Money in card receivables](https://jprevistas.com/2023/11/21/wealth-money-start-up-de-emprestimos-p2p-estreia-no-mercado-de-recebiveis-de-cartoes-de-credito/)
- [BC decreta liquidação da Entrepay (Diário do Comércio)](https://diariodocomercio.com.br/financas/bc-decreta-liquidacao-extrajudicial-de-instituicoes-do-conglomerado-entrepay/) · [JB](https://www.jb.com.br/economia/2026/03/1059110-bc-decreta-liquidacao-extrajudicial-de-instituicoes-da-entrepay.html) · [Finsiders](https://finsidersbrasil.com.br/regulamentacao/entrepay-acqio-e-octa-sao-liquidadas-pelo-bc/) · [Quem é a Entrepay (Finsiders)](https://finsidersbrasil.com.br/noticias-sobre-fintechs/quem-e-a-entrepay-a-fintech-suspeita-de-vinculo-com-o-banco-master/) · [PF investiga (Rondoniaovivo)](https://www.rondoniaovivo.com/noticia/brasilemundo/2026/03/30/entrepay-policia-federal-investiga-relacao-do-master-com-empresa-que-nao-pagou-lojistas.html) · [FIDCs travam R$500 mi (Let's Money)](https://www.letsmoney.com.br/noticias/entrepay-fidcs-garson-redwood-resgates-500-milhoes/) · [Problemas da EntrePay](https://www.televendasecobranca.com.br/credito/os-problemas-da-entrepay-atraso-de-repasses-a-lojistas-mudancas-em-fidcs-e-operacoes-policiais-179015/) · [Livecoins / Mercado Bitcoin](https://livecoins.com.br/clientes-que-investem-na-renda-fixa-do-mercado-bitcoin-enfrentam-problemas-com-liquidacao-da-entrepay-pelo-banco-central-do-brasil-que-pode-ter-vorcaro-como-socio-oculto-e-nao-conta-com-fgc/)
- [Res. BCB 522 (LegisWeb)](https://www.legisweb.com.br/legislacao/?id=486238) · [Chambers](https://chambers.com/articles/banco-central-altera-regras-sobre-gerenciamento-de-riscos-dos-arranjos-de-pagamentos-do-spb) · [Quem paga se o emissor falha (Finsiders)](https://finsidersbrasil.com.br/congresso-abipag-2026/quem-paga-a-conta-se-o-emissor-do-cartao-falha/) · [Novas regras (Finsiders)](https://finsidersbrasil.com.br/pagamentos/novas-regras-bc-arranjos-pagamento-bandeiras-de-cartao/)
- [Will Bank: Brazil Journal](https://braziljournal.com/a-polemica-fatura-dos-cartoes-do-will-bank) · [Bloomberg Línea](https://www.bloomberglinea.com.br/negocios/mastercard-propoe-plano-para-compensar-estragos-do-will-bank-dizem-fontes/) · [Times Brasil](https://timesbrasil.com.br/empresas-e-negocios/financas/calote-will-bank-bandeiras-maquininhas-5-bi/) · [Terra](https://www.terra.com.br/economia/liquidacao-do-will-bank-abre-disputa-bilionaria-entre-mastercard-e-empresas-de-maquininhas,186bc75fa03bc0a144ad8b9e3bace7c6t124pumy.html) · [Caso Will pode ir à Justiça](https://usmoney.com.br/caso-will-pode-levar-adquirentes-a-justica-contra-mastercard/)
- [Fictor RJ (CNN Brasil)](https://www.cnnbrasil.com.br/economia/money/macroeconomia/justica-aceita-recuperacao-judicial-da-fictor-que-tentou-comprar-o-master/) · [Administrador pede falência (Times Brasil)](https://timesbrasil.com.br/brasil/grupo-fictor-administrador-judicial-pede-falencia-e-suspensao-da-assembleia-de-credores-apos-bloqueio-de-r-43-bilhoes-em-ativos/) · [Mastercard e Amex vs maquininhas (Plox)](https://plox.com.br/noticia/12/02/2026/mastercard-american-express-disputa-maquininhas-calotes-will-bank-fictor)
- [Bybit nOPAL listing](https://www.bybit.com/en/press/post/bybit-makes-institutional-grade-assets-accessible-expanding-rwa-earn-with-nopal-plumes-blackopal-vault-bbe75a67fc0f4f4d61b) · [Plume nOPAL on Pendle](https://www.plume.org/blog/nopal-is-now-live-on-pendle-fixed-yield-backed-by-brazilian-credit-card-receivables)
