# Related work: adverse-selection-conformal-quoting

## How entries were verified (2026-12-12)
- **arXiv entries.** The arXiv API returned HTTP 429 for `lit.py verify`. Title, authors and date were therefore taken from the fetched `arxiv.org/abs/<id>` page (citation meta tags), as the STATUS note allows.
- **DOI entries.** Checked with `lit.py verify` (Crossref/OpenAlex).
- **Venue.** Taken from the arXiv comment or the Crossref container. When neither gives one, the entry says "arXiv preprint".

## A. Closest work
1. [Adverse Selection and Fill Timing in Limit Orders: A Dynamic Competing-Risks Framework](https://arxiv.org/abs/2612.12087) (arXiv preprint, Dec 2026).
   - *Authors:* Cheung, Feng, Srinivas, Ramakrishnan.
   - *What it does:* Jointly predicts time-to-fill and whether a fill is toxic, using competing-risks survival models. A passive-order backtest shows lower toxic cost.
   - *Relation:* The closest finance paper. It gives point predictions with no guarantee and no two-sided quote control. Its model could serve as our forecaster.
2. [Conformal Decision Theory: Safe Autonomous Decisions from Imperfect Predictions](https://doi.org/10.1109/icra57147.2024.10610041) (ICRA, 2024; [arXiv 2310.05921](https://arxiv.org/abs/2310.05921)).
   - *Authors:* Lekeufack, Angelopoulos, Bajcsy, Jordan, Malik.
   - *What it does:* A "conformal controller" λ_t gives a long-run risk bound for any sequence, provided the decision family is "eventually safe". It needs no monotonicity, and includes a toy stock-trading demo.
   - *Relation:* **Our proposition is this theorem plus delay**, applied to the linearised per-fill loss. We cite it as the source of the theory.
3. [Efficient Online Conformal Selection with Limited Feedback](https://arxiv.org/abs/2605.14953) (arXiv preprint, May 2026).
   - *Authors:* Gollapudi, Kollias, Munagala, Sinop.
   - *What it does:* Shows that an unprojected ACI update with explicit boundary actions is adversarially valid under bandit feedback, and efficient for i.i.d. inputs.
   - *Relation:* **New threat to the theory novelty.** It solves "only see the outcome of the chosen action" in general. We use the same boundary-action trick, with "no quote" as the boundary.
4. [Online Energy Storage Arbitrage under Imperfect Predictions: A Conformal Risk-Aware Approach](https://arxiv.org/abs/2511.01032) (arXiv preprint, 2025).
   - *Authors:* Wu, Yi, Xu, Anderson.
   - *What it does:* Online conformal risk calibration of electricity arbitrage decisions.
   - *Relation:* The nearest trading application. There the loss is observed every period, so it has no selection or queue issue.
5. [Same Book, Different Fills: Partial Identification of FIFO Execution from Aggregate Order Books](https://arxiv.org/abs/2609.13597) (arXiv preprint, Sep 2026).
   - *Authors:* Danait, Zamora, Boier.
   - *What it does:* Treats queue reconstruction from L2 data as partial identification and reports front/back sensitivity envelopes for passive execution on TSE data.
   - *Relation:* Motivates and grounds our trade-through/touch bracket. It attaches no guarantee to any policy.
6. [Counterfactual Online Conformal Prediction Under Adaptive Logging](https://arxiv.org/abs/2609.30811) (arXiv preprint, Sep 2026).
   - *Authors:* Qiao, Lin, Ji, Wang, Yao.
   - *What it does:* Online conformal prediction with IPW and doubly robust corrections for when predictions drive the logging policy.
   - *Relation:* The template for our T2 (IPW) forecaster-training regime. It targets coverage, not decision risk, and has no finance application.

## B. Decision-level and online conformal foundations
7. [Adaptive Conformal Inference Under Distribution Shift](https://arxiv.org/abs/2106.00170) (arXiv preprint, 2021). Gibbs, Candès. The ACI update and the telescoping argument behind it. *Relation:* the base of our controller.
8. [Conformal Inference for Online Prediction with Arbitrary Distribution Shifts](https://arxiv.org/abs/2208.08401) (arXiv preprint, 2022). Gibbs, Candès. Adaptive step sizes. *Relation:* a way to tune η.
9. [Conformal PID Control for Time Series Prediction](https://arxiv.org/abs/2307.16895) (arXiv preprint, 2023). Angelopoulos, Candès, Tibshirani. Adds integral and scorecasting terms to online conformal. *Relation:* a possible faster controller, used as an ablation.
10. [Online conformal prediction with decaying step sizes](https://arxiv.org/abs/2402.01139) (arXiv preprint, 2024). Angelopoulos, Barber, Bates. *Relation:* step-size schedules and long-run guarantees.
11. [Conformal Risk Control](https://arxiv.org/abs/2208.02814) (arXiv preprint, 2022). Angelopoulos, Bates, Fisch, Lei, Schuster. Split CRC for monotone losses. *Relation:* the split (exchangeable) version fails here because of non-monotonicity and selection; it motivates the online route.
12. [Achieving Risk Control in Online Learning Settings](https://arxiv.org/abs/2205.09095) (arXiv preprint, 2022). Feldman, Ringel, Bates, Romano. Rolling risk control. *Relation:* the online-CRC predecessor.
13. [Conformal Risk Control for Non-Monotonic Losses](https://arxiv.org/abs/2602.20151) (arXiv preprint, 2026). Angelopoulos. *Relation:* the split-CRC alternative for non-monotone losses; it still assumes exchangeability.
14. [Capacity-Constrained Delayed Feedback for Online Conformal Risk Control](https://arxiv.org/abs/2611.17059) (arXiv preprint, Nov 2026). Wang, Simeone. *Relation:* delayed markouts are a special case. Our delay term (2d+1)B is the simple version.
15. [Conformal Policy Control](https://arxiv.org/abs/2603.02196) (ICML, 2026). Prinster, Fannjiang, Park, Cho, Liu, Saria, Stanton. CRC on the likelihood ratio to a safe reference policy, with non-monotone losses. *Relation:* an alternative "safe reference" formulation, where a wide fixed spread is the reference policy.
16. [Online Conformal Abstention Under Adversarial Bandit Feedback](https://arxiv.org/abs/2506.14067) (NeurIPS, 2026, per the arXiv comment). Lee, Jung, Park. Selective risk control under bandit feedback via a regret-to-risk conversion. *Relation:* abstention is the analogue of not quoting. Another general solution to partial feedback.
17. [Online Conformal Prediction Beyond Feedback](https://arxiv.org/abs/2608.07139) (arXiv preprint, Aug 2026). Skalse, Pona, Simeone, Paoletti. Treats predicting versus querying a label as a partial-monitoring game. *Relation:* shows that the partial-feedback online conformal area is active, which raises scoop risk on the theory side.
18. [Conformalized Survival Analysis](https://arxiv.org/abs/2103.09763) (arXiv preprint, 2021). Candès, Lei, Ren. *Relation:* the optional time-to-fill lower bound.

## C. Market making, adverse selection and fill models
19. [Bid, ask and transaction prices in a specialist market with heterogeneously informed traders](https://doi.org/10.1016/0304-405X(85)90044-3) (Journal of Financial Economics, 1985). Glosten, Milgrom. *Relation:* the economic definition of adverse selection.
20. [High-frequency trading in a limit order book](https://doi.org/10.1080/14697680701381228) (Quantitative Finance, 2008). Avellaneda, Stoikov. *Relation:* the main model-based baseline.
21. [Optimal Quoting under Adverse Selection and Price Reading](https://arxiv.org/abs/2508.20225) (arXiv preprint, 2025). Barzykin, Bergault, Guéant, Lemmel. Stochastic-control quoting with adverse selection. *Relation:* a model-based alternative with no distribution-free guarantee.
22. [Robust Market Making: To Quote, or not To Quote](https://doi.org/10.1145/3604237.3626858) (ICAIF, 2023). Wang, Ventre, Polukarov. RL market making that may decline to quote. *Relation:* the "no-quote" action as a safety lever, without a guarantee.
23. [Detecting Toxic Flow](https://arxiv.org/abs/2312.05827) (arXiv preprint, 2023). Cartea, Duran-Martin, Sánchez-Betancourt. Online toxicity classification for a broker. *Relation:* the feature and forecaster design for â.
24. [Econometric models of limit-order executions](https://doi.org/10.1016/S0304-405X(02)00134-4) (Journal of Financial Economics, 2002). Lo, MacKinlay, Zhang. Survival models of time-to-fill. *Relation:* the classical fill model.
25. [Deep Attentive Survival Analysis in Limit Order Books: Estimating Fill Probabilities with Convolutional-Transformers](https://arxiv.org/abs/2306.05479) (arXiv preprint, 2023). Arroyo, Cartea, Moreno-Pino, Zohren. *Relation:* the q̂ forecaster.
26. [KANFormer for Predicting Fill Probabilities via Survival Analysis in Limit Order Books](https://arxiv.org/abs/2512.05734) (arXiv preprint, 2025). Zhong, Bacry, Guilloux, Muzy. *Relation:* an alternative q̂, also a point estimate.
27. [Online Market Making and the Value of Observing the Order Book](https://arxiv.org/abs/2605.19584) (COLT, 2026). Maran, Restelli. Regret-optimal online quoting with action-dependent feedback in a stylised model. *Relation:* a learning-theory relative; it has no risk budget and uses no real data.
28. [Zero-shot adaptation to order book dynamics](https://arxiv.org/abs/2605.21707) (arXiv preprint, May 2026). Asadulaev. Adaptive Avellaneda–Stoikov quoting via a successor-measure mechanism. *Relation:* an adaptive baseline with no guarantee.
29. [Quoting Under a Misspecified Fill Law: Order-Book Queues, Adverse Selection, and Inventory-Control Certificates](https://doi.org/10.5281/zenodo.22759527) (Zenodo monograph, 2026). Noguer Alonso. Synthetic certificates under fill-law misspecification. *Relation:* model-based certificates with no real data.

## D. UQ for limit order books and economic value of coverage
30. [UQ-LOB: Uncertainty-Aware Limit Order Book Mid-Price Forecasting](https://arxiv.org/abs/2609.31491) (arXiv preprint, 2026). Manoharan, Linna, Baltakys, Dong, Kanniainen. *Relation:* calibrated LOB intervals with no decision control. Its group is a scoop risk.
31. [Probabilistic Limit Order Book Forecasting with Conditional Diffusion Models](https://arxiv.org/abs/2610.25495) (arXiv preprint, 2026). Chen, Liu, Xu, Yang. *Relation:* calibration as a by-product, with no quoting rule.
32. [Conformal Kelly: When Marginal Coverage Transfers and the Economics Do Not](https://arxiv.org/abs/2608.01494) (ICAIF, 2026, per the arXiv comment). Ryan. *Relation:* a warning that a guarantee does not imply profit. Our frontier analysis addresses it directly.
33. [Bridging the Reality Gap in Limit Order Book Simulation](https://arxiv.org/abs/2603.24137) (arXiv preprint, 2026). Noble, Rosenbaum, Souilmi. *Relation:* the limits of replay and simulation, and the no-impact assumption.

## E. Added after Phase 5 review (2026-12-13; all checked with `lit.py verify` and abstract read via `lit.py text`)
34. [Online Conformal Shielding: Safe Adaptation under Coupled Distribution Shifts](https://arxiv.org/abs/2612.10763) (arXiv preprint, Dec 2026). Choi, Jung, Lee, Park.
   - *What it does:* A pre-execution safety layer that either executes a proposed action or intervenes. Its threshold is updated online from partial safety feedback, and the safety cost of executed actions is controlled.
   - *Relation:* **The closest structural precedent.** It charges cost only on executed actions and treats intervention as the safe action, which is exactly our "cost only on filled quotes, no-quote is safe" structure. It is a robotics paper with no finance, queue or per-fill ratio loss. It confirms that our theory is not new.
35. [Regret Bounds for Market Making with Persistent Orders](https://arxiv.org/abs/2611.06159) (arXiv preprint, Nov 2026). Cesa-Bianchi, Cesari, Colomboni, Foscari, Pathak.
   - *What it does:* Adversarial market making with orders that persist until execution and are hedged on a secondary market, with regret bounds.
   - *Relation:* The regret-optimal alternative to a risk-budgeted rule. It has no toxicity budget and no real data. We discuss it, but cannot compare against it directly, because its two-market hedging model does not match a single-venue replay.
36. [Optimal Regret for Online Market Making with Limit Order Book](https://arxiv.org/abs/2610.09691) (arXiv preprint, Oct 2026). Vischi, Stradi, Marchesi.
   - *What it does:* Improves the regret of Maran & Restelli's LOB-feedback market-making model, in which the trader's valuation is revealed only when no transaction occurs.
   - *Relation:* Its action-dependent feedback is a stylised cousin of our fill selection. It has regret guarantees only and no risk constraint.
37. [Dynamic slippage control and rejection feedback in spot FX market making](https://arxiv.org/abs/2603.07752) (arXiv preprint, Mar 2026). Barzykin.
   - *What it does:* An Avellaneda–Stoikov-style OTC FX dealer that rejects trades when latency-driven slippage breaches a tolerance threshold, solved by stochastic control.
   - *Relation:* A model-based "toxicity tolerance" lever. It has no distribution-free guarantee and works in an RFQ/last-look setting, not a public LOB.
38. [The Market Maker's Dilemma: Navigating the Fill Probability vs. Post-Fill Returns Trade-Off](https://arxiv.org/abs/2502.18625) (arXiv preprint, 2025). Albers, Cucuringu, Howison, Shestopaloff.
   - *What it does:* A live trading experiment with about 233k minimum-size maker orders on the Binance BTC perpetual. It documents a negative correlation between fill probability and post-fill return, and finds that maker profits come from imbalance reversals. It reports the best-tier maker fee as −0.5 bp and the tick size as ≈0.03 bp.
   - *Relation:* Empirical motivation and the source of our rebate-tier fee scenario. Its resting-order design informs our replay. It gives no guarantee or controller.

## F. Added in Phase 7 verification (2026-12-13; DOI via `lit.py verify`, arXiv via fetched abs page; abstracts read)
39. [Conformal Trust Control for Learned Sequential Policies under Regime Shift](https://doi.org/10.1145/3858063.3858769) (ICAIF, 2026). Li, Guo, Luk.
   - *What it does:* Anchors a learned residual policy to a trusted fallback and sets a trust factor by conformal risk control from completed outcomes; evaluated on S&P 500 weekly-option hedging across held-out regimes (2018–2024).
   - *Relation:* A second trading application of decision-level conformal control, already at our main venue. It is hedging, not quoting; no fill selection, queue or per-fill loss. It shows ICAIF accepts this genre and weakens any "first trading use" framing.
40. [Conformal Sequential Decision Making With Cost and Sublinear Policy Regret Guarantees](https://arxiv.org/abs/2610.15011) (arXiv preprint, Oct 2026). Naram, Durisi, Zecchin, Simeone.
   - *What it does:* An episodic agent that meets a hard per-episode cost budget for every state sequence by switching to a zero-cost action once the remaining budget cannot absorb one more worst-case round, with sublinear policy regret.
   - *Relation:* Structurally our windowed proposition (per-window budget, no-quote as zero-cost action) plus a regret guarantee. A further theory precedent; no finance.
