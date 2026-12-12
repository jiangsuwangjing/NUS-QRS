# lob-ope-execution — Novelty screening

**Idea:** Off-policy evaluation (OPE) of execution policies on historical limit-order-book (LOB) data, with an explicit impact model that is only partially identified. (Gap GM-K1 / G-MS-4.)

Clarification: historical data never contain the agent's own orders, so the market's counterfactual response, the impact, cannot be point-identified from the log. The idea is to posit a set of admissible impact models, such as concave propagators whose exponent and decay lie in ranges, and to report each policy's value, such as implementation shortfall, as an interval. Policies are then ranked only where their intervals separate.

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `("off-policy evaluation" OR "offline policy evaluation" OR "counterfactual evaluation") AND (execution OR trading OR "order book" OR "market making")` | 52 | **2409.06514** (k-NN resampling OPE on LOB), **2306.04836** (k-NN OPE method) |
| 2 | arXiv API (sort=submittedDate) | `("offline reinforcement learning" OR "offline RL" OR "batch reinforcement learning") AND ("optimal execution" OR "order execution" OR "trade execution" OR "market making" OR "order book")` | 3 | 2408.02322 (consistent "time travel" replay for market making), 2307.11685 (IJCAI '23, generalisable RL execution from historical data) |
| 3 | arXiv API | `("partial identification" OR "partially identified" OR "sensitivity analysis" OR bounds) AND ("market impact" OR "price impact") AND (policy OR execution OR counterfactual)` | 15 | **2309.02994** (offline learning of propagator models with pessimism), 1207.6423 (adaptive execution, learning impact) |
| 4 | OpenAlex (from 2023-01-01) | `off-policy evaluation optimal execution historical limit order book data market impact` | 7625 (noisy) | 2409.06514, 2511.15262 (RL in queue-reactive models), ABIDES-MARL 2511.02016 |
| 5 | OpenAlex (from 2025-06-01) | `offline reinforcement learning optimal execution historical data price impact pessimism` | 23 | 0 directly (2609.34510, the gap between crypto backtests and live trading, is tangential) |
| 6 | arXiv API (sort=submittedDate) | `("optimal execution" OR "trade execution" OR "order execution" OR "market making") AND ("historical data" OR backtest* OR replay OR "market replay") AND (impact OR counterfactual)` | 5 | 2408.02322, 2306.04836, 2511.15262 |
| 7 | WebSearch (Google-style) | `"off-policy evaluation" execution algorithm "market impact" historical order book counterfactual bounds` | 10 | 2409.06514, 2609.16930 (scenario-conditioned impact from deep LOB forecasters), 2610.38442 (queue-sensitive propagator for passive impact), LOB-Impact 2610.27100 |
| 8 | WebSearch (SSRN) | `site:papers.ssrn.com counterfactual evaluation execution algorithms market impact historical data offline` | 10 | 2510.22206 (ICAIF '25, simulation-based RL execution), 2405.18936 (broker evaluation by intraday cost modelling), 1906.12010 (market replay vs. interactive simulation) |
| 9 | arXiv API (sort=submittedDate) | `("market replay" OR "historical replay" OR backtest OR backtesting) AND ("market impact" OR "price impact") AND (robust OR bounds OR ambiguity OR uncertainty OR "model uncertainty")` | 2 | 0 |
| 10 | OpenAlex (from 2025-06-01) | `execution strategy evaluation historical order book replay impact model uncertainty robust bounds policy value` | 246 | 2607.08291 (robustness under evolving uncertainty in HF market making); the rest is noise |
| 11 | arXiv API (sharper version) | `("off-policy evaluation" OR "policy evaluation") AND ("partial identification" OR "partially identified" OR "sharp bounds" OR "model-based bounds")` | 15 | **2609.13597** (partial identification of FIFO execution from L2), 2404.00099 (NeurIPS '24, sharp OPE in robust MDPs), 2305.11812 (OPE beyond overlap via partial identification), 2002.04518 (confounding-robust OPE) |
| 12 | arXiv API (sort=submittedDate, sharper version) | `(execution OR liquidation) AND ("model uncertainty" OR misspecification OR ambiguity OR robust) AND (propagator OR "transient impact" OR "impact decay")` | 197 (noise) | 0 |

Sources: arXiv API, OpenAlex, WebSearch (Google-style and SSRN). Semantic Scholar returned HTTP 429 earlier in this batch and was skipped. There are 12 queries, 6 of them restricted to recent work.

## Citation traversal
- **2409.06514** (Giegrich, Oomen, Reisinger, *LOB Simulation and Trade Evaluation with k-NN Resampling*)
  - *Backward refs (41):* impact literature (Tóth et al. PRX 2011, Handbook of Price Impact Modeling, Bouchaud's limit-order impact), queue-reactive and Hawkes LOB models, ABIDES, and OPE (Thomas and Brunskill ICML 2019, "Combining Parametric and Nonparametric Models for OPE"; their own 2306.04836). No impact-ambiguity or bounds paper.
  - *Forward cites (1):* a 2026 book chapter, "Beyond Backtests: Evaluating ML Strategies Under Real Market Constraints" (IGI). Title-level only, and not closer.
- **2309.02994** (Neuman, Stockinger, Zhang, *Offline Learning Approach to Propagator Models*)
  - *Forward cites (14):* "Statistical learning with sublinear regret of propagator models" (Ann. Appl. Probab. 2026), "Optimal Execution with Passive Market Impact" (SSRN 2026), "Nonparametric Estimation of Self- and Cross-Impact" (SSRN 2025), "Trading with Concave Price Impact and Impact Decay" (Operations Research 2025), and in-context operator networks for execution. All of them estimate impact or design optimal control. None evaluates arbitrary (e.g. RL) policies on historical LOB replay with impact ambiguity.
- **2609.13597** (Danait, Zamora, Boier; forward cites: 0)
  - The closest paper in spirit. It treats queue-allocation ambiguity in L2 data as partial identification and shows policy choice changes. Its *Limitations* section states: "Shadow policies also assume zero latency, fees, rebates, **endogenous market impact**…", and its evaluations are "price-taking counterfactuals". That is exactly the piece this idea adds.

## Closest prior work
- [Same Book, Different Fills: Partial Identification of FIFO Execution from Aggregate Order Books](https://arxiv.org/abs/2609.13597) (arXiv preprint, 2026)
  - *What it does:* Bounds the fills and implementation shortfall of execution policies over market-by-order histories that are compatible with observed L2 data (Tokyo Stock Exchange, proprietary LSEG data).
  - *How it differs:* Price-taking with no endogenous impact, and the ambiguity is about queue position only. It is not an OPE estimator, and it uses non-public data.
- [Limit Order Book Simulation and Trade Evaluation with K-Nearest-Neighbor Resampling](https://arxiv.org/abs/2409.06514) (arXiv preprint, 2024)
  - *What it does:* Uses k-NN resampling, an OPE method, on historical LOB data to simulate the market with a trading agent and to evaluate or calibrate liquidation strategies. Impact emerges and matches the literature.
  - *How it differs:* Point estimates. Impact is implicit in the nearest-neighbour transitions, and there is no identification analysis or bounds over impact models.
- [K-Nearest-Neighbor Resampling for Off-Policy Evaluation in Stochastic Control](https://arxiv.org/abs/2306.04836) (arXiv preprint, 2023)
  - *What it does:* The underlying OPE method, with convergence guarantees, illustrated on trading.
  - *How it differs:* A generic estimator, with no impact ambiguity.
- [An Offline Learning Approach to Propagator Models](https://arxiv.org/abs/2309.02994) (arXiv preprint, 2023)
  - *What it does:* Estimates a transient-impact propagator from offline data with confidence sets and designs *pessimistic* liquidation strategies.
  - *How it differs:* It designs a strategy inside a parametric model. It does not evaluate given policies (e.g. RL agents) against replayed LOB data, and it has no LOB state or queue dynamics.
- [Efficient and Sharp Off-Policy Evaluation in Robust Markov Decision Processes](https://arxiv.org/abs/2404.00099) (NeurIPS 2024, per arXiv comment)
  - *What it does:* Sharp OPE bounds when transitions lie in an uncertainty set around the nominal model.
  - *How it differs:* Generic (non-finance) uncertainty sets. This is the machinery to borrow, with the impact class as the uncertainty set.

- *To check before committing:* "The Queue Is Not in the Data: Sharp Identification of Counterfactual Execution" (M. Bafarassat, SSRN 2026, [doi:10.2139/ssrn.7299999](https://doi.org/10.2139/ssrn.7299999)).
  - *Verification:* title, author and year confirmed via OpenAlex. It turned up while screening `lob-conformal-quoting`, as a forward citation of 2306.05479.
  - *Status:* the abstract could not be read (OpenAlex has no abstract and the SSRN page fetch failed), so this is title-level only.
  - *Why it matters:* its title suggests sharp (partial) identification of queue-position counterfactuals, which overlaps 2609.13597. If it also bounds endogenous impact, it would push this candidate towards TAKEN.

## Delta statement
The idea is OPE of execution policies on historical LOB replay in which the *endogenous impact* of the agent's orders is only set-identified, through a structured class of concave and decaying propagators. It reports sharp value intervals and robust policy rankings. Existing work instead gives point estimates with implicit impact (2409.06514), bounds over queue position with zero impact (2609.13597), or pessimistic control inside one parametric model (2309.02994).

## Verdict: INCREMENTAL
"OPE of trading strategies on historical LOB data" is taken (2409.06514, 2306.04836). "Partial identification of execution outcomes from LOB data" appeared in September 2026 (2609.13597, from an Oxford group). Combining them with an impact ambiguity set is a real but narrow gap, so the novelty is medium. A reviewer may see it as plugging a robust-MDP OPE estimator (2404.00099) into the k-NN replay of 2409.06514.

**Sharper version (plausibly NOVEL):** Derive sharp bounds on implementation shortfall from replay under two ambiguities, an impact class (a propagator family with exponent and decay ranges) and a queue-allocation class. Then show empirically which published execution-policy rankings (TWAP/VWAP, Almgren–Chriss and RL agents) survive. Validate the bounds' coverage of the truth in a simulator with known impact (JAX-LOB, ABIDES or a queue-reactive model). This turns "which policy is better?" into a robustness certificate. The extra queries #11 and #12 found no paper with the joint impact-plus-queue ambiguity or with coverage validation against a known-impact simulator.

## Feasibility
- **Data:**
  - [LOBSTER](https://vdc.univie.ac.at/data-access/lobster) for NASDAQ message data (sample files public, full data by subscription).
  - [Binance public data](https://github.com/binance/binance-public-data) for crypto trades and depth.
  - Impact-parameter ranges come from published metaorder studies (the square-root law and decay); no proprietary metaorders are needed.
  - Validation simulators: JAX-LOB, ABIDES and queue-reactive models, all open source per the landscape file.
- **Compute:** CPU or one GPU. Replay plus bound optimisation is light.
- **Effort:** about 7 person-months: 1.5 to learn OPE and partial identification, 2 for replay and impact classes, 2 for the bound computation and simulator validation, 1.5 for experiments and writing.
- **Skills gap:** substantial. The work needs robust-MDP and partial-identification theory and microstructure impact models (propagators), which go beyond basic RL and probability. A co-advisor in statistics or operations research would help a lot.
- **[WRDS]:** not needed. TAQ would help for US equities but is optional.
- **Feasibility score: 3/5.** The empirical version is very doable; the theory for "sharp bounds" is the risky part.

## Venue fit
ACM ICAIF is the best fit (2510.22206 and the LOB-impact papers appear there). KDD (applied data science) is plausible for an empirical robustness study of execution backtests. NeurIPS or ICML are possible only if the sharp-bounds result is a genuine methods contribution (a structured uncertainty set with an efficient estimator). ACM EC is unlikely.
