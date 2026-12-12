# lob-sae-interpretability — Novelty screening

**Idea:** Train sparse autoencoders (SAEs) on the hidden states of a limit-order-book (LOB) foundation model, an autoregressive model trained on order-book message streams. The aim is to find monosemantic microstructure features such as queue depletion, order-flow imbalance (OFI) and iceberg or hidden-liquidity refills. (Gap GM-H1 / G-MS-5.)

Clarification: "monosemantic" here means a feature that fires for one interpretable microstructure event or state, checked against hand-computed labels. Iceberg detection needs order-level (L3) data with hidden executions, such as LOBSTER event type 5. It is not identifiable from crypto L2 snapshots.

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `("sparse autoencoder" OR "sparse autoencoders" OR "dictionary learning" OR monosemantic) AND ("order book" OR LOB OR "order flow" OR "market microstructure")` | 0 | 0 |
| 2 | arXiv API (sort=submittedDate) | `(interpretability OR "mechanistic interpretability" OR probing OR "activation patching") AND ("order book" OR "order flow") AND ("foundation model" OR transformer OR "state space" OR mamba)` | 5 | 0 directly; LOBS5 2309.00638 (a model to dissect) |
| 3 | arXiv API (sort=submittedDate) | `("sparse autoencoder" OR "sparse autoencoders") AND (financial OR finance OR "time series" OR stock OR trading)` | 73 | **2611.18599** (Top-K SAEs on a financial Mamba), TSAE 2610.04925, Temporal-Island SAE 2611.03420, "24 features" 2612.01593, SAE regulariser for crypto returns 2610.39205 |
| 4 | OpenAlex (from 2024-01-01) | `sparse autoencoder limit order book interpretable features` | 2379 (noisy) | 0. Only generic SAE papers (OpenAI scaling, SAEBench and similar) |
| 5 | OpenAlex (from 2025-06-01) | `mechanistic interpretability limit order book foundation model features probing` | 1524 (noisy) | **2610.28753 (ICAIF '26)** |
| 6 | arXiv API (sort=submittedDate) | `(interpretab* OR probing OR steering OR "sparse autoencoder") AND ("order book" OR "order flow imbalance" OR "market microstructure" OR "high-frequency")` | 885 | 0. "high-frequency" pulls in physics noise |
| 7 | Semantic Scholar | `sparse autoencoder order book transformer features` | failed (HTTP 429) | — |
| 8 | WebSearch (Google-style) | `sparse autoencoder "limit order book" model features interpretability` | 10 | 0. SimLOB 2406.19396 (an autoencoder for LOB representations, not an SAE over a foundation model); SAEs for sequential recommenders 2507.12202 (an analogous transfer, in another domain) |
| 9 | WebSearch (OpenReview) | `site:openreview.net sparse autoencoder order book OR "order flow" OR microstructure transformer features` | 10 | 0 |
| 10 | arXiv API (sort=submittedDate) | `("order book" OR "order flow" OR LOB) AND ("foundation model" OR "generative model" OR "world model") AND (interpret* OR features OR concepts OR latent)` | 11 | **2610.20104 (ICAIF '26, probes on synthetic LOBs)**, 2610.28753, TradeFM 2602.23784, order-flow foundation-model fine-tuning 2611.14117 |
| 11 | arXiv API (sharper version) | `("sparse autoencoder*") AND (discover* OR "hypothesis generation" OR "novel predictors" OR "scientific discovery") AND (finance OR market OR returns OR "time series")` | 1 | 0 |
| 12 | OpenAlex (from 2025-06-01, sharper version) | `sparse autoencoder features discover new predictors market microstructure out-of-sample validation random baseline` | 76 | Only 2611.18599 (journal version, Pattern Recognition) |

Sources: arXiv API, OpenAlex, Semantic Scholar (failed), WebSearch (Google-style and OpenReview). There are 12 queries, 5 of them restricted to recent work.

## Citation traversal
- **2610.28753** (Mohl et al., ICAIF '26, probes and steers a Mamba-3 LOB foundation model)
  - *Backward refs (57):* LLM-interpretability canon (probing, activation addition, Othello world models); Mamba-interpretability work (MambaLRP, "Hidden Attention of Mamba", activation-subspace bottlenecks 2602.22719, WriteSAE 2605.12770, SAEs for recurrent state); LOB models (LOBS5, MarS, TradeFM, LOBERT, DiffLOB); and financial SAE work on text ("Interpretable Company Similarity with SAEs", ACL industry 2025). **No LOB SAE in the refs.**
  - *Forward cites:* 0 (OpenAlex).
  - *Full text:* the conclusion says **"In future work, unsupervised tools such as sparse autoencoders could be applied to look for features the model has constructed beyond the concepts we knew to probe for."** That is this idea, flagged publicly by an Oxford group (Zohren, Foerster, Cucuringu, Calinescu) that owns the model. The scoop risk is high.
- **2611.18599** (Roy et al., leakage-controlled SAEs on a financial Mamba)
  - *Backward refs (42):* SAE canon (OpenAI scaling, SAEBench), Mamba time-series forecasters, SAE-FiRE (earnings surprises, ACL Findings 2026). Nothing on LOBs.
  - *Forward cites:* 0.
  - Its key lesson for this idea: an uncontrolled SAE recovered regimes at F1 = 1.00, but under leakage control it fell to F1 = 0.398. That is no better than a logistic model on raw inputs or an SAE on a randomly initialised model. Any LOB SAE paper must use these baselines.

## Closest prior work
- [Understanding the Inner Workings of a State-Space Foundation Model for Limit Order Books](https://arxiv.org/abs/2610.28753) (ICAIF 2026)
  - *What it does:* Linear probes on an 8.2M-parameter Mamba-3 message-stream model decode OFI, volume and volatility, generalise to unseen stocks, and steer predictions.
  - *How it differs:* It is supervised: it probes for known concepts. There is no SAE or unsupervised feature dictionary, which it names as future work.
- [Mechanistic Interpretability of Mamba's Selective Gate in Financial Markets: A Leakage-Controlled Study](https://arxiv.org/abs/2611.18599) (Pattern Recognition vol. 182, 2027, per arXiv journal_ref)
  - *What it does:* Top-K SAEs on a six-layer Mamba trained on daily S&P 500 data. Apparent regime features vanish under leakage control.
  - *How it differs:* It uses daily panels, not LOB messages. The result is negative and cautionary, and it supplies the baselines any LOB SAE needs.
- [What Do Foundation Models for Market Microstructure Learn? A Controlled Study with Synthetic Limit Order Books](https://arxiv.org/abs/2610.20104) (ICAIF 2026)
  - *What it does:* GPT-style models trained on simulator order flow with known latent parameters. Probes recover the agent mix with R² of 0.92–0.97.
  - *How it differs:* Synthetic ground truth and supervised probes; no SAE. Its simulator-with-known-latents set-up is a ready testbed for checking whether SAE features recover the true latents.
- [TSAE: Structured Sparse Autoencoders for Interpreting Time-Series Forecasting Models](https://arxiv.org/abs/2610.04925) (arXiv preprint, 2026) and [Temporal Island Sparse Autoencoders for Interpreting Clinical Time-Series Models](https://arxiv.org/abs/2611.03420) (NeurIPS 2026, per arXiv comment)
  - *What they do:* SAE variants tailored to time-series models.
  - *How they differ:* Generic or clinical time series, not event or message streams, and no microstructure concepts. They supply methods to borrow, and they make the generic "SAE on a time-series model" contribution taken.
- [Exploring Representations and Interventions in Time Series Foundation Models](https://arxiv.org/abs/2409.12915) (ICML 2025, per arXiv comment)
  - *What it does:* Representation analysis and steering in time-series foundation models.
  - *How it differs:* Not LOB, and not SAE-based.

## Delta statement
No paper (to December 2026) has fitted an unsupervised sparse feature dictionary to an LOB message-stream model and matched its features to microstructure events (queue depletion, OFI, hidden-liquidity refills) under leakage and random-initialisation controls.

## Verdict: INCREMENTAL
The exact application is unclaimed: the arXiv API returns 0 hits for SAE plus order book. But it is the stated future work of 2610.28753, whose group owns the model and the tooling. SAEs on financial and time-series models now exist (2611.18599, TSAE, Temporal-Island SAE). A plain "we ran an SAE on LOBS5 and found an OFI feature" paper would be seen as a straightforward transfer, and it is likely to be scooped within 6–9 months. The novelty is medium, with a high scoop risk.

**Sharper version (possibly NOVEL):** Use SAE features as a *hypothesis generator for new microstructure predictors* under a pre-registered falsification protocol, with three tests:
1. Features must beat a random-init-model SAE and raw-input baselines, as in 2611.18599.
2. Features must carry out-of-sample predictive content for short-horizon returns or fills beyond a known-feature library (multi-level OFI, queue imbalance, spread, trade-sign autocorrelation).
3. Features must replicate across venues (NASDAQ LOBSTER and a crypto L3 feed) and be validated on the 2610.20104-style synthetic simulators, where the true latents are known.

The two extra queries (#11, #12) found nothing matching this "discover unknown predictors with SAE plus a falsification test" framing.

## Feasibility
- **Data:**
  - LOBSTER: NASDAQ order-level messages with hidden executions. Free sample files exist ([LOBSTER access via Univie](https://vdc.univie.ac.at/data-access/lobster)); multi-stock histories need a subscription. Free tier: [unverified].
  - Crypto: [Binance public data](https://github.com/binance/binance-public-data) (data.binance.vision) gives trades and aggregated depth only. Tick-level books need [Tardis.dev](https://docs.tardis.dev/) (paid) or self-recording a public websocket. An order-level (L3) crypto feed, such as Coinbase's full channel, would have to be recorded live for 2–3 months [unverified].
  - Synthetic: simulators as in 2610.20104.
- **Model:** LOBS5 code is open source (per the landscape file). Whether the 2610.28753 weights are public is [unverified]. Otherwise, train an ~8M-parameter model, which is days on one consumer GPU.
- **Compute:** SAE training on cached activations is cheap (hours).
- **Effort:** about 6–7 person-months: 1.5 for data and model, 2 for SAE and baselines, 2 for the feature-validation protocol, 1 for writing.
- **Skills gap:** mechanistic-interpretability tooling (SAELens-style code), Mamba internals, LOB message reconstruction. All are learnable, but there is a lot to learn for a first paper.
- **[WRDS]:** not needed. TAQ is not required.
- **Feasibility score: 3/5.** The main risks are data (no free L3 multi-day history) and being scooped by the model's owners.

## Venue fit
ACM ICAIF is the most plausible venue, since the two closest papers are ICAIF '26. KDD (ADS track) or CIKM would fit the sharper "discovery plus validation" framing. NeurIPS or ICML main track would need a methods contribution, such as an SAE variant for event streams with a provable or synthetic-latent identifiability check; otherwise expect a workshop paper.
