# polymarket-manipulation — Novelty screening

**Idea:** Joint text and order-flow detection of prediction-market manipulation on public Polymarket data (gap GM-J5).
*Clarification:* the "text" is Polymarket market comments, linked to the same wallet addresses, plus optionally external social posts and news timestamps. The "order flow" is wallet-level on-chain fills. The target is *manipulation*: price pushing, wash trading, and "manipulation through buzz" (Rasooly & Rozzi). Informed or insider trading is a separate legal and economic object, and much of the existing Polymarket literature is about it.

## Search log

| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API (sort=submittedDate) | `(Polymarket OR Kalshi OR "prediction market(s)") AND (manipulation OR "wash trading" OR insider OR anomal* OR fraud OR sybil)` | 25 | 12: Nechepurenko series (2605.00493, 2605.02286, 2605.02287, 2605.00459, 2604.27041, 2610.00165); Dai/Jia/Yu 2606.31675; Smart et al. 2601.20452; Rasooly & Rozzi 2503.03312; Hindcast 2607.14051; Shen et al. 2606.16852; Rahman et al. SoK 2510.15612 |
| 2 | OpenAlex (from 2024-06-01) | `Polymarket insider trading wash trading manipulation detection wallets` | 11 | 5: Mitts & Ofir (SSRN 7259741); Trzcianowski & Janiszewski (Security & Defence Quarterly 2026); ECGI law WP (insider trading vs manipulation in prediction markets); Fan et al. 2610.36639; Nechepurenko 2605.11640 |
| 3 | arXiv API (relevance) | `(Polymarket OR "prediction market" OR Kalshi OR Manifold) AND (comments OR "social media" OR Twitter OR Reddit OR Telegram OR news OR text) AND (manipulation OR insider OR misinformation OR disinformation OR shill*)` | 240 | 1: ForesightFlow 2605.00493 (most hits were noise from "manifold") |
| 4 | WebSearch-SSRN | `site:papers.ssrn.com Polymarket manipulation OR "wash trading" OR "informed trading" prediction markets detection 2026` | 10 | 3: Nechepurenko 2605.02287; press coverage of the Columbia wash-trading study (Sirolly et al.); press coverage of an "anomalous profit" informed-trading study (not attributed here) |
| 5 | OpenAlex (from 2025-06-01) | `manipulation through buzz prediction market social media sentiment price manipulation detection` | 48 | 0 (social-media signals for crypto/stocks only) |
| 6 | WebSearch-ACM/OpenReview | `site:dl.acm.org OR site:openreview.net prediction market manipulation detection Polymarket wallets graph OR multimodal OR LLM 2026` | 10 | 3: Jia & Sun 2610.34754 (smart money); Rohanifar et al. 2602.05181 (AIES, "prediction laundering"); Jia et al. dataset suite 2604.20421 |
| 7 | OpenAlex (from 2025-06-01), sharper version | `prediction market comments shilling pump and dump trade then comment wallets price impact Polymarket` | 0 | 0 |
| 8 | arXiv API (sort=submittedDate), sharper version | `("pump and dump" OR shilling OR "coordinated inauthentic" OR "manipulation through") AND (multimodal OR text OR "social media" OR Telegram OR comments) AND (trading OR "on-chain" OR "order flow" OR market)` | 13 | 6, all crypto Telegram pump-and-dump: 2610.10149; 2609.01176 (ICWSM'27); 2605.09431 (ICBC'26); 2412.18848; 2204.12929 (SIGMOD'23); 2105.00733 (ACM TOIT) |

The searches used 4 kinds of source: arXiv API, OpenAlex, WebSearch restricted to SSRN, and WebSearch restricted to ACM and OpenReview. Queries 1, 5, 7 and 8 were restricted to recent work.

## Citation traversal

- **ForesightFlow 2605.00493.**
  - Backward references: Kyle (1985); Glosten–Milgrom; Wolfers & Zitzewitz; Mitts & Ofir (SSRN 2026, *From Iran to Taylor Swift: Informed Trading in Prediction Markets*); Political Shocks and Price Discovery (SSRN 6248859). These are all informed-trading or price-discovery work.
  - Forward citations (9): mostly the same author's follow-ups (population-scale leakage 2605.00459, deadline-ILS 2605.02286, order-flow skill 2605.02287), Fan et al. 2610.36639, and a perpetual-futures paper.
  - No text and flow manipulation detector found.
- **Sirolly, Ma, Kanoria, Sethi (SSRN 2025, network-based wash-trading detection), forward citations (24).**
  - Found: Saguillo, Giacomelli, Kiffer (ICAIF 2026 / 2612.13723, profitable signals from public and private information); **Dahlke et al. (JQD:DM 2026), which jointly describes Polymarket *trading, commenting and reacting* across 778k wallets** (trading and commenting "largely decoupled", 90.2% of joint pairs trade-first); Polymarket-v1 Database; several "who profits" and skill papers.
  - Dahlke et al. is the only work linking comments to the same wallets' trades. It is descriptive, not a detector.

## Closest prior work

1. [Network-Based Detection of Wash Trading](https://doi.org/10.2139/ssrn.5714122) (Sirolly, Ma, Kanoria, Sethi; SSRN 2025).
   - What it does: graph-based wash-trading detection applied to Polymarket. Press reported about a quarter of volume as possibly wash trading. Abstract not retrieved; content known from search snippets and press.
   - How it differs: order flow and network only, without text. Wash trading is volume inflation, not price manipulation through buzz.
2. [ForesightFlow: An Information Leakage Score Framework for Prediction Markets](https://arxiv.org/abs/2605.00493) (Nechepurenko; arXiv preprint 2026), and its companions [2605.02286](https://arxiv.org/abs/2605.02286) and [2605.00459](https://arxiv.org/abs/2605.00459).
   - What they do: a real-time information-leakage score aligning wallet order flow with the *public-news timeline*, evaluated on documented Polymarket insider cases (US–Iran 2026 cluster).
   - How they differ: the target is informed or insider trading, not manipulation. News is used only as timestamps, not modelled as text, and comments are not used.
3. [Settlement Manipulation in Prediction Markets](https://arxiv.org/abs/2606.31675) (Dai, Jia, Yu; arXiv preprint 2026).
   - What it does: theory plus evidence that Polymarket 5-minute BTC contracts invited spot-price manipulation at settlement, which disappeared after a design change.
   - How it differs: one mechanism (oracle settlement) and no text.
4. [Electoral Predictions on Polymarket: A Quantitative Description of Trading, Commenting, and Reacting](https://doi.org/10.51685/jqd.2026.011) (Dahlke et al.; Journal of Quantitative Description: Digital Media, 2026).
   - What it does: joins 30.5M trades with 384k comments by wallet across 959 election events.
   - How it differs: descriptive only, with no manipulation detection. It does show that the joined text and flow data can be built from public sources.
5. [Hide-and-Shill: A Reinforcement Learning Framework for Market Manipulation Detection in Symphony](https://arxiv.org/abs/2507.09179) (Shi et al.; arXiv preprint 2025).
   - What it does: MARL detector for *discourse-driven* manipulation (shilling plus on-chain) in DeFi.
   - How it differs: it is in DeFi tokens, not prediction markets. It is the methodological precedent for jointly modelling text and flow.

Also relevant:
- [How manipulable are prediction markets?](https://arxiv.org/abs/2503.03312) (Rasooly & Rozzi 2025): field experiments that call for studying "manipulation through buzz".
- [Manipulation in Prediction Markets: An Agent-based Modeling Experiment](https://arxiv.org/abs/2601.20452) (Smart et al. 2026).
- [Capital flows and blockchain forensics on decentralised prediction markets…](https://doi.org/10.35467/sdq/240535) (Trzcianowski & Janiszewski 2026): qualitative forensics of 6 episodes. It concludes that public data alone "does not separate informed from ordinary trading".
- Crypto Telegram pump-and-dump detectors that combine text and trades: [La Morgia et al., ACM TOIT 2023](https://arxiv.org/abs/2105.00733); [Hu et al., SIGMOD'23](https://arxiv.org/abs/2204.12929); [Moura et al., ICWSM'27](https://arxiv.org/abs/2609.01176).

## Delta statement

No paper builds a *detector* for prediction-market manipulation that fuses wallet-linked Polymarket comments, or other text, with the same wallets' order flow. Existing Polymarket work is flow- or network-only (wash trading, insider and leakage scores, smart money), single-mechanism (settlement), or descriptive (Dahlke et al.). Text-and-trade manipulation detection exists for crypto pump-and-dumps, but not for prediction markets.

## Verdict: INCREMENTAL

The data object (Polymarket wallets plus comments) and the method family (fusing text and flow) both exist: Dahlke et al. for the data, crypto pump-and-dump detectors and Hide-and-Shill for the method. The Polymarket surveillance space is very crowded in 2026: at least six Nechepurenko papers, Mitts & Ofir, Sirolly et al., Saguillo et al. at ICAIF'26, Jia & Sun on smart money, and Dai/Jia/Yu. A generic "multimodal Polymarket anomaly detector" will look like a combination of known parts. The biggest weakness is **ground truth**: there are very few confirmed *manipulation* labels, as opposed to insider cases.

**Sharper version (medium novelty; could be NOVEL):** *"Trade-then-talk" — causal detection of comment-assisted price pushing on Polymarket.*
- Find wallets that take a position, then post directional comments, then sell into the subsequent move.
- Estimate the *causal* price and order-flow effect of those comments on other wallets. Use a within-market event study with matched non-commenting positions and a placebo of comments from wallets without positions.
- Report calibrated, false-discovery-controlled flags (e-BH across markets) rather than AUROC on injected anomalies.

Extra queries 7 and 8 found nothing on prediction markets. Dahlke et al.'s finding that 90% of joint trade–comment pairs are trade-first makes the pattern frequent enough to study. The causal-effect estimate gives a result even without manipulation labels.

## Feasibility

- **Data:**
  - Polymarket-v1 (HF `TimeSeventeen/Polymarket-v1`, per verified [2606.04217](https://arxiv.org/abs/2606.04217)). It does **not** include comments: a full-text grep found no mention of comments.
  - The Jia et al. suite ([2604.20421](https://arxiv.org/abs/2604.20421), polymonitor.club) does not appear to include comments either.
  - Comments must be pulled from Polymarket's public API, as Dahlke et al. did. The Polymarket API host was not reachable from this sandbox, so how far back comments can be retrieved is **not checked**. Check this first; it is the key go/no-go.
  - On-chain fills on Polygon are public.
- **Compute:** a single consumer GPU is enough for a small text encoder or LLM-based labelling of comment stance; the rest is CPU.
- **Effort:** about 5–6 person-months.
- **Skills gap:** wallet-level on-chain data engineering, event-study causal inference, multiple-testing control, and stance classification. These are all learnable.
- **Ethics:** naming individual wallets requires care.
- **Main risks:** comment history may be incomplete; the effect sizes of comments on price may be tiny; there are no manipulation labels.
- **Feasibility score: 3/5.**

## Venue fit

The KDD Applied Data Science track, CIKM (applied), or WWW/ICWSM (comments plus markets is a web-science topic). ICAIF is the best fit for the finance framing. ACL or EMNLP only if the text model (stance and persuasion in comments) is the central contribution.
