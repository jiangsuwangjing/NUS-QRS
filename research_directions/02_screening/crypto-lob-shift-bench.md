# crypto-lob-shift-bench — Novelty screening

**Idea:** A shift-aware and cost-aware benchmark for limit-order-book (LOB) forecasting, built on redistributable crypto data with time and venue shifts. (Gap GM-B6 / G-MS-1.)

Clarification: the benchmark would pair the same assets across several venues (e.g. Binance, Bybit, OKX, Coinbase, Kraken) and use rolling-origin time splits across regimes. Labels would be spread- and fee-aware, and metrics would be after-cost. It would reproduce about 10–15 models and evaluate shift-adaptation methods. "Redistributable" means the raw data or deterministic download scripts can be shared, unlike LOBSTER or FI-2010.

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API (sort=submittedDate) | `(benchmark OR dataset) AND ("order book" OR LOB) AND (crypto* OR bitcoin OR binance OR "digital asset")` | 15 | 2506.05764 (Bybit; simple models match DeepLOB), TLOB 2502.15757, OpenMarket 2607.26245, Bitcoin LOB outlier detection 2507.14960 |
| 2 | arXiv API (sort=submittedDate) | `("order book" OR LOB) AND ("distribution shift" OR "domain shift" OR "out-of-distribution" OR "non-stationar*" OR "concept drift" OR "domain generalization")` | 6 | **DSLOB 2211.11513** (synthetic LOB shift benchmark); robust market-making 2609.22785 is tangential |
| 3 | arXiv API (sort=submittedDate) | `("order book" OR LOB) AND ("transaction cost*" OR "trading cost*" OR profitab* OR "cost-aware") AND (benchmark OR "deep learning") AND (forecast* OR predict*)` | 3 | TLOB, 2311.02088 (DL plus RL for profitable LOB trading) |
| 4 | OpenAlex (from 2024-01-01) | `cryptocurrency limit order book benchmark dataset deep learning forecasting` | 862 | **"Beyond Accuracy: … Market-Validity Benchmark …" (OSF, Nov 2026)**, microstructural guide 2403.09267, UQ-LOB 2609.31491 |
| 5 | OpenAlex (from 2025-06-01) | `limit order book forecasting benchmark distribution shift cross-venue temporal generalization` | 213 | 0 directly (an SSRN LOB-representation survey, 2026) |
| 6 | arXiv API (sort=submittedDate) | `("order book" OR "order flow" OR "high-frequency") AND benchmark AND ("mid-price" OR "price movement" OR "price trend" OR "stock price")` | 21 | LOBCAST 2308.01915, FI-2010 1705.03233, compact transformers 2610.02917 |
| 7 | WebSearch (Google-style) | `"Beyond Accuracy" "Market-Validity Benchmark" deep learning limit order books` | 10 | LOB-Bench, LOBCAST, 2505.02139 (LOB representation benchmark) |
| 8 | WebSearch (OpenReview) | `site:openreview.net cryptocurrency limit order book benchmark dataset forecasting datasets and benchmarks track` | 10 | DSLOB (NeurIPS '22 workshop), FI-2010. No crypto LOB datasets-and-benchmarks paper found |
| 9 | WebSearch (Google-style) | `crypto limit order book benchmark multiple exchanges distribution shift deep learning mid-price prediction 2026 arXiv` | 10 | 2506.05764, DSLOB, 2602.00776 (explainable patterns in crypto microstructure) |
| 10 | Citation search (OpenAlex forward cites of LOBCAST) | forward citations of 2308.01915 (62) | 30 newest | **ICAIF '26: "When Does a Crypto LOB Model Look Predictive?" (OKX, cost hurdles)**, **ICAIF '26: "Train Often, Deploy Selectively" (Binance, temporal model replacement)**, ICAIF '26 conditional-diffusion LOB forecasting, a crypto LOB liquid-network paper (LNCS 2026), an HFT ML-under-transaction-costs paper (2026), the inference-compute frontier 2606.25986 |
| 11 | arXiv API (sort=submittedDate, sharper version) | `"tick size" AND ("order book" OR LOB) AND ("deep learning" OR "neural network" OR "machine learning" OR generaliz*)` | 1 | 0 |
| 12 | arXiv API (sort=submittedDate, sharper version) | `("test-time adaptation" OR "continual learning" OR "online adaptation" OR "domain adaptation" OR "transfer learning") AND ("order book" OR LOB OR "high-frequency trading")` | 3 | 0 |
| 13 | OpenAlex (from 2025-06-01, sharper version) | `cross-exchange cryptocurrency order book forecasting generalization Binance Coinbase Kraken OKX transfer` | 3 | 0 |

Sources: arXiv API, OpenAlex, WebSearch (Google-style and OpenReview), and OpenAlex citations. Semantic Scholar returned HTTP 429 and was skipped. There are 13 queries, 10 of them restricted to recent work.

## Citation traversal
- **LOBCAST 2308.01915** (forward cites, 62, newest 30 read)
  - Eight papers from 2026 work on crypto LOB evaluation. The two closest are ICAIF '26 papers:
    - **Shuai & Yang (10.1145/3858063.3858828):** OKX BTC/ETH, cost hurdles of 8 and 16 bp. They show that apparent predictability comes from the evaluation population.
    - **Dutta (10.1145/3858063.3858713):** Binance, 48 weeks, 8 underlyings. Temporal drift is handled by gated model replacement.
  - Neither releases a multi-venue shift benchmark, but both show that crypto, after-cost, drift-aware LOB evaluation is now an active ICAIF topic.
- **2506.05764** (Bybit crypto LOB): forward cites 0. Its *backward refs* are the standard DeepLOB/LOBCAST/TLOB set; nothing closer.
- **OSF dzkv7** (Manoharan & Kanniainen, registered project): the abstract was read via OpenAlex. It plans a benchmark of representative models "under one protocol on FI-2010 equity data and on Kraken cryptocurrency L2/L3 data". Its research questions include equity-to-crypto ranking transfer (Kendall τ), after-cost profit and spoofing robustness, and it promises an open-source framework. **This is the closest planned work, from the FI-2010 authors' group, and could be released within months.**

## Closest prior work
- [Beyond Accuracy: A Systematic Review and Market-Validity Benchmark of Deep Learning Models for Limit Order Books](https://doi.org/10.17605/osf.io/dzkv7) (OSF registered project, 2026; verified via OpenAlex)
  - *What it does:* A planned review and benchmark with after-cost profit, equity-to-crypto (Kraken) transfer and manipulation robustness.
  - *How it differs:* One crypto venue and FI-2010 labels. No same-asset multi-venue shift, no rolling time-shift splits, and no evaluation of adaptation methods. It is a registration, with no results yet.
- [LOB-Based Deep Learning Models for Stock Price Trend Prediction: A Benchmark Study](https://arxiv.org/abs/2308.01915) (Artificial Intelligence Review 2024, per OpenAlex)
  - *What it does:* LOBCAST, which reproduces 15 models and shows they collapse on new data.
  - *How it differs:* Equities only (FI-2010 and LOBSTER, not redistributable), a single new-data window and no cost-aware training targets.
- [DSLOB: A Synthetic Limit Order Book Dataset for Benchmarking Forecasting Algorithms under Distributional Shift](https://arxiv.org/abs/2211.11513) (NeurIPS 2022 Distribution Shifts Workshop)
  - *What it does:* An ABIDES-simulated LOB with injected shifts.
  - *How it differs:* Synthetic shifts only; no real venues or costs.
- [When Does a Crypto Limit Order Book Model Look Predictive? Target Semantics and Oracle-Population Pipeline Specialization](https://doi.org/10.1145/3858063.3858828) (ICAIF 2026)
  - *What it does:* OKX perpetuals with cost hurdles. Shows that evaluation-population choices create spurious accuracy.
  - *How it differs:* One venue and two assets. An analysis paper, not a shift benchmark.
- [Exploring Microstructural Dynamics in Cryptocurrency Limit Order Books: Better Inputs Matter More Than Stacking Another Hidden Layer](https://arxiv.org/abs/2506.05764) (arXiv preprint, 2025)
  - *What it does:* Bybit BTC LOB data. Simple models with good preprocessing match DeepLOB.
  - *How it differs:* One venue and one asset, with no shift protocol.
- Also relevant: [Train Often, Deploy Selectively: Forward-Gated Model Replacement in Crypto Markets](https://doi.org/10.1145/3858063.3858713) (ICAIF 2026). It studies temporal drift on Binance perpetuals through model-replacement policies; it is not a benchmark.

## Delta statement
None of these papers releases a real-data LOB forecasting benchmark whose splits are defined by shift type: same asset across venues, across assets on the same venue, and rolling time across regimes. None scores both forecasters and shift-adaptation methods on after-cost metrics with redistributable data.

## Verdict: INCREMENTAL
The gap is real: no crypto multi-venue LOB shift benchmark exists as of December 2026. But it is **crowding fast**. The FI-2010 group has a registered benchmark that adds Kraken crypto data and after-cost metrics (OSF dzkv7), and two ICAIF '26 papers already do after-cost or drift-aware crypto LOB evaluation. A "yet another benchmark with costs" paper would be judged incremental unless the shift design is the main contribution and produces a non-obvious finding.

**Sharper version (possibly NOVEL):** "LOB-WILDS". Define splits by identifiable shift mechanisms:
- the same contract across venues with different fee and tick schedules;
- natural experiments such as exchange tick-size or fee changes and listing events;
- regime breaks over time.

Then test whether shift-adaptation methods (RevIN-style normalisation, test-time adaptation, gated retraining) recover after-cost performance, and whether model rankings are stable across shift types. The extra queries #11–#13 found no LOB work on tick-size or fee-change shifts, on cross-venue generalisation, or on test-time adaptation.

## Feasibility
- **Data:**
  - [Binance public data](https://github.com/binance/binance-public-data) (data.binance.vision): trades, aggTrades and, for futures, bookTicker/bookDepth files. Full-depth historical L2 is not there.
  - [Tardis.dev](https://docs.tardis.dev/) for tick-level L2 history across venues. Paid; free first-of-month samples are [unverified].
  - Self-recording the public websocket depth feeds of 4–5 venues gives redistributable data, but only from the start date onward, so about 6 months by mid-2027.
  - **Licence risk:** whether exchange market data may be redistributed varies by venue and is [unverified]. The "redistributable" claim may have to become "reproducible via download scripts".
  - LOBCAST/LOBFrame code can be extended.
- **Compute:** one GPU (DeepLOB/TLOB-scale models). Storage is the main cost, at roughly a few hundred GB per venue-year of L2 diffs [unverified estimate].
- **Effort:** about 6 person-months: 2 for data pipelines and order-book reconstruction, 2 for splits, labels and model reproduction, 1 for adaptation methods, 1 for writing and the datasheet.
- **Skills gap:** small. It is mainly data engineering and careful evaluation, which suits this researcher.
- **[WRDS]:** not needed.
- **Feasibility score: 4/5.**

## Venue fit
The NeurIPS Datasets & Benchmarks track (A*) fits best, but it needs the shift-taxonomy framing and a clean datasheet and licence. The KDD Datasets & Benchmarks or ADS track and the CIKM resource track are good A-level fits. ACM ICAIF is the safe fallback and is where competing work (the ICAIF '26 crypto LOB papers) is appearing.
