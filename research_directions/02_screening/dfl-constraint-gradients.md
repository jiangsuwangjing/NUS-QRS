# dfl-constraint-gradients — Novelty screening

**Idea:** Fix degenerate gradients of constrained portfolio DFL (cardinality, long-only) by perturbation/Fenchel–Young smoothing tuned to mandates. Clarification: when the optimization layer has active constraints (long-only, box, cardinality, turnover caps), the Jacobian of the optimal weights with respect to the predicted returns or covariance has a large null space. Most parameters then get zero gradient, and a model trained under one mandate generalizes badly to another. The proposal is a perturbed-optimizer or Fenchel–Young surrogate whose noise or regularizer is calibrated to the mandate's active set, plus a benchmark of fixes across mandates.

## Search log
| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `("decision-focused" OR "end-to-end" OR "predict-then-optimize") AND portfolio AND (perturb* OR "Fenchel-Young" OR smoothing OR "zero gradient")` | 7 | 2 (2607.00581 sparse tangent DFL; 2611.19575 CVaR-of-regret DFL, generic) |
| 2 | arXiv API | `(cardinality OR sparse OR "long-only") AND portfolio AND ("decision-focused" OR differentiable OR "end-to-end")` | 24 | 5 (2607.00581; 2612.02021; 2507.01918; 2412.17175 DCC cardinality; 2609.39261 Jacobian rank collapse) |
| 3 | OpenAlex (from 2023-01-01) | decision-focused learning portfolio constraints gradient perturbation Fenchel-Young | 28 | 3 generic (DFL directional gradients NeurIPS'24; JAIR DFL survey; LPGD ICML'24) |
| 4 | arXiv API | `("perturbed optimizer(s)" OR "Fenchel-Young loss(es)" OR "SPO+") AND (portfolio OR asset OR financ*)` | 19 | 3 (2605.01176 SPO turnover; 2601.04062 SPO real markets; 2609.39261) |
| 5 | arXiv API (sort=submittedDate) | `("gradient saturation" OR "zero gradient" OR "rank deficient" OR "vanishing gradient" OR "uninformative gradient") AND ("decision-focused" OR "optimization layer" OR "predict-then-optimize")` | 5 | 3 (2602.03461 SRP; 2508.11365 surrogate losses; **2307.16304 You Shall Pass**) |
| 6 | OpenAlex (from 2025-06-01) | end-to-end portfolio optimization long-only constraint differentiable optimization layer gradient | 3634 (top 20) | 4 (2612.02021; 2612.12578 GovE2E; 2607.00581; 2507.01918) |
| 7 | WebSearch-OpenReview | decision-focused learning portfolio long-only cardinality constraint zero gradient perturbation smoothing site:openreview.net | 10 | 2 (2607.00581; Anis & Kwon EJOR cardinality E2E) |
| 8 | WebSearch-SSRN | site:papers.ssrn.com end-to-end portfolio optimization constrained differentiable layer gradient long-only "decision-focused" | 10 | 0 new (arXiv mirrors of 2602.03461, 2512.11273, 2601.04062, 2602.14154) |
| 9 | arXiv API (sort=submittedDate) | `("decision-focused" OR "end-to-end" OR "predict-then-optimize" OR "smart predict") AND portfolio` | 121 (top 25) | 5 (2612.12578; 2612.02021; 2611.35766 DF covariance hybrid; 2609.39261; 2609.21427 KKT-DFL) |
| 10 | arXiv API (sharper version) | `("constraint curriculum" OR "randomized constraints" OR "constraint relaxation" OR "multiple mandates" OR "across mandates") AND (DFL OR "optimization layer" OR "end-to-end") AND (portfolio OR PtO)` | 2 | 1 (2612.02021) |
| 11 | OpenAlex (from 2025-06-01, sharper version) | perturbed optimizers Fenchel-Young loss portfolio optimization decision-focused cardinality | 3 | 0 |

(Semantic Scholar was not used for this candidate. arXiv, OpenAlex and WebSearch covered it.)

## Citation traversal
- **Does End-to-End Portfolio Optimization Always Need Constrained DFL? (2612.02021)**
  - Backward (66 refs): You Shall Pass (2307.16304), *DFL via Tangent-Space Projection of Prediction Error* (ICML 2026, 2605.01361), *Sufficient Decision Proxies* (IJCAI 2026), nonsmooth implicit differentiation, BPQP, "identity with projection" (ICLR 2023), sparsemax, *Risk Reduction in Large Portfolios: Why Imposing the Wrong Constraints Helps* (JF 2003).
  - Forward: 0 citers (posted 1 Dec 2026). Nothing closer.
- **You Shall Pass: zero-gradient problem in convex P&O (2307.16304)**
  - Forward (5 citers): 2612.02021; Sufficient Decision Proxies (IJCAI 2026); Minimizing Surrogate Losses with Differentiable Optimization (ECAI 2025 / FAIA); Robust Losses for DFL (IJCAI 2024).
  - Its own main experiment is **portfolio optimization**: full text section 4.1 and appendix C.1.
  - Nothing closer.
- **Soft-Radial Projection (2602.03461)**
  - Forward (5): DFL TutORial (INFORMS 2026), Convex-SKM-Net, SLP-ProbHard, Legendre-regularized policies.
  - Backward: Pinet (ICLR 2026), homeomorphic projection, hard linear constraints via decision rules (NeurIPS 2025).
  - No portfolio-specific paper closer.

## Closest prior work
1. [You Shall Pass: Dealing with the Zero-Gradient Problem in Predict and Optimize for Convex Optimization](https://arxiv.org/abs/2307.16304) (arXiv preprint, 2023; Veviurko, Böhmer, de Weerdt).
   - What it does: proves that the Jacobian of nonlinear convex P&O solutions has a sizeable null space when constraints are active. Fixes this by smoothing the feasible set (local smoothing plus QP approximation). Its headline experiment is portfolio optimization.
   - How it differs: synthetic or generic portfolio, no cardinality, no real-equity, multi-mandate generalization study.
2. [Soft-Radial Projection for Constrained End-to-End Learning](https://arxiv.org/abs/2602.03461) (NeurIPS 2026; Schneider & Kuhn).
   - What it does: names the problem "gradient saturation" from boundary projections. Proposes a one-to-one radial reparameterization with a full-rank Jacobian. Results are "particularly favorable … in portfolio optimization".
   - How it differs: convex sets only (no cardinality), no perturbation or Fenchel–Young loss, no train/deploy mandate mismatch.
3. [Does End-to-End Portfolio Optimization Always Need Constrained Decision-Focused Learning?](https://arxiv.org/abs/2612.02021) (arXiv preprint, Dec 2026; Abou Hamad, …, Bongiorno).
   - What it does: shows that long-only covariance DFL gives "zero direct gradient" to most covariance entries (1,000 US stocks, 2000–2025). The fix is to train unconstrained, or with 5% short exposure, which "works across mandates".
   - How it differs: the remedy is constraint relaxation rather than smoothing, and only long-only vs. long-short is tested.
4. [Decision-focused Sparse Tangent Portfolio Optimization](https://arxiv.org/abs/2607.00581) (ICML 2026; Jeon et al.).
   - What it does: a smooth top-k operator gives exact-cardinality DFL for Sharpe maximization in four equity markets.
   - How it differs: a single constraint type, and no analysis of gradient support or comparison of fixes.
5. [Jacobian Rank Collapse in Decision-Focused Learning](https://arxiv.org/abs/2609.39261) (arXiv preprint, 2026; Yuan, Zhang, Su).
   - What it does: proves rank-one predictor Jacobians in sparse index tracking. Finds DFL gains below 1.8% over MSE on 38 equity configurations.
   - How it differs: diagnostic only, with no smoothing fix. It is also a warning that the gains may be tiny.

Also related: [End-to-end, decision-based, cardinality-constrained portfolio optimization](https://doi.org/10.1016/j.ejor.2024.08.030) (EJOR, 2025; Anis & Kwon), and [Decision-Focused Learning for MVO via KKT-Based Reformulation](https://arxiv.org/abs/2609.21427) (PRICAI 2026).

## Delta statement
None of these papers uses a perturbation or Fenchel–Young surrogate whose smoothing is calibrated to a mandate's active set. None compares the competing fixes on real equity universes across several mandates (long-only, box, cardinality, turnover cap), measured by cross-mandate generalization:
- local smoothing (2307.16304)
- soft-radial projection (2602.03461)
- unconstrained-then-project (2612.02021)
- smooth top-k (2607.00581)

## Verdict: INCREMENTAL
- **The core claim is already published, with portfolio experiments:** "active constraints → zero/degenerate gradients → fix by smoothing". See You Shall Pass (2023) and SRP (NeurIPS 2026).
- **The portfolio diagnosis already exists:** 2612.02021 has it, with a simpler fix (train unconstrained).
- **Cardinality already has a smooth-top-k DFL paper at ICML 2026.**
- **What is left is narrow:**
  - using Fenchel–Young or perturbation losses instead of local smoothing or SRP;
  - a "which fix under which mandate" comparison.
- **Effect sizes may be small:** 2609.39261 reports DFL gains below 2%.
- **A sharper version could reach medium novelty:** *a gradient-support theory that predicts, from the active-set size of each mandate, how much out-of-mandate risk a DFL model loses. Validated by a pre-registered cross-mandate benchmark of the five existing fixes, plus randomized-mandate training with a perturbed-optimizer loss that provably gives every asset non-zero expected gradient.* Two extra queries on this (#10, #11) found only 2612.02021. Because 2612.02021 covers the empirical half, this is still medium-to-low novelty.

## Feasibility
- **Data:**
  - [Ken French data library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html): 49/100 industry and size–B/M portfolios. Survivorship-free, but low-dimensional.
  - ETF universes from Yahoo/Stooq [link not checked].
  - [Qlib CSI300/CSI500](https://github.com/microsoft/qlib) for a large single-stock universe.
- **[WRDS]:** a 1,000-stock US universe comparable to 2612.02021 needs CRSP.
- **Compute and tools:** cvxpylayers/qpth or SRP on 50–500 assets fits one consumer GPU. Perturbed optimizers are cheap: they only need forward QP solves.
- **Effort:** ~5–6 person-months.
- **Skills gap:** convex duality, active sets and implicit differentiation. Most of the theory sits beyond basic probability.
- **Feasibility score: 3/5.** Engineering is fine; the theory and the small effect sizes are the risks.

## Venue fit
- **ICAIF** is most plausible for the empirical cross-mandate benchmark.
- **IJCAI or ECML-PKDD** if the gradient-support theory is solid.
- **ICML or NeurIPS** would need the theory to generalize beyond portfolios. SRP and You Shall Pass already occupy the generic slot.
