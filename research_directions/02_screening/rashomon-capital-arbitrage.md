# rashomon-capital-arbitrage — Re-screening (sharpened from rashomon-risk-capital)

**Sharpened idea:** "Capital arbitrage inside the Rashomon set." Over the ε-Rashomon set of PD models (and VaR/ES models), keep only the models that pass the supervisor's own validation tests: Gini/AUC, Jeffreys or binomial calibration per grade, out-of-time stability, and the backtesting traffic light. For that set, compute the minimum and maximum attainable Basel IRB RWA (and ES-based capital) on public Freddie Mac and Fannie Mae loan data. Then propose a multiplicity-aware capital buffer, or a supervisory test, with a coverage guarantee.

## Search log
These queries are all new. The first screen's queries (multiplicity × credit, IRB manipulation, multiplicity × VaR/ES/capital) were not repeated.

| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(all:rashomon OR all:"model multiplicity" OR all:"predictive multiplicity" OR all:underspecification) AND (all:"probability of default" OR all:"credit risk" OR all:"internal ratings" OR all:IRB OR all:mortgage)` | 4 | 1: 2603.11750. It studies post-hoc calibration × multiplicity on 9 credit portfolios at the individual level; no capital. |
| 2 | OpenAlex (from 2023) | `model risk internal ratings based capital variability equally accurate machine learning PD models validation tests` | 193 | 3: Contraste (Zenodo 2026; size and power of bank-model validation tests); "Credit Risk After Basel" (Zenodo 2026, a governance essay); Hibbeln et al. JFS 2026 (already known). |
| 3 | OpenAlex (from 2015) | `RWA variability risk weight dispersion internal models hypothetical portfolio exercise banks` | 28 | 2: IMF WP 2017 on heterogeneity of EU risk weights; "On a Quest for Robustness: model risk, randomness and discretion in credit risk stress tests" (SSRN 2018). These are cross-bank and supervisory, with no ML model set. |
| 4 | arXiv API (sort=**submittedDate**) | `(all:rashomon OR all:"model multiplicity" OR all:"predictive multiplicity" OR all:"cherry-picking" OR all:"model shopping") AND (all:audit OR all:regulator OR all:validation OR all:calibration OR all:supervisor)` | 209 | 2: 2611.07378 (Adversarial Multiplicity, already known); 2611.32543 (recourse under multiplicity, marginal). No finance or capital paper among the newest 25. |
| 5 | WebSearch-SSRN | `site:papers.ssrn.com machine learning PD model choice risk-weighted assets range "model risk" IRB capital equally accurate models` | 10 | 3: Hurlin & Pérignon, "Machine Learning and IRB Capital Requirements" (HEC WP 2023); Baviera 2010.08028 (parameter-uncertainty add-on in IRB capital); Alonso Robisco & Carbó (Financial Innovation 2022). |
| 6 | WebSearch (Google) | `"Rashomon set" OR "model multiplicity" "regulatory capital" OR "risk-weighted assets" OR "capital requirements" credit risk models worst-case range` | 10 | 2: ECB WP 3268 (Beyer & Kund 2026, drivers of supervisory IRB RWA add-ons; no Rashomon); CASHomon sets 2603.15321 (a tool for Rashomon sets across model classes). |
| 7 | OpenAlex (from 2019) | `margin of conservatism probability of default estimation uncertainty machine learning IRB` | 41 | 2: Hurlin & Pull, Jeffreys-test PD calibration (EJOR 2026/27); "Machine Learning in Credit Risk: Measuring the Dilemma Between Prediction and Supervisory Cost" (SSRN 2020). Neither covers model-set capital ranges. |
| 8 | OpenAlex (from **2025-06-01**) | `model multiplicity bank capital requirements machine learning credit` | 596 | 0 new: only Hibbeln 2026 and 2611.07378 again. |
| 9 | arXiv API (sort=**submittedDate**) | `(all:"risk-weighted assets" OR all:"capital requirement" OR all:"regulatory capital" OR all:IRB) AND (all:"machine learning" OR all:"gradient boosting" OR all:"neural network") AND (all:"probability of default" OR all:"credit scoring" OR all:mortgage)` | 1 | 0 (2509.11389 is interpretability only). |
| 10 | arXiv API | `(all:rashomon OR all:"set of good models" OR all:"model multiplicity") AND (all:aggregate OR all:"population-level" OR all:"downstream decision" OR all:"worst-case" OR all:"range of")` | 87 | 2 methods precedents: 2101.00352 (Coston et al., range of a fairness metric over the set of good models, with a lending application); 2405.19667 (reconciling multiplicity for downstream decisions). |
| 11 | WebSearch (Google) | `"Contraste" Santibáñez-Leal validating bank risk models size validation tests power planted defects` | 10 | 2: EBA staff paper "Systematic backtesting of PD models with regulatory data" (2026) [unverified, PDF not opened]; 2410.13877 (model validation practice in banking). |

Semantic Scholar was not tried; it returned 429 errors in the first screen.

## Citation traversal
- **Adversarial Multiplicity (2611.07378), backward, 66 references.**
  - Precedents for "hacking" a metric within the model set: D-hacking, X-hacking, fairness hacking, "Hyperparameter Optimization Is Deceiving Us", and Coston et al. (ICML'21), which computes the range of a population-level metric over the set of good models.
  - It cites no bank-capital, IRB or validation-test paper.
  - Forward citations were 0 in the first screen; the paper appeared in November 2026.
- **Fraisse & Laporte (JBF 2022), forward, 62 citers.** This is the closest empirical "ML PD model → capital" paper: it shows ML PD models lower RWA, which makes it the "return on AI" baseline.
  - The only methodologically relevant citer is Hurlin & Pull, "A Bayesian approach to PD model calibration … Jeffreys test" (EJOR). That is useful as the calibration test to constrain on.
  - The rest are bank-AI-adoption, profitability and survey papers.
  - None asks how much capital *varies* across equally valid ML models.

## Closest prior work
1. [Adversarial Multiplicity: Cherry-Picked Models and the Limits of Disclosure](https://arxiv.org/abs/2611.07378) (arXiv preprint, 2026), by Chou, Huynh, Koenecke & Chin.
   - What it does: shows that soft model search can move individual and aggregate estimates while passing audits and disclosure checks.
   - How the sharpened idea differs: here the "audit" is the actual Basel validation battery (Jeffreys, Gini, traffic light), the aggregate is IRB RWA through the nonlinear ASRF formula, and the output is a buffer with a coverage guarantee. Chou et al. have no finance setting.
2. [Return on investment on artificial intelligence: The case of bank capital requirement](https://doi.org/10.1016/j.jbankfin.2022.106401) (Journal of Banking & Finance, 2022), by Fraisse & Laporte.
   - What it does: shows on French bank data that moving PD models to ML changes (lowers) IRB capital.
   - How the sharpened idea differs: it compares model *classes*. It does not bound capital over the set of equally accurate, validation-passing models, and its data are proprietary.
3. [The measure of model risk in credit capital requirements](https://arxiv.org/abs/2010.08028) (arXiv preprint, 2020), by Baviera.
   - What it does: adds PD/LGD *parameter-estimation* uncertainty (following Löffler 2003 and Tarashev 2010) to ASRF capital on homogeneous Moody's portfolios and finds a 38–66% add-on.
   - How the sharpened idea differs: Baviera's add-on is statistical noise in one model's parameters. The sharpened idea is about *model choice* across ML models, constrained by validation tests, on loan-level data.
4. [Predictive multiplicity, procedural multiplicity, and heterogeneous machine learning ensembles in recovery rate forecasting](https://doi.org/10.1016/j.jfs.2026.101510) (Journal of Financial Stability, 2026), by Hibbeln, Kopp & Urban.
   - What it does: individual-level multiplicity in ML LGD models, with ensembles as the fix.
   - How the sharpened idea differs: there is no portfolio capital, no validation constraint and no buffer.
5. [Strategic Selection of Risk Models and Bank Capital Regulation](https://doi.org/10.1287/mnsc.2017.2898) (Management Science, 2019), by Colliard.
   - What it does: a theory of banks choosing risk models to lower capital.
   - How the sharpened idea differs: it is theory only. The sharpened idea is the first empirical, computable bound on that strategic choice set.
   - Also relevant: [Trustworthy Calibration or Vulnerability? … Rashomon Sets](https://arxiv.org/abs/2603.11750) (arXiv preprint, 2026, Cavus) shows that post-hoc calibration can raise individual-level multiplicity on 9 credit portfolios. That supports the claim that passing a calibration test does not pin down the model.

## Delta statement
No paper computes the min/max *portfolio* IRB RWA (or ES capital) over the set of ML PD/VaR models that are both ε-optimal and pass the supervisor's validation battery, and none turns that range into a buffer or test with a coverage guarantee. The work that exists covers individual-level multiplicity (Hibbeln; Cavus), generic audit evasion (Chou et al.), the effect of switching model class on capital (Fraisse & Laporte), parameter-noise add-ons (Baviera) or theory (Colliard).

## Verdict: NOVEL (novelty: medium)
- Eleven new queries across arXiv, OpenAlex and Google/SSRN, plus two traversals, found no paper on validation-constrained Rashomon capital ranges, in either the ML or the banking literature.
- The "novelty: medium" rating holds for three reasons:
  - Each ingredient exists: the Rashomon range of an aggregate metric (Coston et al. 2021), audit-passing cherry-picking (Chou et al. 2026), and capital add-ons for estimation risk (Baviera, and the EBA Margin of Conservatism concept).
  - A reviewer may say the range collapses after grade-level calibration and PD floors. The paper must show that it does not, and should report the case where it does.
  - The "coverage guarantee" must be a real result, for example a conformal or bootstrap bound on capital over held-out vintages, not a heuristic. Otherwise the contribution drops back to INCREMENTAL.

## Feasibility
- **Data (public, no [WRDS]):**
  - [Freddie Mac Single-Family Loan-Level Dataset](https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset) (free registration; quarterly vintages, so out-of-time tests are possible).
  - [Fannie Mae Single-Family Loan Performance Data](https://capitalmarkets.fanniemae.com/credit-risk-transfer/single-family-credit-risk-transfer/fannie-mae-single-family-loan-performance-data) (free registration).
  - For ES capital: public daily index and ETF returns.
  - The first screen found the sandbox proxy blocks these hosts, so they were not re-opened this session.
- **Compute:**
  - Rashomon exploration through hundreds of GBDT/logistic/MLP refits, dropout-based Rashomon exploration, or CASHomon-style search.
  - Optionally, a min/max-RWA search via a penalised or Lagrangian objective under test constraints.
  - CPU or one consumer GPU is enough.
- **Effort:** about 4–5 person-months.
- **Skills gap:**
  - The Basel IRB ASRF formula, PD grading/master scale, and Jeffreys/binomial and traffic-light tests (CFA L1 and the bank-risk internship help).
  - Constrained search over the Rashomon set.
  - A conformal or bootstrap coverage argument for the buffer, which is the main gap.
- **Feasibility score: 4/5.**

## Venue fit
- **ACM ICAIF** is the primary target (regulatory capital, model risk).
- **KDD ADS** or **ECML-PKDD ADS** as a supervisory auditing tool, if the coverage-guaranteed buffer is solid.
- FAccT-adjacent venues if framed as "audit-passing multiplicity in regulated models".
- NeurIPS/ICML only with a genuinely new bound, which is unlikely for a first solo paper.
