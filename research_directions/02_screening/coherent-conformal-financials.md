# coherent-conformal-financials — Novelty screening

**Idea:** Probabilistic forecasting of financial statements that respects accounting identities (assets = liabilities + equity, the subtotal structure, cash-flow articulation) through forecast reconciliation, with distribution-free (conformal) calibration on public SEC XBRL data. Delisted firms would be scored properly rather than conditioning on survivors (gap GM-C6).

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(all:"financial statement" OR all:"balance sheet" OR all:fundamentals OR all:earnings) AND (all:forecast*) AND (all:"accounting identit*" OR all:coherent OR all:reconciliation OR all:hierarchical OR all:constraint*)` | 258 | 2: **Forma 2608.11327 (ICAIF'26)**, NumHTML 2201.01770. The rest is physics noise. |
| 2 | arXiv API | `(all:conformal OR all:"distribution-free" OR all:"prediction intervals") AND (all:hierarchical OR all:coherent OR all:reconciliation OR all:"linear constraints")` | 905 | 6: **Principato et al. 2411.13479 (conformal + reconciliation)**, Generalized Hierarchical CP 2608.15500, Lee–Barber–Willett 2306.06342, 2506.19554 (probabilistic reconciliation covariance), 2602.22694, 2411.12193 |
| 3 | arXiv API (sort=**submittedDate**) | `(all:conformal OR all:"prediction interval*" OR all:"uncertainty quantification" OR all:calibrat*) AND (all:earnings OR all:EPS OR all:"financial statement*" OR all:fundamentals OR all:XBRL OR all:revenue) AND (cat:q-fin.* OR cat:cs.LG OR cat:stat.ML OR cat:cs.CL)` | 374 | 1: EPSBench 2610.38293 (LLM-agent EPS intervals under-cover). Nothing conformal on statements. |
| 4 | OpenAlex (from 2023) | `financial statement forecasting machine learning accounting identities balance sheet consistency` | 2,120 | 4: **Lässer & Prandl, "Articulated Probabilistic Scenarios for Balance Sheet, Income Statement and Cash Flows" (SSRN 2026)**, Forma (ICAIF'26), XBRL-guided revenue forecasting (ACM BDAIDE 2026), "Financial Statement Analysis with LLMs" (SSRN 2024) |
| 5 | WebSearch-SSRN | `site:papers.ssrn.com probabilistic financial statement forecasting accounting identities articulated balance sheet machine learning uncertainty intervals` | 10 | 3: **Geertsema, Lu & Ma, "Projecting Financial Statements with Chained ML" (SSRN 2024)**, **Divo et al., "Forecasting Company Fundamentals" (TMLR 2025)**, Forma |
| 6 | OpenAlex `refs` | Backward references of Forma | 38 | 6: MinT (JASA 2019), end-to-end coherent probabilistic forecasts (ICML 2021), probabilistic reconciliation (EJOR 2023), **Girolimetto & Di Fonzo, general linearly constrained reconciliation (SMA 2023)**, "Forecasting Risk in Earnings" (CAR 2015), Campbell et al. (MS 2026) |
| 7 | arXiv API, sharper version | `(all:conformal OR all:"distribution-free") AND (all:survivorship OR all:delisting OR all:"informative dropout" OR all:"missing not at random" OR all:censor*) AND (all:forecast* OR all:financial OR all:firm)` | 1 | 0 (an irrelevant university-intake paper) |
| 8 | OpenAlex (from **2025-06-01**), sharper version | `conformal prediction earnings forecast intervals firms XBRL survivorship` | 0 | — |
| 9 | Semantic Scholar | — | — | Not used (HTTP 429 earlier in this batch). |

## Citation traversal
- **Forma (2608.11327).**
  - **Backward:**
    - The full reconciliation stack: MinT; Rangapuram et al. end-to-end coherent probabilistic forecasts; Panagiotelis et al. probabilistic reconciliation; Girolimetto & Di Fonzo, *general linearly constrained* reconciliation.
    - Earnings-risk density forecasting (Konstantinidi & Pope, CAR 2015).
    - ML earnings literature (JAR 2022; CAR 2023; MS 2026).
    - Geertsema et al. chained-ML statements.
    - *Forma's authors evidently know about coherent probabilistic forecasting.*
  - **Forward (2):** Forma-Comps 2612.05014 (same group) and a deep-LSTM profit-prediction paper (ORP 2026). Nothing closer.
- **Principato et al. (2411.13479).**
  - Generic method: it adds a reconciliation (projection) step inside split conformal and proves smaller regions with joint coverage. Tested on electricity hierarchies.
  - Related hierarchical conformal work: Generalized Hierarchical CP 2608.15500 (Mallick, Tchetgen Tchetgen, Dobriban & Lee, 2026).
  - No finance or accounting application found among these. Nothing closer.

## Closest prior work
1. [Long-Horizon Forecasting of Complete Financial Statements with Forma](https://arxiv.org/abs/2608.11327) (ACM ICAIF, 2026), by Johnson, Jiang, Chaudhuri, Chen, Falvey & O'Cofaigh. A transformer forecasts 78 Compustat line items for 1–20 quarters ahead (ProForma-20Q). It lists 26 accounting identities, reports violations, and applies **variance-weighted reconciliation** ("exact coherence is recoverable at a small accuracy cost"). Its Gaussian intervals "never under-cover". **Difference:** Compustat [WRDS]; Gaussian rather than conformal intervals; survivor-conditioned evaluation, which the authors list as a limitation. **The coherence half of the idea is already done here.**
2. [Conformal Prediction for Hierarchical Data](https://arxiv.org/abs/2411.13479) (arXiv preprint, 2024), by Principato, Stoltz, Amara-Ouali, Goude, Hamrouche & Poggi. Split conformal with a reconciliation/projection step for linearly constrained multivariate targets, with proofs of smaller regions. **Difference:** a generic method shown on electricity data. **The "coherent + conformal" method is therefore not new;** applying it to accounting identities is an application.
3. [Forecasting the Integrated Financial Plan: Articulated Probabilistic Scenarios for Balance Sheet, Income Statement and Cash Flows](https://doi.org/10.2139/ssrn.7553858) (SSRN working paper, 2026), by Lässer & Prandl. Probabilistic three-statement forecasts that articulate, i.e. respect identities. **Difference:** [abstract not read; details unverified]. It appears to be a corporate-planning setting, not a public cross-sectional benchmark with conformal guarantees.
4. [Forecasting Company Fundamentals](https://arxiv.org/abs/2411.05791) (TMLR, 2025), by Divo, Endress, Endler, Kersting & Dhami. It benchmarks 24 deterministic and probabilistic models (including Chronos) on company fundamentals with CRPS. **Difference:** per-variable forecasts with no identity constraints and no conformal coverage.
5. [Point and probabilistic forecast reconciliation for general linearly constrained multiple time series](https://doi.org/10.1007/s10260-023-00738-6) (Statistical Methods & Applications, 2023), by Girolimetto & Di Fonzo. Probabilistic reconciliation for *general* signed linear constraints, which accounting identities are (Forma cites it for exactly this point). **Difference:** method only, not applied to accounting.

Also relevant:
- [Geertsema, Lu & Ma, "Projecting Financial Statements with Chained Machine Learning"](https://doi.org/10.2139/ssrn.5039433) (SSRN 2024).
- [EPSBench 2610.38293](https://arxiv.org/abs/2610.38293): LLM EPS intervals under-cover.
- [EDINET-Bench 2506.08762](https://arxiv.org/abs/2506.08762) (ICLR'26): the Japanese public-filings analogue.
- [Konstantinidi & Pope, "Forecasting Risk in Earnings"](https://doi.org/10.1111/1911-3846.12158) (CAR 2015).
- [Campbell et al. MS 2026](https://doi.org/10.1287/mnsc.2024.05808).

## Delta statement
The only uncovered combination is a **public US XBRL** statement-forecasting benchmark with **conformal joint coverage under accounting-identity reconciliation**, scored with **delisting- and survivorship-aware** coverage. Nobody has shown that survivor-conditioned evaluation (as in Forma) overstates calibration, or corrected it with censoring-aware conformal methods (queries #7–#8 found nothing).

## Verdict: INCREMENTAL (low)
Each pillar exists:
- Identity-respecting statement forecasting with reconciliation and calibrated intervals (Forma, ICAIF'26).
- Conformal + reconciliation for linearly constrained targets (Principato et al. 2024; Mallick et al. 2026).
- Probabilistic reconciliation under general linear constraints (Girolimetto & Di Fonzo 2023).
- Probabilistic fundamentals benchmarks (Divo et al., TMLR 2025).
- Articulated probabilistic three-statement forecasts (Lässer & Prandl 2026).

"Principato-style conformal reconciliation applied to Forma's task on XBRL" is a combination paper that ICAIF reviewers who know Forma would call incremental. The public XBRL benchmark is a useful resource but a weak claim to novelty on its own.

**Sharper version (medium):** *"Survivorship-robust conformal forecasting of fundamentals. Show that conformal and Gaussian intervals validated only on survivors under-cover once delisted, distressed and acquired firms are included. Then give a censoring-weighted (inverse-probability-of-survival) conformal method with identity-coherent joint regions, on a public EDGAR-XBRL panel where delisting is observed from Form 15/25 filings."* Queries #7 and #8 found no conformal work on survivorship or delisting in firm forecasting. The statistical core (weighted conformal under informative dropout) is a real methods contribution, but it needs more statistics than the researcher currently has.

## Feasibility
*Link check:* the sandbox proxy blocks sec.gov [URLs not fetched]. These are the standard SEC DERA pages.
- **Data:**
  - [SEC Financial Statement Data Sets](https://www.sec.gov/dera/data/financial-statement-data-sets) [URL not fetched]: quarterly bulk XBRL, 2009 onward, free and PIT by filing date.
  - XBRL `companyfacts`/`frames` APIs [URL not fetched].
  - Delisting and deregistration from EDGAR Form 15/25 and 8-K filings (public, but noisy).
  - CRSP delisting codes and Compustat would be cleaner and would allow direct comparison with Forma [WRDS].
  - I/B/E/S consensus as a baseline [WRDS]; without it, use seasonal random walk, Forma-style and TSFM baselines.
- **Compute:** small. Tabular and sequence models plus conformal calibration fit on a CPU or one GPU.
- **Effort:** about 5–6 person-months. XBRL tag standardisation across filers and taxonomy years (custom tags, sign conventions, restatements) takes 1.5–2 months on its own.
- **Skills gap:**
  - Conformal theory: weighted, multivariate and joint coverage, and covariate shift / missing-not-at-random.
  - Accounting data engineering.
  - Forecast reconciliation (MinT and its probabilistic variants).
  - The basic-probability background will need a stretch for the sharper version.
- **Feasibility score: 3/5.** Data cleaning is heavy and the theory is a stretch. It rises to 4/5 if the work stays at benchmark plus off-the-shelf conformal reconciliation, but novelty would then be lower.

## Venue fit
- **ACM ICAIF:** the natural home (Forma appeared there), but reviewers will compare directly with Forma.
- **KDD Applied Data Science / CIKM resource track:** fit for a public XBRL benchmark.
- **NeurIPS/ICML or AISTATS-style venues:** plausible only for the sharper survivorship-robust conformal method with guarantees.
