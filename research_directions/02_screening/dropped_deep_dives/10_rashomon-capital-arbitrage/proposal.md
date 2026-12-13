# Capital Arbitrage Inside the Rashomon Set: Certified Capital Ranges and a Coverage-Guaranteed Multiplicity Buffer for ML Credit Models

**One-line pitch:** Equally accurate PD models can all pass the supervisor's validation battery and still imply different IRB capital. We bound that range with explicit finite-sample guarantees, turn it into a capital buffer with conformal coverage across reference dates, and give supervisors an exactly valid rank test for cherry-picked models. Everything runs on public Freddie Mac and Fannie Mae mortgage data.

**Area(s):** Risk management (credit risk, regulatory capital, model risk) + statistics (conformal inference, Rashomon sets)
**Contribution type:** (g) new problem formulation + (e) statistical methodology (with an empirical audit as the main evidence)

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027 (primary).** 2027 TBA, expect ~early August 2027. ICAIF 2026 papers were due 2 Aug 2026, extended to 9 Aug, according to a mailing-list post that other Phase 4 subagents found; the official site was not opened.
- **KDD 2028 ADS track, cycle 1.** TBA, expect ~late July 2027. The KDD 2027 cycle-2 deadline (abstract 18 Jan 2027, paper 25 Jan 2027, checked on kdd2027.kdd.org by subagent 01) is too early.
- **ECML-PKDD 2028 ADS.** The 2027 conference runs 20–24 Sep 2027 in Eindhoven. Its deadline is not posted, and the 2026 ADS deadline was 12 Mar 2026, so the 2027 deadline (~Mar 2027) is too early. Expect the 2028 deadline ~Mar 2028.
- **ACM FAccT 2028 (stretch).** The FAccT 2027 deadlines have passed (abstract 27 Oct 2026, paper 3 Nov 2026, per facctconference.org/2027/cfp.html via search). Expect the 2028 deadlines ~late Oct 2027.

## Problem & motivation
**Finance.** Under the Basel IRB approach, a bank's own PD model sets its credit risk-weighted assets (RWA). Supervisors check these models with a fixed battery: discrimination (Gini/AUC), grade-level calibration (binomial or Jeffreys tests, as in the EBA PD/LGD Guidelines), out-of-time stability and the margin of conservatism (MoC). Banks are now moving PD models to gradient boosting and neural networks (Fraisse & Laporte, JBF 2022; Alonso-Robisco & Carbó, IRFA 2022; Hurlin & Pérignon 2023). Flexible models have large *Rashomon sets*: many models with essentially the same loss. Suppose two of them both pass every validation test but imply RWA 15% apart. Then choosing the model is choosing capital, and current supervision cannot see that choice. Colliard (Mgmt Sci 2019) modelled this strategic risk-model choice in theory. Nobody has measured it for ML models on loan-level data, and no supervisory tool exists to price or detect it.

**ML.** Predictive multiplicity is a well-developed FAccT topic, but nearly all of it is *individual-level*: ambiguity, discrepancy, Rashomon capacity. Two recent works move to aggregates. Coston et al. (ICML 2021) bound a fairness metric over the set of good models, and Chou et al. (2026) show that cherry-picking can move aggregate estimates while passing audits. A regulatory capital function is a useful stress case for this literature for four reasons. It is a *nonlinear, monotone, portfolio-level* functional with a legal definition. It is computed *after* a grading-and-calibration pipeline that may absorb multiplicity. The "audit" is a real, published test battery. And a regulator needs a *number with a guarantee*, not a descriptive spread.

## Gap in the literature
- **Individual-level multiplicity in credit.**
  - Hibbeln, Kopp & Urban (JFS 2026) cover LGD models.
  - Çavuş (2026, 2603.11750) studies calibration × multiplicity on 9 credit datasets.
  - Watson-Daniels, Parkes & Ustun (AAAI 2023) bound individual PD ranges.
  - None of these aggregates to capital, imposes validation tests or gives a buffer.
- **Model-set disagreement on portfolio quantities.** Mathale & Moloi (Risks, Dec 2026; new threat, found today) compute the range of *predicted distress counts* across 15 hand-specified models on Freddie Mac and compare it with out-of-time error.
  - Their set is hand-specified, with no Rashomon criterion.
  - They explicitly say they do not implement regulatory PD or capital.
  - They state that their envelope "is not a confidence or prediction interval".
- **Guarantees about model search.**
  - Hays, Laufer, Barocas & Raghavan (ICLR 2026) give a high-probability bound on how much further retraining could improve disparate impact. This is the closest *statistical* precedent, but for fairness, not capital, and with no validation constraint or temporal coverage.
  - Rashomon Prediction Intervals (Nguyen et al., UAI 2026) bound *individual* predictions over the Rashomon set, for ridge regression.
- **Capital model risk.**
  - Baviera (2020) adds a parameter-estimation-error add-on to ASRF capital.
  - Rallis (2025) studies MoC confidence levels [unverified: title and author from a search snippet only].
  - Both treat noise within *one* model, not choice among ML models.
- **Audit-passing cherry-picking.** Chou et al. (2611.07378) and X-hacking (Sharma et al., ICML 2025) are generic and use no finance tests.

**Missing:** (i) a precise estimand for "capital attainable by validation-passing, near-optimal models", (ii) finite-sample guarantees for estimating it, (iii) a buffer with a stated coverage guarantee over time and (iv) a valid supervisory test, all applied to a real capital pipeline.

## Proposed approach
**Pipeline.** The data are loan-level origination features x and a 12-month default label y (≥90 days past due, the Basel definition). A model f is the output of a training procedure A(θ, D_dev), where the search randomness θ ~ Π covers seed, hyperparameters, feature subset and model class (logistic scorecard, EBM, LightGBM, MLP). The bank-side steps are as follows.
1. **Score and grade.** Map scores to a K-grade master scale.
2. **Calibrate.** The grade PD is the long-run average default rate on the development window, floored at 0.05% (the retail floor in Basel CRE32).
3. **Compute capital.** On the reference-date portfolio P_t = {(x_i, EAD_i, LGD_i)}, use the residential-mortgage risk weight (Basel CRE31, correlation R = 0.15, no maturity adjustment):

   K(f; P_t) = Σ_i EAD_i · LGD_i · [Φ((Φ⁻¹(PD_i) + √R·Φ⁻¹(0.999)) / √(1−R)) − PD_i],  with RWA = 12.5·K.

   LGD is fixed in the core study (portfolio-average realised loss severity from Freddie Mac loss fields, with the 5% floor). An LGD Rashomon set is an extension.

**Validation battery V(f) ∈ {0,1}**, all evaluated on an out-of-time validation vintage:
- AUC ≥ a₀, or within δ_AUC of the reference model.
- A per-grade Jeffreys test at 99%, plus binomial calibration-in-the-large.
- PSI < 0.25 between development and validation.
- Grade monotonicity.

These follow the EBA Guidelines and common practice. Santibáñez-Leal (2026) measures the size and power of these tests, and that informs which tests we use.

**Estimand.** For tolerance ε on the out-of-time log loss L, the *validated Rashomon set* is
R*_t = {f ∈ 𝓜 : L(f) ≤ L(f_ref) + ε, V(f) = 1},
where 𝓜 is the candidate pool and L is population loss. The *capital range* is [K_min,t, K_max,t] = [min, max] of K(f; P_t) over R*_t, and the *relative multiplicity gap* is ρ_t = K_max,t / K_min,t − 1.

**Guarantee G1 (Rashomon membership is estimated; uniform bracket).**
- Assumptions:
  - The pool 𝓜 is fixed before the holdout of size n is touched.
  - Predictions are clipped to [p_min, 1 − p_min], so the per-loan loss lies in [0, B] with B = log(1/p_min).
- Hoeffding plus a union bound give r_n = B·√(log(2|𝓜|/δ₁)/(2n)). With probability ≥ 1−δ₁, every truly ε-good f satisfies L̂(f) ≤ L̂(f_ref) + ε + 2r_n.
- So the empirical inflated set R̂⁺ ⊇ R*, which gives K̂_min ≤ K_min and K̂_max ≥ K_max.
- **Caveat on independence.** Defaults within a vintage are correlated through the systematic factor, which is the premise of ASRF itself. Hoeffding therefore holds *conditionally* on the vintage's factor realisation, where the one-factor model gives conditional independence. L is then that vintage's conditional loss. We state G1 this way, and G3 takes over the job of handling variation across factor draws.
- Paired-difference Bernstein bounds tighten r_n. With n ≈ 10⁵ loans per vintage, r_n is small.
- The validation battery V is applied literally, as the supervisor would. "Passing" is a property of the audit, not a population quantity, so it needs no inflation.

**Guarantee G2 (the pool is a sample; how much more could search find?).** 𝓜 is m i.i.d. draws from Π. Two results are available.
- **Order statistics (Wilks).** Let the admitted capitals be sorted as K_(1) ≤ … ≤ K_(m′). Then P_Π(K(f) < K_(j) | admitted) ≤ q holds with confidence 1 − Binom(j−1; m′, q). This is exact and distribution-free in Π. It answers "how low can a bank go with a search like this".
- **Search certificate.** Following the adaptive-stopping approach of Hays et al. (ICLR 2026), we upper-bound the extra capital reduction that B further draws could achieve. This tells a supervisor whether the observed minimum is near the attainable one.
- **Linear-scorecard class.** For L2-regularised logistic scorecards, the loss is λ-strongly convex. So the ε-Rashomon set lies in the ball ‖β − β̂‖ ≤ √(2ε/λ), and K is Lipschitz in β on that ball, with the constant computed through the grading map smoothed by soft-binning. This gives a *certified outer bound* on the range, which can be compared with the inner bound from optimisation. Proving that the bound is tight is out of scope.

**Guarantee G3 (multiplicity buffer with temporal coverage).**
- For each quarterly reference date t = 1..T (Freddie Mac 1999–2024 gives T ≈ 80–100), recompute ρ̂_t⁺ from the G1 brackets.
- Set the buffer as the conformal quantile b̂ = ρ̂⁺_(⌈(1−α)(T+1)⌉).
- **Proposition.** Suppose the ρ_t are exchangeable over t. Then for any bank model f in R*_{T+1},
  P( K(f)·(1 + b̂) ≥ K_max,T+1 ) ≥ 1 − α − δ₁.
  This holds because K(f) ≥ K_min and ρ_{T+1} ≤ ρ̂⁺_{T+1} on the G1 event. In words: once the buffer is applied, no validation-passing near-optimal model leaves the bank below the most conservative equally valid model.
- **Exchangeability is false in 2007–2010, so this is the honest part.** We report:
  - (a) Barber et al. (2023) weighted conformal, whose coverage loss is at most the weighted total-variation drift, with recency weights.
  - (b) Adaptive conformal inference (Gibbs & Candès 2021). Its long-run miscoverage satisfies |(1/T)Σ err_t − α| ≤ (max(α₁, 1−α₁) + γ)/(γT) for any sequence, with no assumption.
  - (c) The split guarantee restricted to within-regime windows.
- Overlapping vintages make ρ_t serially dependent. We also report the guarantee on non-overlapping annual blocks.

**Guarantee G4 (exactly valid cherry-picking test).** The supervisor draws m models from the bank's declared search Π. For a submitted model f_b, the p-value is p = (1 + #{j : K(f_j) ≤ K(f_b)})/(m + 1).
- **Size.** Under H₀ ("f_b is an exchangeable draw from Π, not selected on capital"), P(p ≤ α) ≤ α exactly.
- **Power.** If the bank keeps the lowest-capital model among B admitted draws, then asymptotically in m, P(p ≤ α) → 1 − (1 − α)^B. For B = 20 and α = 0.05, that is 64%.
- Both properties hold in closed form and can be checked by simulation.

**Extension (stretch, only if time allows).** The same estimand for market-risk ES capital, using daily index returns and the Basel traffic-light backtest as V.

## Why this should work
- Multiplicity is large for GBDT and MLP on tabular credit data (RashomonGB, NeurIPS 2024; Çavuş 2026). Mathale & Moloi (2026) already find material spread in portfolio distress counts across Freddie Mac specifications. The open question is how much survives grading, LRA calibration and floors.
- Calibration to grade averages removes *level* differences but not *rank* differences. Capital is convex in PD over the relevant range, so moving loans across grades changes K even when the average PD is fixed. That is a reason to expect a non-trivial residual ρ.
- G1, G2 and G4 rest on standard, assumption-light tools: Hoeffding/Bernstein bounds, order statistics and rank tests. Their validity is not in doubt, and the contribution is formulating them for this problem. G3 depends on a stated assumption, and we test it empirically.
- Either result is publishable. If ρ is large, there is a model-risk channel that supervisors do not price. If ρ ≈ 0 after grading, that is a certified negative result with practical value: it would mean the IRB pipeline neutralises ML multiplicity.

## Novelty delta
| | Rashomon/model-set criterion | Portfolio-level regulatory capital | Real validation battery as constraint | Finite-sample guarantee on range | Temporal coverage buffer | Cherry-pick test |
|---|---|---|---|---|---|---|
| Hibbeln, Kopp & Urban (JFS 2026) | procedural multiplicity (LGD) | no | no | no | no | no |
| Mathale & Moloi (Risks 2026) | hand-specified 15 models | distress counts, no capital | partial (calibration diagnostics) | no ("not a confidence interval") | no | no |
| Chou et al. (2611.07378) | yes | generic aggregates | generic audits | no | no | no |
| Hays et al. (ICLR 2026) | seed retraining | disparate impact | no | **yes** (search stopping) | no | no |
| Baviera (2010.08028) | no (parameter noise) | **yes** (ASRF) | no | asymptotic | no | no |
| **This work** | **ε-Rashomon + V** | **IRB RWA** | **yes (Jeffreys, AUC, PSI, monotone)** | **yes (G1, G2)** | **yes (G3)** | **yes (G4)** |

## Data
| Dataset | Use | Licence / cost | Link check 2026-12-12 |
|---|---|---|---|
| Freddie Mac Single-Family Loan-Level Dataset (origination + monthly performance, 1999–2025, incl. loss fields) | core PD/LGD panel; quarterly vintages for G3 | free, registration; no redistribution | landing page [freddiemac.com/research/datasets/sf-loanlevel-dataset](https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset): **OK**; download portal freddiemac.embs.com: **FAIL (timeout from this machine)**. The data are live: Mathale & Moloi used Release 47 (Jul 2026). Retry from a browser after registering. |
| Fannie Mae Single-Family Loan Performance Data | replication on a second issuer | free, registration | capitalmarkets.fanniemae.com page: **FAIL (HTTP 403 to curl)**; [datadynamics.fanniemae.com](https://datadynamics.fanniemae.com/data-dynamics/) (download portal): **OK** |
| Home Credit Default Risk (Kaggle) | non-mortgage robustness (retail risk weight) | Kaggle competition rules, login | [kaggle.com/c/home-credit-default-risk](https://www.kaggle.com/c/home-credit-default-risk): **OK** |
| LendingClub accepted loans 2007–2018 (Kaggle mirror) | consumer-loan robustness with time vintages | CC0 on mirror [licence of original unverified] | [kaggle.com/datasets/wordsforthewise/lending-club](https://www.kaggle.com/datasets/wordsforthewise/lending-club): **OK** |
| UCI Taiwan credit card default | small sanity/unit-test dataset | CC BY 4.0 | [archive.ics.uci.edu/dataset/350](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients): **OK** |
| Basel Framework CRE31/CRE32 (risk-weight formula, floors) | capital function | public | [bis.org CRE31](https://www.bis.org/basel_framework/chapter/CRE/31.htm): **OK** (redirects to the CRE standard page) |
| EBA Guidelines on PD/LGD estimation (EBA/GL/2017/16) | validation battery, MoC definitions | public | [eba.europa.eu guidelines page](https://www.eba.europa.eu/regulation-and-policy/model-validation/guidelines-on-pd-lgd-estimation-and-treatment-of-defaulted-assets): **OK** (redirects) |
| Ken French data library (stretch ES leg) | daily factor returns | free | [mba.tuck.dartmouth.edu](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html): **OK** |

No [WRDS]. The only blocker is the Freddie Mac portal timeout. If it cannot be reached, Fannie Mae through Data Dynamics alone is enough for the full study.

## Experiments & evaluation
- **Search distribution Π.** Logistic scorecards (WoE bins), EBM (interpretml), LightGBM and a 2-layer MLP. We vary seeds, hyperparameters (random search), feature-subset dropout and monotonicity constraints, plus dropout-based Rashomon exploration (Hsu et al., ICLR 2024) for the MLP. Each reference date gets m = 500–2,000 models.
- **Out-of-time protocol.**
  - Develop on vintages ≤ t−2y.
  - Validate (V and L̂) on the vintage t−1y, whose 12-month outcomes are fully observed by t.
  - Use the reference portfolio at t for capital.
  - No information after t enters any step. Vintages are kept intact, with no random loan-level splits.
- **Ablations on the bank pipeline** (reported as ρ at each step):
  - raw PD;
  - + grading;
  - + LRA calibration;
  - + PD floor;
  - + MoC add-on.
  This step-by-step attribution shows where multiplicity is absorbed and answers the reviewer objection raised at screening.
- **Sensitivity.** Sweep ε over {0.1%, 0.5%, 1%, 2%} of the reference log loss, and AUC tolerance over {0.005, 0.01}.
- **Checking the guarantees.**
  - G1/G2 by semi-synthetic simulation: plant a known PD function, compute the true range by brute force, and report empirical coverage of the bracket.
  - G3 by rolling-origin evaluation: empirical coverage of b̂ over 2005–2024, broken down for the crisis and COVID periods, and compared across split, weighted and ACI versions.
  - G4 by simulating bank strategies (honest, best-of-B, constrained optimisation), giving size and power curves.
- **Baselines for the buffer.**
  - (i) No buffer.
  - (ii) A Baviera-style parameter-uncertainty add-on.
  - (iii) A bootstrap MoC on the chosen model (EBA category C).
  - (iv) The naive empirical range without guarantees.
  Metrics are coverage and buffer size (capital cost).
- **Statistics.** Paired bootstrap over loans for ρ, with CIs, and Holm correction across the dataset × ε grid.
- **Comparison with out-of-time error**, following Mathale & Moloi: the ratio of the multiplicity gap to the realised capital forecast error. This keeps the claim honest about the share of model risk that multiplicity represents.

## Expected results & what would count as failure
- **Expected.**
  - Raw-PD ρ of 10–30% for GBDT/MLP and 3–10% for scorecards [conjecture].
  - Grading plus LRA calibration halve it, but ρ stays ≥ 5% after floors on at least one issuer.
  - The G3 buffer is at about the 90% level, with near-nominal coverage outside 2008–2010 and under-coverage that ACI corrects.
  - G4 power matches the 1 − (1−α)^B formula.
- **Failure.**
  - ρ < 2% after the full pipeline on all datasets. We would still write it up as a certified negative result (ICAIF short or workshop), but the main claim would fail.
  - G1 brackets too wide to be informative (r_n large relative to ε). Mitigation: Bernstein bounds and a smaller pool.
  - Out-of-time error dwarfing multiplicity so that the buffer is irrelevant. That is reported as a finding.

## Risks & mitigations
| Risk | Mitigation |
|---|---|
| Grading/LRA absorbs multiplicity (the main reviewer objection) | Step-by-step ablation is a headline result. Also report the case without LRA calibration, which is what some banks do for ML models. |
| G4 assumes the supervisor knows Π | Declared-search disclosure is a policy proposal. Also show a robust version in which the supervisor uses a broader Π′, so the test is conservative when Π ⊂ Π′ (argued, not proven [open]). |
| Exchangeability across vintages | G3 reported three ways (split, weighted, ACI), with an explicit statement of which assumption each needs. |
| US agency mortgages are not an IRB portfolio, so the realism of the regulator is questioned | Frame the work as "the Basel formula applied to a public portfolio", which is standard in the literature (Baviera; Mathale & Moloi use the same data). Add the Home Credit retail leg. |
| Scoop (active area: Chou et al. Nov 2026; Mathale & Moloi Dec 2026) | Put a short arXiv version with G1 and G4 plus the Freddie Mac result online by ~M4. |
| Freddie Mac download portal unreachable | Use Fannie Mae Data Dynamics, which was checked OK. |

## Compute & timeline
CPU-bound. About 2,000 LightGBM fits per reference date × 20 dates ≈ 40k fits at ~30 s each on a sample of 1–2M loans, which is roughly 2 CPU-days; the MLP runs on one consumer GPU. Storage is ~50 GB for the raw Freddie Mac files.

| Month | Milestone |
|---|---|
| M1 (Jan 2027) | Data access (Freddie/Fannie), loan-level panel, default definition, capital function with unit tests against Basel examples, Taiwan toy pipeline |
| M2 | Search Π implemented; first ρ on a single reference date, with grading/LRA ablation (**first result**) |
| M3 | G1 + G4 code; semi-synthetic coverage simulation; size/power curves |
| M4 | Rolling 20+ reference dates; G3 split/weighted/ACI; short arXiv preprint |
| M5 | Fannie Mae replication, Home Credit leg, sensitivity grid; logistic certified outer bound (G2 linear) |
| M6 | Buffer-vs-MoC baselines; comparison with out-of-time error; write-up |
| M7 (Jul 2027) | Submit to ICAIF 2027 (~Aug) or KDD 2028 ADS cycle 1 (~late Jul) |
| M8–9 | Stretch ES leg; journal or FAccT 2028 version |

## Skills to learn + reading list
Skills to learn: the IRB ASRF formula and grade calibration, conformal and rank-test theory, and Rashomon-set exploration. The concentration inequalities are already within reach.
1. Gordy (2003), "A risk-factor model foundation for ratings-based bank capital rules" (JFI): where the capital formula comes from.
2. Basel Framework CRE31–CRE32 and the EBA Guidelines on PD/LGD estimation (Chapter on MoC and validation).
3. Hurlin & Pull, "A Bayesian approach to PD model calibration … Jeffreys test" (EJOR 2026/27).
4. Marx, Calmon & Ustun, "Predictive Multiplicity in Classification" (ICML 2020), then Watson-Daniels et al. (AAAI 2023).
5. Coston, Rambachan & Chouldechova (ICML 2021): aggregate metrics over the set of good models.
6. Angelopoulos & Bates, "Conformal Prediction: A Gentle Introduction" (sections 1–3), then Barber et al. (2023) and Gibbs & Candès (2021).
7. Hays et al., "Statistical Guarantees in the Search for Less Discriminatory Algorithms" (ICLR 2026).
8. Chou et al., "Adversarial Multiplicity" (2026), and Mathale & Moloi (Risks 2026).
9. Hsu et al., RashomonGB (NeurIPS 2024) and dropout Rashomon exploration (ICLR 2024).
10. Fraisse & Laporte (JBF 2022): why ML changes capital.

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 3 | No paper combines a validated Rashomon set, IRB capital and guarantees. Each ingredient exists (Hays et al.; Chou et al.; Coston et al.), and Mathale & Moloi (Dec 2026) narrow the empirical gap, so novelty is medium. |
| Significance | 4 | Gives supervisors a computable model-risk quantity and test at a moment when ML is entering IRB; also a clean aggregate-multiplicity case study for FAccT/ML. |
| Feasibility (×1.5) | 4 | Public data, CPU-scale, elementary but rigorous theory; the student's risk internship fits well. The Freddie Mac portal timeout is a minor risk (Fannie Mae is OK). |
| Venue fit | 4 | ICAIF is a natural home; KDD ADS is plausible; FAccT if framed as audit-passing multiplicity. |
| Risk (higher = lower) | 3 | Grading may collapse the range (still publishable as a negative result); scoop risk in an active area; G4 relies on a declared search. |
| Time to first result | 4 | First ρ on one reference date by M2. |
| **Weighted total** | **3×2 + 4 + 4×1.5 + 4 + 3 + 4 = 27.0 / 37.5** | |
