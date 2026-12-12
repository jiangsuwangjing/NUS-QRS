# lob-wilds-natural-shift — Re-screening (sharpened from crypto-lob-shift-bench)

**Sharpened idea:** "LOB-WILDS" is a limit-order-book (LOB) forecasting benchmark whose train/test splits are defined by the *cause* of the distribution shift:
- the same contract on different venues, which have different tick sizes and fee schedules;
- dated exchange tick-size and fee-schedule changes, used as natural experiments;
- regime breaks over time.

Adaptation methods (test-time adaptation (TTA), distributionally robust optimisation (DRO), fine-tuning, gated retraining) are scored per shift type on after-cost metrics.

## Search log
This log covers only new queries aimed at the sharpened delta. Queries #11–#13 of the first screening (tick size, TTA and cross-exchange, all with 0 hits) are not repeated.

| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API (relevance) | `(all:WILDS OR all:"in-the-wild distribution shift" OR all:"natural distribution shift") AND (all:financial OR all:finance OR all:trading OR all:"order book" OR all:stock)` | 192 | 0 (noise). No WILDS-style finance benchmark |
| 2 | arXiv API (sort=submittedDate) | `("tick size" OR "tick-size") AND (pilot OR change OR reform OR "natural experiment") AND (forecast* OR "machine learning" OR "deep learning" OR predict*)` | 6 | 0. Only microstructure theory and agent-based regulation studies; no ML forecasting evaluated across a tick change |
| 3 | arXiv API (sort=submittedDate) | `("test-time adaptation" OR "test-time training" OR "distributionally robust") AND (stock OR financial OR "order book" OR crypto* OR "high-frequency")` | 42 | **2602.00073** (TTA for non-stationary series, from synthetic regime shifts to financial markets); **2610.14376** (DPAL, a TTA loss for financial time series). Neither uses LOB data |
| 4 | OpenAlex (from 2025-06-01) | `limit order book benchmark distribution shift tick size fee change natural experiment adaptation` | 66 | **2611.14117** (fine-tuning an order-flow foundation model). Nothing on fee or tick events |
| 5 | arXiv API (sort=submittedDate) | `("order book" OR LOB OR "order flow") AND ("cross-asset" OR "cross-market" OR "cross-exchange" OR "cross-venue" OR "out-of-sample stocks" OR "unseen stocks" OR "zero-shot" OR "foundation model" OR "transferability")` | 90 | 2611.14117 (zero-shot cross-asset transfer); LOB state-space foundation models 2610.28753 and 2610.25604 (both ICAIF '26); 2608.21888 (a matched crypto-versus-equity measurement of short-horizon reversal). No cross-*venue* shift protocol |
| 6 | arXiv API (sort=submittedDate) | `("maker-taker" OR "fee schedule" OR "fee change" OR "trading fee" OR "exchange fee*") AND ("order book" OR liquidity OR "market quality") AND (crypto* OR bitcoin OR exchange)` | 12 | 0. Only AMM fee design and agent-based fee simulation |
| 7 | OpenAlex (from 2025-06-01) | `deep learning order book model generalization across exchanges regime shift crypto test-time adaptation` | 92 | 0 directly. One 2026 Neurocomputing survey on drift taxonomy in financial series was seen at title level only [unverified] |
| 8 | WebSearch (SSRN / OpenReview) | `site:papers.ssrn.com OR site:openreview.net limit order book deep learning tick size change natural experiment forecasting performance cross-exchange` | 10 | 2403.09267 (several versions), HLOB, 2211.13777. 0 on tick or fee natural experiments |
| 9 | WebSearch (Google-style) | `benchmark distribution shift financial time series "test-time adaptation" order book crypto exchanges venues regime splits 2026` | 10 | 2602.00073, UQ-LOB, DSLOB 2211.11513, and **2308.10846** (a real-world time-series shift benchmark on crude-oil prices) |

Sources: arXiv API, OpenAlex and WebSearch (Google-style and SSRN/OpenReview). Semantic Scholar was not needed. There are 9 queries, and 6 of them (#2–#7) are restricted to recent work.

## Citation traversal
- **DSLOB 2211.11513** (the closest shift benchmark)
  - *Forward cites (10):* LOB-Bench (ICML '25), SimLOB, an LSTM with agent-based synthetic data (DSS 2025), and unrelated wind and PV forecasting papers. **None builds a real-data LOB shift benchmark.**
  - *Backward refs (39):* WILDS, Shifts, OoD-Bench, AdaRNN, a domain-generalisation survey, DeepLOB and FI-2010. DSLOB borrows the WILDS framing but keeps shifts synthetic (ABIDES).
- **2602.00073** (TTA for financial markets)
  - *Forward cites (2):*
    - **ICAIF '26 Mulyawan, Ma & Cong (10.1145/3858063.3858710):** "When Drift Does Not Warrant Retraining". It gives a held-out "recovery fraction" test of freeze versus condition-on-state versus refit on liquid crypto. Only the one-second forecast map shows excess shift.
    - STEPS 2605.08005 (generic TTA for time series).
  - *Backward refs (16):* Tent, continual TTA, test-time batch normalisation, Non-stationary Transformers, White's Reality Check and Hansen's SPA. Nothing on LOBs.
- **Net:** adaptation-versus-drift in crypto is an active topic at ICAIF '26, but every paper defines shift by *time* only. None uses venue, tick-schedule or fee-schedule changes as identifiable shift causes.

## Closest prior work
- [DSLOB: A Synthetic Limit Order Book Dataset for Benchmarking Forecasting Algorithms under Distributional Shift](https://arxiv.org/abs/2211.11513) (Cao, El-Laham, Trinh, Vyetrenko, Liu; NeurIPS 2022 Distribution Shifts Workshop)
  - *What it does:* A WILDS-inspired LOB shift benchmark with ABIDES-simulated shifts.
  - *How the sharpened idea differs:* Real venues, with shifts tied to dated, identifiable mechanisms (tick and fee schedules, venues), and after-cost scoring of adaptation methods.
- [Beyond Accuracy: A Systematic Review and Market-Validity Benchmark of Deep Learning Models for Limit Order Books](https://doi.org/10.17605/osf.io/dzkv7) (Manoharan & Kanniainen; OSF registration, Nov 2026)
  - *What it does:* A planned FI-2010 to Kraken transfer study with after-cost profit and manipulation robustness.
  - *How the sharpened idea differs:* It has one crypto venue and no shift-cause taxonomy, natural-experiment splits or adaptation methods. **It is the most likely competitor to scoop the benchmark part.**
- [When Drift Does Not Warrant Retraining: A Held-Out Test for In-Context Adaptation versus Retraining in Markets](https://doi.org/10.1145/3858063.3858710) (Mulyawan, Ma, Cong; ICAIF 2026)
  - *What it does:* A held-out test of whether freezing, conditioning on observable state, or refitting is warranted after drift, run on liquid crypto at one-second to daily horizons.
  - *How the sharpened idea differs:* That paper is a diagnostic test on return regressions with time-defined drift. It has no LOB-depth models, no venue or tick or fee shift causes and no benchmark release. Its "recovery fraction" is a metric LOB-WILDS should adopt.
- [Test-Time Adaptation for Non-stationary Time Series: From Synthetic Regime Shifts to Financial Markets](https://arxiv.org/abs/2602.00073) (Wu, Deng, Chung, Li; arXiv preprint, 2026)
  - *What it does:* Applies TTA to synthetic regime shifts and then to daily SPY, QQQ and EUR/USD.
  - *How the sharpened idea differs:* It uses daily OHLCV data rather than LOBs, does not identify the shift cause and evaluates no costs.
- [Fine-Tuning an Order-Flow Foundation Model for Sub-Second Forecasting](https://arxiv.org/abs/2611.14117) (Shabashev; arXiv preprint, Nov 2026)
  - *What it does:* A pretrained order-flow model with zero-shot cross-asset transfer, and the observation that "predictable ≠ tradeable".
  - *How the sharpened idea differs:* It transfers across assets, not across venues or market-rule changes, and is not a benchmark.
- **Motivating evidence:** [Deep Limit Order Book Forecasting](https://arxiv.org/abs/2403.09267) (Briola, Bartolucci, Aste; Quantitative Finance 2025, per the first screening's OpenAlex record). It notes that tick size "varies across exchanges and … across time", and its central finding is that predictability depends on microstructural properties. That is the hypothesis LOB-WILDS would test causally.

## Delta statement
No prior work builds real-data LOB splits around *identifiable shift mechanisms*: the same contract across venues with different tick and fee schedules, and dated tick-size or fee-schedule changes used as natural experiments. None tests whether forecasters and adaptation methods (TTA, DRO, fine-tuning, gated retraining) keep their after-cost value differently by shift type.

## Verdict: NOVEL (novelty: medium)
The shift-cause taxonomy and the natural-experiment splits are unclaimed. Every 2026 drift paper found (ICAIF '26 Mulyawan et al., Dutta's gated replacement, 2602.00073) defines shift by calendar time only, and DSLOB's shifts are synthetic.

Skeptically, the novelty is in the *design*, not the method, and four risks remain:
- The benchmark half could be scooped by the Kanniainen-group registration within months.
- Clean natural experiments may be few, and some are endogenous; for example, venues retick when the price level changes.
- The headline result may be "no adaptation method survives costs".
- A NeurIPS Datasets & Benchmarks reviewer will want breadth: many venues, many events and a maintained loader.

## Feasibility
- **Data.** None of these hosts was opened in this session; the links are carried over from the first screening.
  - [Binance public data](https://github.com/binance/binance-public-data) (data.binance.vision):
    - spot and futures trades and aggTrades;
    - USD-M futures bookTicker (L1) and bookDepth (aggregated depth bands).
    - It is free and historical, so it covers past tick and fee events at L1 or aggregated depth. Exact coverage dates are [unverified].
  - [Tardis.dev](https://docs.tardis.dev/): tick-level L2 for many venues. It is paid; free first-of-month samples are [unverified]. It is the realistic source of full-depth data around past events.
  - Self-recorded websocket L2 from 4–5 venues gives redistributable data, but only forward in time, so it captures only events that happen after recording starts.
  - [LOBSTER](https://vdc.univie.ac.at/data-access/lobster) for an equity sanity check.
  - **Event catalogue:** exchange announcements of tick-size and fee changes must be hand-collected, and the events and their dates are [unverified]. The US SEC Tick Size Pilot (2016–18) would be the cleanest equity natural experiment, but it needs TAQ: **[WRDS]**.
- **Compute:** one consumer GPU (DeepLOB/TLOB-scale models). Storage of a few hundred GB is the bottleneck [unverified estimate].
- **Effort:** about 7 person-months:
  - 2.5 for data and the event catalogue;
  - 1.5 for splits, labels and model reproduction;
  - 1.5 for adaptation methods and after-cost scoring;
  - 1.5 for analysis, the datasheet and writing.
- **Skills gap:** moderate. Data engineering suits this researcher. The event-study and difference-in-differences logic around tick and fee events is new but learnable, and the CFA L1 background helps with fee schedules.
- **Feasibility score: 3/5.** It is down from 4 because full-depth history around past events is paid, or limited to L1 and aggregated depth for free.

## Venue fit
- **NeurIPS Datasets & Benchmarks track (A\*):** the best fit if there are at least 3 venues and at least 5 dated events, and the data are reproducible via scripts. The shift-cause framing is exactly what that track rewards (WILDS precedent).
- **KDD (Datasets & Benchmarks or ADS track) and CIKM (resource track):** A-level alternatives.
- **ACM ICAIF:** the fallback, and where the competing drift papers are appearing.
