# arb-free-conformal-iv — Novelty screening

**Idea:** Conformal (distribution-free, finite-sample) bands for implied-volatility or call-price surfaces that stay arbitrage-free: monotone and convex in strike, and consistent across maturities. This would come from a shape-constrained conformal construction (gap GM-C4).
- Clarification: a pointwise band [L, U] is not itself "arbitrage-free". The right object is a **prediction set of surfaces**: {arbitrage-free surfaces C : conformal lower bound ≤ C ≤ conformal upper bound}.
- Its pointwise envelope can be computed by linear programmes over the static no-arbitrage polytope: call prices decreasing and convex in strike, and increasing in maturity at fixed log-forward-moneyness.
- Coverage is preserved whenever the target surface is admissible, and the band gets narrower. The open questions are listed below:
  1. noisy or arbitrage-violating quotes (bid–ask tolerance);
  2. non-exchangeable daily data;
  3. downstream use (illiquid-strike quotes, bands on Greeks).

## Search log
| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(conformal OR "distribution-free") AND ("implied volatility" OR "option pric*" OR "volatility surface" OR "option prices")` | 7 | 0 |
| 2 | arXiv API (sort=submittedDate) | `conformal AND ("implied volatility" OR option OR derivatives) AND cat:q-fin.*` | 16 | 0 for IV (conformal VaR papers 2602.03903 and 2606.18199 only) |
| 3 | arXiv API | `conformal AND ("shape constraint*" OR "shape-constrained" OR monotone OR convex OR "structured prediction sets" OR "constraint satisf*")` | 1083 (top 25) | 3, all ML-side tools (CoCoNet 2610.24246; Conformal Structured Prediction 2410.06296; volume-optimal structured sets 2502.16658) |
| 4 | arXiv API (sort=submittedDate) | `conformal AND ("functional data" OR "simultaneous band*" OR curve* OR surface*) AND (constraint* OR "no-arbitrage" OR feasib*)` | 139 (top 20) | 0 (noise from conformal geometry and physics) |
| 5 | arXiv API | `"conformal prediction" AND ("shape constraint*" OR monotonicity OR "physical constraint*" OR "constraint-aware" OR "feasible set" OR projection OR "structural constraint*")` | 77 (top 20) | 2 (nested monotone online CP 2605.12668; coherent hierarchical CP 2411.13479) |
| 6 | OpenAlex (from 2023-01-01) | conformal prediction implied volatility surface uncertainty arbitrage-free | 131 (top 15) | 4 (Market Implied Conformal Volatility Intervals, PMLR 2023; arbitrage-constrained denoising, JMFRM 2026; SPX-VIX neural operator 2511.06451; distribution-free yield-curve UQ, AIMS Math 2026) |
| 7 | OpenAlex (from 2025-06-01) | uncertainty quantification implied volatility surface neural network prediction intervals option prices | 721 (top 15) | 5 (repair risk, ICAIF 2026; 2607.29220; AddMart 2610.25671; deep rough-vol posterior 2609.31570; error-bounded pricing 2606.15502) |
| 8 | Semantic Scholar | conformal prediction implied volatility surface no-arbitrage | 14 (top 10) | 0 conformal; context only (two-step arbitrage-free IVS prediction 2106.07177; Deep Smoothing 1906.05065) |
| 9 | arXiv API (sort=submittedDate) | `("implied volatility" OR "volatility surface") AND (uncertainty OR "prediction interval*" OR credible OR coverage)` | 28 (top 20) | 5 (2608.22478; 2607.29220; 2609.31570; FX IV imputation with uncertainties 2411.05998; Bayesian neural SDE 2409.06551) |
| 10 | WebSearch (Google-style) | conformal prediction option pricing implied volatility "arbitrage" prediction intervals SSRN OR arXiv 2025 2026 | 10 | 0 conformal-IV (context: marking-aware VaR recalibration 2604.03499; DYSANOS 2608.12587; GROMM 2610.16732) |
| 11 | arXiv API (sharper version) | `"conformal prediction" AND (polytope OR "linear constraints" OR "constrained output*" OR feasibility OR "physically consistent" OR "hard constraints")` | 59 (top 15) | 2 (non-crossing quantile regression plus conformal 2210.10161; online CP for non-exchangeable panels 2605.17705) |
| 12 | OpenAlex (from 2024-01-01, sharper version) | conformal prediction bands yield curve OR term structure OR option surface shape constraints coverage functional | very many, mostly noise (top 12) | 0 (only generic conditional-coverage CP, JRSSB 2025) |

## Citation traversal
- **Arbitrage-Aware Probabilistic Multi-Step Forecasting of IV Surfaces … Latent Diffusion ([2608.22478](https://arxiv.org/abs/2608.22478))**
  - Backward (33): SANOS and DYSANOS, VolGAN, arbitrage-free VAE (SIFIN 2023), two-step arbitrage-free IVS prediction (QF 2022), Carr–Madan sufficient conditions. No conformal or calibration-guarantee paper.
  - Forward: none yet.
- **Quantifying Repair Risk in Crypto Option Surfaces ([2611.00958](https://arxiv.org/abs/2611.00958), ICAIF 2026)**
  - Backward (22), the relevant ones:
    - Detecting and Repairing Arbitrage in Traded Option Prices ([AMF 2020](https://doi.org/10.1080/1350486x.2020.1846573))
    - Nonparametric option pricing under shape restrictions ([J. Econometrics 2003](https://doi.org/10.1016/s0304-4076(03)00102-7))
    - The Range of Traded Option Prices (MF 2007), arbitrage-free SVI
    - predictive multiplicity (ICML 2020)
    - [Operator Deep Smoothing](https://arxiv.org/abs/2406.11520) (ICLR 2025)
    - [Marking-Aware Sequential VaR Recalibration](https://arxiv.org/abs/2604.03499) (CIFEr 2026)
  - None is conformal. Forward: none yet.
- **Extra hop: forward citations of Operator Deep Smoothing (25).** These include [Neural Slack Variables for Shape Constraints](https://arxiv.org/abs/2606.13803), an AFNO "certifiably arbitrage-free" operator (SSRN 2026, title only), and Inverse Learning of Latent RNDs ([ICAIF 2026](https://doi.org/10.1145/3858063.3858705)). These are hard-constraint *point* estimators; none gives coverage guarantees.

## Closest prior work
1. [Quantifying Repair Risk in Crypto Option Surfaces](https://arxiv.org/abs/2611.00958) (ACM ICAIF, 2026; Zhong)
   - What it does: defines the *set* of admissible arbitrage-free repairs inside bid–ask on Deribit BTC/ETH chains, and measures the dispersion of Greeks, hedges and VaR across that set.
   - How it differs: a deterministic, same-day set with no predictive target, no coverage guarantee and no forecasting. It is the closest "set of arbitrage-free surfaces" object, and the author's group is active in this area.
2. [Decoupled Probabilistic Forecasting and Arbitrage-Aware Refinement of Implied Volatility Surfaces](https://arxiv.org/abs/2607.29220) (arXiv preprint, 2026; Hao & Ji)
   - What it does: a conditional diffusion model gives predictive intervals for CSI 300 IV surfaces, and an attention refiner reduces static-arbitrage violations of the median surface.
   - How it differs: the intervals are model-based with no finite-sample coverage. Arbitrage is controlled only on the point surface, not on the band.
3. [Arbitrage-Aware Probabilistic Multi-Step Forecasting of Implied Volatility Surfaces … Latent Diffusion](https://arxiv.org/abs/2608.22478) (arXiv preprint, 2026; Buchegger & Gonon)
   - What it does: probabilistic SPX surface-and-return scenarios through an arbitrage-aware autoencoder.
   - How it differs: generative uncertainty only, with no distribution-free calibration or coverage guarantee.
4. [Market Implied Conformal Volatility Intervals](https://proceedings.mlr.press/v204/canete23a.html) (PMLR v204 / COPA, 2023; Cañete)
   - What it does: online conformal intervals for future realized volatility, using IV as the point forecast.
   - How it differs: a scalar target with no surface and no shape constraints. It shows conformal-for-vol is accepted at ML venues but not done for surfaces.
5. [Online Conformal Prediction: Enforcing monotonicity via Online Optimization](https://arxiv.org/abs/2605.12668) (arXiv preprint, 2026), [Conformal Prediction for Hierarchical Data](https://arxiv.org/abs/2411.13479) (arXiv preprint, 2024) and [Nonparametric Quantile Regression: Non-Crossing Constraints and Conformal Prediction](https://arxiv.org/abs/2210.10161) (arXiv preprint, 2022)
   - What they do: make conformal sets respect structural constraints (nestedness, hierarchical coherence, non-crossing).
   - How they differ: none handles convexity or calendar constraints on function-valued outputs.

## Delta statement
None of these papers gives conformal, finite-sample prediction sets for whole IV or call-price surfaces in which every member of the set is statically arbitrage-free. None handles the realistic case where observed quotes are themselves noisy or slightly arbitrage-violating, and none evaluates the set downstream (coverage of next-day illiquid-strike quotes, and bands on Greeks and hedge ratios).

## Verdict: NOVEL
- **Medium novelty.** In 12 queries across arXiv, OpenAlex, Semantic Scholar and web search, I found no conformal or distribution-free method for IV surfaces. The neighbours are probabilistic generative forecasts with arbitrage penalties (2607.29220, 2608.22478) and deterministic arbitrage-repair sets (2611.00958).
- **Risk 1: the core trick is simple.** Intersecting a conformal tube with the convex no-arbitrage polytope keeps coverage when the truth is admissible. NeurIPS/ICML reviewers will call that alone "obvious".
- **What the paper needs:**
  - a result for inadmissible, noisy targets (coverage of the bid–ask-consistent admissible set);
  - quantified width reduction;
  - validity under temporal dependence (ACI or weighted conformal);
  - downstream value.
- **Risk 2: competition.** The ICAIF 2026 repair-risk group (Zhong et al.) is one step away from a predictive version, so speed matters.

## Feasibility
- **Data:**
  - Deribit BTC/ETH option chains: Tardis free first-of-month snapshots with bid/ask ([docs](https://docs.tardis.dev/historical-data-details/deribit)); denser data from the Deribit public trades endpoint, which returns per-trade `iv` and `mark_price` ([docs](https://docs.deribit.com/api-reference/market-data/public-get_last_trades_by_currency_and_time.md)); how far back that goes for expired instruments still needs checking.
  - SPX: OptionMetrics [WRDS]. That is optional, since crypto alone is enough for a first paper.
- **Compute:**
  - Base surface model: SSVI/SVI or a small MLP or operator, on CPU or one GPU.
  - Envelope: LPs via cvxpy, on CPU (a few hundred small LPs per day).
- **Effort:** about 5–6 person-months. Theory takes about 2 of them; the data pipeline and empirics take about 3.
- **Skills gap:**
  - Conformal theory (split CP, ACI, functional or simultaneous bands).
  - Convex optimisation and LP duality.
  - Static no-arbitrage conditions (Carr–Madan, Gatheral–Jacquier).
  All are learnable for this researcher; the theory part is the stretch.
- **Feasibility score: 4/5.**

## Venue fit
- ACM ICAIF is the safe target.
- ECML-PKDD or ICDM if framed as "conformal prediction under convex shape constraints for functional outputs" with IV as the flagship application.
- NeurIPS/ICML only with a general theory: coverage under projection with noisy, inadmissible targets, plus efficiency guarantees.
