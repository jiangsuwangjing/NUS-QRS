# Related work — arb-free-conformal-iv (Phase 4, 2026-12-12)

All entries were verified on 2026-12-12:
- DOIs via `lit.py verify` (Crossref);
- arXiv ids via OpenAlex `doi:10.48550/arxiv.<id>` metadata (the arXiv API returned 429 under parallel load);
- the PMLR paper via its proceedings page.

## A. Conformal / distribution-free sets for option prices and volatility (closest)
1. [Arbitrage-Free Conformal Prediction Sets and Scenarios for Option Surfaces](https://doi.org/10.1145/3858063.3858754) (ACM ICAIF, 2026; T. Herlau, H. Herlau)
   - What it does:
     - **ArbCal-Set** projects a surface forecast onto the convex no-arbitrage set and restricts the conformal ball to it, keeping coverage and excluding arbitrage.
     - **ArbCal-Rank** calibrates family-wise breach limits for books repriced under spot-surface scenarios.
     - ACI is used throughout; data are SPX daily 2018–2022 with a 2023 hold-out.
   - Relation: **takes the core of the screening idea.** The residual direction is interval-valued (bid–ask), inconsistent and partially observed targets, plus per-strike envelopes. The full text returned 403 and was not read.
2. [Conformal prediction of option prices](https://doi.org/10.1016/j.eswa.2023.123087) (Expert Systems with Applications, 2024; Bastos)
   - What it does: per-option conformal intervals for option prices from ML pricers.
   - Relation: scalar, per-option sets with no joint surface and no arbitrage constraints. It is a baseline (B3) and cited by ArbCal.
3. [Market Implied Conformal Volatility Intervals](https://proceedings.mlr.press/v204/canete23a.html) (PMLR 204 / COPA, 2023; Cañete)
   - What it does: conformal intervals for realised volatility, using IV as the point forecast.
   - Relation: shows conformal volatility work is accepted, but the target is scalar, not a surface.
4. [Marking-Aware Sequential VaR Recalibration for Standardized Option Books](https://arxiv.org/abs/2604.03499) (arXiv preprint, 2026; Zhong, Wu)
   - What it does: sequential conformal recalibration of next-day tail risk for option books.
   - Relation: same group as item 5. Close to ArbCal-Rank, so the book-level scenario angle is crowded.

## B. Arbitrage repair and sets of admissible surfaces from noisy quotes
5. [Quantifying Repair Risk in Crypto Option Surfaces](https://arxiv.org/abs/2611.00958) (ACM ICAIF, 2026; Zhong; also [doi:10.1145/3858063.3858699](https://doi.org/10.1145/3858063.3858699))
   - What it does: the set of arbitrage-free repairs inside bid–ask on Deribit, and the dispersion of Greeks and VaR across it.
   - Relation: the closest object to our 𝒬(O), but same-day with no coverage. A natural follow-up competitor.
6. [Detecting and Repairing Arbitrage in Traded Option Prices](https://doi.org/10.1080/1350486x.2020.1846573) (Applied Mathematical Finance, 2020; Cohen, Reisinger, Wang)
   - What it does: LP-based minimal repair of arbitrage in quotes.
   - Relation: defines our ε-slack and the quote-consistent set.
7. [The Range of Traded Option Prices](https://doi.org/10.1111/j.1467-9965.2007.00291.x) (Mathematical Finance, 2007; Davis, Hobson)
   - What it does: characterises when a set of call prices is consistent with no arbitrage.
   - Relation: the theory behind the polytope with discrete quotes.
8. [A note on sufficient conditions for no arbitrage](https://doi.org/10.1016/j.frl.2005.04.005) (Finance Research Letters, 2005; Carr, Madan)
   - What it does: sufficient static no-arbitrage conditions on a grid.
   - Relation: defines 𝒜.
9. [Arbitrage-free SVI volatility surfaces](https://doi.org/10.1080/14697688.2013.819986) (Quantitative Finance, 2014; Gatheral, Jacquier)
   - What it does: SSVI with no-arbitrage conditions.
   - Relation: base forecaster and calendar conditions.
10. [Arbitrage-free smoothing of the implied volatility surface](https://doi.org/10.1080/14697680802595585) (Quantitative Finance, 2009; Fengler)
    - What it does: spline smoothing of call prices under shape constraints.
    - Relation: a classic constrained smoother; its "fitted target" practice is what we argue against.
11. [Nonparametric option pricing under shape restrictions](https://doi.org/10.1016/s0304-4076(03)00102-7) (Journal of Econometrics, 2003; Aït-Sahalia, Duarte)
    - What it does: convexity/monotonicity-constrained kernel estimation.
    - Relation: the shape-constrained estimation ancestor.
12. [Arbitrage-Free Option Price Surfaces via Chebyshev Tensor Bases and a Hamiltonian Fog Post-Fit](https://arxiv.org/abs/2512.01967) (arXiv preprint, 2025; Jenkinson Alvarez)
    - What it does: convex fit of arbitrage-free surfaces to noisy bid–ask quotes; reports the share of quotes inside bid–ask.
    - Relation: a point estimator with no coverage. Its "inside bid–ask" metric is related to our per-quote coverage.
13. [SANOS: Smooth strictly Arbitrage-free Non-parametric Option Surfaces](https://arxiv.org/abs/2601.11209) (arXiv preprint, 2026; Buehler, Horvath, Kratsios, Limmer, Saqur)
    - What it does: strictly arbitrage-free smooth surfaces by construction.
    - Relation: an alternative base smoother.

## C. Neural / generative IV surface models (forecasters whose outputs we calibrate)
14. [Operator Deep Smoothing for Implied Volatility](https://arxiv.org/abs/2406.11520) (ICLR, 2025; Wiedemann, Jacquier, Gonon)
    - What it does: a neural operator from raw quotes to arbitrage-constrained surfaces.
    - Relation: the main candidate base model.
15. [Deep Smoothing of the Implied Volatility Surface](https://arxiv.org/abs/1906.05065) (arXiv preprint, 2019; Ackerer, Tagasovska, Vatter)
    - What it does: NN surface with soft arbitrage penalties.
    - Relation: a baseline smoother.
16. [A two-step framework for arbitrage-free prediction of the implied volatility surface](https://arxiv.org/abs/2106.07177) (arXiv preprint, 2021; OpenAlex dates the published version 2022, venue not checked; Zhang, Li, Zhang)
    - What it does: forecasts then repairs surfaces.
    - Relation: a point forecaster with no UQ.
17. [Decoupled Probabilistic Forecasting and Arbitrage-Aware Refinement of Implied Volatility Surfaces](https://arxiv.org/abs/2607.29220) (arXiv preprint, 2026; Hao, Ji)
    - What it does: a diffusion model gives intervals, and a refiner reduces arbitrage of the median.
    - Relation: model-based intervals with no coverage guarantee (baseline B4).
18. [Arbitrage-Aware Probabilistic Multi-Step Forecasting of Implied Volatility Surfaces … Latent Diffusion](https://arxiv.org/abs/2608.22478) (arXiv preprint, 2026; Buchegger, Gonon)
    - What it does: SPX surface and return scenarios.
    - Relation: generative UQ with no calibration guarantee.
19. [Forecasting Implied Volatility Surface with Generative Diffusion Models](https://arxiv.org/abs/2511.07571) (arXiv preprint, 2025; Chen, Agarwal)
    - What it does: conditional DDPM with an arbitrage penalty, and notes arbitrage in the raw data.
    - Relation: motivation for inconsistent targets.
20. [DYSANOS: Generative Dynamic Smooth Arbitrage-free Non-parametric Option Surfaces](https://arxiv.org/abs/2608.12587) (arXiv preprint, 2026; Buehler, Horvath, Kratsios, Wiese)
    - What it does: a dynamic generative version of SANOS.
    - Relation: scenario generator; could feed ArbCal-Rank-style use.
21. [Arbitrage-Free Implied Volatility Surface Generation with Variational Autoencoders](https://doi.org/10.1137/21m1443546) (SIAM J. Financial Mathematics, 2023; Ning, Jaimungal, Zhang, Bergeron)
    - What it does: VAE surfaces.
    - Relation: a generative baseline.
22. [VolGAN: A Generative Model for Arbitrage-Free Implied Volatility Surfaces](https://doi.org/10.1080/1350486x.2025.2471317) (Applied Mathematical Finance, 2024/25; Vuletić, Cont)
    - What it does: GAN for joint surface and returns.
    - Relation: a generative baseline.
23. [Arbitrage-Free Implied Volatility Surface Smoothing via Generative Adversarial Networks](https://doi.org/10.1145/3768292.3771252) (ACM ICAIF, 2025; Ginart Belmonte, Cole)
    - What it does: GAN smoothing.
    - Relation: ICAIF precedent; cited by ArbCal.
24. [Robust financial calibration: a Bayesian approach for neural SDEs](https://arxiv.org/abs/2409.06551) (arXiv preprint, 2024; Cuchiero, Flonner, Kurt)
    - What it does: Bayesian UQ for calibration.
    - Relation: model-based UQ alternative.
25. [Filling in Missing FX Implied Volatilities with Uncertainties](https://arxiv.org/abs/2411.05998) (arXiv preprint, 2024; Gopal)
    - What it does: VAE imputation with uncertainty.
    - Relation: illiquid-point prediction without guarantees.

## D. Conformal methodology needed
26. [Conformal Prediction: A Gentle Introduction](https://doi.org/10.1561/2200000101) (Foundations and Trends in ML, 2023; Angelopoulos, Bates)
    - What it does: textbook.
    - Relation: split CP basics.
27. [Adaptive Conformal Inference Under Distribution Shift](https://arxiv.org/abs/2106.00170) (arXiv preprint, 2021; Gibbs, Candès)
    - What it does: ACI.
    - Relation: time-series validity, also used by ArbCal.
28. [Conformal Inference for Online Prediction with Arbitrary Distribution Shifts](https://arxiv.org/abs/2208.08401) (arXiv preprint, 2022; Gibbs, Candès)
    - What it does: DtACI.
    - Relation: robustness of the ACI step size.
29. [Conformal PID Control for Time Series Prediction](https://arxiv.org/abs/2307.16895) (arXiv preprint, 2023; Angelopoulos, Candès, Tibshirani)
    - What it does: online conformal with PID control.
    - Relation: alternative online calibration.
30. [Prediction Sets and Conformal Inference with Interval Outcomes](https://arxiv.org/abs/2501.10117) (arXiv preprint, 2025; Liu, de Paula, Tamer)
    - What it does: conformal sets when Y is only known to lie in an interval.
    - Relation: **the key ML building block.** We extend it to function-valued outcomes under polyhedral constraints.
31. [Online Conformal Prediction: Enforcing monotonicity via Online Optimization](https://arxiv.org/abs/2605.12668) (arXiv preprint, 2026; Ochoa Rivera, Tewari)
    - What it does: monotone online conformal sets.
    - Relation: a structural constraint in CP; cited by ArbCal.
32. [Conformal Prediction for Hierarchical Data](https://arxiv.org/abs/2411.13479) (arXiv preprint, 2024–26; Principato et al.)
    - What it does: coherence-constrained conformal.
    - Relation: a linear-constraint CP analogue.
33. [Nonparametric Quantile Regression: Non-Crossing Constraints and Conformal Prediction](https://arxiv.org/abs/2210.10161) (arXiv preprint, 2022; Tang, Shen, Lin, Huang)
    - What it does: shape-constrained quantiles plus CP.
    - Relation: the shape-constraint plus CP precedent.
34. [Online Conformal Prediction for Non-Exchangeable Panel Data](https://arxiv.org/abs/2605.17705) (arXiv preprint, 2026; Tu, Giesecke)
    - What it does: panel conformal.
    - Relation: possible tool for cross-maturity dependence.
35. [Convex Optimization](https://doi.org/10.1017/cbo9780511804441) (Cambridge University Press, 2004; Boyd, Vandenberghe)
    - What it does: textbook.
    - Relation: LP duality for envelopes.
