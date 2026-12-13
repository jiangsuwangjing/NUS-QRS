# Novelty check — rashomon-capital-arbitrage (Phase 4, 2026-12-12)

**Claim checked.** The claim has four parts:
- (i) The min/max of portfolio IRB capital over the ε-Rashomon set of ML PD models, restricted to models that pass a real supervisory validation battery.
- (ii) Finite-sample guarantees for that range, and for how much further search could find.
- (iii) A multiplicity buffer with conformal coverage across reference dates.
- (iv) An exactly valid rank test for capital cherry-picking.

## Search log
Queries S1–S14 are from `02_screening/rashomon-risk-capital.md` and R1–R11 from `02_screening/rashomon-capital-arbitrage.md`; both are summarised. Queries 1–9 below were run today.

| # | date | source | query | hits | relevant |
|---|---|---|---|---|---|
| S1–S14 | screening | arXiv, OpenAlex, WebSearch/SSRN, S2 (failed) | multiplicity × credit/LGD/PD; model risk × RWA; IRB manipulation; multiplicity × VaR/ES/capital | — | Hibbeln et al. JFS 2026; 2603.02620; 2206.01131; Colliard 2019; 2611.07378 |
| R1–R11 | re-screen | arXiv, OpenAlex, WebSearch | Rashomon × PD/IRB/mortgage; RWA variability; MoC × ML; cherry-picking × audit; set-of-good-models × aggregate | — | 2603.11750; Fraisse & Laporte 2022; Baviera 2010.08028; Coston 2101.00352; Santibáñez-Leal 2026 |
| 1 | **today** | WebSearch | Rashomon set conformal guarantee range of aggregate metric "set of good models" capital requirement credit 2026 | 10 | 1 new: **Rashomon Prediction Intervals** (UAI 2026, PMLR v337), individual-level, ridge regression |
| 2 | **today** | WebSearch | "model multiplicity" OR "Rashomon" "probability of default" IRB capital validation tests supervisor arXiv 2026 | 10 | 0 new threats (2603.11750; 2601.09071; EBA staff paper on PD backtesting [PDF not opened]) |
| 3 | **today**, last 6 months | OpenAlex from 2026-06-01 | Rashomon set model multiplicity capital requirement risk-weighted assets bank | 0 | 0 |
| 4 | **today**, last 6 months | OpenAlex from 2026-06-01 | model multiplicity credit risk regulatory capital | 910 (top 15 read) | **1 new threat: Mathale & Moloi, Risks 14(12):300, 9 Dec 2026**; also 2611.07378 again, Santibáñez-Leal Zenodo |
| 5 | **today**, last 6 months | OpenAlex from 2026-06-01 | Rashomon set guarantee coverage conformal | 14 | 2 background (UAI 2026 RPI; FAccT 2026 "Conformal Prediction and the Many-Worlds of Fairness") |
| 6 | **today** | WebSearch | machine learning IRB PD model choice risk-weighted assets variability "margin of conservatism" equally performing models 2026 | 10 | 1 tangential: Rallis 2025 (MoC confidence levels across portfolios) [unverified]; EBA 2026 benchmarking report (cross-bank variability) |
| 7 | **today** | arXiv API (by date) | `(rashomon OR "model multiplicity" OR "predictive multiplicity") AND (conformal OR certif* OR "high-probability" OR stopping)` | — | **did not run: arXiv HTTP 429** (two attempts) |
| 8 | **today**, last 6 months | OpenAlex from 2026-06-01 | supervisor test cherry-picking model selection internal model bank capital machine learning | 31 | 0 (all off-topic) |
| 9 | **today** | OpenAlex | RashomonGB / ML-and-IRB / Jeffreys-test / Rashomon prediction-interval title lookups | — | used to verify references only |

Sources used today: WebSearch, OpenAlex (search and citation graph), Crossref (via verify), PMLR, and the MDPI publisher page. arXiv failed with 429. Seven new queries (1–8 except 7) ran, four of them restricted to the last 6 months (3, 4, 5, 8).

## Forward / backward traversal on the 2 closest papers
**Mathale & Moloi, Risks 2026 (10.3390/risks14120300).**
- Read via the MDPI page.
  - It computes a "specification spread" (the range of predicted portfolio distress counts across 14 regressions plus boosting) and a "transfer discrepancy" on 250k Freddie Mac loans, 2016–2020 vintages.
  - It explicitly does **not** implement regulatory PD, ECL or capital.
  - It has no Rashomon criterion and gives no interval guarantee ("the envelope is not a confidence or prediction interval").
- Backward (27 refs): GBM, bootstrap, calibration (Guo et al.; Van Calster et al.), landmarking, Sadhwani–Giesecke–Sirignano (Deep Learning for Mortgage Risk), "Specification and Calibration Errors in Measures of Portfolio Credit Risk: The Case of the ASRF Model" (RePEc listing; authors not checked), and Haase et al. JRMV 2026. It cites no multiplicity or Rashomon paper, so it was written outside the ML multiplicity literature.
- Forward: 0 (published 9 Dec 2026).
- **Impact:** it narrows the "first empirical spread on Freddie Mac" claim. It leaves the capital estimand, the validation constraint and all guarantees open. We cite it and adopt its transfer-discrepancy comparison.

**Chou, Huynh, Koenecke & Chin, Adversarial Multiplicity (2611.07378).**
- Backward (66 refs, filtered): Marx et al. ICML'20; Black et al. FAccT'22; Coston et al. ICML'21; Watson-Daniels et al. AAAI'23; dropout Rashomon (ICLR'24); Rashomon Capacity; D-hacking; fairness hacking; X-hacking; "One Model Many Scores"; reconciling multiplicity (ICLR'25 and FAccT'25); robust ML auditing. None of them concerns finance, capital or bank validation.
- Forward: 0.

**Extra traversal: Hays et al. ICLR 2026 (2512.23943), the closest statistical method.**
- Forward has 2 citers: 2611.05774 (recourse under multiplicity) and an ICAIF 2026 paper on human oversight of financial AI agents (10.1145/3858063.3858778). Neither concerns capital.
- Coston et al. (2101.00352), forward, newest 25 of 106 read: "Hidden Tails" (2611.12713) certifies CVaR claims under selective labels (loan repayments). That is a tail-risk certificate for *one* predictor's loss, not a range over a model set or regulatory capital.

## Closest 3–5 papers
| Paper | Model set | Quantity | Constraint = real validation tests | Guarantee | Buffer / test |
|---|---|---|---|---|---|
| Mathale & Moloi 2026 (Risks) | 15 hand-specified | portfolio distress counts | calibration diagnostics only | none (explicitly) | none |
| Chou et al. 2026 (2611.07378) | soft search | individual + aggregate estimates | generic audits | none | disclosure analysis |
| Hays et al. 2026 (ICLR) | seed retraining | disparate impact | none | **high-probability search bound** | stopping rule |
| Hibbeln et al. 2026 (JFS) | procedural multiplicity | individual LGD | none | none | ensembles |
| Baviera 2020 (2010.08028) | one model, parameter noise | ASRF capital | none | asymptotic | add-on |
| **This work** | ε-Rashomon ∩ {V = 1} | IRB RWA | Jeffreys / AUC / PSI / monotonicity | G1 bracket, G2 search, G3 conformal over time | buffer + exact rank test |

## Verdict: NOVEL (novelty: medium)
- No paper found computes validation-constrained Rashomon ranges of regulatory capital or gives any coverage guarantee for them.
- The direction is a *combination* of existing pieces, which is why novelty is medium:
  - Hays et al. supply the search-bound idea.
  - Coston et al. supply the aggregate range.
  - Standard conformal and rank tests supply the guarantees.
  - Mathale & Moloi (Dec 2026) already show model-set spread on Freddie Mac.
- The guarantees are deliberately elementary. The contribution is the precise estimand and the end-to-end certified pipeline, and that has to be argued clearly against "just Hoeffding plus conformal".
- **Open risk.** arXiv could not be searched by date today (HTTP 429). Re-run query 7 before submission.
