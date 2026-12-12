# conformal-fdr-stock-selection — Novelty screening

**Idea:** Conformal selection with finite-sample (or explicitly bounded) false discovery rate control for stock picking, when stocks share common factors (cross-sectional dependence) and the calibration data are serially dependent. Clarification: a "discovery" is a stock put in the long book whose realised (factor-adjusted) return exceeds a threshold; FDR is the expected fraction of losing picks. The method contribution is the dependence theory (factor-structured test units, non-exchangeable time-ordered calibration), not the application alone.

## Search log
| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `("conformal selection" OR "conformalized selection" OR "conformal p-values") AND (stock OR financ* OR portfolio OR asset OR return)` | 5 | 0 (no finance application) |
| 2 | arXiv API (sort=submittedDate) | `("conformal selection" OR "selection by prediction" OR "conformal p-values") AND (dependence OR "time series" OR online OR non-exchangeable)` | 100 (top 20) | 2 (2611.26328 hierarchical streaming; 2611.21509 BH on weighted conformal p-values) |
| 3 | OpenAlex (from 2023-01-01) | false discovery rate stock selection conformal prediction finite-sample guarantee | 301 | 1 (CAP online selective conformal, 2403.07728) |
| 4 | arXiv API | `("conformal selection" OR "selective conformal") AND (online OR streaming OR "time series" OR mixing OR "temporal dependence")` | 18 | 7 (online conformal selection: 2508.13838 AAAI 2026, 2605.14953, 2611.26328, 2503.16809, 2602.10018, 2509.03297, 2508.10336) |
| 5 | arXiv API | `(conformal OR "distribution-free") AND ("false discovery rate" OR FDR) AND (stock OR stocks OR "asset selection" OR portfolio OR fund)` | 0 | 0 |
| 6 | OpenAlex (from 2025-06-01) | conformal selection online time series dependent data false discovery rate control | 2698 (top 15) | 4 (Diversifying conformal selections 2506.16229; post-hoc e-variable selection TPAMI 2026; optimized conformal selection JRSSB 2026; FDP bounds 2605.20726) |
| 7 | WebSearch (Google-style) | "conformal selection" OR "conformal p-values" stock selection false discovery rate returns factor dependence | 10 | 0 finance (Neyman–Pearson conformal selection 2502.16513; multivariate conformal selection 2505.00917) |
| 8 | arXiv API (sort=submittedDate) | `(conformal OR e-values OR e-BH) AND (cross-sectional OR panel OR "factor structure" OR "factor model") AND (selection OR screening OR "multiple testing")` | 24 | 1 (e-BH closure 2504.11759, method only) |
| 9 | OpenAlex forward cites of Jin & Candès 2210.01408 (148 citers, newest ~90 scanned for finance terms) | stock / financ / portfolio / asset / trading | 0 finance | 0 |

(Semantic Scholar was rate-limited with HTTP 429 during this batch and was skipped.)

## Citation traversal
- **Selection by Prediction with Conformal p-values (2210.01408, JMLR)** — forward: 148 citers; the newest ~90 contain online, hierarchical, robust, label-shift and treatment-selection variants but **no stock/finance application**. Backward refs: BH/BY, weighted conformal; nothing finance.
- **Conformal Selection for Hierarchical Streaming Data (2611.26328)** — backward refs: e-BH (Wang & Ramdas), online multiple testing with e-values, SAFFRON, ACS (JASA 2026), *Selection from Hierarchical Data with Conformal e-values* (JASA 2026), online conformal selection (AAAI 2026). Its applications are air quality and drug–target affinity. Nothing closer in finance.
- **Diversifying Conformal Selections (2506.16229)** — forward (12): optimized conformal selection (JRSSB 2026), ACS (JASA 2026), unified conformalized multiple testing (JRSSB 2026), robust selection with noisy responses, post-hoc e-variable selection (TPAMI 2026). It uses Sharpe-ratio and Markowitz *diversity objectives* as motivating examples, but none of these papers runs a stock-selection experiment or handles factor dependence.

## Closest prior work
1. [Selection by Prediction with Conformal p-values](https://arxiv.org/abs/2210.01408) (JMLR, 2023; arXiv 2022) — conformal p-values + BH give finite-sample FDR for selecting units whose outcome exceeds a threshold. — Assumes exchangeable calibration/test units; no factor dependence, no time series, no finance.
2. [Selection from Hierarchical Data with Conformal e-values](https://doi.org/10.1080/01621459.2026.2763644) (JASA, 2026) — FDR-controlled selection when units are nested in groups, using conformal e-values. — Group (hierarchical) dependence is the closest analogue of sector clustering, but it is not a continuous latent-factor structure and has no serial dependence or finance application.
3. [Conformal Selection for Hierarchical Streaming Data](https://arxiv.org/abs/2611.26328) (arXiv preprint, 2026) — online hierarchical selection with within/between-group e-values and feedback, plus covariate-shift extensions. — Streams with group structure, but applications are air quality and drug screening; no common-factor shocks hitting all test units at once.
4. [Online Conformal Selection with Accept-to-Reject Changes](https://doi.org/10.1609/aaai.v40i28.39551) (AAAI, 2026) — online conformal selection with revisable decisions. — Online exchangeable streams; no cross-sectional factor dependence.
5. [Online Conformal Prediction for Non-Exchangeable Panel Data](https://arxiv.org/abs/2605.17705) (arXiv preprint, 2026) — weighted/adaptive online conformal *intervals* for financial panels (Tu & Giesecke). — Intervals with coverage, not selection with FDR.
Also related: [Diversifying Conformal Selections](https://arxiv.org/abs/2506.16229) (arXiv preprint, 2025), which uses Sharpe/Markowitz as diversity metrics but does not test them on stocks.

## Delta statement
No method controls the FDR of the *set* of selected stocks when all test units load on common factors (so their outcomes are jointly shifted by one day's factor shock) and calibration comes from earlier, serially dependent dates. This idea gives that guarantee (exactly under a factor-residualised exchangeability condition, or with an explicit β-mixing/factor-estimation slack) and evaluates it as a "fraction of losing picks" on real stock panels.

## Verdict: NOVEL (medium)
No finance application of conformal selection was found (queries 1, 5, 7, 9 and the citer scan), and no paper treats latent-factor cross-sectional dependence plus serial calibration dependence. However, the statistics community is producing online, hierarchical and e-value selection variants monthly (four relevant 2026 papers), so the method novelty must come from the factor-dependence theory; a pure "apply e-BH conformal selection to stocks" paper would be judged INCREMENTAL. **Sharper version:** *factor-neutral conformal selection*: residualise outcomes on cross-sectionally estimated daily factor returns, prove FDR ≤ α + (factor-estimation error + β-mixing term), use e-BH for the remaining arbitrary dependence, and report a dollar-weighted FDR that matches the economic "losing-pick fraction" of a long book.

## Feasibility
- **Data:** Qlib CN stock panel with Alpha158 features ([microsoft/qlib](https://github.com/microsoft/qlib)); crypto cross-section from Binance public klines [link not checked]; US firm-level signals from Chen–Zimmermann [Open Source Cross-Sectional Asset Pricing](https://www.federalreserve.gov/econres/feds/open-source-cross-sectional-asset-pricing.htm), but its US returns need CRSP: **[WRDS]** for the cleanest US leg (otherwise use the CN and crypto panels plus Ken French factors from the [French data library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html)).
- **Compute:** gradient boosting or small MLP base predictors; the conformal layer is CPU-trivial. One consumer GPU is more than enough.
- **Effort:** about 5–6 person-months. Proofs under factor/serial dependence are the bottleneck; a "bounded-slack theorem + strong empirics" paper is realistic.
- **Skills gap:** significant: multiple testing (BH/e-BH), conformal p-values/e-values, mixing arguments. The researcher has basic probability only, so needs about 1–2 months of reading (Jin & Candès; Wang & Ramdas e-BH; Barber et al. non-exchangeable conformal). A statistician co-advisor would help.
- **Feasibility score: 3/5.**

## Venue fit
NeurIPS / ICML (method + theory + finance experiments), or AISTATS-type venues (not on the list). KDD Research track if framed as "trustworthy stock selection" with heavier empirics; ICAIF as fallback.
