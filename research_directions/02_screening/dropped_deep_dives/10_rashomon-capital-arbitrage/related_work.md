# Related work — rashomon-capital-arbitrage (verified 2026-12-12 with `lit.py verify`, except where marked)

## A. Closest work (from screening, plus new threats found today)
1. [Adversarial Multiplicity: Cherry-Picked Models and the Limits of Disclosure](https://arxiv.org/abs/2611.07378) (arXiv preprint, 2026). Chou, Huynh, Koenecke & Chin.
   - What it does: shows that soft model search can move individual and aggregate estimates while passing audits and disclosure checks.
   - Relation: the closest conceptual precedent. We replace generic audits with the Basel/EBA validation battery and the aggregate with IRB capital, and we add guarantees (G1–G4).
2. [Specification Disagreement and Forecast-Transfer Discrepancy in Mortgage Credit Risk: Evidence from Behavioural-History Models](https://doi.org/10.3390/risks14120300) (Risks, Dec 2026). Mathale & Moloi. **New threat found today.**
   - What it does: compares the range of portfolio distress counts across 15 specifications on 250k Freddie Mac loans with out-of-time discrepancy.
   - Relation: the closest empirical work. It has no Rashomon criterion, no regulatory PD or capital (stated explicitly) and no interval guarantee. Its "transfer discrepancy" is a comparison we adopt.
3. [Predictive multiplicity, procedural multiplicity, and heterogeneous ML ensembles in recovery rate forecasting](https://doi.org/10.1016/j.jfs.2026.101510) (Journal of Financial Stability, 2026). Hibbeln, Kopp & Urban.
   - What it does: individual-level multiplicity in LGD models, with ensembles as the fix.
   - Relation: credit-risk multiplicity without capital aggregation, buffer or validation constraint.
4. [Statistical Guarantees in the Search for Less Discriminatory Algorithms](https://arxiv.org/abs/2512.23943) (ICLR, 2026; venue per OpenAlex). Hays, Laufer, Barocas & Raghavan.
   - What it does: an adaptive stopping rule with a high-probability bound on further disparate-impact gains from retraining, validated on credit and housing data.
   - Relation: the closest *statistical* precedent, and the source of our G2 search certificate. Its target is fairness, not capital, and it has no validation tests or temporal buffer.
5. [The measure of model risk in credit capital requirements](https://arxiv.org/abs/2010.08028) (arXiv preprint, 2020/21). Baviera.
   - What it does: an add-on for PD/LGD parameter-estimation error in ASRF capital.
   - Relation: a baseline buffer. It covers noise in one model, not choice among models.
6. [Strategic Selection of Risk Models and Bank Capital Regulation](https://doi.org/10.1287/mnsc.2017.2898) (Management Science, 2019). Colliard.
   - What it does: a theory of banks choosing internal models to lower capital.
   - Relation: the economic motivation. We supply the first computable, ML-based version of the choice set.

## B. Predictive multiplicity and Rashomon sets (ML)
7. [Predictive Multiplicity in Classification](https://arxiv.org/abs/1909.06677) (ICML, 2020; venue per OpenAlex). Marx, Calmon & Ustun.
   - What it does: defines ambiguity and discrepancy over the ε-level set.
   - Relation: the foundational definitions.
8. [Predictive Multiplicity in Probabilistic Classification](https://arxiv.org/abs/2206.01131) (AAAI, 2023; venue per OpenAlex). Watson-Daniels, Parkes & Ustun.
   - What it does: a MIP for ranges of individual risk estimates, with credit motivation.
   - Relation: individual PD ranges. We aggregate through a nonlinear capital function.
9. [Characterizing Fairness Over the Set of Good Models Under Selective Labels](https://arxiv.org/abs/2101.00352) (ICML, 2021; venue per OpenAlex). Coston, Rambachan & Chouldechova.
   - What it does: the range of a population-level metric over the set of good models (lending application).
   - Relation: methodological ancestor of the "range of an aggregate" estimand.
10. [Rashomon Capacity: A Metric for Predictive Multiplicity in Classification](https://arxiv.org/abs/2206.01295) (NeurIPS, 2022; venue per OpenAlex). Hsu & Calmon.
    - What it does: an information-theoretic multiplicity metric.
    - Relation: an individual-level metric, used as a diagnostic.
11. [RashomonGB: Analyzing the Rashomon Effect and Mitigating Predictive Multiplicity in Gradient Boosting](https://doi.org/10.52202/079017-3854) (NeurIPS, 2024). Hsu, Brugere, Sharma, Lecue & Chen.
    - What it does: Rashomon exploration for GBDT.
    - Relation: a candidate generator for Π (the GitHub repo URL guessed at hsiangh/RashomonGB returned 404, so the code location is unverified).
12. [Dropout-Based Rashomon Set Exploration for Efficient Predictive Multiplicity Estimation](https://arxiv.org/abs/2402.00728) (ICLR, 2024; venue per OpenAlex). Hsu, Li, Hu & Chen.
    - What it does: cheap Rashomon sampling for neural networks.
    - Relation: the MLP leg of Π.
13. [CASHomon Sets: Efficient Rashomon Sets Across Multiple Model Classes and Their Hyperparameters](https://arxiv.org/abs/2603.15321) (arXiv preprint, 2026). Ewald, Binder, Feurer, Bischl & Casalicchio.
    - What it does: Rashomon sets across model classes and hyperparameters.
    - Relation: an alternative search Π across classes.
14. [When Does Model Multiplicity Affect Prediction Intervals? A Sharp Phase Transition](https://proceedings.mlr.press/v337/nguyen26c.html) (UAI, 2026; PMLR v337). Nguyen et al. Verified from the PMLR page.
    - What it does: Rashomon prediction intervals and a Rashomon–conformal bridge for ridge regression; finds multiplicity "invisible" at standard tolerances.
    - Relation: closest conformal × Rashomon theory, but individual-level and for regression. Its negative finding motivates our step-by-step ablation.
15. [Trustworthy Calibration or Vulnerability? Unveiling the Over-Calibration Paradox and Attack Surface in Rashomon Sets](https://arxiv.org/abs/2603.11750) (arXiv preprint, 2026). Çavuş.
    - What it does: calibration × multiplicity on 9 credit datasets.
    - Relation: evidence that calibration changes multiplicity. Here calibration is part of the regulatory pipeline.
16. [Model Multiplicity: Opportunities, Concerns, and Solutions](https://doi.org/10.1145/3531146.3533149) (FAccT, 2022). Black, Raghavan & Barocas.
    - What it does: a conceptual survey that includes "multiplicity as an opportunity to choose".
    - Relation: framing.
17. [Systemizing Multiplicity: The Curious Case of Arbitrariness in Machine Learning](https://doi.org/10.1609/aies.v8i2.36609) (AIES, 2025). Ganesh, Taik & Farnadi.
    - What it does: an SoK of arbitrariness.
    - Relation: taxonomy and background.
18. [Reconciling Model Multiplicity for Downstream Decision Making](https://arxiv.org/abs/2405.19667) (ICLR, 2025; venue per OpenAlex). Du, Ngo & Wu.
    - What it does: reconciles multiple predictors for downstream decisions.
    - Relation: an alternative remedy (reconcile rather than buffer).
19. [Resolving Predictive Multiplicity for the Rashomon Set](https://arxiv.org/abs/2601.09071) (AAAI, 2026; venue per AAAI OJS search result). Haghighat, Anahideh & Rudin.
    - What it does: resolves conflicting predictions within a Rashomon set.
    - Relation: a remedy-side baseline.
20. [Temporal Predictive Multiplicity: Equally Accurate Time Series Models Yield Different Forecast Trajectories](https://arxiv.org/abs/2610.09994) (arXiv preprint, 2026). Albini, Toni, Mishra & Leofante.
    - What it does: multiplicity in time-series forecasts.
    - Relation: the temporal dimension, with no capital.
21. [Same Error, Different Function: The Optimizer as an Implicit Prior in Financial Time Series](https://arxiv.org/abs/2603.02620) (arXiv preprint, 2026). Cortesi et al.
    - What it does: loss-tied volatility models that imply different turnover.
    - Relation: multiplicity with economic consequences, but not capital.
22. [Underspecification Presents Challenges for Credibility in Modern Machine Learning](https://arxiv.org/abs/2011.03395) (arXiv preprint, 2020). D'Amour et al.
    - What it does: underspecification across seeds.
    - Relation: background.
23. [On the Existence of Simpler Machine Learning Models](https://arxiv.org/abs/1908.01755) (arXiv preprint; 2022 version; venue [unverified]). Semenova, Rudin & Parr.
    - What it does: the Rashomon ratio.
    - Relation: background on Rashomon-set size.
24. [X Hacking: The Threat of Misguided AutoML](https://arxiv.org/abs/2401.08513) (ICML, 2025; venue per OpenAlex). Sharma et al.
    - What it does: AutoML search to obtain desired explanations.
    - Relation: a generic cherry-picking precedent.

## C. Conformal and distribution-free inference
25. [Conformal Prediction: A Gentle Introduction](https://arxiv.org/abs/2107.07511) (arXiv preprint, 2021/2023; journal venue [unverified]). Angelopoulos & Bates.
    - What it does: split-conformal quantile coverage.
    - Relation: the basis of G3.
26. [Conformal prediction beyond exchangeability](https://arxiv.org/abs/2202.13415) (arXiv preprint, 2022/2023; journal venue [unverified]). Barber, Candès, Ramdas & Tibshirani.
    - What it does: a weighted conformal coverage gap bounded by total-variation drift.
    - Relation: the G3 variant for vintage drift.
27. [Adaptive Conformal Inference Under Distribution Shift](https://arxiv.org/abs/2106.00170) (arXiv preprint, 2021; NeurIPS venue [unverified]). Gibbs & Candès.
    - What it does: long-run coverage for arbitrary sequences.
    - Relation: the G3 variant with no assumption.
28. [Learn then Test: Calibrating predictive algorithms to achieve risk control](https://arxiv.org/abs/2110.01052) (arXiv preprint, 2021/2025; journal venue [unverified]). Angelopoulos, Bates, Candès, Jordan & Lei.
    - What it does: multiple-testing-based risk control.
    - Relation: an alternative way to certify the validation constraints, if a population version of V is wanted.
29. [Conformal Risk Control](https://arxiv.org/abs/2208.02814) (arXiv preprint, 2022/2024; venue [unverified]). Angelopoulos, Bates, Fisch, Lei & Schuster.
    - What it does: controls expected monotone losses.
    - Relation: a possible extension of the buffer to an expected-shortfall-of-capital criterion.
30. [Conformal Prediction and the Many-Worlds of Fairness](https://doi.org/10.1145/3805689.3812391) (FAccT, 2026). Broden, Simson & Kern.
    - What it does: conformal prediction under multiverse and model-choice variation.
    - Relation: a nearby conformal × multiplicity link, outside finance.

## D. Credit risk, IRB capital and validation
31. [A risk-factor model foundation for ratings-based bank capital rules](https://doi.org/10.1016/S1042-9573(03)00040-8) (Journal of Financial Intermediation, 2003). Gordy.
    - What it does: the ASRF basis of the IRB formula.
    - Relation: our capital functional.
32. [Return on investment on artificial intelligence: The case of bank capital requirement](https://doi.org/10.1016/j.jbankfin.2022.106401) (JBF, 2022). Fraisse & Laporte.
    - What it does: ML PD models change (lower) RWA at French banks.
    - Relation: compares model classes, not equally valid models.
33. [Can machine learning models save capital for banks? Evidence from a Spanish credit portfolio](https://doi.org/10.1016/j.irfa.2022.102372) (IRFA, 2022). Alonso-Robisco & Carbó.
    - What it does: ML versus logit capital savings.
    - Relation: same as above.
34. [Machine Learning in Credit Risk: Measuring the Dilemma Between Prediction and Supervisory Cost](https://doi.org/10.2139/ssrn.3724374) (SSRN, 2020). Alonso & Carbó.
    - What it does: model-risk-adjusted ML performance.
    - Relation: a supervisory-cost framing.
35. [Machine Learning and IRB Capital Requirements: Advantages, Risks, and Recommendations](https://doi.org/10.2139/ssrn.4483793) (SSRN, 2023). Hurlin & Pérignon.
    - What it does: a policy discussion of ML in IRB.
    - Relation: regulatory framing.
36. [A Bayesian approach to probability default model calibration: Theoretical and empirical insights on the Jeffreys test](https://doi.org/10.1016/j.ejor.2026.05.008) (EJOR, 2026/27). Hurlin & Pull.
    - What it does: the theory of the Jeffreys test.
    - Relation: the calibration test in V.
37. [Twelve of 21 credit-risk validation tests hold their size on 200,000 null repetitions](https://doi.org/10.5281/zenodo.24053208) (Zenodo preprint, 2026). Santibáñez-Leal.
    - What it does: the size and power of bank validation tests.
    - Relation: informs which tests to include in V; not peer-reviewed.
38. [Deep Learning for Mortgage Risk](https://doi.org/10.1093/jjfinec/nbaa025) (Journal of Financial Econometrics, 2020). Sadhwani, Giesecke & Sirignano.
    - What it does: deep learning on loan-level mortgage data.
    - Relation: the modelling precedent for Freddie Mac-type data.
39. [Model Validation Practice in Banking: A Structured Approach for Predictive Models](https://arxiv.org/abs/2410.13877) (arXiv preprint, 2024). Sudjianto.
    - What it does: an MRM validation framework.
    - Relation: practice background; it does not quantify multiplicity.
40. [Beyond mirror validation: the cost of ineffective challenge in model risk management](https://doi.org/10.21314/jrmv.2026.011) (Journal of Risk Model Validation, 2026). Haase et al.
    - What it does: MRM effective challenge.
    - Relation: practice background.
41. Model Risk Diversification in Bank-wide Risk Weighted Assets (Edinburgh Credit Research Centre conference paper, 2025). Rallis. **[unverified: title and author from a search snippet only; PDF not parsed]**
    - What it does: confidence levels for MoC buffers across portfolios.
    - Relation: an MoC-calibration neighbour.
