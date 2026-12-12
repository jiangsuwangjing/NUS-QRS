# Do Published Stock-Prediction Models Survive Publication? A Post-Publication Audit of the KDD/CIKM/AAAI/Qlib Model Zoo with Anytime-Valid Leaderboards

**One-line pitch:** Re-run about 12 published deep stock-prediction models on A-share data dated *after* each paper went public (a holdout no author could tune on, now 3–6 years long), measure McLean–Pontiff-style decay relative to fixed baselines, and test with anytime-valid e-processes how many published "A beats B" orderings survive.

**Area(s):** statistics/evaluation methodology + asset pricing (cross-sectional return prediction); touches TS forecasting.
**Contribution type:** (f) empirical audit / negative-results study, (d) benchmark/resource (living post-publication leaderboard + released prediction panels).

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027** (primary). 2026 edition: deadline 2 Aug 2026, extended to 9 Aug (per CFP mailing-list post found via search); **2027 TBA, expect ~early Aug 2027**.
- **CIKM 2027** (full research or applied track). CIKM 2026 full-paper deadline was 23 May 2026 (abstract 16 May; cikm2026.diag.uniroma1.it); **2027 TBA, expect ~late May 2027**.
- **NeurIPS 2027 Datasets & Benchmarks** if released as a living leaderboard: **2027 TBA, expect ~May 2027**.
- **KDD 2027 Datasets & Benchmarks, second cycle:** abstract 18 Jan 2027, paper 25 Jan 2027 (verified on kdd2027.kdd.org, 2026-12-12). Too early for a full result; realistic KDD target is **KDD 2028 cycle 1 (TBA, expect ~late Jul 2027)**.

## Problem & motivation
Cross-sectional stock-prediction papers at KDD, CIKM, AAAI and ICDM report gains of 0.002–0.01 in daily rank-IC over the previous state of the art, almost always on CSI300/CSI800 with the Qlib test window 2017-01-01 to 2020-08-01 (checked in the Qlib HIST config). The test window is reused for years, and each new model is selected, tuned and written up after its authors have seen it. Finance has a canonical answer to this selection problem: McLean and Pontiff measured how much anomaly returns fall out-of-sample and post-publication, separating statistical bias from arbitrage. Jensen, Kelly and Pedersen and Chen and Zimmermann extended that replication agenda, and Meng and Chen (2026) updated it through 2024 for 210 anomalies. No one has applied this design to the *ML models themselves*.

- **For finance:** practitioners pick architectures from these papers. Whether HIST, TRA, DoubleAdapt or MASTER still beat LightGBM on 2021–2026 data (a period with the 2024 small-cap and quant-crowding crash and the September 2024 stimulus rally) is a directly useful answer.
- **For ML:** the field has the "are we really making progress?" literature (Dacrema et al. for recommenders, Recht et al.'s ImageNet re-test), but in finance it re-tests models on the *same* windows. Time-series finance is the rare domain where a genuinely fresh test set arrives every day, so the publication date gives a clean, quotable identification argument that other domains cannot get.

## Gap in the literature
- **Klinger (ICAIF 2026), *Simpler Is Sometimes Better*** audits seeding in 10 papers and runs generic architectures under shared conditions. It does not test the published stock-specific models and does not use publication-date holdouts or formal model-set inference.
- **Meng and Chen (arXiv 2605.23905)** do McLean–Pontiff for anomaly *signals*, not ML models.
- **FINSABER (Li, Kim, Cucuringu, Ma; KDD 2026, doi:10.1145/3770854.3785702, arXiv 2505.07078)** re-tests *LLM* strategies over longer periods; no publication-date split, no seeds × HPO decomposition.
- **QuantBench (2504.18600)** shows seed variance in Qlib-style models on fixed in-period windows; **LOBCAST (2308.01915)** re-implements LOB models; **2603.16886** and **2603.01820** compare generic architectures on futures/indices.
- **Method side:** sequential model confidence sets (Arnold et al., 2404.18678), rank confidence sequences / anytime-valid leaderboards (Khosravi and Huo, 2609.32211, Sep 2026) and comparative e-backtesting (2511.05840) exist but have not been applied to published finance-model orderings.

**Missing:** an evaluation of the published deep cross-sectional models on data strictly after their publication, with (i) a three-period decomposition (in-paper test / post-test-pre-publication / post-publication), (ii) staggered-publication identification against control models, (iii) anytime-valid survival tests for each published pairwise ordering, and (iv) a seed × HPO × period variance decomposition explaining why orderings flip.

## Proposed approach
**Models (≈12).** Controls with no publication event inside the sample: Linear, LightGBM, MLP, GRU/LSTM (Qlib configs). Treated models with their public release date d_m (arXiv v1, or proceedings date if earlier): DoubleEnsemble (ICDM 2020), TRA (KDD 2021), AdaRNN (CIKM 2021), HIST (2021), IGMTF and TCTS (Qlib-zoo implementations; original papers and release dates still to be verified [unverified]), DDG-DA (AAAI 2022), FactorVAE (AAAI 2022), DoubleAdapt (KDD 2023), MASTER (AAAI 2024). All except FactorVAE, DoubleAdapt and MASTER have configs in `microsoft/qlib/examples/benchmarks`; DoubleAdapt and MASTER have official repos (SJTU-DMTai). Optionally one or two 2025 models if code exists (shorter windows, reported separately).

**Three periods per model** (McLean–Pontiff analogue). P1 = the paper's own test window; P2 = from end of P1 to d_m (out-of-sample but pre-publication: measures pure statistical overfitting); P3 = d_m to 2026-12-11 (post-publication). For the Qlib-zoo models P1 ends 2020-08-01, so P2 is often 1–3 years.

**Protocol.** Rolling re-training each year with fixed train/valid lengths (as in the paper's config), CSI300 and CSI800 universes with point-in-time membership, Alpha158/Alpha360 features. Each (model, seed s ∈ 1..10, HPO budget b ∈ {paper config, 20 trials, 50 trials on rolling validation}) produces a daily prediction panel. Daily loss L_{m,t} = −RankIC_{m,t}; secondary: TopK-Drop (top 50, drop 5) portfolio return net of Qlib's default costs (open 0.05%, close 0.15%, as in the zoo configs), plus a stress case at 2× costs.

**Decay regression (staggered DiD).** With y_{m,s,b,t} = RankIC of model m minus the LightGBM control on day t,
 y_{m,s,b,t} = α_m + β₁·1[t∈P2_m] + β₂·1[t∈P3_m] + γ_{month(t)} + ε,
calendar-month effects γ absorb market regimes common to all models; β₁, β₂ are identified from staggered d_m. Use an interaction-weighted / Callaway–Sant'Anna-style estimator to avoid negative-weight bias, with Driscoll–Kraay or day-clustered errors. Report the relative decay (β₂/α_m) next to McLean–Pontiff's out-of-sample and post-publication decay figures for anomalies (to be quoted from the paper, not from memory).

**Ordering survival.** Extract every claimed pairwise ordering "A > B" from each paper's main table where both models are in our set (expected 40–80 pairs). For each pair, start an e-process on d_A (the later paper's release) using the daily difference D_t = L_{B,t} − L_{A,t} (seed-averaged); bet with a predictable, clipped betting fraction (aGRAPA / ONS) on weekly non-overlapping means to reduce serial dependence. A pair "survives" if the e-process for H0: E[D]≤0 exceeds 1/α (Bonferroni or e-BH across pairs); "reverses" if the opposite e-process does; otherwise "unresolved". Add the sequential MCS of Arnold et al. on the common post-publication window (from MASTER's release onward) and rank confidence sequences (2609.32211) for the leaderboard. Fixed-sample robustness: Hansen–Lunde–Nason MCS with block bootstrap and HAC Diebold–Mariano.

**Variance decomposition.** Crossed random-effects model on yearly RankIC: model + seed + HPO budget + year + model×year + model×seed, to show which share of ranking variance is "who wins in which year" vs. seeds vs. tuning. Report a per-pair *minimum detectable effect* given observed variance, so "unresolved" is distinguished from "no effect".

**Mechanism analysis.** Separate (a) selection/overfitting (P2 decay with no market feedback), (b) regime change (month effects, the 2024 crash), (c) crowding: Alpha158-type price-volume features are widely used by Chinese quant funds, so publication-era crowding is plausible; test whether decay is larger where the model's top-decile overlaps with high-turnover, quant-heavy small-caps.

## Why this should work
- The data exist now: the community Qlib A-share dataset (`chenditc/investment_data`) has a release dated 2026-12-12 with `target_trade_date` 2026-12-11 (manifest read), and it is the source the Qlib README now points to because the official dataset is "disabled temporarily". Qlib configs make the 2020–2021 models a few GPU-hours each.
- Prior evidence of fragility: Qlib's own README reports ±σ over 20 seeds that overlap for many neighbouring models; QuantBench documents seed variance and alpha decay; Klinger shows a seed alone flips rankings. These suggest many orderings will be unresolved or reversed post-publication, while the identification makes the finding non-trivial.
- Power: with daily RankIC-difference SD around 0.05–0.10 [to be measured], 3–6 years (750–1,500 days) detects differences of roughly 0.005–0.01, the size of typical claimed gains. So "unresolved" will be informative, and the minimum-detectable-effect table says how long a test window papers *would have needed*.

## Novelty delta
| | Unit audited | Post-publication split | Seeds × HPO decomposition | Formal set/ordering inference | Published stock-specific DL models |
|---|---|---|---|---|---|
| McLean & Pontiff (JF 2016); Meng & Chen (2605.23905) | anomaly signals | yes | n/a | t-tests | no |
| Klinger, ICAIF 2026 (10.1145/3858063.3858830) | generic architectures | no | seeds (descriptive) | no | no |
| FINSABER, KDD 2026 (2505.07078) | LLM strategies | longer window, no pub-date split | no | no | no |
| QuantBench (2504.18600) | pipeline incl. Qlib-style models | no | seeds | no | partly |
| Sequential MCS (2404.18678); Rank CS (2609.32211) | methods only | n/a | n/a | yes (anytime-valid) | no |
| **This work** | **published KDD/CIKM/AAAI/Qlib models** | **yes, 3 periods, staggered** | **yes** | **e-process ordering survival + sequential MCS** | **yes** |

## Data
- **A-share daily OHLCV + point-in-time index membership (Qlib bin format):** [chenditc/investment_data releases](https://github.com/chenditc/investment_data/releases) — link checked 2026-12-12: OK (latest release tag `2026-12-12`, `qlib_bin.tar.gz` 575 MB, manifest `target_trade_date: 2026-12-11`). Scripts Apache-2.0; underlying data from Tushare and other public sources, so redistribution of raw data is unclear — release derived prediction panels only. Free. Raw tables also on [DoltHub](https://www.dolthub.com/repositories/chenditc/investment_data) — link checked 2026-12-12: OK. **Answer to the lead's question:** the *official* Qlib CN dataset is disabled per the [Qlib README](https://github.com/microsoft/qlib) (link checked 2026-12-12: OK), so it does not extend to 2025–26; this community dataset is the public substitute and does reach Dec 2026. **Risk:** vendor change. Mitigation in Month 1: re-run 5 zoo models on 2017–2020 with the community data and compare with the README numbers; if IC differs by >1σ of the seed spread, all three periods are computed on the community data only (the comparison is within-dataset anyway).
- **Model configs:** [Qlib benchmarks](https://github.com/microsoft/qlib/tree/main/examples/benchmarks) — OK; [MASTER](https://github.com/SJTU-DMTai/MASTER) — OK; [DoubleAdapt](https://github.com/SJTU-DMTai/DoubleAdapt) — OK. StockMixer repo URL tried (github.com/CMLF-git-dev/StockMixer) — FAIL (404), so StockMixer is excluded unless another official repo is found.
- **US leg (secondary, optional):** no free survivorship-free US daily panel exists. Options: Qlib's [Yahoo collector](https://github.com/microsoft/qlib/tree/main/scripts/data_collector/yahoo) — OK (current constituents only, survivorship bias; Yahoo ToS); [Stooq bulk](https://stooq.com/db/h/) — page OK, but the bulk US file URL returned an HTML page, not a zip (probably a manual/captcha gate) — FAIL for scripted download. Clean version: CRSP **[WRDS]**. The A-share leg alone is sufficient for the paper; the US leg is a robustness appendix.
- **Factor controls (US):** [Ken French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) — OK. **Anomaly-decay reference:** [Open Source Asset Pricing](https://www.openassetpricing.com/data/) — OK.
- **Publication dates:** arXiv v1 dates via `lit.py verify`; proceedings dates via [DBLP](https://dblp.org/) — OK.

## Experiments & evaluation
- **Baselines/controls:** Linear, LightGBM, MLP, GRU, LSTM (pre-2020, treated as controls); seed-averaged ensemble of all models; a "naive" short-term reversal signal.
- **Metrics:** daily IC and RankIC, ICIR; TopK-Drop (k=50, drop 5) excess return over CSI300, information ratio, max drawdown, turnover; net of the costs above (limit-up/down threshold 9.5% as in the configs).
- **Statistical tests:** staggered DiD for decay; e-process ordering survival with e-BH across pairs; sequential MCS; rank confidence sequences; fixed-sample MCS / HAC-DM as robustness; variance decomposition.
- **Leakage safeguards:** features from Qlib's point-in-time pipeline (adjusted OHLCV only, no fundamentals); labels are t+1→t+2 returns as in Qlib; point-in-time index membership; HPO only on rolling validation windows strictly before each test year; the post-publication period is never used for any choice, and the analysis code is frozen (pre-registered on OSF) before the 2025–26 predictions are scored. Suspended/limit-up stocks handled with Qlib's tradability flags.
- **Splits:** P1/P2/P3 per model; regime sub-splits (2021 bull, 2022–23 drawdown, Jan–Feb 2024 small-cap/quant crash, post-Sep-2024 rally); CSI300 vs CSI800 (size).

## Expected results & what would count as failure
- **Expected:** most post-2021 models are statistically indistinguishable from LightGBM post-publication; P2 decay is already large (selection effect); 30–60% of published orderings are unresolved and a minority reverse; year (regime) explains more ranking variance than architecture. A minimum-detectable-effect table shows typical claimed gains needed 5+ years of test data.
- **Interesting either way:** if some models (e.g. adaptive ones like DoubleAdapt/DDG-DA) decay *less*, that is a positive, actionable finding about robustness to shift.
- **Failure:** (a) the community data cannot reproduce 2017–2020 zoo numbers even roughly, making cross-period comparison doubtful; (b) fewer than ~6 models can be ported, making the staggered design too thin; (c) reviewers judge it "just a later test window" — mitigated by the three-period identification and the ordering-survival statistic.

## Risks & mitigations
| Risk | Mitigation |
|---|---|
| Data-vendor change between paper data and community data | Month-1 calibration; all inference within one dataset; report both |
| Broken repos (FactorVAE, StockMixer) | Prefer Qlib-zoo implementations; drop unportable models and say so |
| E-process validity under serial dependence and heavy tails | Weekly aggregation, clipping, predictable bets; fixed-sample HAC/MCS robustness; simulation check of type-I error on block-bootstrapped nulls |
| "Unsurprising" null result | Identification (P2 vs P3, staggered DiD), mechanism analysis, MDE table, released living leaderboard |
| Scoop (re-evaluation genre is crowded) | Pre-register and post an arXiv preprint early (Month 4) |
| Only A-shares | Frame explicitly as the Qlib/CS-venue benchmark market; optional US appendix |

## Compute & timeline
Compute: ~12 models × 10 seeds × 3 HPO budgets × ~6 yearly refits × 2 universes; most Qlib models train in minutes to ~1 h on one consumer GPU; HPO budgets dominate. Estimate 2–4 GPU-weeks; HPO-50 can be restricted to 5 seeds if needed.
- **Month 1 (Jan 2027):** install Qlib + community data; calibration re-run of 5 zoo models on 2017–2020; collect publication dates and claimed orderings.
- **Month 2:** port DoubleAdapt, MASTER, FactorVAE, DDG-DA; rolling-retrain harness; pre-register analysis on OSF.
- **Month 3:** full seed × config runs (paper configs); first decay estimates → *first submittable result* (ICAIF workshop / internal).
- **Month 4:** HPO budgets; e-process and sequential-MCS code with simulation checks; arXiv preprint v1.
- **Month 5:** variance decomposition, mechanism analysis, MDE table; optional US leg.
- **Month 6 (Jun 2027):** write-up → CIKM 2027 (~late May) if ready, otherwise ICAIF 2027 (~Aug).
- **Months 7–9:** living leaderboard (monthly auto-update from new releases), NeurIPS D&B / KDD 2028 extension.

## Skills to learn + reading list
Skills: Qlib engineering; staggered DiD; e-values / testing by betting; MCS.
1. McLean & Pontiff, "Does Academic Research Destroy Stock Return Predictability?" (JF 2016) — the template.
2. Qlib paper (arXiv 2009.11189) + the benchmarks README — the experimental substrate.
3. HIST (2110.13716), TRA (2106.12950), DoubleAdapt (2306.09862), MASTER (2312.15235) — what you are auditing.
4. Hansen, Lunde & Nason, "The Model Confidence Set" (Econometrica 2011).
5. Ramdas et al., "Game-theoretic statistics and safe anytime-valid inference" (2210.01948), then Choe & Ramdas, "Comparing sequential forecasters" (2110.00115).
6. Arnold et al., "Sequential model confidence sets" (2404.18678); Khosravi & Huo, "Rank Confidence Sequences" (2609.32211).
7. Callaway & Sant'Anna, "Difference-in-Differences with multiple time periods" (J. Econometrics 2021).
8. Bouthillier et al., "Accounting for Variance in Machine Learning Benchmarks" (2103.03098).
9. Klinger, ICAIF 2026 and Meng & Chen (2605.23905) — the two closest papers.

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty ×2 | 3 | Publication-date holdout + ordering survival for DL models not found anywhere; but the re-evaluation genre is crowded (novelty: medium) |
| Significance | 3 | Useful to both CS-venue authors and practitioners; a clean protocol other areas can copy; impact capped by A-share focus |
| Feasibility ×1.5 | 4 | Data confirmed through 2026-12-11, Qlib configs exist, one GPU suffices; porting 3–4 non-zoo models is the main cost |
| Venue fit | 4 | ICAIF and CIKM fit well; KDD D&B/NeurIPS D&B if the living leaderboard is released |
| Risk (higher = lower) | 4 | Main risks (vendor change, null result) have concrete mitigations; result is publishable in either direction |
| Time to first result | 4 | Zoo decay estimates in ~3 months |
| **Weighted total** | **27 / 37.5** | 3×2 + 3 + 4×1.5 + 4 + 4 + 4 |
