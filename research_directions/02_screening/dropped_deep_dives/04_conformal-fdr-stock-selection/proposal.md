# Factor-Neutral Conformal Selection: Losing-Pick-Rate (FDR) Control for Stock Picking with Time-Ordered, Non-Exchangeable Dates

**One-line pitch:** Choose which stocks go in a long book so that the expected fraction of picks that underperform their factor-neutral median stays at or below α. The guarantee holds under any cross-sectional dependence within a date. It needs exchangeability of one scalar series only: the daily losing-rate of the top bucket. When that fails, it carries an explicit drift penalty.

**Area(s):** statistics/ML methods (conformal selection, e-values, multiple testing) + empirical asset pricing (cross-sectional stock selection) **Contribution type:** (e) statistical method with guarantees, (a) new method for a finance task

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027**: main target for the empirical-plus-Theorem-1 version. 2027 TBA, expect ~early Aug 2027. ICAIF 2026's deadline was 2 Aug 2026, extended to 9 Aug, according to a mailing-list post found by web search [not confirmed on the official site].
- **KDD 2028 Research Track, cycle 1**: 2027 TBA, expect ~late Jul 2027. KDD 2027's 2nd-cycle deadline (abstract 18 Jan 2027, paper 25 Jan 2027, confirmed on kdd2027.kdd.org) is too early.
- **NeurIPS 2027**: only if Theorem 2 (below) is proven. 2027 TBA, expect ~early-mid May. NeurIPS 2026's abstract deadline was 4 May 2026.
- **ICML 2027**: paper deadline 22 Jan 2027, confirmed on icml.cc/Conferences/2027/Dates. Too early, listed only for completeness.
- **ICDM 2027**: 2027 TBA, expect ~June. Fallback.

## Problem & motivation
A long-only or long-short equity book is a *selection* problem. Each day the manager picks a subset of the universe. The quantity that matters to a portfolio manager or risk committee is the share of picks that lose: picks whose realised factor-neutral return falls below a benchmark. This share is a false discovery proportion (FDP), and its expectation is the false discovery rate (FDR). Today ML stock-selection pipelines (e.g. Gu–Kelly–Xiu-style return models, Qlib LightGBM/Alpha158 rankers) output a ranking and take the top-k or top decile. Nothing calibrates *how many* names to take, and nothing bounds the losing-pick rate.

For **ML/statistics**, stocks are a hard test bed for conformal selection ([Jin & Candès 2022](https://arxiv.org/abs/2210.01408)). (i) All test units on a date share common factor shocks, so they are strongly dependent. (ii) Calibration data come from *earlier* dates that are time-ordered, serially dependent and drifting, so they are not exchangeable with the test date. (iii) The signal is weak (daily rank IC ≈ 0.03–0.06), so power is the binding constraint. [Lee & Ren (JASA 2026)](https://doi.org/10.1080/01621459.2026.2763644) list exactly this setting as open. Their discussion asks how to extend hierarchical conformal selection to groups with "time series" structure, "where it is hard to expect exchangeability".

For **finance**, the output is a number a risk committee can audit: "the expected share of this book's picks that underperform their factor-neutral median is ≤ 45%". Selection size also adapts automatically. When the signal is weak the book shrinks or goes empty, which is a built-in alpha-decay brake.

## Gap in the literature
- **Conformal selection with FDR** ([Jin & Candès 2022](https://arxiv.org/abs/2210.01408); weighted version, [Biometrika 2025](https://doi.org/10.1093/biomet/asaf066); [ACS, JASA 2026](https://doi.org/10.1080/01621459.2026.2757634); [Nair et al. 2025](https://arxiv.org/abs/2506.16229)) assumes exchangeable calibration/test units, or a covariate shift whose likelihood ratio is known. Its forward-citation set contains no stock-selection application (screening query 9; Lee–Ren citers re-checked today).
- **Hierarchical conformal selection** ([Lee & Ren, JASA 2026](https://doi.org/10.1080/01621459.2026.2763644); [Sun et al. 2026](https://arxiv.org/abs/2611.26328)) is the closest work. Map dates to groups and stocks to individuals. Their e-values then already give exact FDR control when date-blocks are *exchangeable*, including a common additive group shock (their App. D.4 simulates one). **What is missing: both papers assume between-group exchangeability.** Lee & Ren's group-shift extension (App. B.2) needs a *known* likelihood ratio on observed group features. Trading dates are time-ordered, mixing and drifting, and the likelihood ratio is unknown.
- **Finance conformal work** gives *intervals or coverage*, not FDR-controlled selection. Examples: [Kato 2024 CPPS](https://arxiv.org/abs/2410.16333), [Kaya & Nguyen, COPA 2025](https://proceedings.mlr.press/v266/kaya25a.html), [Tu & Giesecke 2026](https://arxiv.org/abs/2605.17705) (panel intervals), [Manokhin 2026](https://doi.org/10.2139/ssrn.7757202) (panel predictive distributions) and [Liu et al. 2026](https://arxiv.org/abs/2601.00593) (uncertainty-adjusted sorting). [Ryan 2026 (Conformal Kelly)](https://arxiv.org/abs/2608.01494) shows that coverage does not imply economic value.
- **FDR in finance** targets *funds* or *factors* (alpha t-tests): [Barras–Scaillet–Wermers 2010](https://doi.org/10.1111/j.1540-6261.2009.01527.x), [Harvey–Liu–Zhu 2015](https://doi.org/10.1093/rfs/hhv059), [Giglio–Liao–Xiu 2021](https://doi.org/10.1093/rfs/hhaa111), [Wang et al. 2025](https://arxiv.org/abs/2411.14016). It does not target the predictive selection of individual stocks for the next period.

## Proposed approach
**Setup.** Trading dates $t$, universe $U_t$ ($N_t$ stocks), features $X_{i,t}$ known at the close of $t$, horizon $h$ (5 trading days by default).

1. **Factor-neutral, median-centred outcome.** Regress the forward return $r_{i,t\to t+h}$ cross-sectionally on exposures $B_{i,t}$ known at $t$ (industry dummies, log size, beta, and optionally style exposures). The residual $\varepsilon_{i,t}$ is the return in excess of a factor-mimicking benchmark. Define $Y_{i,t}=\varepsilon_{i,t}-\operatorname{med}_j \varepsilon_{j,t}$ and the null $H_{i,t}: Y_{i,t}\le 0$ ("the pick does not beat the median factor-neutral stock"). By construction exactly half the universe is null on every date ($\pi_0=1/2$). So the market level, industry/style moves and the cross-sectional scale on date $t+h$ cannot change *which* units are null. This is the formal job of "factor-neutral": it removes the date-level shocks that most violate exchangeability.
2. **Rank-normalised score.** Train any base model $\hat\mu$ (LightGBM on Alpha158 by default) on data ending $\ge h$ days before the calibration window. Use the within-date rank $u_{i,t}=\operatorname{rank}_t(\hat\mu(X_{i,t}))/N_t$, which is uniform on every date by construction.
3. **Date-block conformal e-values.** For a threshold $\tau$ (top bucket $u\ge\tau$) and each calibration date $k=1..K$ (outcomes known, gap $\ge h$ to the test date $T$), compute the observed null-hit rate $G_k(\tau)=N_k^{-1}\sum_i \mathbb 1\{u_{i,k}\ge\tau,\,Y_{i,k}\le 0\}$. For the test date use the observable upper bound $\hat G_T(\tau)=N_T^{-1}\#\{u_{j,T}\ge\tau\}$. Set
 $$e_j(\tau)=\frac{(K+1)\,\mathbb 1\{u_{j,T}\ge\tau\}}{\sum_{k=1}^K G_k(\tau)+\hat G_T(\tau)} .$$
 Average over a fixed grid of $\tau$ values (or use a weighted average). Then run e-BH ([Wang & Ramdas 2022](https://doi.org/10.1111/rssb.12489)) at level $\alpha$ on the test date. For a single $\tau$ this reduces to an interpretable rule: *take the top bucket iff its conformal FDP estimate $\frac{\sum_k G_k(\tau)+\hat G_T(\tau)}{(K+1)\hat G_T(\tau)}\le\alpha$.* In words, the historical losing-pick rate of that bucket, with a +1-date correction, must be at most α.
4. **Weighted version for drift.** Use recency weights $p_k\propto w_k$ (exponential decay), as in [Barber et al. 2023](https://doi.org/10.1214/23-aos2276): $e^w_j=\mathbb 1\{u_{j,T}\ge\tau\}/(\sum_k p_kG_k+p_T\hat G_T)$.
5. **Extensions (stretch goals):** a dollar-weighted FDR for value-weighted books; a short book (symmetric); and online e-BH across days ([Sun et al. 2026](https://arxiv.org/abs/2611.26328) style).

**Theory: what assumption is needed, and is it within reach?**
- **Theorem 1 (exact; undergraduate-level, ~1 page).** Suppose the date-level summaries $(G_1(\cdot),\dots,G_K(\cdot),G_T(\cdot))$ are exchangeable. Then $\sum_{j\in\mathcal H_0}\mathbb E[e_j]\le N_T$, so the $e_j$ are *compound* e-values ([Ignatiadis, Wang & Ramdas 2024](https://arxiv.org/abs/2409.19812)), and e-BH gives FDR ≤ α. The proof:
  - $\sum_{j\,\text{null}} e_j = N_T (K+1)G_T/(\sum_k G_k+\hat G_T)\le N_T (K+1)G_T/\sum_{\text{all}}G$, and the last ratio has mean 1 by exchangeability.
  - The e-BH FDR bound uses only $\sum_{\text{null}}\mathbb E[e_j]\le m$.
  - **No assumption at all on the dependence among stocks within a date**: factor loadings, industry clusters and contagion are all allowed.
  - Only the *scalar* sequence of daily top-bucket losing-rates must be exchangeable. This is weaker than the full-block exchangeability in Lee & Ren and it is *testable*, because $G_k(\tau)$ is observed after the fact. The result is close to Lee & Ren's hierarchical e-values and is presented as a specialisation, not a claimed novelty. *[Proof sketch written for this proposal; must be checked line by line. The compound-e-value e-BH step should be confirmed against Ignatiadis et al. §3.]*
- **Theorem 2 (the main research contribution; target).** Without exchangeability, with weights $p$, the target bound is $\mathrm{FDR}\le\alpha+C\sum_k p_k\, d_{TV}\big(\mathbf G,\mathbf G^{(k)}\big)$. Here $\mathbf G^{(k)}$ swaps the test date with date $k$, and TV is taken on the *low-dimensional summary* $\mathbf G$, not on the full panel. This is the analogue of Barber et al.'s coverage-gap bound. The proof route is Barber et al. §4 (random swap index) applied to the bounded FDP functional rather than to a single e-value; the e-value itself is unbounded, which is why the FDP route is needed. Being honest about reach: the swap argument is ~2 pages and within reach of a strong undergraduate *with a statistician's check*. The constant $C$ and whether it scales with $1/p_T$ are the open risk.
- **Proposition 3 (asymptotic, serial dependence).** Assume $\{G_k(\tau)\}$ is stationary and β-mixing, and use a calibration–test gap $g$. Then FDR ≤ α + O(β(g) + \sqrt{\log K/K}). The route follows [Oliveira et al. 2022](https://arxiv.org/abs/2203.15885). Stated with a cited argument and not claimed as fully original.
- **Fallback if Theorem 2 fails: a weaker, empirical-validity claim.** Keep (a) Theorem 1 under date exchangeability, plus (b) a pre-registered *diagnostic*: a test of exchangeability/stationarity of the observed $G_k(\tau)$ series (runs test, variance-ratio, conformal test martingale), plus (c) realised FDR over 8+ years of out-of-sample dates with block-bootstrap CIs, plus (d) a semi-synthetic study (real $X$, simulated factor-model $Y$ with controlled IC drift) that maps the amount of drift to the FDR inflation. That is a solid ICAIF/KDD paper. It is not a NeurIPS paper.

## Why this should work
- **Exchangeability is needed only for one scalar series.** Whether dates are exchangeable is a statement about the daily hit-rate of the signal's top bucket among median-centred, factor-neutral returns. Market, industry and style shocks are removed by construction. What is left is drift in signal efficacy (IC regimes, alpha decay), which is slow relative to a 1–3 year calibration window outside crises. Without factor-neutralisation, $G_k$ swings with market direction (on up days almost no stock is "null" when the threshold is a raw return) and the series is strongly autocorrelated. The ablation will show this.
- **Cross-sectional dependence is free.** e-BH with compound e-values is valid under arbitrary dependence. The exact construction needs no assumption on within-date dependence. Lee & Ren (App. C) show that p-value BH can violate FDR under hierarchical structure, so pooled stock-date calibration with BH is a natural baseline that should fail.
- **Power is realistic only at economically meaningful α.** With $\pi_0=1/2$ a random pick has FDP ≈ 0.5. A top-decile hit rate of 55–57% (typical for Alpha158/LightGBM on CSI300/500 [to be measured]) supports α ≈ 0.40–0.45. Framing α as "the guaranteed edge over a coin flip" is honest and matches how PMs talk about hit rates.

## Novelty delta
| | Selection with FDR | Arbitrary within-date dependence | Time-ordered, non-exchangeable groups (unknown drift) | Factor-neutral null design | Finance evaluation with costs | Explicit violation bound |
|---|---|---|---|---|---|---|
| [Jin & Candès 2022](https://arxiv.org/abs/2210.01408) | yes (BH) | no (i.i.d.) | no | no | no | no |
| [Jin & Candès, Biometrika 2025](https://doi.org/10.1093/biomet/asaf066) | yes | no | covariate shift, known LR | no | no | no |
| [Lee & Ren, JASA 2026](https://doi.org/10.1080/01621459.2026.2763644) | yes (e-BH) | yes (group shock) | no; known-LR group shift only | no | no | no |
| [Sun et al. 2026](https://arxiv.org/abs/2611.26328) | yes (online e-BH) | yes | no (between-group exchangeability) | no | no | no |
| [Tu & Giesecke 2026](https://arxiv.org/abs/2605.17705) | no (intervals) | partly | yes (online, adaptive) | no | partly | coverage only |
| **This work** | yes (e-BH, compound) | yes | **yes (weighted + TV/mixing slack)** | **yes (π₀=½ by construction)** | **yes** | **target (Thm 2)** |

## Data
All links checked 2026-12-12 with `curl -sIL`.
- **China A-shares (main):** [microsoft/qlib](https://github.com/microsoft/qlib) (MIT) — link checked 2026-12-12: OK. Qlib's own data scripts plus the community daily bin data [chenditc/investment_data releases](https://github.com/chenditc/investment_data/releases) (Apache-2.0) — link checked 2026-12-12: OK. The latest release is `2026-12-12` (`qlib_bin.tar.gz`, ~575 MB), so data run through Dec 2026. Free. Survivorship (delisted names) in this community build is **[unverified]** and must be checked in month 1. Universes: CSI300, CSI500, all-A. Industry exposures need a classification. Qlib does not ship SW/CITIC industries [unverified]; the fallback is to use return-correlation clusters as "industries" or size/beta/style exposures only.
- **Crypto cross-section (second market):** Binance public klines, [data.binance.vision](https://data.binance.vision/) — link checked 2026-12-12: OK (sample file `BTCUSDT-1d-2025-11.zip` returns HTTP 200). Free; terms of use [unverified]. Universe: top-100 USDT spot pairs by volume, 2020–2026. Factors: market, size, momentum.
- **Factor returns / sanity checks:** [Ken French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) — link checked 2026-12-12: OK. [JKP factors](https://jkpfactors.com/) — link checked 2026-12-12: OK. Both are portfolio-level only.
- **US firm-level (optional):** [Open Source Asset Pricing](https://www.openassetpricing.com/) (signals; code under [GPL-2.0](https://github.com/OpenSourceAP/CrossSection)) — link checked 2026-12-12: OK. The firm-level *returns* need CRSP: **[WRDS]**. Without WRDS the US leg is dropped. This does not block the paper.
- **Semi-synthetic:** real Qlib features, outcomes simulated from a factor model with controlled IC drift. Generated locally.

No dataset failed its link check.

## Experiments & evaluation
- **Protocol.** Rolling walk-forward on CSI300/CSI500/all-A over 2012–2026. The base model is retrained annually. The calibration window is the last K ∈ {120, 250, 500} dates, with a gap ≥ h to the test date. Out-of-sample test dates run 2017–2026 (≈2,300 days). Regime splits: 2018 bear market, 2020 Covid, 2021–22 style rotation, early-2024 small-cap/quant drawdown [event dating to be sourced], 2025–26. Crypto: 2021–2026 including the 2022 drawdown.
- **Leakage and look-ahead safeguards.** Features use data up to the close of t. Labels follow Qlib convention (entry at t+1). Exposures $B_{i,t}$ and the universe are fixed at t. No calibration outcome may overlap the test horizon. Hyperparameters (τ grid, K, decay) are frozen on 2012–2016 and the evaluation is pre-registered.
- **Baselines.**
  1. Top-k / top-decile (no guarantee).
  2. Jin–Candès conformal BH with *pooled* stock-date calibration (ignores dependence).
  3. The same with BY correction.
  4. Lee–Ren subsampling/hierarchical e-values (date = group).
  5. Our method on *raw* (non-neutral) returns (ablation).
  6. A heuristic ACI-style adaptive threshold ([Gibbs & Candès](https://arxiv.org/abs/2106.00170)) targeting FDP.
  7. Uncertainty-adjusted sorting ([Liu et al. 2026](https://arxiv.org/abs/2601.00593)).
- **Metrics.**
  - Realised FDR = mean daily FDP with a 95% stationary-block-bootstrap CI. FDP quantiles and P(FDP > α + 0.1).
  - Power = share of true non-nulls selected. Selection size; share of empty-book days.
  - Economic: factor-neutral excess return of the equal-weighted selected book, Sharpe, turnover.
  - Costs: A-shares use Qlib-style costs (open 5 bp, close 15 bp incl. stamp duty [to be checked against the 2023 stamp-duty change]). Crypto uses 10 bp taker.
- **Statistical tests.**
  - FDR ≤ α: one-sided block-bootstrap test per method × regime.
  - Diebold–Mariano-style comparison of daily excess returns between methods.
  - Diagnostic tests of the exchangeability of $G_k(\tau)$ (runs/variance-ratio/conformal martingale), and their correlation with the realised FDR excess.

## Expected results & what would count as failure
**Expected:**
1. Pooled-BH and raw-return variants exceed α in crisis regimes.
2. The factor-neutral date-block method stays within CI of α overall, with documented, bounded excursions in drift regimes.
3. Weighting trades a small FDR slack for higher power.
4. The selected book's hit rate is ≥ 1−α and transfers to positive after-cost factor-neutral returns on CSI500.

**Failure:**
1. (a) Realised FDR > α + 0.05 overall for the main method, *and* the $G$-series diagnostics fail to flag it.
2. (b) Power ≈ 0 at α ≤ 0.45 (the book is empty most days) on all universes.
3. (c) Lee–Ren e-values used out of the box do just as well. The paper then becomes an application note (ICAIF only).

## Risks & mitigations
- **Theorem 2 not proven** (main risk). Mitigation: the fallback claim set above. Ask a statistics faculty member at NUS to check the proof (co-advisor).
- **Scoop by the conformal-selection groups** (the area moves monthly; Lee & Ren explicitly flag time-series groups). Mitigation: put a short version on arXiv early, and lean on the finance-specific pieces (factor-neutral null design, economic evaluation) that statisticians are less likely to do.
- **Weak power.** Mitigation: weekly horizon, CSI500/all-A (stronger signals than CSI300), the τ-grid average, and reporting the α at which power is non-trivial.
- **Data quality** (survivorship, industry codes). Mitigation: check delisting coverage in month 1; fall back to statistical industries.
- **Reviewer objection that the guarantee is unconditional (time-averaged).** State it up front. Conditional-on-date FDR is impossible with one test block; report FDP tails.

## Compute & timeline
CPU-scale throughout (LightGBM plus a conformal layer of O(K·N) per day). One consumer GPU is optional (an MLP base model).
- **M1 (Jan 2027):** reading list items 1–5. Replicate Jin–Candès and Lee–Ren on their toy simulations. Download the Qlib data; check survivorship.
- **M2 (Feb):** walk-forward pipeline, factor-neutral labels, top-k and pooled-BH baselines; first realised-FDR plot (**first result ~6 weeks in**).
- **M3 (Mar):** Theorem 1 written up and checked; date-block e-values plus e-BH; G-series diagnostics.
- **M4 (Apr):** Theorem 2 attempt with an advisor. Go/no-go for a NeurIPS 2027 submission (~May): go only if the proof is complete.
- **M5 (May):** crypto leg; semi-synthetic drift study; ablations (raw vs neutral, K, decay).
- **M6 (Jun):** costs and economic evaluation; regime tables; robustness.
- **M7 (Jul):** write up; arXiv; submit to KDD 2028 cycle 1 (~late Jul) or ICAIF 2027 (~Aug).
- **M8–9 (Aug–Sep):** rebuttal buffer; extensions (dollar-weighted FDR, short book).

## Skills to learn + reading list
Skills to learn: BH/BY and e-BH; conformal p-values and e-values; total-variation swap arguments; β-mixing basics; Qlib pipeline.

Reading list, in order:
1. Benjamini & Hochberg 1995 ([doi](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x)) and Benjamini & Yekutieli 2001 ([doi](https://doi.org/10.1214/aos/1013699998)).
2. Angelopoulos, Barber & Bates, *Theoretical Foundations of Conformal Prediction* ([2411.11824](https://arxiv.org/abs/2411.11824)), chapters on split conformal and exchangeability.
3. Jin & Candès, *Selection by Prediction with Conformal p-values* ([2210.01408](https://arxiv.org/abs/2210.01408)).
4. Wang & Ramdas, *False Discovery Rate Control with E-values* ([JRSSB 2022](https://doi.org/10.1111/rssb.12489)), then Ignatiadis, Wang & Ramdas on compound e-values ([2409.19812](https://arxiv.org/abs/2409.19812)).
5. Lee & Ren, *Selection from Hierarchical Data with Conformal e-values* ([JASA 2026](https://doi.org/10.1080/01621459.2026.2763644)).
6. Barber, Candès, Ramdas & Tibshirani, *Conformal Prediction Beyond Exchangeability* ([AoS 2023](https://doi.org/10.1214/23-aos2276)).
7. Oliveira et al., *Split Conformal Prediction and Non-Exchangeable Data* ([2203.15885](https://arxiv.org/abs/2203.15885)).
8. Gu, Kelly & Xiu, *Empirical Asset Pricing via Machine Learning* ([RFS 2020](https://doi.org/10.1093/rfs/hhaa009)), plus the Qlib paper ([2009.11189](https://arxiv.org/abs/2009.11189)).
9. Barras, Scaillet & Wermers 2010 ([JF](https://doi.org/10.1111/j.1540-6261.2009.01527.x)), on FDR as used in finance.

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 3 | The finance application and the factor-neutral null are new. The exact block-exchangeable theory is essentially Lee & Ren (JASA 2026); the new theory is the non-exchangeable/mixing slack (Thm 2), which is not yet proven. Novelty: medium. |
| Significance | 3 | Gives an auditable "losing-pick rate" for ML stock pickers and a clean test bed for an open question in conformal selection. Power at useful α is uncertain. |
| Feasibility (×1.5) | 4 | Data confirmed and free; CPU compute. Theorem 1 plus the empirics are within reach. Theorem 2 needs help but has a defined fallback. |
| Venue fit | 4 | Strong for ICAIF and KDD (applied). NeurIPS/ICML only with Theorem 2. |
| Risk (higher = lower) | 3 | Risks: proof, scooping by fast-moving statistics groups, and weak power. All have mitigations. |
| Time to first result | 4 | First realised-FDR comparison in ~6 weeks on Qlib. |
| **Weighted total** | **26.0 / 37.5** | 3·2 + 3 + 4·1.5 + 4 + 3 + 4 |
