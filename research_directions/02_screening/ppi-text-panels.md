# ppi-text-panels — Novelty screening

**Idea:** Prediction-powered inference (PPI/PPI++/DSL-style bias correction with a small human-labelled validation sample) for finance regressions that use LLM-labelled text variables (sentiment, uncertainty, risk) as regressors or outcomes, valid under panel dependence (firm clustering, serial correlation) and drift between the labelled and unlabelled periods (gap GM-C8).

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(all:"prediction-powered" OR all:"design-based supervised learning" OR all:"generated regressors" OR all:"AI-generated variables") AND (all:panel OR all:dependent OR all:clustered OR all:"time series" OR all:finance OR all:economics)` | 1051 (top 25 read) | 7: **2610.09601 (Cluster-Robust PPI)**, **2610.08715 (PPI for time series across space)**, 2608.10356 (PPI under spatial dependence), 2605.08773 (PP linear regression), 2301.10643 (ML-generated regressors GMM), 2606.29009, 2604.21260 |
| 2 | arXiv API (sort=**submittedDate**) | `(all:"prediction-powered" OR all:"measurement error" OR all:"bias correction") AND (all:LLM OR all:"large language model") AND (all:regression OR all:inference) AND (all:finance OR all:financial OR all:economics OR all:accounting OR all:earnings)` | 16 | 3: 2509.20634 (PPI with LLM text measures, recidivism and peer effects), 2609.27686 (measurement error in AI literature reviews), 2512.23847 (look-ahead bias in LLM forecasts) |
| 3 | WebSearch-SSRN | `site:papers.ssrn.com "prediction-powered inference" OR "design-based supervised learning" LLM measures finance accounting regressions` | 10 | 4: 2412.07031 (Ludwig, Mullainathan & Rambachan), 2611.39336 (design-based inference with AI predictions, Chernozhukov et al.), 2611.11111 (LLM probabilities in human-assisted regression), NBER w33344 |
| 4 | OpenAlex (from **2025-06-01**) | `large language model generated variables measurement error valid inference earnings calls annual reports regression` | 1226 | 4: **2612.02996 (AI-generated covariates in clustered business panels)**, NBER w35744 (Dell & Rambachan), SSRN 7226800 (split-sample correction, Canen & Enamorado), Annual Review LLM econometrics |
| 5 | OpenAlex | `Large language models: an applied econometric framework` (venue check) | — | 1: Annual Review of Economics 2026 / NBER w33344 |
| 6 | Phase-1 landscape (nlp_llm_altdata.md, queries 16–17) | arXiv `"prediction-powered" AND (finance OR ...)` | — | none at the time. Superseded by the Oct–Dec 2026 papers above. |
| 7 | arXiv API (sort=**submittedDate**), sharper version | `(all:"prediction-powered" OR all:"design-based supervised") AND (all:stock OR all:firm OR all:filings OR all:returns OR all:"earnings call" OR all:"10-K")` | 168 (noisy OR parsing) | 0 real-data finance PPI applications; 2611.06743 (AI predictions to augment surveys) is tangential. |
| 8 | OpenAlex (from **2025-06-01**), sharper version | `human annotated validation sample LLM labels corporate disclosures earnings calls dataset bias correction inference` | 63 | 0 with paired human and LLM labels for PPI. Tangential: 2612.11667 (SWELL), ICAIF'26 extraction-error stress test, MD&A sentiment validity thesis. |
| 9 | Semantic Scholar | (skipped; repeated 429) | — | — |

## Citation traversal
- **Nejatbakhsh et al. 2026 (2612.02996): backward, 42 references.**
  - Finance panel-econometrics canon: "Estimating Standard Errors in Finance Panel Data Sets" (RFS 2008), "When Is a Liability Not a Liability?" (JF 2011), "Lazy Prices" (JF 2020), "Econometric Issues in the Analysis of Regressions with Generated Regressors" (IER 1984).
  - The PPI line: "Prediction-powered inference" (Science 2023), PPI++ (AoAS 2026), cross-PPI (PNAS 2024), PPI with imputed covariates (2501.18577).
  - DSL ("Using Imperfect Surrogates for Downstream Inference", NeurIPS'23), "Can Unconfident LLM Annotations Be Used for Confident Conclusions?" (NAACL'25), and Ludwig–Mullainathan–Rambachan.
  - No real-data finance PPI paper is cited, which confirms nobody has done the empirical study.
- **Forward:** 0 citers (posted 2 Dec 2026).
- **Broska & Howes 2026 (2610.09601): forward.** 2 citers (LLM-augmented RCTs; LLM labelers of toxicity), neither in finance.
- **Boustanifar & Mansouri 2026 (2609.31013): forward.** 1 citer: 2611.37296 (multi-LLM agreement on debt covenants in 10-Ks, IEEE BigData'26). It uses design-based CIs for disagreement but no PPI regression.

## Closest prior work
1. [Valid Inference with AI-Generated Covariates in Clustered Business Panels: Informative Validation, Temporal Contamination and Stabilization](https://arxiv.org/abs/2612.02996) (arXiv preprint, Dec 2026), by Nejatbakhsh, Aliasgari, Shokoohyar, Kia & Fahanzadesaadi. It gives theory and simulations for rectified estimating equations when LLM-generated covariates from filings and calls enter short firm panels, covering cluster-sampled informative validation, non-classical machine error and temporal (training-cutoff) contamination. **Difference:** simulation only. In its own words, "no filings have been collected, no labels coded and no estimates computed". *This takes the theory and the framing of this idea.*
2. [Cluster-Robust Prediction-Powered Inference](https://arxiv.org/abs/2610.09601) (arXiv preprint, Oct 2026), by Broska & Howes. It is PPI++ with cluster-robust variance and cluster-aware power tuning for partially labelled clusters; on TV-news text, naive PPI++ coverage drops below 60% and the cluster-robust version restores 95%. **Difference:** not finance, and no serial dependence or drift.
3. [Large Language Models: An Applied Econometric Framework](https://arxiv.org/abs/2412.07031) (Annual Review of Economics, 2026; NBER w33344), by Ludwig, Mullainathan & Rambachan. It is the econometric framework for using LLM outputs in estimation, arguing that a validation sample is needed and that bias correction makes inference valid even with arbitrary LLM error. **Difference:** general, with no finance panel or dependence structure.
4. [Prediction-powered inference for time series across space](https://arxiv.org/abs/2610.08715) (NeurIPS 2026 TS-LIMITS workshop), by Rizvi, Burt, Srinivasan, Berlinghieri, Del Col & Broderick. It extends PPI to spatio-temporal dependence. **Difference:** environmental-style data, not text-derived finance variables.
5. [Same Text, Different Numbers: The Divergence of LLM-Based Measures](https://arxiv.org/abs/2609.31013) (arXiv preprint, 2026), by Boustanifar & Mansouri. It documents that LLM choice moves finance regression coefficients by up to 60% and can flip signs. **Difference:** it diagnoses the problem but applies no PPI/DSL correction.

## Delta statement
None of these papers applies PPI/DSL to a *real* finance text panel with real paired human/LLM labels and returns or volatility outcomes. The theory for clustered business panels with temporal contamination (2612.02996), cluster-robust PPI (2610.09601) and the general econometric framework (Ludwig et al.) are all out, so the remaining delta is an empirical-plus-dataset contribution: execute 2612.02996's proposed protocol and show which canonical text–return findings survive valid inference.

## Verdict: INCREMENTAL
In October–December 2026 the method gap closed. Cluster-robust PPI (2610.09601), time-series PPI (2610.08715) and a finance-specific theory paper for clustered firm panels with temporal contamination (2612.02996) all appeared. A new "PPI under panel dependence" theory paper would now be incremental at NeurIPS/ICML. The empirical gap is still open and valuable to finance and accounting readers, but it is an application paper.

**Sharper version (medium; could be NOVEL as a resource paper):** *Release the first open, point-in-time panel of paired human and multi-LLM annotations of corporate text (e.g., 10-K risk factors or MD&A uncertainty, 2005–2025, EDGAR) with a validation sample drawn by a documented, partly pre-cutoff design. Use it to re-estimate 3–4 canonical text→volatility/returns regressions with cluster- and time-robust PPI++/DSL, and report how often naive LLM-regressor conclusions (sign, significance) change, including across LLMs and across the LLM training cutoff.*
Extra queries #7 and #8 found no such dataset or real-data application.

## Feasibility
*Link check:* EDGAR-CORPUS (Hugging Face, eloukas/edgar-corpus) was confirmed via web search; the SEC EDGAR search URL is standard (sandbox proxy blocks sec.gov).
- **Data:**
  - [SEC EDGAR full-text filings](https://www.sec.gov/edgar/search/) (public) and [EDGAR-CORPUS on Hugging Face](https://huggingface.co/datasets/eloukas/edgar-corpus) (10-K sections 1993–2020).
  - Prices from public sources for large caps. Proper survivorship-free returns and controls need CRSP/Compustat: **[WRDS]** for publication-grade panels.
  - Earnings-call transcripts are not freely licensed, so prefer 10-K text.
  - Human labels: about 1,000–2,000 paragraphs hand-annotated by the researcher (CFA L1 helps), ideally with a second annotator for reliability.
- **Compute:** labelling about 10⁵–10⁶ paragraphs with a 7–8B open model on one consumer GPU is feasible (days); API models cost money.
- **Effort:** about 5–7 person-months, with annotation as the bottleneck.
- **Skills gap:**
  - M-estimation and influence functions, cluster-robust and HAC variance, PPI++ power tuning: graduate-level statistics beyond "basic probability".
  - Finance panel econometrics (firm/time clustered standard errors).
- **Feasibility score: 3/5**

## Venue fit
- With the dataset and an empirical "what survives" study: **ACL/EMNLP** (computational social science or resources track; "valid inference from LLM annotations" has appeared at NAACL'25), **KDD ADS** or **CIKM resource track**.
- **ACM ICAIF** as a fallback.
- A pure-theory submission to **NeurIPS/ICML** is no longer advisable given 2610.09601 and 2612.02996.
