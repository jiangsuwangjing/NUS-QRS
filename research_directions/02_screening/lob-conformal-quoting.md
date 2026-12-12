# lob-conformal-quoting — Novelty screening

**Idea:** Use adaptive conformal intervals for the short-horizon price and the fill probability to set a market maker's quote widths directly. (Gap GM-C5 / G-MS-3.)

Clarification: adaptive or online conformal prediction (ACI-style updates under drift) would wrap a limit-order-book (LOB) forecaster of the mid-price move and of fill or no-fill (or time-to-fill) over a horizon h. The interval half-widths, and the calibrated fill probabilities, would map to bid and ask offsets. This would be compared with Avellaneda–Stoikov (AS) and fixed-spread baselines on after-cost P&L, inventory risk and coverage under shift.

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(conformal OR "distribution-free" OR "prediction interval*") AND ("market making" OR "market maker" OR quoting OR "bid-ask")` | 27 | 0 (physics "conformal" noise); performative market making 2508.04344 is tangential |
| 2 | arXiv API (sort=submittedDate) | `(conformal OR "conformal prediction") AND ("order book" OR LOB OR "high-frequency" OR "mid-price" OR "fill probability")` | 123 | 0 (physics noise); gate-localised conformal for non-stationary series 2607.23165 is generic |
| 3 | arXiv API (sort=submittedDate) | `("fill probability" OR "fill probabilities" OR "execution probability") AND (calibrat* OR uncertainty OR conformal OR survival)` | 5 | KANFormer 2512.05734, deep attentive survival 2306.05479 (both point-estimate survival models) |
| 4 | arXiv API (sort=submittedDate, q-fin categories only) | `(conformal OR "distribution-free") AND (cat:q-fin.TR OR q-fin.CP OR q-fin.ST OR q-fin.RM OR q-fin.MF)` | 78 | **Conformal Kelly 2608.01494 (ICAIF '26)**; conformal VaR papers 2602.03903, 2603.22569, 2611.04223; conformal portfolio risk certificates 2611.14699. **None on quoting** |
| 5 | OpenAlex (from 2024-01-01) | `conformal prediction market making quote width spread uncertainty limit order book` | 75 | 0. A conformal VaR recalibration paper (Zenodo); a "coverage-constrained selective prediction for crypto event contracts" paper (Algorithms 2026) is tangential |
| 6 | OpenAlex (from 2025-06-01) | `adaptive conformal inference high-frequency price prediction intervals market maker` | 436 | 0 directly. Generic financial conformal work (regime-aware conformal transformer, online conformal for panels) |
| 7 | WebSearch (Google-style) | `"conformal prediction" "market making" quotes spread arXiv` | 10 | **Wisniewski et al., "Application of conformal prediction interval estimations to market makers' net positions" (PMLR v128, COPA 2020)**; robust market making (ICAIF '23) 2508.16588 |
| 8 | WebSearch (OpenReview) | `site:openreview.net conformal OR "uncertainty quantification" market making limit order book quotes` | 10 | **UQ-LOB 2609.31491**, quantile-regression DeepLOB 1906.04404, robust market making under regime-switching order flow 2609.11614, COLT '26 online market making 2605.19584 |
| 9 | Citation search (OpenAlex forward cites of 2306.05479) | forward citations of the fill-probability survival paper (44) | 20 newest | **2612.12087** (Dec 2026, competing-risks fill timing plus adverse selection), Cartea et al. SIAM JFM 2026 (multitask GPs for tactical execution under regime shifts), "Detecting toxic flow" (QF 2026). No conformal quoting |
| 10 | arXiv API (sort=submittedDate, sharper version) | `("conformal risk control" OR "conformal decision" OR "decision-focused conformal" OR "conformalized survival" OR "conformal survival") AND (trading OR market OR inventory OR order OR pricing)` | 29 | 0 in finance; only generic conformal risk control applications |
| 11 | OpenAlex (from 2025-06-01, sharper version) | `conformal prediction adverse selection limit order fill time censored market maker guarantee` | 22 | 0 |

Sources: arXiv API, OpenAlex, WebSearch (Google-style and OpenReview), and OpenAlex citations. Semantic Scholar returned HTTP 429 and was skipped. There are 11 queries, 8 of them restricted to recent work. Note that arXiv `all:conformal` is swamped by physics, so query #4 restricts to q-fin categories.

## Citation traversal
- **UQ-LOB 2609.31491** (Manoharan, …, Kanniainen)
  - *Backward refs (40):* calibration and UQ canon (temperature scaling, deep ensembles, MC dropout, Kuleshov calibrated regression, the "Gentle Introduction" to conformal prediction, dataset-shift UQ). No market-making or quoting reference.
  - *Forward cites:* 0 so far.
  - It cites conformal prediction but uses an attentive-neural-process Gaussian, with no distribution-free guarantee. Its downstream use is *selective prediction* (trade only on confident signals), not quote setting.
- **2306.05479** (fill probabilities via survival analysis)
  - *Forward cites (44, newest 20):* the closest new item is 2612.12087 (7 Dec 2026). It jointly models fill timing and adverse selection with competing risks and runs a passive-order backtest. It is point-estimate survival, not conformal, and not used to set quote widths.
  - Also of interest: "The Queue Is Not in the Data: Sharp Identification of Counterfactual Execution" (SSRN 2026, title-level). It is relevant to how fills are simulated, and is flagged in `lob-ope-execution.md`.

## Closest prior work
- [UQ-LOB: Uncertainty-Aware Limit Order Book Mid-Price Forecasting](https://arxiv.org/abs/2609.31491) (arXiv preprint, 2026)
  - *What it does:* An encoder-agnostic UQ head giving calibrated Gaussian intervals (near-nominal 68% coverage) on 5.2B events across 7 crypto assets, used for selective prediction.
  - *How it differs:* No conformal or online coverage guarantee under drift. No fill-probability calibration and no quoting or market-making decision.
- [Probabilistic Limit Order Book Forecasting with Conditional Diffusion Models](https://arxiv.org/abs/2610.25495) (ICAIF 2026)
  - *What it does:* LOBGrad, a conditional DDPM with an excess-risk bound. It produces "reasonably calibrated" queue-based predictive intervals on BTC/USDT, GOOGL and META and runs a stylised downstream task.
  - *How it differs:* Calibration is a by-product rather than a guarantee, and there is no quote-width rule or market-making P&L evaluation.
- [Conformal Kelly: When Marginal Coverage Transfers and the Economics Do Not](https://arxiv.org/abs/2608.01494) (ICAIF 2026)
  - *What it does:* Maps conformal half-widths to position sizes under a pre-registered protocol. Coverage held (0.745 against a 0.75 target), but the economics failed.
  - *How it differs:* Portfolio sizing on daily ETFs, not quoting. It is a **direct warning** that "coverage leads to good decisions" must be demonstrated, not assumed.
- [Adverse Selection and Fill Timing in Limit Orders: A Dynamic Competing-Risks Framework](https://arxiv.org/abs/2612.12087) (arXiv preprint, Dec 2026)
  - *What it does:* Jointly predicts time-to-fill and whether the fill is toxic, and reduces toxic cost in a passive-order backtest.
  - *How it differs:* Point predictions with no coverage guarantees, applied to order management rather than two-sided quote widths.
- [Online Market Making and the Value of Observing the Order Book](https://arxiv.org/abs/2605.19584) (COLT 2026, per arXiv comment)
  - *What it does:* Regret-optimal online bid and ask posting with action-dependent order-book feedback.
  - *How it differs:* Learning-theoretic with stylised traders. No forecaster, no conformal calibration and no real LOB data.
- Older related work: Wisniewski et al., ["Application of conformal prediction interval estimations to market makers' net positions"](https://proceedings.mlr.press/v128/wisniewski20a.html) (PMLR v128, COPA 2020). Title, venue and year were seen in a search result, and the first author was taken from the URL; [co-authors unverified]. It applies conformal intervals to market makers' *net positions*, not to quote setting from LOB forecasts.

## Delta statement
No paper found uses online or adaptive conformal intervals for both the short-horizon price and fill probability as the *control variable* for two-sided quote widths on real LOB data, with coverage tracked under drift and compared with Avellaneda–Stoikov on after-cost P&L.

## Verdict: INCREMENTAL
The exact combination is unclaimed, but each piece is standard: adaptive conformal inference, calibrated LOB intervals (UQ-LOB from the Kanniainen group, and LOBGrad), fill survival models and AS quoting. Reviewers at KDD or ICAIF will read "wrap a forecaster in ACI and widen quotes" as an engineering combination. Conformal Kelly (ICAIF '26) already shows that coverage does not imply economic value, so the paper's claim would hinge on P&L, which is fragile under the queue-position assumptions of crypto L2 data. The novelty is medium and the crowding is moderate (the Kanniainen group may add quoting to UQ-LOB).

**Sharper version (plausibly NOVEL):** *Decision-level* conformal quoting. Use online conformal **risk control** to guarantee a bound on the market maker's expected adverse-selection loss per fill, measured as markout after the fill, rather than interval coverage. Combine it with **conformalised survival** for censored fill times, so that quote offsets are chosen to maximise spread capture subject to a distribution-free, drift-robust toxicity budget. Report sensitivity to the unidentified queue position. The extra queries #10 and #11 found no conformal risk control or conformal survival work in trading or market making.

## Feasibility
- **Data:**
  - [Binance public data](https://github.com/binance/binance-public-data) gives trades, aggTrades and futures bookTicker/bookDepth. Higher-resolution L2 can be self-recorded from public websockets or bought from [Tardis.dev](https://docs.tardis.dev/) (paid).
  - [LOBSTER](https://vdc.univie.ac.at/data-access/lobster) samples, for an equity sanity check.
  - Fill outcomes must be *simulated* from L2 with a queue-position assumption. This is a known weakness (see 2609.13597), so state it and bound it.
- **Compute:** one consumer GPU is ample. Conformal layers cost almost nothing.
- **Effort:** about 5 person-months: 1 for data and the fill simulator, 1 for the forecaster and survival models, 1.5 for the conformal and risk-control layer and quoting rule, 1.5 for backtests and writing.
- **Skills gap:** moderate. Conformal and risk-control theory (manageable with basic probability) and AS market-making maths. A CFA L1 and bank-risk background helps on markouts and inventory risk.
- **[WRDS]:** not needed.
- **Feasibility score: 4/5.**

## Venue fit
KDD (applied data science track), CIKM or ICDM suit a methods-plus-application paper on decision-level conformal control on streaming data. ECML-PKDD (ADS track) is also plausible. ACM ICAIF is the safest venue, and both UQ-LOB-adjacent work and Conformal Kelly are appearing there. NeurIPS or ICML would need a new online risk-control result, for example for censored, action-dependent feedback.
