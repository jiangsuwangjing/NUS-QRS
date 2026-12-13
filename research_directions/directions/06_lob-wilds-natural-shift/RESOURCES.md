# Resources — LOB-WILDS: Cause-Labelled Shifts in Crypto Limit-Order-Book Forecasting, with Tick-Rule Natural Experiments

*Direction 06 of 10. A self-contained resource pack for whoever carries out this direction. Generated 2026-12-13 from
every file written for this idea in Phases 1–7 (landscape, screening, deep dive, review, verification).*

**Pitch.** A free crypto LOB benchmark whose test splits are labelled by shift *cause*: product (Bybit perp↔spot), venue (Bybit↔Hyperliquid), and dated tick-size rule changes analysed as DiD on the *oracle-refit-minus-frozen* gap, plus a null control. It scores 5 forecasters and 4 adaptation families under proper scoring rules.

**Start here:** [proposal.md](proposal.md) (plan, method, evaluation, timeline) → [review.md](review.md) (what a hostile
reviewer attacked and how the plan changed) → [related_work.md](related_work.md) (annotated closest work) →
[novelty_check.md](novelty_check.md) (search logs you can re-run, Phase 7 citation audit) → [references.bib](references.bib).

Contents: 1. Reading list · 2. Closest prior work · 3. Datasets · 4. Code repositories · 5. Venues and deadlines ·
6. All papers cited in this direction (60) · 7. More papers found while screening this idea (5) · 8. Wider
context · 9. Tools for keeping the literature current · 10. Open checks before starting

## 1. Reading list and skills (in reading order)

Skills: compiled order-book reconstruction; DiD with placebo inference; label-shift correction; TTA; block bootstrap; datasheets.

1. Koh et al., *WILDS* ([2012.07421](https://arxiv.org/abs/2012.07421)).
2. Cao et al., *DSLOB* ([2211.11513](https://arxiv.org/abs/2211.11513)).
3. Prata et al., *LOBCAST* ([2308.01915](https://arxiv.org/abs/2308.01915)).
4. Briola et al., *microstructural guide* ([QF 2025](https://doi.org/10.1080/14697688.2025.2522911)).
5. Dyhrberg, Foley & Svec ([JFQA](https://doi.org/10.1017/S0022109022001077)): crypto tick-size effects.
6. Albers et al., Hyperliquid L4 ([Zenodo](https://doi.org/10.5281/zenodo.18184441)).
7. Berti & Kasneci, *TLOB* ([2502.15757](https://arxiv.org/abs/2502.15757)).
8. Kolm, Turiel & Westray, *Deep OFI* ([Math. Finance 2023](https://doi.org/10.1111/mafi.12413)).
9. Mulyawan, Ma & Cong ([ICAIF 2026](https://doi.org/10.1145/3858063.3858710)): recovery fraction.
10. Manoharan & Kanniainen, OSF dzkv7 ([10.17605/osf.io/dzkv7](https://doi.org/10.17605/osf.io/dzkv7)).

## 2. Closest prior work (novelty delta)

These are the papers a reviewer will compare you against. Re-check them for new versions before submitting.

| | Real data | Shift cause labelled | Dated rule events (DiD) | Breakage vs predictability separated | Adaptation scored | Redistributable |
|---|---|---|---|---|---|---|
| DSLOB (2211.11513) | ✗ (ABIDES) | ✓ synthetic | ✗ | ✗ | ✗ | ✓ |
| LOBCAST (AI Rev 2024) | ✓ equities | ✗ | ✗ | ✗ | ✗ | ✗ |
| OSF dzkv7 (2026 reg.) | ✓ FI-2010 + Kraken | equity→crypto only | ✗ (cross-sectional tick) | ✗ | ✗ | partial |
| Mulyawan et al. (ICAIF'26) | ✓ crypto | time only | ✗ | partial (oracle refit) | ✓ freeze/condition/refit | ? |
| Hyperliquid L4 (Zenodo 2026) | ✓ | ✗ (dataset only) | ✗ | ✗ | ✗ | ✓ CC-BY |
| **LOB-WILDS (this)** | ✓ | ✓ (3 causes + null) | ✓ placebo + pre-reg. MDE | ✓ | ✓ (4 families, 3 tiers) | ✓ hosted HL slice + Bybit loaders |

## 3. Datasets

Copied from the proposal. "Link checked" notes come from alex's machine (2026-12-12/13); the cloud sandbox could not
open data hosts.

Links checked 2026-12-12/13 (`curl -sIL`, archive listings, Zenodo API). Access: free.
- **Bybit order-book archive (core):** [quote-saver.bycsi.com/orderbook/](https://quote-saver.bycsi.com/orderbook/). **OK.**
  - `linear/`: 2,160 symbols; BTCUSDT `ob500` from 2023-01-18, `ob200` from 2025-08-21, through 2026-12-11. Zips are 88–278 MB/day for BTC.
  - `spot/`: 879 symbols; BTCUSDT from 2025-04-29.
  - JSON `snapshot`/`delta` lines; the depth change matches Bybit's 21 Aug 2025 API notice.
  - Trades: [public.bybit.com/trading/](https://public.bybit.com/). **OK.**
  - **Licence [unverified]:** Bybit's ToS page (fetched 2026-12-13) is JS-rendered with no extractable text. Week 1: request written terms from Bybit API support; until then release loaders, SHA-256 manifests and feature *code* only.
- **Hyperliquid L4 (S2, hosted component):** [Zenodo 18184441](https://doi.org/10.5281/zenodo.18184441), Albers et al., published 2026-03-25, **CC-BY-4.0**.
  - `book_diffs_202512.tar` is 49.6 GB (BTC/ETH/SOL, Dec 2025).
  - Trades cover 250+ perps, Oct 2025–Jan 2026.
  - Derived features will be hosted on Zenodo with a datasheet.
- **Binance** ([data.binance.vision](https://data.binance.vision/)): 30 s depth bands only, no full L2; licence unstated; optional coarse check of the 2025-12-22 event.
- **Event catalogue:**
  - Bybit spot tick changes on 2025-05-29, 2025-06-19 and 2025-11-17 (seen in a search result of the Bybit API Telegram relay); pair lists [unverified].
  - Bybit perp events: not yet found.
  - Binance perp event on 2025-12-22 (announcement fetched; coarse track only).
  - **Week-1 gate:** detect tick changes directly from the archive price grid across all spot/linear symbols. Require ≥6 events whose treated pairs are liquid (median ≥1 mid change/s) and each have ≥3 matched controls.
- **Dropped:** self-recorded websockets, Tardis (HTTP 429 transfer limit on 2026-12-12), LOBSTER. **[WRDS]:** not needed.

## 4. Code repositories

- https://github.com/binance/binance-public-data — mentioned in 02_screening/crypto-lob-shift-bench.md, 02_screening/lob-wilds-natural-shift.md

## 5. Venues and deadlines

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027** (main; the 2026 crypto-LOB drift papers appeared there): 2027 TBA, expect ~early Aug 2027 (2026: 2 Aug, extended to 9 Aug).
- **KDD 2028 Datasets & Benchmarks, cycle 1:** 2028 TBA, expect ~late July 2027. KDD 2027 cycle 2 (paper 25 Jan 2027; verified 2026-12-12 on kdd2027.kdd.org) is too early.
- Dropped after review: NeurIPS 2027 E&D (~May 2027), unrealistic at this scope.

## 6. All papers cited in this direction

Every arXiv id and DOI that appears in this folder. Titles come from the arXiv API and OpenAlex (2026-12-13); all
were checked with `lit.py verify` in Phase 7. "Cited in" names the file(s) to open for the annotation.

| Title | First author | Year | Link | Cited in |
|---|---|---|---|---|
| Fine-Tuning an Order-Flow Foundation Model for Sub-Second Forecasting | Shabashev | 2026 | [arXiv:2611.14117](https://arxiv.org/abs/2611.14117) | novelty_check, proposal, references, related_work, review |
| TensorLOB: Structure-Preserving Tensor Learning for Limit Order Book Forecasting | Gu et al. | 2026 | [arXiv:2611.02866](https://arxiv.org/abs/2611.02866) | novelty_check |
| Herding or Racing? Decomposing Cross-Account Order-Flow Persistence in On-Chain Markets | Bai | 2026 | [arXiv:2611.02616](https://arxiv.org/abs/2611.02616) | novelty_check |
| Understanding the Inner Workings of a State-Space Foundation Model for Limit Order Books | Mohl et al. | 2026 | [arXiv:2610.28753](https://arxiv.org/abs/2610.28753) | novelty_check, references, related_work |
| LOB-Impact Benchmark: Emergent Market Impact in Generative Limit Order Book Models | Nigmatulin et al. | 2026 | [arXiv:2610.27100](https://arxiv.org/abs/2610.27100) | novelty_check, references, review |
| Adversarial Post-Training of Foundation Models for High-Frequency Trading | Bismuth et al. | 2026 | [arXiv:2610.25604](https://arxiv.org/abs/2610.25604) | novelty_check |
| Probabilistic Limit Order Book Forecasting with Conditional Diffusion Models | Chen et al. | 2026 | [arXiv:2610.25495](https://arxiv.org/abs/2610.25495) | novelty_check |
| StochLOB: Heavy-Tailed Score Matching for Robust Limit Order Book Trend Prediction | Abolghasemi et al. | 2026 | [arXiv:2610.21081](https://arxiv.org/abs/2610.21081) | novelty_check |
| What Do Foundation Models for Market Microstructure Learn? A Controlled Study with Synthetic Limit Order Books | Acero | 2026 | [arXiv:2610.20104](https://arxiv.org/abs/2610.20104) | novelty_check |
| DPAL: A Test-Time Adaptation Loss for Financial Time Series Forecasting | Lian et al. | 2026 | [arXiv:2610.14376](https://arxiv.org/abs/2610.14376) | novelty_check, proposal, references, related_work |
| Latent Continuum of Regimes in Limit Order Book Dynamics | Thawait | 2026 | [arXiv:2610.05740](https://arxiv.org/abs/2610.05740) | novelty_check |
| Event History Over Scale: Compact Transformers for Low-Latency Limit Order Book Forecasting | Schaurecker et al. | 2026 | [arXiv:2610.02917](https://arxiv.org/abs/2610.02917) | novelty_check, references, related_work, review |
| ReLOBGen: Replayable Limit Order Book Message Generation | Kang et al. | 2026 | [arXiv:2609.35867](https://arxiv.org/abs/2609.35867) | novelty_check, references |
| UQ-LOB: Uncertainty-Aware Limit Order Book Mid-Price Forecasting | Manoharan et al. | 2026 | [arXiv:2609.31491](https://arxiv.org/abs/2609.31491) | novelty_check, proposal, references, related_work, review |
| Short-horizon mean reversion in cryptocurrency markets: a matched cross-market measurement | Kitron et al. | 2026 | [arXiv:2608.21888](https://arxiv.org/abs/2608.21888) | novelty_check, references, related_work |
| LOB-ID: Evaluating Synthetic Market Data by Inception Distances | Bacalum et al. | 2026 | [arXiv:2608.13082](https://arxiv.org/abs/2608.13082) | novelty_check |
| OpenMarket: A Synchronized Polymarket-Binance Dataset for High-Frequency Prediction-Market Research | Young | 2026 | [arXiv:2607.26245](https://arxiv.org/abs/2607.26245) | novelty_check, references, review |
| When Does Order Flow Matter? State-Dependent L2 Liquidity-State Transitions in Crypto Futures | Jeon | 2026 | [arXiv:2607.09230](https://arxiv.org/abs/2607.09230) | novelty_check, references, related_work |
| Is Trend Still Your Friend?: A Microstructural Account of the Demise of Short-Term Trend-Following | Kurth et al. | 2026 | [arXiv:2607.01550](https://arxiv.org/abs/2607.01550) | novelty_check |
| Zero-shot adaptation to order book dynamics | Asadulaev | 2026 | [arXiv:2605.21707](https://arxiv.org/abs/2605.21707) | novelty_check, references, related_work, review |
| STEPS: A Temporal Smooth Error Propagation Solver on the Manifolds for Test-Time Adaptation in Time Series Forecasting | Liu et al. | 2026 | [arXiv:2605.08005](https://arxiv.org/abs/2605.08005) | novelty_check, references, related_work |
| Explainable Patterns in Cryptocurrency Microstructure | Bieganowski et al. | 2026 | [arXiv:2602.00776](https://arxiv.org/abs/2602.00776) | novelty_check, references, related_work |
| Test-Time Adaptation for Non-stationary Time Series: From Synthetic Regime Shifts to Financial Markets | Wu et al. | 2026 | [arXiv:2602.00073](https://arxiv.org/abs/2602.00073) | novelty_check, proposal, references, related_work |
| Microstructure alpha: hierarchical learning and cross-asset transfer in cryptocurrency markets | Pindza | 2026 | [doi:10.3389/fbloc.2026.1811716](https://doi.org/10.3389/fbloc.2026.1811716) — Frontiers in Blockchain | novelty_check, proposal, references, related_work, review |
| Beyond Accuracy: A Systematic Review and Market-Validity Benchmark of Deep Learning Models for Limit Order Books | Manoharan et al. | 2026 | [doi:10.17605/osf.io/dzkv7](https://doi.org/10.17605/osf.io/dzkv7) — Open Science Framework | novelty_check, proposal, references, related_work |
| When Does a Crypto Limit Order Book Model Look Predictive? Target Semantics and Oracle-Population Pipeline Specialization | Shuai et al. | 2026 | [doi:10.1145/3858063.3858828](https://doi.org/10.1145/3858063.3858828) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, proposal, references, related_work |
| METT: High-Frequency Return Forecasting from Event Streams | Wang et al. | 2026 | [doi:10.1145/3858063.3858779](https://doi.org/10.1145/3858063.3858779) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, proposal, references, related_work |
| Train Often, Deploy Selectively: Forward-Gated Model Replacement in Crypto Markets | Dutta | 2026 | [doi:10.1145/3858063.3858713](https://doi.org/10.1145/3858063.3858713) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, proposal, references, related_work |
| When Drift Does Not Warrant Retraining: A Held-Out Test for In-Context Adaptation versus Retraining in Markets | Mulyawan et al. | 2026 | [doi:10.1145/3858063.3858710](https://doi.org/10.1145/3858063.3858710) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, proposal, references, related_work |
| Non-stationarity in financial time series: A taxonomy-based survey of drift detection, adaptation, and evaluation | Cabral et al. | 2026 | [doi:10.1016/j.neucom.2026.134647](https://doi.org/10.1016/j.neucom.2026.134647) — Neurocomputing | novelty_check |
| Exploring Microstructural Dynamics in Cryptocurrency Limit Order Books: Better Inputs Matter More Than Stacking Another Hidden Layer | Wang | 2025 | [arXiv:2506.05764](https://arxiv.org/abs/2506.05764) | novelty_check, references, related_work |
| Representation Learning of Limit Order Book: A Comprehensive Study and Benchmarking | Zhong et al. | 2025 | [arXiv:2505.02139](https://arxiv.org/abs/2505.02139) | novelty_check, references, related_work |
| TLOB: A Novel Transformer Model with Dual Attention for Price Trend Prediction with Limit Order Book Data | Berti et al. | 2025 | [arXiv:2502.15757](https://arxiv.org/abs/2502.15757) | novelty_check, proposal, references, related_work |
| LOB-Bench: Benchmarking Generative AI for Finance -- an Application to Limit Order Book Data | Nagy et al. | 2025 | [arXiv:2502.09172](https://arxiv.org/abs/2502.09172) | novelty_check, references, related_work |
| LiT: limit order book transformer | Xiao et al. | 2025 | [doi:10.3389/frai.2025.1616485](https://doi.org/10.3389/frai.2025.1616485) — Frontiers in Artificial Intelligence | novelty_check, proposal, references, related_work |
| Deep limit order book forecasting: a microstructural guide | Briola et al. | 2025 | [doi:10.1080/14697688.2025.2522911](https://doi.org/10.1080/14697688.2025.2522911) — Quantitative Finance | novelty_check, proposal, references, related_work, review |
| HLOB -- Information Persistence and Structure in Limit Order Books | Briola et al. | 2024 | [arXiv:2405.18938](https://arxiv.org/abs/2405.18938) | novelty_check, references, related_work |
| Deep Limit Order Book Forecasting | Briola et al. | 2024 | [arXiv:2403.09267](https://arxiv.org/abs/2403.09267) | novelty_check, references, related_work |
| Lob-based deep learning models for stock price trend prediction: a benchmark study | Prata et al. | 2024 | [doi:10.1007/s10462-024-10715-4](https://doi.org/10.1007/s10462-024-10715-4) — Artificial Intelligence Review | novelty_check, proposal, references, related_work |
| Real World Time Series Benchmark Datasets with Distribution Shifts: Global Crude Oil Price and Volatility | Pasula | 2023 | [arXiv:2308.10846](https://arxiv.org/abs/2308.10846) | novelty_check, references, related_work |
| LOB-Based Deep Learning Models for Stock Price Trend Prediction: A Benchmark Study | Prata et al. | 2023 | [arXiv:2308.01915](https://arxiv.org/abs/2308.01915) | novelty_check, proposal, references, related_work |
| Dish-TS: A General Paradigm for Alleviating Distribution Shift in Time Series Forecasting | Fan et al. | 2023 | [arXiv:2302.14829](https://arxiv.org/abs/2302.14829) | novelty_check, proposal, references, related_work |
| Deep order flow imbalance: Extracting alpha at multiple horizons from the limit order book | Kolm et al. | 2023 | [doi:10.1111/mafi.12413](https://doi.org/10.1111/mafi.12413) — Mathematical Finance | novelty_check, proposal, references, related_work |
| Wild-Time: A Benchmark of in-the-Wild Distribution Shift over Time | Yao et al. | 2022 | [arXiv:2211.14238](https://arxiv.org/abs/2211.14238) | novelty_check, proposal, references |
| DSLOB: A Synthetic Limit Order Book Dataset for Benchmarking Forecasting Algorithms under Distributional Shift | Cao et al. | 2022 | [arXiv:2211.11513](https://arxiv.org/abs/2211.11513) | novelty_check, proposal, references, related_work, review |
| Non-stationary Transformers: Exploring the Stationarity in Time Series Forecasting | Liu et al. | 2022 | [arXiv:2205.14415](https://arxiv.org/abs/2205.14415) | novelty_check, references, related_work |
| When Bigger is Better: The Impact of a Tiny Tick Size on Undercutting Behavior | Dyhrberg et al. | 2022 | [doi:10.1017/s0022109022001077](https://doi.org/10.1017/s0022109022001077) — Journal of Financial and Quantitative Analysis | novelty_check, proposal, references, related_work, review |
| Adaptive Conformal Inference Under Distribution Shift | Gibbs et al. | 2021 | [arXiv:2106.00170](https://arxiv.org/abs/2106.00170) | novelty_check, references, related_work |
| Ascertaining price formation in cryptocurrency markets with machine learning | Fang et al. | 2021 | [doi:10.1080/1351847x.2021.1908390](https://doi.org/10.1080/1351847x.2021.1908390) — European Journal of Finance | novelty_check, references, related_work |
| WILDS: A Benchmark of in-the-Wild Distribution Shifts | Koh et al. | 2020 | [arXiv:2012.07421](https://arxiv.org/abs/2012.07421) | novelty_check, proposal, references, related_work |
| Tent: Fully Test-time Adaptation by Entropy Minimization | Wang et al. | 2020 | [arXiv:2006.10726](https://arxiv.org/abs/2006.10726) | novelty_check, proposal, references, related_work |
| Deep Learning for Digital Asset Limit Order Books | Jha et al. | 2020 | [doi:10.2139/ssrn.3704098](https://doi.org/10.2139/ssrn.3704098) — SSRN Electronic Journal | novelty_check, references, related_work |
| Distributionally Robust Neural Networks for Group Shifts: On the Importance of Regularization for Worst-Case Generalization | Sagawa et al. | 2019 | [arXiv:1911.08731](https://arxiv.org/abs/1911.08731) | novelty_check, references, related_work |
| DeepLOB: Deep Convolutional Neural Networks for Limit Order Books | Zhang et al. | 2019 | [doi:10.1109/tsp.2019.2907260](https://doi.org/10.1109/tsp.2019.2907260) — IEEE Transactions on Signal Processing | novelty_check, references, related_work |
| DeepLOB: Deep Convolutional Neural Networks for Limit Order Books | Zhang et al. | 2018 | [arXiv:1808.03668](https://arxiv.org/abs/1808.03668) | novelty_check, proposal, references, related_work |
| Universal features of price formation in financial markets: perspectives from Deep Learning | Sirignano et al. | 2018 | [arXiv:1803.06917](https://arxiv.org/abs/1803.06917) | novelty_check, proposal, references, related_work |
| Benchmark Dataset for Mid-Price Forecasting of Limit Order Book Data with Machine Learning Methods | Ntakaris et al. | 2017 | [arXiv:1705.03233](https://arxiv.org/abs/1705.03233) | novelty_check, references, related_work |
| The Price Impact of Order Book Events | Cont et al. | 2010 | [arXiv:1011.6402](https://arxiv.org/abs/1011.6402) | novelty_check, proposal, references, related_work |
| *(title not resolved by OpenAlex — see the citing file)* | | | [doi:10.5281/zenodo.18184441](https://doi.org/10.5281/zenodo.18184441) | novelty_check, proposal, references, related_work |
| *(title not resolved by OpenAlex — see the citing file)* | | | [doi:10.1145/3858063.3858779:](https://doi.org/10.1145/3858063.3858779:) | review |

## 7. More papers found while screening this idea

Papers that appear in the screening notes for this idea ([crypto-lob-shift-bench](../../02_screening/crypto-lob-shift-bench.md), [lob-wilds-natural-shift](../../02_screening/lob-wilds-natural-shift.md)) but not in the final folder. They include the
papers that killed earlier versions of the idea, and adjacent work. Use them for related-work sections and for
avoiding ideas that are already taken.

| Title | First author | Year | Link | Screening note |
|---|---|---|---|---|
| Robust Market Making with Hawkes Order Flow and Price Impact via Adversarial Reinforcement Learning | Yang et al. | 2026 | [arXiv:2609.22785](https://arxiv.org/abs/2609.22785) | crypto-lob-shift-bench |
| The Inference-Compute Frontier for Limit Order Book Prediction | Hedges | 2026 | [arXiv:2606.25986](https://arxiv.org/abs/2606.25986) | crypto-lob-shift-bench |
| A Comparative Analysis of Statistical and Machine Learning Models for Outlier Detection in Bitcoin Limit Order Books | Letteri | 2025 | [arXiv:2507.14960](https://arxiv.org/abs/2507.14960) | crypto-lob-shift-bench |
| Combining Deep Learning on Order Books with Reinforcement Learning for Profitable Trading | Jaddu et al. | 2023 | [arXiv:2311.02088](https://arxiv.org/abs/2311.02088) | crypto-lob-shift-bench |
| The Short-Term Predictability of Returns in Order Book Markets: a Deep Learning Perspective | Lucchese et al. | 2022 | [arXiv:2211.13777](https://arxiv.org/abs/2211.13777) | lob-wilds-natural-shift |

## 8. Wider context

- Area landscapes (state of the art 2023–26, open problems quoted from papers, weaknesses, public data, gaps): [microstructure](../../00_landscape/microstructure.md), [stats_methods](../../00_landscape/stats_methods.md).
- Ideas near this one that were killed, with the killing papers: [02_screening/rejected.md](../../02_screening/rejected.md).
- How the whole search was run: [METHOD.md](../../METHOD.md); ranking: [03_selection/scores.md](../../03_selection/scores.md).

## 9. Tools for keeping the literature current

From the repo root: `python3 -I research_directions/tools/lit.py <cmd>` (no arguments prints help). It needs network
access to export.arxiv.org, api.openalex.org and api.crossref.org.
- `arxiv '<query>' sort=submittedDate max=20` for new arXiv papers on the core terms.
- `cites <arXiv id or DOI> n=25` for new papers citing the closest prior work (section 2); run monthly.
- `verify <id> ...` before adding any citation.
- The exact queries used so far are in the search-log tables of [novelty_check.md](novelty_check.md); re-run them in
  the month before submission.

## 10. Open checks before starting

Exchange data terms of use (redistribution); exact dates of the tick-size rule changes used as natural experiments.
