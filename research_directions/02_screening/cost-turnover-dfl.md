# cost-turnover-dfl — Novelty screening

**Idea:** End-to-end DFL with non-convex impact and turnover costs in training.

**Clarification.** The predictor (returns and/or covariance) is trained through an optimization layer whose objective already contains trading costs. Those costs are:
- linear (spread);
- turnover penalties;
- nonlinear market impact (Almgren/square-root law, cost ∝ |Δw|^{3/2}).

The training loss is realized net-of-cost portfolio performance, multi-period where needed.

Two points about convexity. The square-root law gives a **convex** 3/2-power cost, which a power-cone layer can represent. Genuinely **non-convex** costs come from fixed or minimum-ticket costs and need smoothing or perturbation. The question is whether putting costs *inside* the DFL layer beats putting them in the loss only, or only at evaluation, and how the answer depends on AUM.

## Search log
| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `("decision-focused" OR "end-to-end" OR "predict-then-optimize" OR "differentiable optimization") AND portfolio AND ("transaction cost*" OR turnover OR "market impact" OR "price impact")` | 17 | 6 (2601.04062; **2605.01176**; 2607.00475; 2605.28853; **2512.11273 IPMO**; 2601.05975 DeePM) |
| 2 | arXiv API | `("square-root impact" OR "square root law" OR "nonlinear impact" OR "non-convex transaction cost*" OR "fixed transaction cost*") AND portfolio AND (learning OR neural OR differentiable)` | 4 | 1 (2603.29086 realistic impact for RL environments; RL, not DFL) |
| 3 | OpenAlex (from 2025-06-01) | decision-focused learning portfolio transaction costs turnover market impact training loss differentiable | 1193 (top 20) | 4 (2605.01176; IPMO; DeePM; ADP with transaction costs, QF 2026) |
| 4 | WebSearch (Google-style) | "decision-focused" OR "end-to-end" portfolio optimization "market impact" OR "square-root impact" differentiable optimization layer training net of costs | 10 | 2 (IPMO; 2601.04062). Others are generic or energy (2505.01551) |
| 5 | WebSearch-ACM | site:dl.acm.org ICAIF end-to-end portfolio learning transaction costs turnover differentiable optimization layer | 10 | 2 (IPMO; 2611.34590 differentiable QCP layers for portfolios) |
| 6 | arXiv API (sort=submittedDate) | `("transaction cost*" OR "market impact" OR "trading cost*" OR "execution cost*") AND ("decision-focused" OR "differentiable MPC" OR "differentiable model predictive" OR "optimization layer" OR "integrated estimation")` | 4 | 3 (2605.01176; 2601.04062; IPMO) |
| 7 | Semantic Scholar | decision-focused learning portfolio transaction costs market impact | 10+ | 2 (*Smart Trading Rule: modular ML framework for portfolio optimization with transaction costs*, JFDS 2026 [abstract not read]; *Adaptive OLPS with transaction costs*, EJOR 2021) |
| 8 | WebSearch-SSRN (Google-style) | "Machine Learning and the Implementable Efficient Frontier" Jensen Kelly Malamud Pedersen transaction costs | 10 | 1 (**JKMP, SSRN 4187217 / RFS 2026**) |
| 9 | WebSearch-SSRN | "Trading Costs and Machine-Learning Return Forecasts" Bianchi Jiao SSRN abstract | 10 | 0 new (abstract not found) |
| 10 | arXiv API (sort=submittedDate, sharper version) | `(capacity OR "assets under management" OR AUM OR "fund size") AND portfolio AND ("market impact" OR "price impact") AND (learning OR "machine learning" OR "end-to-end" OR neural)` | 1 | 0 |
| 11 | OpenAlex (from 2024-01-01, sharper version) | machine learning signals capacity market impact portfolio fund size trained net of trading costs | 2888 (top 15) | 0 |

## Citation traversal
- **IPMO, Integrated Prediction and Multi-period Portfolio Optimization (2512.11273)**
  - Backward (51 refs): Gârleanu & Pedersen *Dynamic Trading with Predictable Returns and Transaction Costs* (JF 2013); *Large-scale portfolio allocation under transaction costs and model uncertainty* (J. Econometrics 2019); *Online portfolio selection with state-dependent price estimators and transaction costs* (EJOR 2023); MPC multi-period MV (EJOR 2021); Anis & Kwon cardinality E2E (EJOR 2025).
  - Forward (3): a "simple portfolios" note (2610.36491), an IEEE SIDE 2026 paper, and an SSRN survey. Nothing closer.
- **Machine Learning and the Implementable Efficient Frontier (RFS 2026, DOI 10.1093/rfs/hhag022)**
  - Forward (63; ~40 newest scanned):
    - *Trading Costs and Machine-Learning Return Forecasts* (SSRN 2026, Bianchi & Jiao) [abstract unavailable].
    - *Learning to Rebalance* (SSRN 2026) [abstract unavailable].
    - *Do Daily Adaptive ML Stock Rankings Survive Trading Costs?* (Economies 2026).
    - *From Economic Explanation to Performance Improvement in ML Portfolios* (SSRN 2026, Liang, Zohren, Cucuringu).
  - None trains through a nonlinear-impact optimization layer, based on titles and abstracts where available.
- **Decision-Induced Ranking … SPO-Based Portfolio Optimization (2605.01176)**
  - Forward: 1 (2609.39261).
  - Its own SPO layer already includes *linear* transaction costs (sections "Return Maximization with Linear Transaction Cost" and "Mean–Variance Optimization with Linear Transaction Cost").

## Closest prior work
1. [Integrated Prediction and Multi-period Portfolio Optimization (IPMO)](https://arxiv.org/abs/2512.11273) (arXiv preprint, 2025; Linghu, Liu, Deng).
   - What it does: DFL through a multi-period mean-variance layer with a **turnover penalty**, so "transaction costs … influence training through the allocation layer". Uses mirror-descent fixed-point gradients and is evaluated net of costs.
   - How it differs: smooth turnover penalty only, no nonlinear impact, no AUM dependence, convex MV only.
2. [Machine Learning and the Implementable Efficient Frontier](https://doi.org/10.1093/rfs/hhag022) (Review of Financial Studies, 2026; Jensen, Kelly, Malamud, Pedersen).
   - What it does: learns portfolio weights directly from characteristics with a **trading-cost-aware** economic objective. Costs are quadratic and wealth-dependent, à la Gârleanu–Pedersen. Shows that cost-agnostic ML over-relies on "fleeting small-scale characteristics".
   - How it differs: a finance-econometrics model (random-feature / linear-in-signals), not an optimization-layer DFL with power-law impact. It needs CRSP-scale data.
3. [Decision-Induced Ranking Explains Prediction Inflation and Excessive Turnover in SPO-Based Portfolio Optimization](https://arxiv.org/abs/2605.01176) (arXiv preprint, 2026; Wang & Hasuike).
   - What it does: SPO-DFL with **linear transaction costs inside the optimization problem**. A KKT analysis shows that portfolios rank "risk- and transaction-cost-adjusted marginal scores", and it explains excess turnover.
   - How it differs: linear costs, single period, and the fixes are post hoc (clipping, partial adjustment).
4. [DeePM: Regime-Robust Deep Learning for Systematic Macro Portfolio Management](https://arxiv.org/abs/2601.05975) (arXiv preprint, 2026; Wood, Roberts, Zohren).
   - What it does: an end-to-end policy network with "principled treatment of transaction costs" in a differentiable robust utility, on 50 futures.
   - How it differs: costs sit in the loss of a direct policy, with no optimization layer and no nonlinear impact.
5. [End-to-End Large Portfolio Optimization … through Covariance Cleaning](https://arxiv.org/abs/2507.01918) (J. Finance and Data Science, 2026; Bongiorno, Manolakis, Mantegna).
   - What it does: covariance DFL, evaluated under a highly realistic implementation (auction orders, empirical slippage, fees).
   - How it differs: costs are applied at evaluation, not in training.

## Delta statement
No paper found trains a return or covariance predictor *through* an optimization layer whose cost term is a nonlinear (3/2-power, square-root-law) impact. None makes AUM an input so that a single DFL model traces a net-of-cost capacity curve. None separates "cost in layer", "cost in loss" and "cost at evaluation" on the same predictor.

## Verdict: INCREMENTAL
- **"Costs in training, not just evaluation" is no longer open:**
  - finance has it at the top journal level (JKMP, RFS 2026: cost-aware ML portfolios);
  - DFL with turnover penalties exists (IPMO);
  - DFL with linear costs exists (2605.01176);
  - costs in end-to-end losses are standard in the Oxford-Man line (DeePM; Zhang et al. 2020).
- **What remains is narrower:** swapping linear or quadratic costs for power-law impact inside the DFL layer. Unless it produces a clear new phenomenon, reviewers will see that as an engineering extension.
- **Sharper version (medium novelty):** *"Decision-focused capacity: train one predictor through a power-cone multi-period layer with square-root impact and AUM as an input, prove how the DFL gradient re-weights features toward persistent, liquid signals as AUM grows (extending JKMP's quadratic-cost intuition to nonlinear impact and to optimization-layer DFL), and report net Sharpe-vs-AUM capacity curves against cost-in-loss and cost-at-evaluation baselines."* Two extra queries (#10, #11) found no ML or DFL paper on learned capacity curves. JKMP is the conceptual neighbour, and the authors must position against it explicitly.

## Feasibility
- **Data:**
  - ETFs and liquid futures with volume from public daily bars (Yahoo/Stooq) [link not checked]. These give ADV for impact calibration.
  - [Qlib](https://github.com/microsoft/qlib) CN stock panel, which includes volume.
  - [Ken French data library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) portfolios, though these carry no volume data.
  - The [JKP global factor data](https://jkpfactors.com) [link not checked] gives factor returns only.
- **[WRDS]:** a US single-stock cross-section comparable to JKMP needs CRSP/Compustat.
- **Compute and tools:** cvxpylayers with power-cone constraints, or the differentiable QCP layers of 2611.34590, on 50–300 assets fits one GPU. Multi-period layers are slower, so keep the horizon at 5 steps or fewer.
- **Effort:** ~5 person-months.
- **Skills gap:** market-impact modelling (Almgren–Chriss, square-root law) and conic optimization. The CFA L1 and bank-risk background help with the cost modelling.
- **Feasibility score: 3/5.** Doable on public data, but the strongest US-equity version needs WRDS.

## Venue fit
- **ICAIF** is the natural venue: a practitioner-relevant capacity story.
- **KDD (ADS track)** if framed as an applied ML system with capacity curves.
- **NeurIPS or ICML** would need the feature-reweighting theory to be a real result.
