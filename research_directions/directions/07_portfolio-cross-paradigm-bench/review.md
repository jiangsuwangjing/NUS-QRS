# Review: 07 portfolio-cross-paradigm-bench (Phase 5, Reviewer 2)

Venue I reviewed for: **KDD 2027 Datasets & Benchmarks**, with notes for **ACM ICAIF 2027**. Reviewer date: 2026-12-13. I did not write the proposal.

**Not killed.** I found no paper that compares optimization-layer DFL, direct E2E policies, DRL and classical rules under one protocol with several mandates and multiplicity-aware inference. I did find four relevant neighbours that the proposal does not cite (below). The novelty is real but combinatorial, and the evaluation design has two serious statistical flaws (pseudo-replication and a "sealed" hold-out that has already been observed).

## Summary
The proposal is a benchmark plus an audit. It runs about 12 arms from 4 families (classical; DFL layers via cvxpylayers/SPO+; E2E Sharpe/utility policies; PPO/SAC with EIIE) on 4 free universes (Ken French 49 industries and 100 size×BM portfolios, about 20 Yahoo ETFs, CSI300 from Qlib, with crypto optional). It uses 4 mandates (long-only, dollar-neutral long-short, cardinality ≤10, turnover cap) and one proportional cost model in both training and evaluation. Splits are expanding-window walk-forward, with seed × config distributions. Inference uses the Ledoit–Wolf Sharpe test, SPA/RC, MCS, DSR, and a mixed model with a family × mandate term. The design is "pre-registered", with a hold-out of 2023-01 to 2026-12. The deliverable is the `pf-bench` package. The headline question is which paradigm wins net of costs, under which mandate.

## Novelty attack

### Search log (independent of novelty_check.md; 2026-12-13)
| # | source | query / action | relevant hits |
|---|---|---|---|
| 1 | WebSearch | benchmark comparing end-to-end portfolio optimization, predict-then-optimize and RL against equal weight | 2311.07633 (PtO/PnO benchmark incl. portfolio), 2609.04917 (review); no cross-paradigm benchmark |
| 2 | WebSearch | "differentiable optimization" portfolio "reinforcement learning" "minimum variance" empirical comparison 2026 | 2602.17098, 2508.10776, 2507.01918, 2203.11318: all two-paradigm |
| 3 | OpenAlex (from 2025-06) | unified evaluation deep learning portfolio allocation methods classical baselines transaction costs model confidence set | **2604.24486** (cross-family DL/DRL vs EW/60-40/MVO), Sahu & Bhandari 2026 (known) |
| 4 | OpenAlex cites | forward citations of 2601.04062, 2612.02021, Kruthof & Müller FRL 2025, 2607.00475, 2311.07633, QuantBench 2504.18600 | Kruthof citers: "Training-Intensity-Aware Evaluation of DRL for Portfolio Allocation" (MLBDBI 2026, DOI 10.1109/mlbdbi71498.2026.11808878, OpenAlex record only), Unstable Gains, CapRL; QuantBench citers: all LLM/factor/alpha benchmarks; **none cross-paradigm** |
| 5 | WebSearch | portfolio benchmark "decision-focused" "deep reinforcement learning" "equal-weight" "Ledoit-Wolf" leaderboard 2026 | 2601.04062, 2605.17307, 2503.13544: no leaderboard |
| 6 | WebSearch | "pre-registered" backtest ML portfolio allocation benchmark multiple testing | 2611.35631 has a pre-registered replication section (already cited); Arnott–Harvey–Markowitz backtesting protocol [unverified, not cited as prior art] |
| 7 | WebSearch (last 6 months) | 2026 benchmark long-only / long-short / cardinality / turnover constraints, learned allocators, DL vs RL | **2606.09420** (benchmark with constrained QP layer + costs), **2605.01176** (SPO turnover) |
| 8 | WebSearch (Nov–Dec 2026) | "end-to-end" portfolio RL "predict-then-optimize" unified comparison same data costs | nothing new after Nov 2026 |
| 9 | arXiv API (by date) | abs:portfolio AND (optimization layer OR decision-focused OR predict-then-optimize) AND abs:"reinforcement learning" | 4 hits (2606.12612, 2501.17992, 2411.10496, 2312.05250): none a benchmark |
| 10 | Semantic Scholar | benchmark end-to-end portfolio DFL RL classical comparison | did not run: HTTP 429 |
| 11 | `lit.py text` | QuantBench 2504.18600 and FinWorld 2508.02292 full text, checked for DFL / 1/N / MVO | QuantBench has "end-to-end modeling" and MVO stages but no differentiable-layer DFL; FinWorld's portfolio task is RL vs rule-based. Confirms the authors' reading |

### Findings: relevant work the proposal omits (all verified from the fetched arxiv.org/abs metadata)
1. **Geng, Ruan, Wang, Li, Wang et al., "Benchmarking PtO and PnO Methods in the Predictive Combinatorial Optimization Regime", arXiv 2311.07633, NeurIPS 2024 Datasets & Benchmarks.** This benchmark covers 11 PtO/PnO (DFL) methods on 8 problems, and **one of them is a Markowitz portfolio QP on Quandl stocks**. It found PnO beat PtO on 7 of 8. It is the direct D&B precedent for the "DFL vs PtO" half of the study. Reviewers will ask what this proposal adds on the DFL side beyond real costs and mandates. **Must cite.**
2. **Zhang, Cheng, Leung, "Benchmarking Deep Time Series Models for Equity Portfolios", arXiv 2606.09420 (Jun 2026).** This is a CRSP benchmark with 15 forecasters, a constrained-QP portfolio layer (capacity, beta, industry, leverage, turnover), cost sweeps and SMAA rank-acceptability. It reports that no model dominates and that net Sharpe at 20 bps is negative. It weakens the claims that the cost sweep and "constraints as an axis" are new. It covers PtO only, with no DFL, E2E or RL arms. **Must cite and contrast.**
3. **Ozechi, Francis, Yakanu, Byers, "Comparative Evaluation of Modern Deep Learning Methodologies for Portfolio Optimization", arXiv 2604.24486 (Apr 2026).** This compares GNN, DRL, Transformer and autoencoder arms against equal-weight, 60/40 and MVO on equities, ETFs and bonds. It finds that MVO wins on Sharpe and that standalone DRL does worst. It is weak (no inference, no costs in training), but it already makes a "cross-family, classical wins" claim. Cite it.
4. **Wang & Hasuike, "Decision-Induced Ranking Explains Prediction Inflation and Excessive Turnover in SPO-Based Portfolio Optimization", arXiv 2605.01176 (May 2026).** This is the same authors as the planned reproduction target 2601.04062. It shows that SPO portfolios have excessive turnover and need clipping or partial adjustment. It is directly relevant to fair tuning of the DFL arm under M4 and to the cost-in-loss ablation.

**Verdict on novelty:** medium, and lower than the proposal's own table suggests. The "1/N or MVO is hard to beat net of costs" headline is already established for DRL (Kruthof & Müller 2025; Unstable Gains 2026), for E2E (2607.00475), for forecasters behind a QP layer (2606.09420), and loosely across DL families (2604.24486). What remains new is (a) DFL layers on the same leaderboard as DRL/E2E, (b) a mandate axis, and (c) uniform multiplicity-aware inference. That is enough for a benchmark paper only if the mandate × family interaction is shown with valid statistics, and the current design does not deliver that (see below). Scoop risk from QuantBench and FinWorld remains: neither has a DFL arm yet, and both have resources to add one fast.

## Evaluation attack
1. **Pseudo-replication in the headline mixed model (fatal as written).** $SR_{a,u,m,s}$ treats seeds and top-3 configs as replicates. All seeds of all arms are evaluated on the *same* market path, so seed variance is optimiser noise, not sampling uncertainty about returns. A mixed model with ε iid over (a,u,m,s) will report tiny standard errors and a "significant" family × mandate interaction almost surely. The unit of inference must be time (blocks of the return series). Either bootstrap the whole mixed-model fit over block-resampled dates, or model per-date net returns (or loss differentials) with HAC/clustered errors, and treat seed as a nuisance random effect nested within arm.
2. **The "sealed, pre-registered" hold-out has already been observed.** The 2023-01 to 2026-12 data exist today. The researcher, the published arms and the ETF list were all designed after seeing those markets (2023–24 mega-cap momentum, the 2025 tariff shock). Pre-registration controls the analyst's forking paths but not this. Call it "frozen-protocol evaluation". If the authors want a genuine out-of-sample claim, they should add a true forward test (e.g. Jan–Jun 2027 paper-traded from the tagged release), even though it is short.
3. **Power is not credible at cell level.** For two highly correlated strategies (ρ≈0.9), the SE of the annualised Sharpe difference is about √(2(1−ρ)/T_years). That is about 0.12 over 15 years and about 0.22 over the 4-year hold-out, giving MDEs of about 0.35 and about 0.6 Sharpe. Typical gaps between learned and classical arms are below this. Combine that with BH over 16 cells, plus SPA, plus MCS, plus DSR, plus the mixed model. The likely result is "MCS contains everything", which is the authors' own failure mode (i). The power analysis must be done **before** the study (it is cheap with classical arms) and should set the minimum design: which universes, mandates and frequency.
4. **Four "universes" amount to about two independent markets.** U1 and U2 are both US-equity Ken French portfolios built from the same CRSP stocks. The paradigm-level claim really rests on US equities, one ETF set and China. Present U1/U2 as one market and add a genuinely different one (e.g. Ken French international or developed-market portfolios, or futures via 2607.00475's universe if obtainable).
5. **Cost realism is weak where it matters.**
   - Ken French industry and size×BM portfolios are not tradable instruments. A 5 bps cost on them ignores the costs of their internal rebalancing, especially for small-cap/high-BM corners of the 100-portfolio set.
   - M2 (dollar-neutral, gross ≤2) has no borrow fee and no short-rebate spread. On CSI300, retail single-stock shorting is effectively unavailable, so M2-on-U4 is not a realistic mandate.
   - China also has 0.05% sell-side stamp duty, T+1 settlement and ±10% price limits. A flat 10 bps understates costs, and limit-locked stocks cannot trade.
   - Proportional costs only, with no impact term, are fine for 49 industries but should be stated as a limitation.
6. **Arm definitions are technically shaky under the mandates.**
   - SPO+/PyEPO targets linear (and integer) objectives. For a mean-variance QP, the "SPO+" arm needs a stated surrogate, or the arm should be dropped in favour of cvxpylayers regret loss.
   - M3 (cardinality ≤10) is non-convex. cvxpylayers cannot differentiate through it, so DFL arms must use a relaxation (top-k after a convex solve, or an L1/entropic surrogate), and E2E arms need a differentiable top-k. That breaks "same projection for all arms" and needs explicit specification.
   - EIIE was designed for long-only crypto. Its M2 variant is a new method, not a baseline.
7. **Selection, look-ahead and survivorship.**
   - The ~20 ETFs are picked today: liquid ETFs that survived to 2026. That is survivor selection. Fix the list using a pre-2012 rule (e.g. the largest AUM per asset class as of the first test year).
   - Ken French data are revised retroactively each year (CRSP vintage changes). Pin and hash a vintage, and check whether redistribution of the snapshot is allowed.
   - Crypto top-20 by trailing volume with missing delisted pairs is survivorship-biased, which the proposal states. Keep it out of any headline claim.
   - Check whether the chenditc Qlib release actually contains dated CSI300 membership (`instruments/csi300.txt` with start/end dates) before claiming point-in-time.
8. **DSR trial count is mis-specified.** Seeds of the same config are not independent strategy trials. DSR needs the effective number of trials (e.g. from the correlation of the trial return series), not configs × seeds. Otherwise it is over-penalised and becomes a strawman for learned arms.
9. **Missing or dated baselines.**
   - Ledoit–Wolf 2004 linear shrinkage is a weak "strong classical" in 2027. Add nonlinear shrinkage GMV (Ledoit–Wolf 2017/2020) [unverified citation; verify before use] and volatility-timing / inverse-vol.
   - Add DeMiguel-style norm-constrained MVO [unverified] and a no-trade / buy-and-hold policy (2609.04917 lists this as a minimum bar).
   - Add one online portfolio selection method (OLMAR/UP), since the DRL community uses OLPS as a baseline.
   - A KDD 2027 D&B reviewer will also ask why there is no LLM-agent or time-series foundation-model arm. Justify the exclusion in one paragraph.
10. **Too many inferential layers without a primary hypothesis.** Pre-register one primary test, e.g. "MCS on net CE utility over the hold-out, pooled across universes, per mandate". Treat everything else as secondary or descriptive. Otherwise the inference suite is itself a garden of forking paths.

## Feasibility attack
- **Data: OK (tested 2026-12-13 with curl).** Ken French 49-industry daily zip: HTTP 200, 4.18 MB. 100 size×BM daily zip: HTTP 200, 15.8 MB. chenditc/investment_data latest release: tag 2026-12-12, `qlib_bin.tar.gz` 575 MB. Binance monthly kline zip: HTTP 200. Yahoo v8 chart endpoint: HTTP 200 (unofficial, and its terms of service bar redistribution). WRDS is not needed. The CSI300 PIT membership file is not yet verified.
- **Compute is underestimated by roughly an order of magnitude.** "1,900 runs" counts arm × universe × mandate × seed. It omits B=20 tuning draws, top-3 configs, and yearly refits (about 30 refits for U1/U2 tested 1990–2026). A rough count per (learned arm, universe, mandate) is (20 + 30) × 30 refits, or about 1,500 trainings. Across about 6 learned arms × 4 × 4, that is about 140k trainings. DRL at even 10 min per training does not fit 2–3 GPU-weeks on one consumer GPU. **Required:** refit every 3–5 years, tune only once per decade, limit DRL to U1 + U3 and 2 mandates, and report the reduced design honestly.
- **Engineering load for a solo undergrad.** About 12 arms × 4 mandates (including non-convex M3), a differentiable environment, a gym environment and a stats suite, all in Jan–Apr 2027, is ambitious. The theory is within the profile (`arch` has SPA/MCS; the Ledoit–Wolf Sharpe test is short). The risk is strawman implementations of DRL and DFL. Reproduction checks for 3 source papers are well planned but will consume M2–M3 on their own.
- **Venue timing.** KDD 2027 D&B cycle 2 (paper 25 Jan 2027) is infeasible for the full study, as the proposal itself notes. A KDD submission realistically means KDD 2028 cycle 1, after graduation. ICAIF 2027 (~Aug) is the realistic first target. NeurIPS 2027 E&D (~May) is only possible with a cut-down U1-only, 2-mandate version.
- **KDD D&B fit.** The data are all existing public data; the resource is the protocol and package. D&B reviewers want a new dataset or task, maintenance commitments and documentation (datasheet, licence). The Yahoo and Ken French redistribution limits mean the "dataset" is a download script. That is acceptable but weaker. ICAIF reviewers would value the finance realism more.

## Score & recommendation
- **KDD 2027 D&B (as proposed): 4/10, Weak reject.** The question is useful and the resource could be well built. But the headline statistic is pseudo-replicated, the "sealed" hold-out has already been observed, the cell-level tests are underpowered, the compute plan does not add up, and 2311.07633 and 2606.09420 are uncited and narrow the delta.
- **ICAIF 2027, with the changes below: 6/10, Weak accept.**
- Killing paper: **none**. Closest omitted neighbours: 2311.07633 (NeurIPS 2024 D&B), 2606.09420, 2604.24486, 2605.01176.

## Required changes (in priority order)
1. **Fix the inference unit.** Replace the seed-replicate mixed model with date-block inference: either a block bootstrap of the whole pipeline over test dates, or HAC/clustered regression on per-date net-utility differentials, with seed as a nested nuisance effect. Pre-specify **one** primary test per mandate, and run an *ex-ante* power / minimum-detectable-Sharpe analysis that fixes the design (number of universes, mandates, test span) before any learned arm is trained.
2. **Make the out-of-sample claim honest and shrink the grid to fit compute.**
   - Rename the 2023–26 "sealed hold-out" to frozen-protocol evaluation, and add a genuine forward paper-trade window from the tagged release (Jan 2027 onward).
   - Fix the ETF list by a rule dated to the first test year, and pin data vintages.
   - Recount compute including tuning × refits, then cut to about 2 markets (merge U1/U2, keep U3 or U4) × 3 mandates, with 3–5-year refits.
3. **Strengthen the arms and position against the missed neighbours.**
   - Cite and contrast 2311.07633, 2606.09420, 2604.24486 and 2605.01176.
   - Specify how each family handles the non-convex cardinality mandate, and replace or justify SPO+ for a QP.
   - Add nonlinear-shrinkage GMV, inverse-vol, buy-and-hold/no-trade and one OLPS method as baselines.
   - Use realistic China frictions (stamp duty, T+1, price limits, no M2) and borrow costs for M2.

## Author response

*(Author, 2026-12-13.)*

**Novelty findings**
- 2311.07633: Accepted. Verified (NeurIPS 2024 D&B). Its portfolio task is a 50-stock Quandl Markowitz QP scored by regret. Changed: Gap, Novelty delta row, related_work #7, references.bib.
- 2606.09420: Accepted. Cited and contrasted in Problem, Gap and the Novelty delta. Cost sweeps and constraint controls are no longer claimed as new.
- 2604.24486: Accepted. Cited in Problem, Gap and the Novelty delta.
- 2605.01176: Accepted. Its clipping and partial-adjustment stabilisers are now in the DFL arm's tuning space (Proposed approach, Risks).
- Novelty is "medium, lower than the table suggests": Accepted. Novelty score 3→2.5. The delta is restated as DFL on the leaderboard + mandate axis + date-unit inference. A post-review addendum was added to novelty_check.md.

**Evaluation attack**
1. Pseudo-replication: Accepted. The seed-replicate mixed model is removed. The deployed series is now the seed-ensemble per arm. Inference uses a stationary block bootstrap over dates. Seed dispersion is a nested nuisance effect, carried into secondary tests by a two-level bootstrap. Changed: Proposed approach, "Inference (unit = date)".
2. Hold-out already observed: Accepted. It is renamed "frozen protocol" and pinned by hashes. A genuine forward window has been added, paper-traded from the tag. The tag can only come once the arms exist (Apr 2027), so the window runs about 3 months to submission, not from Jan 2027. It is labelled descriptive with no power.
3. Power: Accepted. An ex-ante power/MDE analysis on classical arms in Month 1 fixes the design (MDE ≤ 0.3 rule) before any learned arm is trained. The primary test runs on the 37-year US span (MDE ≈ 0.21 at ρ = 0.9). The ETF replication (MDE ≈ 0.32) is likely descriptive. The 4-year window is no longer used for inference.
4. Two markets, not four: Accepted. 100 size×BM is now a robustness set. The core is US + ETFs, with CSI300 as a secondary market. Partly not addressed: no additional developed-market universe, for compute reasons. CSI300 is the "genuinely different" market, and it depends on the membership check.
5. Cost realism: Accepted.
   - Size-graded κ (5–30 bps) on the 100 size×BM set; non-tradability of Ken French portfolios stated as a limitation.
   - 25 bps/yr borrow fee on M2.
   - CSI300: stamp duty, limit-locked/suspended stocks untradable, no M2.
   - No impact term, stated.
   - The exact historical stamp-duty schedule still has to be checked in M1.
6. Arm definitions: Accepted.
   - SPO+ is dropped as an arm and kept only as a reproduction check.
   - M3 now has a stated relaxation per family and is secondary only (it no longer claims "same projection").
   - EIIE/PPO runs only under M1/M4.
7. Selection and survivorship: Accepted.
   - The ETF list now comes from a slot rule (earliest launch ≤ 2006).
   - Ken French and Qlib vintages are pinned by SHA-256; scripts are shipped, not data.
   - Crypto is dropped.
   - CSI300 dated membership is flagged as unverified, with "drop if absent" as the fallback.
   - Residual: ETFs that closed before 2026 cannot enter the slot rule, so some survivorship remains. It is now stated in the proposal as a residual bias.
8. DSR trials: Accepted. DSR now uses the effective number of trials (correlation clusters), not configs × seeds.
9. Baselines: Accepted.
   - Added NL-shrinkage GMV (Ledoit–Wolf 2020, verified; now the primary benchmark), norm-constrained MVO (DeMiguel et al. 2009, verified), inverse-vol (Kirby–Ostdiek 2012, verified), buy-and-hold and OLMAR (Li–Hoi 2012, verified).
   - Naive risk parity, momentum and SAC are cut to stay at 12 arms.
   - LLM/TSFM exclusion is justified in one paragraph.
10. No primary hypothesis: Accepted. There is one pre-specified SPA per core mandate (Holm over 3; benchmark NL-GMV) on the US market. MCS, LW tests, the interaction and DSR are labelled secondary.

**Feasibility**
- Compute underestimate: Accepted. Recounted with tuning × refits (the original design was about 140k trainings).
  - The new design has 5-year refits, tuning once per decade, S = 5, DRL on M1/M4 only, and 2 core markets × 3 mandates: about 2,500 trainings, or about 3–4 GPU-weeks.
  - Per-run times are estimates, to be measured in M2. Feasibility score 4→3.5.
- Engineering load: Accepted in part. Arms were cut (no SAC, no DR-E2E, no Uysal arm). The load is still heavy for one person, which is reflected in the score.
- Venue timing and KDD D&B fit: Accepted. Primary target retargeted to ICAIF 2027. NeurIPS E&D only as a US-only, 2-mandate cut. KDD 2028 D&B cycle 1 only if a leaderboard and datasheet are maintained. CIKM dropped.

**Not addressable now**
- Whether the chenditc release has dated CSI300 membership. The release is 575 MB, and it will be checked in Month 1.
- Scoop risk from QuantBench and FinWorld adding a DFL arm. This can only be reduced by speed and by preprinting the protocol.
