# Related work — lob-wilds-natural-shift (Phase 4, 2026-12-12)

Every entry was verified today. arXiv ids were checked from the fetched arxiv.org/abs page, because the arXiv API returned HTTP 429. DOIs were checked via Crossref, and the OSF registration via the OSF API. Venues come from Crossref/OpenAlex or the arXiv page; "arXiv preprint" means no venue was confirmed.

## A. Closest work (from screening + today)
1. [Beyond Accuracy: A Systematic Review and Market-Validity Benchmark of Deep Learning Models for Limit Order Books](https://doi.org/10.17605/osf.io/dzkv7) (OSF registration, registered 2026-11-17; Manoharan & Kanniainen)
   - *What it does:* A PRISMA review plus a benchmark of 5 architecture families on FI-2010 and Kraken L2/L3. RQ3 asks about input representation and microstructure (incl. tick size), RQ4 about equity→crypto ranking transfer (Kendall τ-b) and after-cost profit, RQ5 about spoofing robustness.
   - *Relation:* **Main scoop risk.** Status checked 2026-12-12 via the OSF API: not withdrawn, not embargoed, no result files. It has one crypto venue and no venue/product pairs, dated rule events or adaptation methods.
2. [UQ-LOB: Uncertainty-Aware Limit Order Book Mid-Price Forecasting](https://arxiv.org/abs/2609.31491) (arXiv preprint, 2026; Manoharan, Linna, Baltakys, Dong, Kanniainen)
   - *What it does:* Uncertainty-aware mid-price forecasting on Kraken L2/L3 for 7 assets, Nov 2025–Feb 2026 (~5.2B events).
   - *Relation:* **New threat signal.** It shows that the dzkv7 group already has a crypto LOB pipeline, so their benchmark could appear quickly.
3. [DSLOB: A Synthetic Limit Order Book Dataset for Benchmarking Forecasting Algorithms under Distributional Shift](https://arxiv.org/abs/2211.11513) (NeurIPS 2022 DistShift workshop; arXiv 2022)
   - *What it does:* A WILDS-inspired LOB shift benchmark with ABIDES-simulated shifts.
   - *Relation:* The closest *shift* benchmark. Our shifts are real, cause-labelled and scored after costs.
4. [LOB-Based Deep Learning Models for Stock Price Trend Prediction: A Benchmark Study](https://doi.org/10.1007/s10462-024-10715-4) (Artificial Intelligence Review, 2024; [arXiv 2308.01915](https://arxiv.org/abs/2308.01915))
   - *What it does:* LOBCAST. It reproduces 15 models; all degrade on new LOBSTER data.
   - *Relation:* The model zoo and protocol we extend. It does not label shift causes, uses no crypto data and its data are not redistributable.
5. [When Drift Does Not Warrant Retraining: A Held-Out Test for In-Context Adaptation versus Retraining in Markets](https://doi.org/10.1145/3858063.3858710) (ICAIF 2026; Mulyawan, Ma, Cong)
   - *What it does:* A held-out test that compares freezing, conditioning on state and refitting after drift, on liquid crypto.
   - *Relation:* We adopt its "recovery fraction". It defines drift by time only and uses no LOB-depth models.
6. [When Does a Crypto Limit Order Book Model Look Predictive? Target Semantics and Oracle-Population Pipeline Specialization](https://doi.org/10.1145/3858063.3858828) (ICAIF 2026; Shuai & Yang)
   - *What it does:* OKX perpetuals, cost hurdles. Evaluation-population choices create spurious accuracy.
   - *Relation:* Shapes our cost-aware labels and the "pre-cost vs after-cost" tracks. It is a single-venue analysis.
7. [Train Often, Deploy Selectively: Forward-Gated Model Replacement in Crypto Markets](https://doi.org/10.1145/3858063.3858713) (ICAIF 2026; Dutta)
   - *What it does:* Gated model replacement under temporal drift on Binance perpetuals.
   - *Relation:* One of our adaptation baselines (gated refit).

## B. LOB forecasting models and microstructure-dependence
8. [DeepLOB: Deep Convolutional Neural Networks for Limit Order Books](https://doi.org/10.1109/tsp.2019.2907260) (IEEE TSP, 2019; [arXiv 1808.03668](https://arxiv.org/abs/1808.03668))
   - *What it does:* The canonical CNN-LSTM on raw LOB levels.
   - *Relation:* A core model. Its tick-unit raw inputs should be most exposed to S3.
9. [TLOB: A Novel Transformer Model with Dual Attention for Price Trend Prediction with Limit Order Book Data](https://arxiv.org/abs/2502.15757) (arXiv preprint, 2025; Berti & Kasneci)
   - *What it does:* A dual-attention transformer plus the MLPLOB baseline. It uses spread-threshold labels and reports predictability decay over time.
   - *Relation:* Models plus the label design we make venue-cost-specific.
10. [Deep limit order book forecasting: a microstructural guide](https://doi.org/10.1080/14697688.2025.2522911) (Quantitative Finance, 2025; [arXiv 2403.09267](https://arxiv.org/abs/2403.09267))
    - *What it does:* LOBFrame. Predictability depends on microstructure (tick size), and accuracy is not tradability.
    - *Relation:* Motivates S3. We test the claim *within instrument* across a tick change.
11. [HLOB – Information Persistence and Structure in Limit Order Books](https://arxiv.org/abs/2405.18938) (arXiv preprint, 2024; Briola, Bartolucci, Aste)
    - *What it does:* Finds that small-tick stocks give sparse LOBs that hurt deep models, and that degradation speed depends on microstructure.
    - *Relation:* Supports the S3/S5 hypotheses.
12. [Deep order flow imbalance: Extracting alpha at multiple horizons from the limit order book](https://doi.org/10.1111/mafi.12413) (Mathematical Finance, 2023; Kolm, Turiel, Westray)
    - *What it does:* Stationary OFI inputs beat raw-book inputs across 115 Nasdaq stocks, and forecastability is linked to microstructure.
    - *Relation:* OFI-input model family; we predict it is robust to tick shifts.
13. [LiT: limit order book transformer](https://doi.org/10.3389/frai.2025.1616485) (Frontiers in AI, 2025; Xiao et al.)
    - *What it does:* A patch-transformer LOB model that claims robustness under distribution shift via fine-tuning.
    - *Relation:* A model in the zoo and a fine-tune baseline claim to test.
14. [Representation Learning of Limit Order Book: A Comprehensive Study and Benchmarking](https://arxiv.org/abs/2505.02139) (arXiv preprint, 2025; Zhong, Lin, Yang)
    - *What it does:* A benchmark of LOB representation learners.
    - *Relation:* A representation baseline. It has no shift taxonomy.
15. [The Price Impact of Order Book Events](https://arxiv.org/abs/1011.6402) (arXiv 2010; Journal of Financial Econometrics 12(1), 2014, per the arXiv journal-ref; Cont, Kukanov, Stoikov)
    - *What it does:* Defines OFI.
    - *Relation:* Feature definition for our venue-agnostic input.
16. [Benchmark Dataset for Mid-Price Forecasting of Limit Order Book Data with Machine Learning Methods](https://arxiv.org/abs/1705.03233) (arXiv preprint, 2017; Ntakaris et al.)
    - *What it does:* FI-2010.
    - *Relation:* Optional equity sanity check (CC BY 4.0, link checked). It is also the label convention dzkv7 keeps, which we deliberately do not.

## C. Crypto LOB and transfer across assets / venues
17. [Exploring Microstructural Dynamics in Cryptocurrency Limit Order Books: Better Inputs Matter More Than Stacking Another Hidden Layer](https://arxiv.org/abs/2506.05764) (arXiv preprint, 2025; Wang)
    - *What it does:* Bybit BTC LOB data; simple models with good preprocessing match DeepLOB.
    - *Relation:* Bybit precedent. It has one venue and no shift protocol.
18. [Microstructure alpha: hierarchical learning and cross-asset transfer in cryptocurrency markets](https://doi.org/10.3389/fbloc.2026.1811716) (Frontiers in Blockchain, 2026; Pindza)
    - *What it does:* Minute-level Binance spot and perpetual data with purged walk-forward evaluation. No strategy survives fees. Models do not transfer across coins but do transfer spot↔futures for the same coin.
    - *Relation:* **New today.** Direct preliminary evidence for our S1 vs S5 contrast, but it uses minute bars rather than LOB depth, and has no adaptation or rule events.
19. [Ascertaining price formation in cryptocurrency markets with machine learning](https://doi.org/10.1080/1351847x.2021.1908390) (European Journal of Finance, 2021; Fang et al.)
    - *What it does:* Universal features across cryptocurrencies; pooled models beat asset-specific ones for tick-level mid-price direction.
    - *Relation:* Counter-evidence to Pindza on asset transfer, which S5 can adjudicate.
20. [Deep Learning for Digital Asset Limit Order Books](https://doi.org/10.2139/ssrn.3704098) (SSRN, 2020; Jha et al.)
    - *What it does:* Early deep LOB forecasting on crypto (title-level; abstract not available via OpenAlex).
    - *Relation:* Background.
21. [Universal features of price formation in financial markets: perspectives from Deep Learning](https://arxiv.org/abs/1803.06917) (arXiv preprint, 2018; Sirignano & Cont)
    - *What it does:* A universal model trained across many stocks transfers to unseen stocks.
    - *Relation:* The "universality" hypothesis that S5 tests on crypto.
22. [Fine-Tuning an Order-Flow Foundation Model for Sub-Second Forecasting](https://arxiv.org/abs/2611.14117) (arXiv preprint, 2026; Shabashev)
    - *What it does:* A pretrained order-flow model with zero-shot cross-asset transfer; predictable ≠ tradeable.
    - *Relation:* An optional zoo member. It does cross-asset but not cross-venue or rule shifts.
23. [Understanding the Inner Workings of a State-Space Foundation Model for Limit Order Books](https://arxiv.org/abs/2610.28753) (arXiv preprint, 2026; Mohl et al.)
    - *What it does:* Probes a Mamba LOB model; OFI is linearly decodable and generalises to unseen stocks.
    - *Relation:* Evidence that OFI-like representations transfer.
24. [When Does Order Flow Matter? State-Dependent L2 Liquidity-State Transitions in Crypto Futures](https://arxiv.org/abs/2607.09230) (arXiv preprint, 2026; Jeon)
    - *What it does:* Binance top-20 L2, 2023–2026, rolling monthly folds around macro-event windows.
    - *Relation:* Shows that multi-year Binance L2 is being used (source not checked), and that event-window designs are accepted. It uses event labels, not rule changes.
25. [Short-horizon mean reversion in cryptocurrency markets: a matched cross-market measurement](https://arxiv.org/abs/2608.21888) (arXiv preprint, 2026; Kitron & Wengrowicz)
    - *What it does:* A matched crypto-vs-equity measurement.
    - *Relation:* A matching-design precedent. It is not LOB forecasting.
26. [Explainable Patterns in Cryptocurrency Microstructure](https://arxiv.org/abs/2602.00776) (arXiv preprint, 2026; Bieganowski & Ślepaczuk)
    - *What it does:* Crypto microstructure feature patterns.
    - *Relation:* Background on cross-asset feature stability.

## D. Distribution-shift benchmarks and adaptation methods
27. [WILDS: A Benchmark of in-the-Wild Distribution Shifts](https://arxiv.org/abs/2012.07421) (ICML 2021, PMLR v139, verified on proceedings.mlr.press; arXiv 2020; Koh et al.)
    - *What it does:* Real, cause-labelled shift benchmark; robust methods rarely beat ERM.
    - *Relation:* The design template for our benchmark.
28. [Real World Time Series Benchmark Datasets with Distribution Shifts: Global Crude Oil Price and Volatility](https://arxiv.org/abs/2308.10846) (arXiv preprint, 2023; Pasula)
    - *What it does:* A real-world financial time-series shift benchmark (daily oil).
    - *Relation:* A precedent for a finance shift benchmark; not LOB.
29. [Distributionally Robust Neural Networks for Group Shifts](https://arxiv.org/abs/1911.08731) (arXiv 2019; Sagawa et al.)
    - *What it does:* Group DRO.
    - *Relation:* Adaptation baseline (venues and coins as groups).
30. [Tent: Fully Test-time Adaptation by Entropy Minimization](https://arxiv.org/abs/2006.10726) (arXiv 2020; Wang et al.)
    - *What it does:* Entropy-minimisation TTA.
    - *Relation:* Adaptation baseline for 3-class LOB labels.
31. [Test-Time Adaptation for Non-stationary Time Series: From Synthetic Regime Shifts to Financial Markets](https://arxiv.org/abs/2602.00073) (arXiv preprint, 2026; Wu et al.)
    - *What it does:* TTA on synthetic regime shifts and daily SPY/QQQ/EURUSD.
    - *Relation:* A TS-TTA baseline. Daily OHLCV only, with no shift cause and no costs.
32. [DPAL: A Test-Time Adaptation Loss for Financial Time Series Forecasting](https://arxiv.org/abs/2610.14376) (arXiv preprint, 2026; Lian, Wang, Deng)
    - *What it does:* A TTA loss for financial forecasting.
    - *Relation:* An optional adaptation baseline; it uses no LOB data.
33. [STEPS: A Temporal Smooth Error Propagation Solver on the Manifolds for Test-Time Adaptation in Time Series Forecasting](https://arxiv.org/abs/2605.08005) (arXiv preprint, 2026; Liu et al.)
    - *What it does:* Generic TS TTA.
    - *Relation:* An optional baseline.
34. [Non-stationary Transformers: Exploring the Stationarity in Time Series Forecasting](https://arxiv.org/abs/2205.14415) (arXiv 2022; Liu et al.)
    - *What it does:* De-stationarisation and normalisation for forecasting.
    - *Relation:* Normalisation-family baseline.
35. [Dish-TS: A General Paradigm for Alleviating Distribution Shift in Time Series Forecasting](https://arxiv.org/abs/2302.14829) (arXiv 2023; Fan et al.)
    - *What it does:* Learned input/output distribution coefficients.
    - *Relation:* Normalisation-family baseline.
36. [Adaptive Conformal Inference Under Distribution Shift](https://arxiv.org/abs/2106.00170) (arXiv 2021; Gibbs & Candès)
    - *What it does:* Online calibration under shift.
    - *Relation:* An optional calibration-under-shift metric for the probabilistic track.
37. [LOB-Bench: Benchmarking Generative AI for Finance — an Application to Limit Order Book Data](https://arxiv.org/abs/2502.09172) (arXiv 2025; ICML 2025 per OpenAlex; Nagy et al.)
    - *What it does:* An evaluation standard for generative LOB models.
    - *Relation:* A benchmark-paper precedent in the LOB area (generative, not forecasting under shift).

## E. Added after Phase 5 review (verified 2026-12-13)
38. [An Open Book: Level 4 Order Book Data from the Hyperliquid Exchange](https://doi.org/10.5281/zenodo.18184441) (Zenodo dataset, 2026-03-25, CC-BY-4.0; Albers, Cucuringu, Howison, Shestopaloff; verified via the Zenodo API)
    - *What it does:* Releases Hyperliquid order lifecycles (incl. rejected orders) and raw book diffs for BTC/ETH/SOL perps for Dec 2025 (book diffs 49.6 GB), plus trades for 250+ perps from Oct 2025 to Jan 2026.
    - *Relation:* It is now the second venue for S2 (Bybit↔Hyperliquid, same coins and month) and the hosted, redistributable component of the benchmark. It is a dataset release with no forecasting-under-shift protocol.
39. [METT: High-Frequency Return Forecasting from Event Streams](https://doi.org/10.1145/3858063.3858779) (ICAIF 2026; Wang, Wang, Mansi, Lu, Chen; verified via lit.py)
    - *What it does:* Event-stream return forecasting on equities, across stocks.
    - *Relation:* A recent ICAIF LOB forecaster. It has no shift-cause labels and no rule events.
40. [Event History Over Scale: Compact Transformers for Low-Latency Limit Order Book Forecasting](https://arxiv.org/abs/2610.02917) (arXiv preprint, 2026; Schaurecker, Strand, O'Sullivan, Jakob)
    - *What it does:* MBOFormer/MBOFusion are tiny L3 transformers evaluated on equity and intraday-electricity markets.
    - *Relation:* It spans multiple markets but has no shift protocol. A possible optional zoo member.
41. [Zero-shot adaptation to order book dynamics](https://arxiv.org/abs/2605.21707) (arXiv preprint, 2026; Asadulaev)
    - *What it does:* Adapts an Avellaneda–Stoikov market maker to regime changes.
    - *Relation:* The adaptation is of a market-making policy, not forecasting, and there is no benchmark.
42. [When Bigger is Better: The Impact of a Tiny Tick Size on Undercutting Behavior](https://doi.org/10.1017/S0022109022001077) (Journal of Financial and Quantitative Analysis, 2022 online / 2023; Dyhrberg, Foley, Svec)
    - *What it does:* A tick-size increase on a crypto exchange reduced undercutting, raised depth and lowered short-term volatility.
    - *Relation:* Evidence that tick changes alter the *market*. This motivates separating Δ^market from Δ^model in S3.
- Tick-size changes across 7 crypto exchanges (420 increases / 434 decreases), Auckland University of Technology working paper, acfr.aut.ac.nz **[unverified: PDF returned 403; title/authors not confirmed; not found by an OpenAlex query in Phase 7]**. Not cited in references.bib and, since Phase 7, not cited in proposal.md; not used as evidence.
