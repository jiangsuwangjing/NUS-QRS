# llm-monoculture-event-study — Novelty screening

**Idea:** Identify LLM-induced correlated trading from many LLM outages and model-release events (multi-event design) (gap GM-J2).
*Clarification:* the outcome is correlated behaviour: cross-asset return and order-flow comovement, order-imbalance synchronisation, crowding. It is not volume, liquidity or price impact. The identifying variation is pooled across many provider outages (OpenAI, Anthropic, Google, etc.) and model launches, instead of the single GPT-4 date used by the Consensus Trap.

## Search log

| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `all:outage AND (all:ChatGPT OR all:LLM OR all:"generative AI") AND (all:trading OR all:market OR all:investors)` (relevance) | 4 | 1: Wu, AIDA outage registry 2611.01656 |
| 2 | OpenAlex | `ChatGPT outage trading investors natural experiment` (from 2023-01-01) | 407 | 5: Cheng et al. JAE 2025; Bandyopadhyay & Li SSRN 7551179 (= arXiv 2610.01897); Artrip & Lee SSRN 7482799; Gen-AI and retail processing of earnings news SSRN 6814304; Paul (Research Square 2026) |
| 3 | WebSearch-SSRN | `site:papers.ssrn.com generative AI outage herding comovement correlated trading` | 10 | 3: **He (2026), "When ChatGPT Stops Talking", Bank of Finland conference PDF**; Meng & Chen 2604.03272 (AI disclosures and fund comovement); Hansen & Lee 2510.01451 |
| 4 | WebSearch | `"Shared Models, Selective Trading, and Order Flow" Bandyopadhyay Li` | 10 | 1: arXiv 2610.01897 (simulated LLM agents, not real markets) |
| 5 | arXiv API (sort=submittedDate) | `("generative AI" OR LLM OR ChatGPT) AND (comovement OR herding OR "correlated trading" OR crowding OR monoculture) AND (cat:q-fin.* OR cat:econ.*)` | 17 | 3: Consensus Trap 2612.05866; Hansen & Lee 2510.01451; Ballestero et al. 2604.09502 |
| 6 | OpenAlex (from 2025-06-01) | `AI outages comovement herding synchronization trading LLM release event study` | 3 | 0 (surveys only) |
| 7 | OpenAlex (from 2025-06-01) | `ChatGPT outage cryptocurrency comovement synchronicity order flow` | 0 | 0 |
| 8 | Semantic Scholar | `LLM outage event study correlated trading herding` | HTTP 429 | n/a (rate-limited) |
| 9 | WebSearch | `LLM model release announcements event study stock comovement OR "trading synchronization" OR herding OpenAI Anthropic Gemini outages multiple providers` | 10 | 2: He (2026) again; CXO Advisory summary of LLM-outage studies |
| 10 | arXiv API (sort=submittedDate) | `(all:outage OR all:"service disruption" OR all:downtime) AND (all:"language model" OR all:ChatGPT OR all:OpenAI OR all:Anthropic) AND (all:returns OR all:volatility OR all:liquidity OR all:crypto)` | 4 | 1: AIDA 2611.01656 |
| 11 | OpenAlex (from 2025-01-01), sharper version | `wallet-level on-chain traders AI outage decentralized exchange trading behavior generative AI dependence` | 6 | 1: AIDA |
| 12 | arXiv API (sort=submittedDate), sharper version | `(wallet OR address OR "on-chain") AND (outage OR ChatGPT OR "AI agent" OR "LLM agent") AND (DEX OR Uniswap OR Polymarket OR "decentralized exchange")` | 10 | 0 directly (2609.17897 on AI agents and MEV is tangential) |
| 13 | WebFetch (He 2026 PDF, Bank of Finland conference page) | design details: events, outcomes, limitations | 1 | 1: killing paper confirmed |

The searches used 6 kinds of source: arXiv API, OpenAlex, Semantic Scholar (failed), general WebSearch, WebSearch restricted to SSRN, and WebFetch. Queries 5, 6, 7, 10, 11 and 12 were restricted to recent work.

## Citation traversal

- **Cheng, Lin, Zhao (JAE 2025), forward citations** (OpenAlex, 80 citing works, newest first). This found the killing paper **He (2026), SSRN 6350140**. It also found more outage designs: Paydarzarnaghi & Rakowski (FRL 2026, OpenAI outages); Chang, Dong, Martin, Zhou (JAR 2026, where outages reduce retail–AI alignment); and AIDA 2611.01656. Synchronicity-type outcomes appear in Su, Wang, Jia (FRL 2026), "Retail investor AI usage, investor attention, and stock price synchronicity: evidence from China". That paper is title-level only; its design was not checked. A comovement study of GenAI disclosure in China (RIBAF 2026) also appeared and is not outage-based. Shared Models (2610.01897) is simulated.
- **He (2026), forward citations** (OpenAlex): 0 so far.
- **AIDA 2611.01656, backward references**: the outage literature is Cheng et al. 2025; Chang et al. 2026; Paydarzarnaghi & Rakowski 2026; Cao, Wang, Yang (SSRN 6885378, crypto liquidity, ChatGPT outages); and Wang & Zhang (SSRN 7300331, crypto price impact). AIDA itself notes that "existing event studies have relied on one or two providers". None of these measures cross-provider comovement. The closer work is He (2026).

## Closest prior work

1. [When ChatGPT Stops Talking: GenAI-induced Retail Herding and Systematic Risk](https://doi.org/10.2139/ssrn.6350140) (Xiaoxue He; SSRN working paper 2026, presented at the BoF/ESRB conference, June 2026).
   - What it does: uses **21 ChatGPT outages** (2023–24) on US stocks at 5-minute frequency, with TAQ retail order imbalance. It measures SYNCH synchronicity, PCA variance shares of returns *and order imbalance*, and opinion divergence. It finds that ChatGPT availability **synchronises retail beliefs and trades** and aggregates idiosyncratic noise into systematic risk.
   - How it differs: one provider only (the author could not get Gemini/Claude incident histories), no model-release events, US equities only, and no account-level data. **This is the core claim of the candidate.**
2. [Does generative AI facilitate investor trading? Early evidence from ChatGPT outages](https://doi.org/10.1016/j.jacceco.2025.101821) (Cheng, Lin, Zhao; Journal of Accounting and Economics, 2025).
   - What it does: ChatGPT outages as a natural experiment; volume, price impact and variance fall during outages.
   - How it differs: outcomes are levels (volume, informativeness), not correlation.
3. [AIDA: An AI Outage Registry with Evidence from On-Chain MEV](https://arxiv.org/abs/2611.01656) (Wenbin Wu; arXiv preprint, Nov 2026).
   - What it does: releases a **multi-vendor registry of 5,868 incidents across 30 providers**, including 709 foundation-model disruptions. It pairs the registry with address-level Ethereum and Base MEV data: outages stall new bot deployment, while deployed bots keep trading.
   - How it differs: the outcome is software deployment and MEV execution, not correlated positioning. It already provides the multi-provider event set this candidate would need.
4. [Generative AI Service Outages and Price Impact in Cryptocurrency Markets](https://doi.org/10.2139/ssrn.7300331) (Wang & Zhang; SSRN 2026) and [Does Generative AI Enhance Liquidity of Cryptocurrency Markets? Theory and Evidence from ChatGPT Outages](https://doi.org/10.2139/ssrn.6885378) (Cao, Wang, Yang; SSRN 2026).
   - What they do: outage designs in 24/7 crypto, with price impact and liquidity as outcomes. Both are title-level only; abstracts were not retrieved.
   - How they differ: they do not measure comovement, as far as their titles show.
5. [AI Democratization and Trading Inequality](https://doi.org/10.1111/1475-679x.70063) (Chang, Dong, Martin, Zhou; Journal of Accounting Research, 2026).
   - What it does: retail trading aligns with AI-extracted earnings-call sentiment after ChatGPT, and "exogenous outages reduce the alignment".
   - How it differs: alignment with an AI signal rather than cross-trader synchronisation, and only one provider.

Also relevant: [The Consensus Trap](https://arxiv.org/abs/2612.05866) (Yang; arXiv 2026) uses a single GPT-4-launch shock for crypto crowding.

## Delta statement

What is left after He (2026) is (i) **multi-provider** outage and model-release identification, using the now-public AIDA registry, (ii) **24/7 crypto or on-chain** markets, and (iii) **wallet-level** rather than aggregate synchronisation. None of the papers above measures order-flow comovement across many providers' outages. These are extensions of an existing design and finding, not a new question.

## Verdict: TAKEN

He (2026) already identifies LLM-induced synchronised (correlated) trading in real markets from many (21) outages, using order-imbalance PCA and synchronicity. At least five other outage event studies (Cheng et al. JAE 2025; Paydarzarnaghi & Rakowski FRL 2026; Chang et al. JAR 2026; Cao/Wang/Yang 2026; Wang & Zhang 2026) cover the level outcomes, and AIDA (2611.01656) has released the multi-vendor event registry. Multi-provider plus crypto is a robustness extension that a finance referee would call incremental.

**Sharper version (medium-low novelty, INCREMENTAL at best):** use provider-specific outages from AIDA to classify *individual on-chain wallets* (DEX or Polymarket) as dependent on LLM provider *k*, from the drop in their activity during *k*'s outages. Then test whether wallets dependent on the same provider co-trade more (same direction, same block window) than matched wallets dependent on a different provider or on none. This targets He's stated limitation ("no account-level trades… single platform"). Extra queries 11 and 12 found no such paper. However, AIDA already runs address-level outage panels on-chain, so the scoop risk is high and the contribution is mostly econometric.

## Feasibility

- **Data:**
  - AIDA registry: per 2611.01656, at https://huggingface.co/datasets/venvoo/aida with replication code at https://github.com/dthinkr/agentic-mev. These links are taken from the verified paper; the hosts could not be reached from this sandbox.
  - Ethereum and Base swaps: Google BigQuery public crypto datasets, or Dune. Not checked here.
  - Binance public trade dumps (data.binance.vision). Host blocked in the sandbox; not checked.
  - Polymarket-v1 (HF `TimeSeventeen/Polymarket-v1`, per verified 2606.04217).
  - Replicating He-style equity results needs TAQ, CRSP and Compustat: **[WRDS]**.
- **Compute:** CPU and SQL only; the GPU is irrelevant.
- **Effort:** about 4–6 person-months for the sharper wallet-level version, mostly data engineering on wallet heuristics.
- **Skills gap:** event-study and staggered-DiD econometrics, clustered inference with overlapping events, and on-chain data engineering. CFA L1 helps little here.
- **Main risk:** weak or null effects. Outages during active trading hours are short, and attributing a wallet to an LLM user is noisy. Scoop risk from finance groups is high.
- **Feasibility score: 3/5** for the sharper version; 4/5 for a replication-style extension, which has low publishability.

## Venue fit

As an ML venue paper it is a weak fit. The plausible venues are the KDD Applied Data Science track (on-chain measurement), ICAIF, or WWW (web/crypto measurement). The natural home is a finance or accounting journal, where He (2026) and Cheng et al. (2025) already sit, and that venue is hard for a solo undergraduate.
