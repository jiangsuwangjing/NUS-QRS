# Do Published Stock-Prediction Models Survive Their Own Test Window? A Post-Selection Audit of the Qlib/CS-Venue Model Zoo

**One-line pitch:** Re-run 6–8 published deep stock-prediction models on A-share data from after each paper's own test window ended (now 3–6 years of data no author could tune on). Split the gap between the published number and today's performance into a *reproduction gap* (vendor and protocol) and a *post-selection decay*, both measured against an equally tuned LightGBM. Then test, with power stated up front, which published "A beats B" claims still hold.

**Area(s):** statistics/evaluation methodology + asset pricing (cross-sectional return prediction); touches TS forecasting.
**Contribution type:** (f) empirical audit / negative-results study, (d) resource (seeded prediction panels + harness; living leaderboard as a follow-up).

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027** (primary). 2026 edition: deadline 2 Aug 2026, extended to 9 Aug (per CFP mailing-list post found via search); **2027 TBA, expect ~early Aug 2027**.
- **KDD 2028 Datasets & Benchmarks, cycle 1** (secondary, only if the living leaderboard is running at submission): **TBA, expect ~late Jul 2027**.
- **CIKM 2027** (stretch, applied track): CIKM 2026 full-paper deadline was 23 May 2026 (cikm2026.diag.uniroma1.it); **2027 TBA, expect ~late May 2027**.
- KDD 2027 D&B cycle 2 (paper 25 Jan 2027, verified on kdd2027.kdd.org) is **dropped**: Month 1 is calibration, so it cannot be met.

## Problem & motivation
Cross-sectional stock-prediction papers at KDD, CIKM, AAAI and ICDM report gains of 0.002–0.01 in daily rank-IC over the previous state of the art, mostly on CSI300/CSI800. In the Qlib zoo they share the test window 2017-01-01 to 2020-08-01 (checked in the Qlib HIST config). Each new model is selected, tuned and written up after its authors have seen a reused test window. Finance has a template for this selection problem: McLean and Pontiff split anomaly returns into in-sample, out-of-sample and post-publication periods. Jensen, Kelly and Pedersen, Chen and Zimmermann, and Meng and Chen (2026, 210 anomalies through 2024) extended that replication agenda. Azevedo, Hoegner and Velikov (SSRN 4702406) move it to *finance ML strategies*: they ask how much typical ML return forecasts lose when restricted to post-publication anomaly inputs, after 2005 and net of costs. No one has audited the *CS-venue architectures* against the end of *their own* test windows.

- **For finance:** practitioners pick architectures from these papers. Whether HIST, TRA, DoubleAdapt or MASTER still beat a properly tuned LightGBM on 2021–2026 data is a directly useful answer.
- **For ML:** this is the finance version of "are we really making progress?" (Dacrema et al.) and the ImageNet re-test (Recht et al.). Here time supplies the fresh test set. The audit also reports, per claim, whether the original test window was ever long enough to support it.

## Gap in the literature
- **Azevedo, Hoegner and Velikov (SSRN 4702406, working paper)**: ML *strategies* built from published anomaly *inputs*. The audited object is a finance ML pipeline. The audit dates come from the inputs' publication dates. Not covered: CS-venue architectures, their own selection windows, or their published pairwise claims.
- **Meng and Chen (arXiv 2605.23905)**: McLean–Pontiff for 210 anomaly *signals*. Here "ML/LLM" names the era, not the predictors.
- **Klinger (ICAIF 2026)**: audits seeding in 10 papers and runs generic architectures under shared conditions. No published stock-specific models, no post-selection holdout.
- **FINSABER (KDD 2026)**: LLM strategies over longer windows. **FinTSB (Frontiers of CS 2026)** and **QuantBench (2504.18600)**: unified benchmarks on fixed windows. **LOBCAST**: LOB models. None of these uses a post-selection split.

**Missing:** a re-run of the published deep cross-sectional models on data strictly after their selection windows that (i) separates the reproduction gap from post-selection decay, (ii) audits the *claim as published* (the authors' baselines) separately from the *architecture* (equal tuning), and (iii) reports each claimed ordering together with the minimum detectable effect, so that "unresolved" is read against power.

## Proposed approach
**Models (4 controls + 6 core treated + 2 stretch).** Never-treated controls (Qlib configs): Linear, LightGBM, MLP, GRU. Core treated models: DoubleEnsemble (ICDM 2020), TRA (KDD 2021), AdaRNN (CIKM 2021), HIST (2021), all in `microsoft/qlib/examples/benchmarks`, plus DoubleAdapt (KDD 2023) and MASTER (AAAI 2024) from the official SJTU-DMTai repos. Stretch: DDG-DA (AAAI 2022; meta-learning wrapper) and FactorVAE (AAAI 2022; no official Qlib config). These are dropped and reported if porting takes more than two weeks. IGMTF and TCTS are dropped because their release dates are unverified.

**Event and periods.** The event for model m is e_m, the end of the test window *in its own paper*. Month 1 checks this window against each paper; it is not assumed to be the Qlib window. Periods:
- P1 = the paper's test window.
- POST = e_m to 2026-12-11.
- POST is split into P2 (before public release d_m) and P3 (after d_m), *descriptively only*. Publishing an architecture discloses no tradeable signal, so no publication-effect mechanism is claimed. P2 is only 2–14 months for the zoo models.

**Three-step decomposition per model** (all values seed-averaged RankIC minus the LightGBM control):
1. **Published** (number in the paper's table, minus that paper's own LightGBM number where reported).
2. **Reproduced P1**: same window and paper config, on the community data under our protocol. *Reproduction gap* = 1 − 2 (vendor + protocol). For MASTER, the repo states that the published valid/test data were dumped with the wrong processors and cover ~95% of stocks. The repo also says the original data can no longer be regenerated, so the authors re-released community-data results for seeds 0–4. For MASTER the gap is therefore measured against both the paper and that re-release.
3. **POST**: same protocol with annual rolling retraining. *Post-selection decay* = 2 − 3.

**Primary estimand (pre-registered, one).** On CSI300, model m at its paper config versus LightGBM tuned with the shared 20-trial HPO budget, both averaged over 5 seeds: δ_m = E_POST[RankIC_m − RankIC_LGBM] − E_P1[same]. Everything else is labelled secondary or exploratory in the OSF pre-registration.

**Inference (fixed-sample, primary).** δ_m and each ordering use Newey–West HAC t-tests and a stationary block bootstrap (block length chosen by Politis–White) on the daily difference series. The cross-model "decay vs controls" analysis is descriptive. Its p-values come from randomization inference: rerun the same contrast at placebo event dates inside the pre-2017 data and at permuted model labels, rather than from clustered SEs with few units. Multiplicity across orderings: Holm and Benjamini–Hochberg.

**MDE table first.** For each model and pair, we compute the minimum detectable effect at 80% power from the measured HAC variance. A rough prior from the review: SD ≈ 0.075 over 750 days gives SE ≈ 0.0027 and an MDE ≈ 0.008, or ≈ 0.012–0.015 after multiplicity. That exceeds most claimed gains. We pre-commit to classifying each ordering as *survives / reverses / unresolved-but-powered / underpowered*. The headline is the size of the reproduction gap and of δ_m, plus the share of claims that were *never testable* on their original windows. It is not "most are unresolved".

**Two audits.** (A) *Claim as published*: paper configs for the proposer and for its baselines as the authors ran them (Qlib configs where the paper used them). This audit checks each "A > B" claim from the paper's main table (expected 25–40 pairs among the core models). (B) *Architecture*: every model, LightGBM included, gets the same single HPO budget (20 trials, rolling validation, CSI300).

**Regime and style.** Report RankIC raw and size-neutralised. Size proxy: log 20-day mean traded amount from the OHLCV data, since market cap is not guaranteed in the community data. Add model × regime interactions for 2021 bull, 2022–23 drawdown, Jan–Feb 2024 small-cap crash and post-Sep-2024 rally. Crowding is *not* tested, because no public A-share quant-fund holdings exist.

**Variance decomposition.** Crossed random effects on yearly RankIC: model + seed + HPO + year + model×year (as in Bouthillier et al.). Descriptive.

**Follow-up (not in the core paper).** Freeze the harness on 2027-01-01 and run a prospective living leaderboard on monthly data releases. Only there, where optional stopping really happens, use e-processes, sequential MCS (Arnold et al.) and rank confidence sequences (Khosravi and Huo).

## Why this should work
- **Data exist and are verified.** The community dataset `chenditc/investment_data` is the source the Qlib README points to, since the official dataset is "disabled temporarily". Its release `2026-12-12` has `target_trade_date` 2026-12-11. The MASTER authors themselves moved to this dataset.
- **Fragility is documented.** Qlib's README reports ±σ over seeds that overlap for neighbouring models. QuantBench documents seed variance. Klinger shows a seed alone flips rankings.
- **The decomposition does not depend on power for every pair.** The reproduction gap and δ_m pool many days per model, so they are estimable even when individual orderings are not. The MDE table is a finding in its own right: it shows how many days of test data each claimed gain would have needed.

## Novelty delta
| | Unit audited | Holdout defined by | Reproduction gap separated | Claim vs architecture audit | Powered inference (MDE) |
|---|---|---|---|---|---|
| McLean & Pontiff (JF 2016); Meng & Chen (2605.23905) | anomaly signals | signal publication | n/a | n/a | t-tests |
| Azevedo, Hoegner & Velikov (SSRN 4702406) | finance ML strategies | publication of *input* anomalies | no | no | not stated [abstract-level only] |
| Klinger, ICAIF 2026 | generic architectures | none (shared window) | no | no | no |
| FINSABER, KDD 2026; FinTSB (2502.18834); QuantBench (2504.18600) | LLM strategies / unified benchmarks | none or longer window | no | no | no |
| **This work** | **published CS-venue architectures** | **end of each paper's own test window** | **yes** | **yes** | **yes, pre-registered** |

The inference tools are off-the-shelf. The novelty is the audit design and the empirical result (novelty: medium).

## Data
- **A-share daily OHLCV + point-in-time index membership (Qlib bin):** [chenditc/investment_data releases](https://github.com/chenditc/investment_data/releases). Link checked 2026-12-12: OK (tag `2026-12-12`, `qlib_bin.tar.gz` 575,222,051 bytes; manifest `target_trade_date: 2026-12-11`; README documents historical membership intervals). The data are rebuilt daily from Tushare and other sources, so history may be revised. We **pin tag `2026-12-12` and publish its SHA-256**. Scripts are Apache-2.0. Raw-data redistribution is unclear, so only derived prediction panels and code are released. Free. The [Qlib README](https://github.com/microsoft/qlib) (checked: OK) confirms the official CN dataset is disabled.
- **Model code:** [Qlib benchmarks](https://github.com/microsoft/qlib/tree/main/examples/benchmarks), [MASTER](https://github.com/SJTU-DMTai/MASTER) (data notice read 2026-12-13) and [DoubleAdapt](https://github.com/SJTU-DMTai/DoubleAdapt): all OK.
- **Publication dates:** arXiv v1 via `lit.py verify`; proceedings dates via [DBLP](https://dblp.org/) (OK).
- US leg dropped from scope. A clean version would need CRSP **[WRDS]**.

## Experiments & evaluation
- **Controls/baselines:** Linear, LightGBM (Qlib config *and* HPO-20), MLP, GRU; a 5-seed ensemble of the controls; an equal-weighted Alpha158 composite; a short-term reversal signal.
- **Metrics:** daily RankIC (primary), IC, ICIR; secondary TopK-Drop (k=50, drop 5) excess return over CSI300, IR, max drawdown, turnover.
- **Costs over time:** open 0.05%; close 0.15% until 2023-08-25 and 0.10% from 2023-08-28, when stamp duty was halved; stress case at 2×. Limit-up/down (9.5%), suspensions and T+1 are checked on the community data against Qlib tradability flags, with a spot-audit of 50 stock-days.
- **Leakage safeguards:** Qlib point-in-time features (adjusted OHLCV only); labels are t+1→t+2 returns; point-in-time membership; HPO only on rolling validation windows before each test year; the analysis code and primary estimand are frozen on OSF before any POST predictions are scored.
- **Splits:** P1 / POST (P2/P3 descriptive); regime sub-periods; CSI300 primary, CSI800 robustness (paper configs, 5 seeds, no HPO).

## Expected results & what would count as failure
- **Expected:** a non-trivial reproduction gap for several models (vendor + protocol). δ_m < 0 for most treated models, with LightGBM-HPO within the MDE of most of them. Many published orderings were underpowered even on their original windows. Year effects exceed architecture effects. Adaptive models (DoubleAdapt) may decay less, which would be a useful positive finding.
- **Failure:** (a) the reproduced P1 is so far from the published numbers (> 2σ seed spread for most models) that POST decay cannot be compared with the paper; the paper then becomes a reproduction study. (b) Fewer than 5 treated models port. (c) The MDE exceeds every δ_m, leaving only the MDE table and the reproduction gap, which is a workshop-level result.

## Risks & mitigations
| Risk | Mitigation |
|---|---|
| Vendor/protocol change (MASTER data notice) | Explicit reproduction-gap component; MASTER's own community-data re-release as anchor |
| Underpowered orderings | MDE table first; pre-committed four-way classification; pooled δ_m as primary |
| Few models / porting failures | 6 core models already have runnable code; stretch models reported if dropped |
| Style/regime confound | Size-neutralised RankIC; model × regime terms |
| Garden of forking paths | One pre-registered primary estimand; all else labelled secondary |
| Scoop (crowded genre) | arXiv preprint at Month 4 |

## Compute & timeline
Compute (CSI300): 10 models × 5 seeds × ~6 annual refits = 300 paper-config fits. HPO-20: 10 × 6 × 20 = 1,200 single-seed trials, then 300 fits at the chosen config. CSI800 robustness: 300 fits. Total ≈ 2,100 fits. About 1,500 of these are deep models at ~0.3–1 GPU-h each, so **≈ 500–1,000 GPU-h (4–6 weeks of continuous use of one consumer GPU)**. If this overruns, cut to biennial refits for HPO.
- **Month 1 (Jan 2027):** Qlib + pinned data; read each paper's test window, baselines and claimed orderings; reproduce P1 for 4 zoo models.
- **Month 2:** port DoubleAdapt and MASTER; rolling harness; OSF pre-registration; MDE table from P1 variances.
- **Month 3:** paper-config POST runs → reproduction gap + δ_m for 6 models (*first result*).
- **Month 4:** HPO-20 architecture audit; arXiv v1.
- **Month 5:** orderings, randomization inference, regime/size analysis; stretch models.
- **Month 6–7:** write-up → ICAIF 2027 (~Aug); CIKM 2027 only if ready by late May.
- **Months 8–9:** frozen living leaderboard with e-processes → KDD 2028 D&B (~late Jul 2027 if already live; otherwise the next cycle).

## Skills to learn + reading list
Skills: Qlib engineering; HAC/block-bootstrap testing; power analysis; randomization inference.
1. McLean & Pontiff, "Does Academic Research Destroy Stock Return Predictability?" (JF 2016).
2. Azevedo, Hoegner & Velikov, "The Expected Returns on Machine-Learning Strategies" (SSRN 4702406), the closest finance analogue.
3. Qlib (arXiv 2009.11189) + the benchmarks README; MASTER repo data notice.
4. HIST (2110.13716), TRA (2106.12950), DoubleAdapt (2306.09862), MASTER (2312.15235).
5. Bouthillier et al., "Accounting for Variance in Machine Learning Benchmarks" (2103.03098).
6. Hansen, Lunde & Nason, "The Model Confidence Set" (Econometrica 2011).
7. Klinger (ICAIF 2026), Meng & Chen (2605.23905), FinTSB (2502.18834).
8. Follow-up only: Choe & Ramdas (2110.00115); Arnold et al. (2404.18678); Khosravi & Huo (2609.32211).

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty ×2 | 3 | No re-run of CS-venue models against their own test-window end found; but Azevedo–Hoegner–Velikov narrow the claim, the tools are off-the-shelf, and the genre is crowded |
| Significance | 3 | Reproduction gap + powered claim audit is useful to authors and practitioners; A-share only; no publication-mechanism story |
| Feasibility ×1.5 | 4 | Data pinned and verified; 6 core models have code; compute re-estimated at 4–6 GPU-weeks after the scope cut |
| Venue fit | 4 | ICAIF 2027 fits a powered empirical audit; KDD D&B only with a live leaderboard |
| Risk (higher = lower) | 3 | The reproduction gap may dominate; many orderings will be underpowered by construction |
| Time to first result | 3 | First δ_m at ~Month 3, after window checking and porting |
| **Weighted total** | **25.0 / 37.5** | 3×2 + 3 + 4×1.5 + 4 + 3 + 3 |

Pre-review score: 27.0 → post-review: 25.0. Risk 4→3: the review showed that the "unresolved" headline was predictable from power and that MASTER's P1 cannot be reproduced. Time to first result 4→3: Month 1 now includes per-paper window checks. Novelty stays 3 but is narrower (Azevedo–Hoegner–Velikov; inference not novel). Feasibility stays 4 only because of the scope cut; the original 2–4 GPU-week estimate was wrong by about an order of magnitude.
