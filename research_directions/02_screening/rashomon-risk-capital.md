# rashomon-risk-capital — Novelty screening

**Idea:** Quantify predictive multiplicity (the Rashomon set) of ML VaR/PD models and the variance it implies in regulatory capital, and propose a multiplicity-aware capital buffer (gap GM-D2).
*Clarification:* the unit of analysis is a capital quantity: Basel IRB RWA from PD (and optionally LGD) models, or ES/VaR-based market-risk capital. Individual-level prediction disagreement is not the target. The question is how far equally accurate models that pass validation move a bank's capital number.

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(all:rashomon OR all:"predictive multiplicity" OR all:"model multiplicity") AND (all:credit OR all:lending OR all:loan OR all:default)` | 20 | 5: 2206.01295 (Rashomon Capacity), 2206.01131 (PM in probabilistic classification), 2503.13506 (hyperparameters and PM; credit cited as motivation), 2501.16549 (Reconcile; German Credit), 2512.23943 (LDA search). None about capital. |
| 2 | OpenAlex (from 2021) | `predictive multiplicity Rashomon credit scoring` | 151 | 4: RashomonGB (NeurIPS'24), Allocation Multiplicity (FAccT'25), AAAI'23 PM paper, Reconciling PM (FAccT'25). Also a low-quality "Rashomon-based audit of AI lending" (World J. Sociology & Law). |
| 3 | OpenAlex (from 2022) | `model risk regulatory capital machine learning PD model uncertainty risk-weighted assets` | 519 | 3: Alonso Robisco & Carbó (Financial Innovation 2022, model-risk-adjusted ML performance), Canals-Cerdá (FRB Philadelphia WP 2026, CECL model risk), IRB RWA modelling (Economic Notes 2025). None uses Rashomon sets. |
| 4 | OpenAlex (from **2025-06-01**) | `Rashomon effect credit risk underspecification` | 32 | 2: 2603.02620 (multiplicity in volatility forecasting with trading consequences), 2611.07378 (adversarial multiplicity / cherry-picking). |
| 5 | arXiv API (sort=**submittedDate**) | `(all:rashomon OR all:multiplicity OR all:underspecification OR all:arbitrariness) AND (cat:q-fin.RM OR cat:q-fin.ST OR cat:q-fin.CP OR cat:q-fin.GN)` | 1028 (generic "multiplicity" matches) | 0 in the newest 25. Nothing on multiplicity and capital. |
| 6 | WebSearch-SSRN | `site:papers.ssrn.com Rashomon predictive multiplicity credit risk capital` | 10 (all arXiv) | 1 (2603.02620). No SSRN paper on multiplicity and capital. |
| 7 | WebSearch (Google) | `"model multiplicity" OR "Rashomon" "Value-at-Risk" OR "regulatory capital" OR "expected shortfall" machine learning model risk 2025` | 10 | 0 direct (2602.11944 PM under the AI Act; 2501.14959 arbitrariness SoK). |
| 8 | arXiv API | `(all:"equally accurate" OR all:"seed variance" OR all:underspecification OR all:"model uncertainty") AND (all:"value-at-risk" OR all:"expected shortfall" OR all:"regulatory capital" OR all:"risk-weighted")` | 20 | 2: 2303.08217 (axiomatic model uncertainty in rating systems, J. Math. Econ.), 2608.26805 (ES model averaging). Classical robust-VaR work, not ML multiplicity. |
| 9 | Semantic Scholar | `predictive multiplicity credit lending probability of default` | failed (429 / timeout) | — |
| 10 | WebSearch (Google) | `"Rashomon" OR "model multiplicity" credit scoring probability of default capital requirements paper` | 10 | 1: 2407.13070 (legal cost of arbitrariness). |
| 11 | OpenAlex (from 2023) | `predictive multiplicity recovery rate loss given default machine learning` | 2145 | 1: **Hibbeln, Kopp & Urban, JFS 2026** (predictive and procedural multiplicity in recovery-rate models). |
| 12 | OpenAlex (from 2010), sharper version | `internal ratings-based risk weights manipulation model choice banks capital arbitrage` | 867 | 2: Colliard (Mgmt Sci 2019, strategic risk-model selection); "Do European banks manipulate risk weights?" (IRFA 2018). |
| 13 | arXiv API (sort=**submittedDate**), sharper version | `(all:rashomon OR all:"predictive multiplicity" OR all:"model multiplicity") AND (all:capital OR all:"risk-weighted" OR all:Basel OR all:"expected shortfall" OR all:"value-at-risk")` | 5 | 0. |
| 14 | WebSearch (Google) | `"recovery rate forecasting" "predictive multiplicity" Journal of Financial Stability 2026` | 10 | 0 new (2504.12156 PM in survival models). |

## Citation traversal
- **Watson-Daniels, Parkes & Ustun, AAAI'23 (2206.01131): forward, 92 citers, newest 40 read.** The closest finance paper is Hibbeln, Kopp & Urban (JFS 2026), on multiplicity in recovery-rate (LGD) models. Other citers are generic: Adversarial Multiplicity (2611.07378), PM under the AI Act (FAccT'26), ranking multiplicity (2611.15705), recourse under PM (2611.05774). No citer computes capital, RWA or ES dispersion.
- **Cortesi et al. 2026 (2603.02620): backward, 96 references.** Multiplicity references are "Predictive Multiplicity in Classification" (ICML), "Model Multiplicity: Opportunities, Concerns, and Solutions" (FAccT'22), "Underspecification Presents Challenges for Credibility in Modern ML" and the Rashomon-set literature. The finance references are all volatility forecasting (the HAR model, neural realised-volatility forecasting in JFEc 2020, "Empirical Asset Pricing via Machine Learning" in RFS 2020). **Forward:** 0 citers. Nothing on capital.
- **Hibbeln et al. JFS 2026: forward, 7 citers.** 2610.09994 (temporal predictive multiplicity; Bitcoin and exchange-rate series among its benchmarks, no risk measure), SSRN 5241694 (out-of-sample vs out-of-time validation), plus surveys. Nothing closer.

## Closest prior work
1. [Predictive multiplicity, procedural multiplicity, and heterogeneous machine learning ensembles in recovery rate forecasting](https://doi.org/10.1016/j.jfs.2026.101510) (Journal of Financial Stability, 2026), by Hibbeln, Kopp & Urban. It documents individual-level predictive multiplicity and procedural multiplicity in ML recovery-rate (LGD) models on a large proprietary default-loss database and proposes heterogeneous ensembles as the fix. **Difference:** its focus is fairness and stability for individual borrowers. Per the abstract, it does not aggregate to portfolio capital (IRB RWA), it does not treat PD or market-risk VaR/ES, and it proposes no buffer.
2. [Same Error, Different Function: The Optimizer as an Implicit Prior in Financial Time Series](https://arxiv.org/abs/2603.02620) (arXiv preprint, 2026), by Cortesi, Iannone, Crippa, Poggio & Beneventano. It shows that neural volatility forecasters on S&P 500 stocks (CRSP) are tied in loss yet functionally different, and that portfolio turnover differs as a result. **Difference:** the downstream quantity is trading turnover, not VaR/ES or capital. It has no Rashomon-set bound and no buffer.
3. [Predictive Multiplicity in Probabilistic Classification](https://arxiv.org/abs/2206.01131) (AAAI, 2023), by Watson-Daniels, Parkes & Ustun. It gives an MIP framework for the range of risk estimates over the ε-Rashomon set and motivates it with lending and credit use cases. **Difference:** it bounds individual probability ranges and does not push them through a nonlinear regulatory capital function or aggregate them over a portfolio.
4. [Adversarial Multiplicity: Cherry-Picked Models and the Limits of Disclosure](https://arxiv.org/abs/2611.07378) (arXiv preprint, 2026), by Chou, Huynh, Koenecke & Chin. It shows that "soft" model search (hyperparameters, features) can reverse individual predictions and even aggregate estimates while passing audits. **Difference:** its examples are generic plus wildfire attribution, and it studies no bank capital or IRB validation tests. It is nonetheless the closest conceptual precedent for "capital arbitrage inside the Rashomon set".
5. [Strategic Selection of Risk Models and Bank Capital Regulation](https://doi.org/10.1287/mnsc.2017.2898) (Management Science, 2019), by Colliard. It is a theoretical model of banks choosing internal risk models strategically to lower capital. **Difference:** it is pure theory with no ML, Rashomon set or empirical quantification.

## Delta statement
No paper bounds the range of portfolio-level regulatory capital (Basel IRB RWA from PD/LGD, or ES-based market-risk capital) attainable over the set of ML models that are equally accurate *and* pass standard validation (discrimination, calibration, out-of-time tests), or turns that range into a calibrated multiplicity buffer. Existing work stops at individual-level disagreement (credit/LGD), trading turnover (volatility), or theory (strategic model choice).

## Verdict: INCREMENTAL
Multiplicity in credit-risk ML is now published in a finance journal (Hibbeln et al., JFS 2026). Multiplicity with economic consequences in financial forecasting is on arXiv (2603.02620), and cherry-picking within the Rashomon set is formalised (2611.07378). The plain version ("measure the Rashomon effect in PD/VaR models") would therefore read as an application paper. The capital aggregation and the buffer are still unclaimed, which makes this medium novelty.

Reviewer risk: IRB PDs are calibrated to grade-level long-run averages with floors, and that calibration may absorb most of the dispersion. The paper has to show the dispersion that *survives* calibration and grading.

**Sharper version (could become NOVEL):** *"Capital arbitrage inside the Rashomon set": solve for the minimum and maximum IRB RWA (and FRTB-style ES capital) over the ε-Rashomon set of PD/VaR models constrained to pass the supervisor's own validation tests (Gini/AUC, Jeffreys/binomial calibration, out-of-time and backtesting traffic-light tests). This shows how much capital a bank can choose without detection, and the paper would propose a supervisory buffer or test with a coverage guarantee.*
Two extra queries (#12, #13) found only the theory paper (Colliard 2019) and no empirical ML work on this.

## Feasibility
*Link check:* the sandbox proxy blocks these data hosts, so the URLs below (standard official portals and Kaggle pages) were not re-fetched this session; the Kaggle LendingClub mirror path is [unverified].
- **Data (public):**
  - [Freddie Mac Single-Family Loan-Level Dataset](https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset) (free registration; vintages support out-of-time tests).
  - LendingClub accepted-loan files (official download withdrawn; Kaggle mirrors such as [wordsforthewise/lending-club](https://www.kaggle.com/datasets/wordsforthewise/lending-club)).
  - [Home Credit Default Risk (Kaggle)](https://www.kaggle.com/c/home-credit-default-risk).
  - [UCI Taiwan default](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients).
  - For VaR/ES: daily index and ETF returns from public sources. CRSP is not needed.
  - No [WRDS].
- **Compute:** hundreds of GBDT/MLP refits per dataset, or Rashomon exploration via RashomonGB/dropout. Fine on CPU or one consumer GPU.
- **Effort:** about 4–5 person-months.
- **Skills gap:**
  - Basel IRB formula and validation tests (partly covered by CFA L1 and the risk internship).
  - Constrained optimisation over the Rashomon set (MIP or penalty search).
  - Some theory, or a clean conformal/bootstrap argument for the buffer.
- **Feasibility score: 4/5**

## Venue fit
- **ACM ICAIF** is the most natural fit (regulatory quantities, model risk).
- **ECML-PKDD Applied Data Science** or **KDD ADS** if it is framed as a validated auditing tool.
- A stronger theory version (a capital-range bound with guarantees) could reach FAccT-adjacent ML venues. NeurIPS/ICML is a stretch for a solo undergrad.
