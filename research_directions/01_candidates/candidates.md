# Phase 2 — Candidate long list

56 candidates. Gap IDs link to [gaps_master.md](../00_landscape/gaps_master.md). Contribution types:
(a) new method fixing a documented weakness · (b) new problem formulation · (c) principled transfer from another ML field ·
(d) dataset / benchmark / evaluation protocol · (e) theoretical or statistical result · (f) rigorous negative result /
reproducibility · (g) cross-disciplinary bridge. `[WRDS]` = needs WRDS for the full version. `[LLM-agent]` counts
against the cap of 2.

Screening batches (Phase 3) are given in the last column.

| # | Slug | One-sentence idea | Gap | Type | Batch |
|---|---|---|---|---|---|
| 1 | tsfm-membership-inference | Adapt membership-inference attacks to time-series foundation models to test, per series and window, whether financial test data sat in their pretraining corpora, and show how much "zero-shot" finance skill this explains. | GM-A1 | d, f, c | B1 |
| 2 | tsfm-cutoff-live-bench | A rolling benchmark that scores TSFMs on returns/volatility only after each model's release date, with cross-asset leakage controls (no correlated-asset bleed). | GM-A1, GM-F6 | d | B1 |
| 3 | firm-reidentification-attack | Show LLMs re-identify "anonymized" firms from financial statements and filing snippets, quantify how much of reported LLM fundamental-analysis skill this explains, and propose a provably harder anonymization. | GM-A2 | f, d | B1 |
| 4 | multilingual-lookahead-audit | Measure look-ahead bias of LLM signals in Chinese/Japanese/Korean markets using local-language news and market-specific cutoffs, testing whether bias is larger where pretraining coverage is thinner. | GM-A3 | d, f | B1 |
| 5 | staggered-cutoff-did | Identify the memorisation premium of LLM trading signals as a staggered difference-in-differences across model families with different training cutoffs. | GM-A4 | e, b | B1 |
| 6 | agent-eval-power | Variance-component model + power analysis + paired sequential (anytime-valid) tests for LLM-trading-agent benchmarks; show most published leaderboard gaps are not significant. `[LLM-agent]` | GM-B1 | e, d, f | B2 |
| 7 | equal-budget-multiagent | Compare multi-agent LLM trading systems with a single agent at equal token budget and net of token cost on post-cutoff data. `[LLM-agent]` | GM-B7 | f | B2 |
| 8 | llm-call-cascade | Value-of-computation controller that decides when a trading loop escalates from a cheap model to an expensive LLM, with a regret bound on cost-adjusted PnL. `[LLM-agent]` | GM-E5 | a | B2 |
| 9 | llm-signal-plus-classical | Leakage-free head-to-head: LLM used only as a calibrated signal feeding classical sizing/risk limits vs end-to-end LLM agents. `[LLM-agent]` | GM-E6 | f | B2 |
| 10 | report-judge-validation | Validate LLM-judge rubric scores of equity research reports against realised outcomes (forecast errors, returns). | GM-B10 | d, f | B2 |
| 11 | seed-mcs-reevaluation | Re-test ~10 KDD/CIKM stock-prediction models with seeds, model confidence sets and e-value comparisons; quantify how many published orderings survive. | GM-B2 | f, d | B3 |
| 12 | graph-placebo-test | A placebo-graph test (shuffled, degree-matched, sector-only graphs, PIT edges) for relational stock prediction, plus a learned edge-reliability gate. | GM-B3 | f, e | B3 |
| 13 | conformal-fdr-stock-selection | Conformal selection with finite-sample FDR control for stock picking when stocks share factors and calibration is serially dependent. | GM-C1 | e, a | B3 |
| 14 | anytime-valid-es-backtest | E-process for Expected Shortfall (via the joint VaR–ES elicitability) giving an anytime-valid online calibration + regulatory backtest. | GM-C2 | e | B3 |
| 15 | regime-conditional-conformal | Online conformal risk forecasts with coverage conditional on learned latent stress regimes (multivalid conformal with few episodes). | GM-C3 | a, e | B3 |
| 16 | retrain-trigger-drift | Conformal-martingale shift detection + theory-backed window choice to decide when and how much to retrain return models; trade compute for accuracy. | GM-F2 | a | B4 |
| 17 | countries-as-environments | Use the ~90 countries of public global factor data as natural environments for invariant / group-DRO / test-time-adaptive cross-sectional models; test out-of-country generalisation. | GM-F1 | c | B4 |
| 18 | analogue-context-tsfm | Retrieval-augmented TSFM forecasting that selects historical analogue regimes as context, evaluated at regime breaks. | GM-F3 | c | B4 |
| 19 | factor-zoo-concept-probes | Label the latent factors of deep asset-pricing models with the ~200 published anomaly signals (concept probes / sparse dictionary), testing whether "new" deep factors are re-discovered anomalies. | GM-H2 | c, g | B4 |
| 20 | online-fdr-factor-discovery-oosp | Use post-publication decay of the Open Source Asset Pricing signals as ground truth to evaluate and tune sequential FDR procedures for automated factor discovery. | GM-D1 | d, e | B4 |
| 21 | rashomon-risk-capital | Quantify predictive multiplicity (Rashomon set) of ML VaR/PD models and its implied variance in regulatory capital; propose a multiplicity-aware capital buffer. | GM-D2 | g, e | B5 |
| 22 | pd-oot-reject-inference | Evaluate tabular foundation models and GBMs for credit PD out-of-time and under reject-inference bias together (Freddie Mac / LendingClub). | GM-B9 | f, d | B5 |
| 23 | credit-fairness-partial-id | Partial-identification bounds on fairness metrics of credit models when outcomes of rejected applicants are missing, incl. LLM scorers. | GM-L1 | e, g | B5 |
| 24 | network-reconstruction-uq | Propagate uncertainty from interbank-network reconstruction (ensemble of max-entropy networks) into GNN systemic-risk estimates. | GM-C9 | a | B5 |
| 25 | tail-faithful-scenario-bench | Real-data benchmark of generative stress-scenario models on extremal dependence (tail coefficients, angular measure) and portfolio ES. | GM-G5 | d | B5 |
| 26 | generator-memorization | Data-copying / memorisation tests for financial time-series generators (diffusion, GAN, TSFM sampling) and show copying inflates "train-on-synthetic" backtests. | GM-G1 | d, f, c | B6 |
| 27 | fidelity-metric-meta-eval | Meta-evaluate synthetic-market fidelity metrics (stylized facts, MMD, signature distances) by how well they predict downstream decision error. | GM-B8 | d | B6 |
| 28 | sbi-misspecified-abm | Misspecification-robust simulation-based inference for market ABM calibration with posterior predictive checks on real LOB data. | GM-G3 | c | B6 |
| 29 | lob-gen-interventional | Interventional test suite for generative LOB models: inject metaorders and test square-root impact and decay vs empirical laws. | GM-G2 | d | B6 |
| 30 | llm-sim-leakage-protocol | Protocol to separate emergent from memorised behaviour in LLM market simulators (counterfactual/renamed assets, post-cutoff periods). | GM-A5 | d | B6 |
| 31 | sim2real-posterior-randomization | Train trading agents with domain randomisation over the SBI posterior of simulator parameters and measure sim-to-real gap. | GM-G4 | c | B6 |
| 32 | lob-sae-interpretability | Sparse autoencoders on LOB foundation models to find monosemantic microstructure features (queue depletion, OFI, iceberg). | GM-H1 | c | B7 |
| 33 | lob-ope-execution | Off-policy evaluation of execution policies on historical LOB data with an explicit, partially identified impact model. | GM-K1 | b, e | B7 |
| 34 | crypto-lob-shift-bench | Shift-aware, cost-aware LOB forecasting benchmark on redistributable crypto data (time and venue shifts). | GM-B6 | d | B7 |
| 35 | lob-conformal-quoting | Adaptive conformal intervals for short-horizon price and fill probability used directly to set market-maker quote widths. | GM-C5 | a | B7 |
| 36 | cost-aware-lob-training | Train LOB classifiers on a differentiable trading-cost-aware loss instead of 3-class proxy labels. | GM-E2 | a | B7 |
| 37 | dfl-constraint-gradients | Fix degenerate gradients of constrained portfolio DFL (cardinality, long-only) by perturbation/Fenchel–Young smoothing tuned to mandates. | GM-E1 | a | B8 |
| 38 | differentiable-backtester-apg | Analytic policy gradients through a differentiable, cost-aware backtester as an alternative to portfolio DRL. | GM-E3 | c, f | B8 |
| 39 | cost-turnover-dfl | End-to-end DFL with non-convex impact and turnover costs in training. | GM-E2 | a | B8 |
| 40 | online-regime-dfl | Online DFL with regime-adaptive learning rate / mixture of experts for portfolios. | GM-E7 | a | B8 |
| 41 | portfolio-cross-paradigm-bench | Fair benchmark of DFL vs DRL vs classical portfolios with costs and statistical tests on free data. | GM-B5 | d, f | B8 |
| 42 | no-trade-band-offline-hedging | Offline RL hedger with a learned no-trade band, regularised toward Whalley–Wilmott, trained on real crypto option quotes. | GM-E4 | a | B9 |
| 43 | hedging-reality-check | Real-quote benchmark showing when deep hedging beats cost-aware delta rules, with block-bootstrap tests. | GM-B4 | f, d | B9 |
| 44 | arb-free-conformal-iv | Conformal bands for implied-volatility surfaces that remain arbitrage-free (monotone/convex in strike, calendar-consistent) via shape-constrained conformal. | GM-C4 | e, a | B9 |
| 45 | iv-transfer-illiquid | Few-shot transfer of IV-surface models from liquid to illiquid underlyings judged by hedging error. | GM-F5 | c | B9 |
| 46 | edgar-supply-chain-graph | Point-in-time US customer–supplier graph extracted from 10-K major-customer disclosures with LLMs; temporal link prediction + spillover benchmark. | GM-I1 | d | B10 |
| 47 | pit-industry-embeddings | Chronologically consistent firm embeddings → industry classification evaluated on economic criteria (comovement, peer valuation, stability) vs GICS/SIC/TNIC. | GM-I2 | g, d | B10 |
| 48 | ma-temporal-link-prediction | M&A target and acquirer–target pair prediction as temporal link prediction on EDGAR-derived firm graphs. | GM-I3 | b, d | B10 |
| 49 | coherent-conformal-financials | Probabilistic financial-statement forecasting that respects accounting identities (forecast reconciliation) with conformal calibration on XBRL data. | GM-C6 | c, d | B10 |
| 50 | vintage-text-nowcast | Nowcasting with PIT text encoders + ALFRED real-time vintages and density forecasts. | GM-A6 | a | B10 |
| 51 | llm-monoculture-event-study | Identify LLM-induced correlated trading from many LLM outages/model-release events (multi-event design). | GM-J2 | b, g | B11 |
| 52 | decorrelated-llm-forecasters | Train/prompt LLM forecaster populations to minimise error correlation (negative-correlation learning) and measure information aggregation in prediction-market replays. | GM-J3 | c, g | B11 |
| 53 | financial-collusion-detection | Causal (intervention-based) collusion detection for learning market makers from observable quotes. | GM-J1 | b | B11 |
| 54 | amm-fee-ope | Off-policy evaluation of AMM dynamic-fee policies on logged on-chain swaps with endogenous arbitrageur response. | GM-J7 | b, c | B11 |
| 55 | polymarket-manipulation | Joint text + order-flow detection of prediction-market manipulation on public Polymarket data. | GM-J5 | b, d | B11 |
| 56 | ppi-text-panels | Prediction-powered inference for finance regressions with LLM-labelled text variables under panel dependence. | GM-C8 | e, c | B5 |

Counts by primary type (first letter): a 13 · b 6 · c 11 · d 13 · e 7 · f 5 · g 1 — with secondary types, every type (a)–(g) has ≥5 candidates.
Rejected on sight during generation (not screened, "apply X to Y"): "TSFM for realized volatility" (GM-F6 as stated),
"LLM option-strategy agent" (G-DV-7), "LLM-written stress narratives" (GM-G7), "auction design for LLM bidders" (GM-J8, infeasible solo),
"GNN for supply-chain momentum" (no insight beyond existing work).
