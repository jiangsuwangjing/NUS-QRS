# Review: 04 conformal-fdr-stock-selection (Reviewer 2, NeurIPS 2027; ICAIF 2027 noted)

Reviewer: fresh Phase 5 subagent who did not write the proposal. Date: 2026-12-13.

**Not killed.** I found no paper that applies FDR-controlled conformal selection to stocks, and none that gives a weighted/TV-type FDR bound for conformal selection over time-ordered, non-exchangeable groups. My main objections are about the substance of the contribution, not about priority: the method collapses to something close to trivial, and there is a stronger existing tool that the proposal treats as a "heuristic" baseline.

## Summary
The proposal defines a factor-neutral, median-centred return label, so that π₀ = ½ on every date. It builds date-block conformal e-values from the daily losing-rate G_k(τ) of the model's top-ranked bucket, and runs e-BH on the test date. Theorem 1 gives exact FDR ≤ α when the scalar series (G_1,…,G_K,G_T) is exchangeable. The target Theorem 2 is a Barber-et-al.-style bound, α + C Σ p_k d_TV, for weighted, non-exchangeable dates. Proposition 3 is a β-mixing asymptotic result. The empirical part is a Qlib A-share walk-forward over 2017–2026, plus a crypto leg and a semi-synthetic drift study. The NeurIPS version depends on proving Theorem 2.

## Novelty attack

### Search log (independent; different phrasings from novelty_check.md)
| # | source | query | result |
|---|---|---|---|
| R1 | OpenAlex ≥2025-01 | conformal selection non-exchangeable distribution shift false discovery rate bound total variation | No TV/drift FDR bound for selection. Weighted CS (Biometrika 2025) and ACS only |
| R2 | OpenAlex ≥2025-06 | e-values false discovery rate stock picks portfolio selection guarantee | 0 relevant |
| R3 | arXiv API | conformal AND selection AND (time series OR nonstationary OR non-exchangeable) | HTTP 429, not run |
| R4 | Semantic Scholar | conformal selection false discovery rate time series dependent calibration | HTTP 429 after retries |
| R5 | WebSearch | conformal selection under temporal dependence FDR weighted e-values non-exchangeable 2026 | Lim 2611.21509 (BH on weighted conformal p-values is *not* exactly controlled); SCORE 2601.20386 says conformal selection with shared calibration under temporal dependence needs analysis "beyond the scope". This confirms the gap |
| R6 | WebSearch | "conformal" "false discovery rate" stock selection cross-sectional returns e-BH 2026 | Post-hoc CS 2604.11305; Chen (FDR of published anomalies). No stock-selection CS |
| R7 | WebSearch | conformal selection beyond exchangeability unknown shift FDR inflation bound | SCOP 2301.00584 (FCR gap bound for ranking-based selection, not FDR, not time series) |
| R8 | WebSearch | conformalized selection time series trading signals 2026 | Online CS papers that assume i.i.d. calibration (AAAI 2026 accept-to-reject; 2509.03297). No finance |
| R9 | WebSearch | online FDR control stock picks alpha signals e-values | e-GAI (2506.01452) names stock monitoring only as motivation; generic online FDR |
| R10 | OpenAlex `cites` 2210.01408, 30 newest (last ~2 months) | forward citations of Jin & Candès | New since novelty check: **Robust Selection under Partially Identified Label Shift** (2612.14185, 9 Dec 2026) and **Batch predictive inference** (AoS 2026). No finance selection |
| R11 | OpenAlex `cites` Lee & Ren JASA 2026 | all 13 citers | Same set as novelty_check N8. No time-ordered groups |
| R12 | OpenAlex ≥2026-06 | conformal selection finance equity returns e-values hit rate | Interval/VaR conformal papers only; Sanderink-type ranker-uncertainty SSRN 7150698 |

Sources: OpenAlex, WebSearch, arXiv abs pages, Crossref (`lit.py verify`). arXiv API and S2 returned 429.

### Findings
- **No killing paper.** Verified near-threats:
  - [Robust Selection under Partially Identified Label Shift](https://arxiv.org/abs/2612.14185) (Choi; arXiv preprint, Dec 2026). Abstract read: FDR-controlled selection that is robust to a test class mixture which is only partially identified, using fixed score-bin cells. Not conformal, not temporal, not finance. It does matter, though: it is a *robust, worst-case-over-shift* FDR selection paper using score bins, which is structurally close to the τ-bucket construction. Cite it and contrast with it.
  - [Batch predictive inference](https://doi.org/10.1214/26-aos2678) (Lee, Tchetgen Tchetgen, Dobriban; Annals of Statistics, 2026). This gives inference on functionals of a *batch* of test outcomes. The quantity this proposal controls, the losing fraction of the top bucket on a date, is exactly a batch functional. It must be discussed. [Abstract not read in full; verified title/authors/venue only.]
  - [Almost Controlled](https://arxiv.org/abs/2611.21509) (Lim; arXiv preprint, Nov 2026). It shows that BH on weighted conformal p-values does not have exact finite-sample control. This supports using e-BH, and also shows the weighted direction is being actively worked on.
- **The main novelty problem: the method degenerates.** The score is rank-normalised, so for a fixed τ the test-date quantity Ĝ_T(τ) = #{u_{j,T} ≥ τ}/N_T ≈ 1−τ is *deterministic*. Every unit in the bucket has the same e-value. The decision therefore uses **no information from the test date**: it is "hold the top bucket iff the (K+1)-corrected trailing mean of its losing rate is ≤ α(1−τ)". With K = 250 the +1 correction is negligible. The τ-grid average only picks a nested bucket size from history. So:
  - (a) "Arbitrary within-date dependence is free" is true but trivially so. Within-date dependence never enters, because the inference is about one scalar per date.
  - (b) "Conformal selection" and "e-BH" are framing around a **trailing-hit-rate gate**, a rule practitioners already use (stop trading a signal whose recent hit rate is below a bar).
  - (c) Theorem 1 is correct (I checked it: Σ_null e_j ≤ N_T(K+1)G_T/ΣG_all, which has mean 1 under exchangeability, and the e-BH proof only needs Σ_null E e_j ≤ m). But it is a one-line rank argument on a scalar series, and the proposal itself concedes it is a specialisation of Lee & Ren.

  A NeurIPS reviewer will notice this within minutes.
- **Theorem 2 is likely a near-corollary, and it is weak.** The FDP of the gated bucket is a bounded function of the vector **G**, so Barber et al.'s swap argument carries over almost verbatim (|E f(**G**) − E f(**G**^{(k)})| ≤ d_TV for f ∈ [0,1]). That makes it publishable only as a remark. The bound cannot be estimated, and it is likely vacuous here: G_k is driven by persistent IC regimes and by overlapping h = 5 labels, so swapping the test date with a distant date changes the joint law a great deal.
- **A stronger, existing tool is mislabelled as a heuristic.** Online risk control gives *long-run time-average risk ≤ α for arbitrary, even adversarial, sequences* with bounded losses. See [Feldman, Ringel, Bates, Romano](https://arxiv.org/abs/2205.09095) (arXiv preprint 2022; abstract read) and [Conformal PID Control](https://arxiv.org/abs/2307.16895) (Angelopoulos, Candès, Tibshirani; verified, arXiv 2023), building on [ACI](https://arxiv.org/abs/2106.00170). The daily FDP is bounded in [0,1] and observable after h days, so online risk control on a gate or bucket-size parameter directly gives **assumption-free long-run FDR control under drift**. That is exactly what Theorem 2 and Proposition 3 are trying to buy with TV and mixing assumptions. The proposal must either beat this baseline or adopt it. Listing it as "a heuristic ACI-style threshold" is a factual error that a NeurIPS reviewer will flag.

## Evaluation attack
1. **Trivial-baseline gap.** The key missing baseline is a "trailing K-day top-bucket hit-rate gate" with no conformal machinery. By the argument above it should match the main method almost exactly. If it does, the contribution is the label design and the evaluation, not the method.
2. **Tradability (A-shares).** Limit-up names cannot be bought at t+1. Suspended, ST/*ST and newly listed names (first days, no price limits) distort both the hit rates and the returns. T+1 settlement and the 20% limits on STAR/ChiNext also matter. The Qlib-convention label ignores all of these. Any FDR or return number that includes unbuyable limit-up picks is optimistic, and the effect is concentrated in the top bucket. Filter these names at t and report the share removed.
3. **Serial dependence and power of the "FDR ≤ α" test.** The 5-day labels overlap, so adjacent G_k share 4/5 of their horizon, and IC regimes add persistence.
   - Rough estimate: the per-day FDP standard deviation for a 50-name bucket is about 0.07–0.1. 2,300 test days is about 460 non-overlapping weeks, so the SE of realised FDR is roughly 0.005–0.01 before regime autocorrelation, plausibly 0.01–0.02 after.
   - A per-regime test on about 250 days has an SE of about 0.02–0.04. It cannot distinguish α from α + 0.05, which is the proposal's own failure threshold.
   - Do a power analysis up front, use non-overlapping (or h = 1) evaluation dates, and do not claim regime-level validity from underpowered tests.
4. **Multiple testing over the design grid.** Methods × universes × K × decay × τ-grid × regimes gives dozens of "FDR ≤ α" tests. Freezing hyperparameters on 2012–2016 helps, but the reporting set must also be pre-registered, with a correction for the headline claims.
5. **The α scale is close to vacuous.** With π₀ = ½, α = 0.45 means "5 points better than a coin flip, on average over days". Report the economic content directly: after-cost factor-neutral return of the gated book against plain top-k. Also report the opportunity cost of empty-book days. If the gate removes the high-IC days along with the bad ones, it can lower Sharpe.
6. **Factor neutralisation is incomplete.**
   - Qlib has no point-in-time industry classification. Correlation-cluster "industries" estimated on the full sample would leak information, so estimate them on data up to t.
   - Momentum and reversal exposures are omitted from B. The base model loads on those factors, so residual factor exposure remains in Y, and G_k will still move with factor crashes (for example the 2024 small-cap drawdown).
7. **Survivorship.** The community data README lists filling delisted firms' data as an *initiative*, not a guarantee. Point-in-time index membership files do exist (start/end dates, historical members kept). Use those universes and quantify the missing delisted returns.
8. **Crypto leg.** The top-100-by-volume universe must be formed point-in-time. Spot pairs delist often; Binance's spot archive only covers listed pairs.

## Feasibility attack
- **Data:** feasible and free. Checked today with `curl -sIL`:
  - `chenditc/investment_data` latest release redirects to tag `2026-12-12` (HTTP 200).
  - The Binance sample kline zip returns 200; microsoft/qlib returns 200.
  - The README confirms point-in-time index instrument files.
  - No WRDS is needed.
- **Compute:** CPU-scale; no issue.
- **Theory:**
  - Theorem 1 is within reach (I verified it).
  - Theorem 2 is within reach *because* it is close to a corollary, which is also why it will not carry a NeurIPS paper.
  - Proposition 3 (β-mixing with a gap) is beyond a basic-probability background unless it is cited directly from Oliveira et al. with a careful mapping.
  - A *genuinely* NeurIPS-level result is beyond the researcher's profile without a statistics co-advisor: for example, a valid procedure that uses test-date information under drift, or a lower bound showing no such procedure is possible without assumptions. In contrast, an online-risk-control adaptation with a long-run FDR guarantee has a ~1-page proof and is within reach.
- **Timeline:** NeurIPS (~May 2027) falls in the final undergraduate semester, with the go/no-go in April. Realistically NeurIPS is out of reach. ICAIF 2027 (~Aug) is realistic.
- **Scoop risk:** the Ren and Candès groups, and newer robust-selection work (2612.14185), are active. The finance-specific evaluation is the defensible part.

## Score & recommendation
- **NeurIPS 2027: 3/10, Reject.** As written, the method reduces to a trailing hit-rate gate, Theorem 1 is a known specialisation, Theorem 2 is a near-corollary with an unestimable bound, and the strongest relevant tool (online risk control) is mislabelled as a heuristic.
- **ICAIF 2027: 5/10, Weak reject → Weak accept** if the three changes below are made. A careful, tradability-aware study of "how many picks can you trust" with honest guarantees is useful to that audience.

## Required changes
1. **Confront the degeneracy.**
   - Add the trivial "trailing hit-rate gate" baseline and show where the method differs.
   - Make the selection use test-date information: per-stock or per-bucket scores that are not rank-uniform (for example predicted-return magnitude or dispersion, or conditioning on observable date features such as cross-sectional score spread), so the e-values vary within a date.
   - If that is not done, re-pitch honestly as a calibrated gating rule, not as conformal selection.
2. **Replace the Theorem 2 headline with online risk control on FDP.**
   - Adapt Feldman et al. / conformal PID to the bucket-size or gate parameter, which gives an assumption-free long-run FDR ≤ α (plus O(1/T)) under arbitrary drift. This proof is within the researcher's reach.
   - Compare it head-to-head against the exchangeable e-BH version.
   - Keep the TV bound as a remark at most.
   - Cite and contrast Choi 2612.14185 and Batch predictive inference (AoS 2026).
3. **Make the evaluation realistic and powered.**
   - Remove untradable picks (limit-up/down, suspended, ST, new listings) at t.
   - Use point-in-time universes and industries, and add momentum/reversal to B.
   - Use non-overlapping evaluation dates or HAC/block methods matched to h.
   - Run a pre-registered power analysis for the FDR-excess test, and limit regime claims accordingly.
   - Lead with the after-cost economic comparison against top-k, including the empty-book opportunity cost.

## Author response

*Lead (2026-12-13):* No point-by-point revision was made. In Phase 6 this direction was re-scored at 22.0/37.5 after this review and was **not selected** for the final 10 (see `research_directions/03_selection/scores.md`). The reviewer's points are accepted as the main reasons; the folder was moved to `02_screening/dropped_deep_dives/` and kept as a record.
