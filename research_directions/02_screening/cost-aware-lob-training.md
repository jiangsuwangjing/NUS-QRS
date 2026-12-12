# cost-aware-lob-training — Novelty screening

**Idea:** Train limit-order-book (LOB) classifiers on a differentiable, trading-cost-aware loss instead of 3-class proxy labels. (Gap GM-E2, and G-MS-6 in the microstructure landscape.)

Clarification: replace up/stationary/down labels, built with a threshold on smoothed mid-price changes, with a loss equal to a smooth surrogate of the after-cost P&L of the implied action. The actions are buy at the ask, sell at the bid, or do nothing. Costs include the spread, fees and optionally a slippage term. The model then learns *when not to trade*, rather than having a label threshold imposed.

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API (sort=submittedDate) | `("order book" OR LOB OR "high-frequency") AND ("decision-focused" OR "predict-then-optimize" OR "profit-aware" OR "cost-aware" OR "cost-sensitive" OR "trading-aware" OR "economic loss")` | 17 | 0 (noise); OrderFlowDiT 2610.22727 is tangential |
| 2 | arXiv API | `(differentiable OR "end-to-end") AND ("transaction cost*" OR "trading cost*" OR "P&L" OR profit) AND loss AND ("order book" OR "high-frequency" OR intraday OR "mid-price")` | 1 | 0 (intraday electricity control) |
| 3 | arXiv API (sort=submittedDate) | `("order book" OR LOB) AND (label* OR labelling OR labeling OR "target definition") AND ("mid-price" OR "price movement" OR trend)` | 2 | TLOB 2502.15757 (label-bias analysis) |
| 4 | OpenAlex (from 2023-01-01) | `limit order book deep learning profit-aware loss function transaction costs training objective` | 4508 (noisy) | 0 directly; Bitcoin ML trading under transaction costs (SSRN 2026, evaluation only) |
| 5 | OpenAlex (from 2025-06-01) | `decision-focused learning trading transaction costs end-to-end stock prediction loss` | 5236 (noisy) | End-to-end portfolio DFL 2612.02021, intraday strategy selection under costs (Frontiers 2026), "From Forecasting Accuracy to Trading Profitability" (Algorithms 2026). All daily or portfolio level, not LOB |
| 6 | arXiv API (sort=submittedDate) | `("decision-focused learning" OR "predict-and-optimize" OR "smart predict-then-optimize") AND (trading OR portfolio OR stock OR financial)` | 122 | Mean-variance DFL 2609.21427 (PRICAI '26), end-to-end portfolio DFL 2612.02021, CVaR-of-regret DFL 2611.19575 (generic). No LOB |
| 7 | arXiv API | `("Sharpe ratio" OR utility OR profit OR returns) AND ("loss function" OR "training objective" OR "directly optimi*") AND ("order book" OR "high-frequency trading" OR "tick data" OR "mid-price")` | 3 | 2302.13850 (transformers for HFT), DeepFolio 2008.12152 |
| 8 | arXiv API (sort=submittedDate) | `("order book" OR LOB) AND ("reinforcement learning" OR "end-to-end") AND ("trading signal*" OR "alpha signal*" OR forecast*) AND ("transaction cost*" OR spread OR fees)` | 1 | **2311.02088** (DeepLOB forecasts fed to an RL trader) |
| 9 | WebSearch (Google-style) | `limit order book deep learning "loss function" trading profit transaction costs instead of classification labels mid-price` | 10 | TLOB, quantile-regression DeepLOB 1906.04404, 2409.14157, the microstructural guide 2403.09267 |
| 10 | WebSearch (OpenReview / ACM) | `site:openreview.net OR site:dl.acm.org "order book" profit-aware OR "cost-sensitive" OR "decision-aware" loss training forecasting model trading` | 10 | **Finance-Grounded Optimization 2509.04541**, **ICAIF '24 DFL for order execution (10.1145/3677052.3698665)**, 2211.13777 (return regression from LOB), 2311.02088 |
| 11 | arXiv API (sort=submittedDate, sharper version) | `(abstention OR "reject option" OR "selective classification" OR "learning to defer") AND (trading OR "order book" OR "high-frequency" OR "transaction cost*")` | 100 (noise) | 0 on LOB; hourly-Bitcoin decision-layer evaluation 2612.03609 is tangential |
| 12 | OpenAlex (from 2024-01-01, sharper version) | `consistent surrogate loss cost-sensitive trading decision bid-ask spread abstention limit order book classifier` | 1 | 0 |

Sources: arXiv API, OpenAlex, WebSearch (Google-style, OpenReview and ACM), and OpenAlex citations. Semantic Scholar returned HTTP 429 and was skipped. There are 12 queries, 8 of them restricted to recent work.

## Citation traversal
- **Finance-Grounded Optimization 2509.04541**
  - *Forward cites (2):* a carbon-market portfolio paper and an agentic-AI survey. Nothing closer.
  - *Backward refs:* only 10 in OpenAlex, none on LOBs.
- **ICAIF '24 DFL for order execution (Kweon, Yim, Min)**
  - *Forward cites (2):* DFL for goal-based investing (Quantitative Finance 2026) and an unrelated paper. Nothing closer.
- **Extra: forward cites of the microstructural guide 2403.09267** (40), which is the paper that motivates the gap. The newest include:
  - **METT (ICAIF '26):** event-stream return forecasting on NYSE TAQ, with out-of-sample-calibrated thresholds and "GrossEdge" evaluation at a target coverage. It is trained on returns plus auxiliary arrival supervision, with selection done afterwards, not via a cost-aware loss.
  - **Chen (2026):** FI-2010 models judged under transaction costs. Macro-F1 has near-zero correlation with net return. Evaluation only.
  - The two ICAIF '26 crypto LOB papers (target semantics; gated replacement).
  - "Multi-scale LSTM … NSGA-II optimisation for dynamic threshold of HF trading signal" (2026): it tunes thresholds afterwards and does not train on cost.
  - **No paper trains an LOB model end-to-end on after-spread P&L.**

## Closest prior work
- [Finance-Grounded Optimization For Algorithmic Trading](https://arxiv.org/abs/2509.04541) (arXiv preprint, 2025)
  - *What it does:* Sharpe, P&L and max-drawdown loss functions plus turnover regularisation. They beat MSE on trading metrics for return prediction.
  - *How it differs:* Generic return series with turnover only. No LOB inputs, no bid-ask spread-crossing actions and no comparison against LOB label engineering.
- [Enhancing Time Series Momentum Strategies Using Deep Neural Networks](https://arxiv.org/abs/1904.04912) (Journal of Financial Data Science, 2019)
  - *What it does:* Deep momentum networks trained directly on a Sharpe-ratio objective, with transaction costs assessed.
  - *How it differs:* Daily futures momentum. It establishes the "train on the trading objective" idea that reviewers will cite as prior art.
- [Optimizing Sequential Predictions for Order Execution: a Decision Focused Learning Approach](https://doi.org/10.1145/3677052.3698665) (ICAIF 2024)
  - *What it does:* DFL for liquidity forecasts inside a liquidation schedule. It reduces actual transaction cost on US stocks.
  - *How it differs:* An execution-schedule problem with a liquidity target, not directional LOB classification for alpha.
- [Combining Deep Learning on Order Books with Reinforcement Learning for Profitable Trading](https://arxiv.org/abs/2311.02088) (arXiv preprint, 2023)
  - *What it does:* DeepLOB-style forecasts are fed into an RL agent that trades after costs.
  - *How it differs:* Two stages: the forecaster is still trained on proxy labels.
- [METT: High-Frequency Return Forecasting from Event Streams](https://doi.org/10.1145/3858063.3858779) (ICAIF 2026)
  - *What it does:* Event-time transformer on 15B TAQ events. Thresholds are calibrated out of sample and judged by GrossEdge at a target coverage.
  - *How it differs:* Trained on returns, with selection and costs added afterwards. It shows the field currently handles this with thresholds, not losses.
- Motivating evidence: [Deep Limit Order Book Forecasting](https://arxiv.org/abs/2403.09267) (Quantitative Finance 2025, per OpenAlex). Accuracy does not equal actionability, and it proposes transaction-level evaluation.

## Delta statement
None of these trains LOB forecasters end-to-end with a differentiable after-spread, after-fee P&L surrogate over the buy-at-ask / sell-at-bid / abstain action set. None compares this with 3-class label engineering across microstructure regimes such as large- versus small-tick, fee tier and spread-to-volatility ratio.

## Verdict: INCREMENTAL
The LOB-specific application looks unclaimed. But "train on the trading objective instead of a proxy" is well-established: Sharpe-loss deep momentum networks (2019), finance-grounded losses with turnover regularisation (2025) and DFL in execution and portfolios (ICAIF '24, PRICAI '26, Dec 2026 portfolio DFL). A reviewer will call porting it to LOBs incremental, which the landscape file already anticipated. Its empirical risk is also high: after realistic spreads, most LOB signals are unprofitable (Chen 2026; the ICAIF '26 target-semantics paper), so the headline result may be "the model learns to never trade". The novelty is medium-low.

**Sharper version (plausibly NOVEL):** Derive a *classification-calibrated (consistent) surrogate* for the 3-action, spread-cost decision problem with abstention. Its Bayes-optimal rule should provably equal the after-cost optimal trade, unlike thresholded 3-class labels, which are inconsistent whenever the label threshold ≠ the half-spread plus fees. Then map empirically *when* it helps, as a function of tick size, spread-to-volatility ratio and fee tier, across crypto venues and LOBSTER stocks. The extra queries #11 and #12 found no consistent-surrogate or abstention-loss work for LOB trading decisions. The theory is standard cost-sensitive and reject-option learning, so novelty comes from the microstructure-specific link between the label threshold and the spread, and its empirical map.

## Feasibility
- **Data:**
  - FI-2010 is *not* suitable, because prices are pre-normalised and spreads in currency units cannot be recovered.
  - Use [LOBSTER](https://vdc.univie.ac.at/data-access/lobster) (samples free, history by subscription) or crypto L2 with real tick sizes and fee schedules: [Binance public data](https://github.com/binance/binance-public-data), self-recorded websocket depth, or [Tardis.dev](https://docs.tardis.dev/) (paid).
  - The LOBCAST/TLOB code bases can supply the label-engineering baselines.
- **Compute:** one consumer GPU (DeepLOB/TLOB-scale).
- **Effort:** about 4–5 person-months for the empirical version. Add about 1.5 for the surrogate-consistency theory.
- **Skills gap:**
  - Small for the empirical version.
  - The sharper version needs surrogate-loss and calibration theory (Bartlett-style classification calibration and cost-sensitive learning with a reject option), which is a real but bounded learning curve.
- **[WRDS]:** not needed. TAQ would help for METT-style equity data but is optional.
- **Feasibility score: 4/5.** It drops to 3 if the theory is attempted without a mentor.

## Venue fit
ECML-PKDD (ADS or research track), ICDM or KDD (ADS) suit an empirical "when does decision-aware training help in LOBs" study with a clean microstructure analysis. ACM ICAIF is the safest venue, since METT and the crypto target-semantics paper sit there. NeurIPS or ICML would need a genuine surrogate-consistency result. On its own, the empirical version is unlikely to clear A* bars.
