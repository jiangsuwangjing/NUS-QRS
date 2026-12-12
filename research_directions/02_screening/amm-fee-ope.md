# amm-fee-ope — Novelty screening

**Idea:** Off-policy evaluation (OPE) of AMM dynamic-fee policies on logged on-chain swaps, with endogenous arbitrageur response (gap GM-J7).
*Clarification:* the logs are on-chain swap, mint and burn events plus CEX reference prices. The target policies are trader-facing dynamic-fee rules, for example volatility-, size- or LVR-indexed fees. The estimand is LP welfare (fee revenue minus LVR), or per-swap markout, under a counterfactual fee rule. Arbitrageur and noise-trader flow respond to the fee rather than being held fixed.

## Search log

| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API (sort=submittedDate) | `(AMM OR "automated market maker" OR Uniswap OR "decentralized exchange") AND ("dynamic fee" OR "dynamic fees" OR "fee tier" OR "fee policy" OR "optimal fee")` | 18 | 10: Baggiani et al. 2506.02869 and 2603.09669; Campbell et al. 2508.08152; Ghasemlu 2606.21769; Di Nosse & Lillo 2606.23070; **Wang 2607.08525 and 2607.10960**; Ledrov et al. 2609.27937; Lebedeva et al. 2506.03001; Churiwala & Krishnamachari 2211.14977 |
| 2 | arXiv API | `("off-policy" OR "counterfactual evaluation" OR "offline reinforcement learning" OR "doubly robust" OR "importance sampling") AND (AMM OR Uniswap OR DeFi OR "decentralized exchange" OR "liquidity provision" OR blockchain)` | 2 | 0 (DeFi lending-rate RL 2506.00505 is adjacent) |
| 3 | OpenAlex (from 2025-01-01) | `Uniswap v4 hooks dynamic fees empirical evidence liquidity providers arbitrage` | 11 | 2: Campbell et al. (SSRN 5387290); Sadeghi et al. 2609.37963 |
| 4 | OpenAlex (from 2024-01-01) | `fee tier choice Uniswap v3 traders liquidity providers causal empirical loss-versus-rebalancing` | 9 | 2: Sadeghi et al.; Alexander et al. (J. Futures Markets 2025) |
| 5 | WebSearch-SSRN | `site:papers.ssrn.com dynamic fees automated market maker empirical Uniswap v4 hooks OR "Liquidity Book" OR Curve counterfactual fee policy evaluation` | 10 | 4: 2508.08152; 2607.08525; Lehar/Parlour/Zoican 2307.13772; Nutz AMM-fees note |
| 6 | arXiv API (sort=submittedDate) | `("Uniswap v4" OR "Liquidity Book" OR "Trader Joe" OR (hooks AND AMM))` | 7 | 2: Ma et al. 2610.36682 (empirical study of hook-based DEX charges); 2606.21769 |
| 7 | OpenAlex (from 2023-01-01) | `off-policy evaluation exchange fee pricing mechanism logged transactions counterfactual dynamic fee policy` | 526 | 3: Wang 2607.10960; Di Nosse & Lillo (SSRN 6976560); Ai, Simchi-Levi, Zhu (NeurIPS 2024, fee pricing with strategic response, "actions as instruments") |
| 8 | WebSearch-ACM | `site:dl.acm.org automated market maker dynamic fee reinforcement learning OR "off-policy" OR counterfactual Uniswap ICAIF OR KDD OR WWW` | 10 | 2: QLAMMP 2211.14977; Urusov et al. 2505.15338 |
| 9 | OpenAlex (from 2023-01-01), sharper version | `Trader Joe Liquidity Book variable fee volatility accumulator Curve dynamic fee empirical arbitrage` | 1 | 0 new (Di Nosse & Lillo only) |

The searches used 4 kinds of source: arXiv API, OpenAlex, WebSearch restricted to SSRN, and WebSearch restricted to the ACM Digital Library. Queries 1, 3, 6 and 9 were restricted to recent work.

## Citation traversal

- **Wang 2607.08525 (causal protocol-fee effects).**
  - Backward references: staggered-DiD and causal-inference methods (Sun & Abraham, Rambachan & Roth, entropy balancing); Baggiani et al.; Campbell et al.; Bayraktar, Cohen, Nellis, "DEX Specs" mean-field paper (SIAM J. Fin. Math. 2026).
  - Forward citations (2): Wang 2607.10960 and a Research Square paper on routing frictions.
  - Nothing does OPE.
  - Full-text check: the paper states that **"Fixed-fee Uniswap v3 history cannot separate these channels or identify counterfactual trader-facing dynamic-fee rules… within a pool the trader-facing fee never moves, cross-tier contrasts confound the fee with pool fundamentals and router behavior."**
- **Baggiani, Herdegen, Sánchez-Betancourt 2506.02869, forward citations (20).**
  - Found: SAiFE-gym (ICAIF 2026, model-based CL-AMM environments for RL); Chionas et al. 2608.19389 (RL for CL provision); Wang 2607.10960 (closed-loop dynamic-fee DEX simulator); Campbell et al.; three ICBC 2026 impermanent-loss papers.
  - All are model-based or simulation-based. None evaluates fee rules off-policy on logs.

## Closest prior work

1. [Reinforcement Learning for Execution under Dynamic Fees in a Closed-Loop DEX Simulator](https://arxiv.org/abs/2607.10960) (Wen-Ting Wang; arXiv preprint 2026).
   - What it does: argues that "historical data do not identify how order flow would respond: trader-facing fees do not vary, trader types are latent". It therefore builds a closed-loop simulator with fee-sensitive noise flow and closed-form CEX–AMM arbitrage.
   - How it differs: it explicitly chooses simulation *instead of* log-based OPE. This is a direct argument against the candidate as stated.
2. [Causal Effects of Protocol-Fee Changes on Liquidity Provision in Automated Market Makers](https://arxiv.org/abs/2607.08525) (Wen-Ting Wang; arXiv preprint 2026).
   - What it does: a matched event-study DiD around the Uniswap protocol-fee switch (28 Dec 2025), measuring LP-side responses.
   - How it differs: one real policy change and an LP-side estimand. It explicitly says trader-facing dynamic-fee counterfactuals are not identified from v3 logs.
3. [Optimal Fees for Liquidity Provision in Automated Market Makers](https://arxiv.org/abs/2508.08152) (Campbell, Bergault, Milionis, Nutz; arXiv / SSRN 2025).
   - What it does: optimal fee design that trades off arbitrage and noise flow, calibrated to Uniswap data.
   - How it differs: model-based optimisation, not evaluation of arbitrary policies from logs.
4. [Mitigating Adverse Selection in Concentrated Liquidity AMMs with Dynamic Fees: An Agent-Based Model Approach](https://arxiv.org/abs/2606.23070) (Di Nosse & Lillo; arXiv preprint 2026).
   - What it does: an ABM evaluation of dynamic-fee rules in CL-AMMs.
   - How it differs: behaviour parameters are set by hand, with no off-policy estimator.
5. [SAiFE-gym: Model-based Environments for Automated Market Making with Concentrated Liquidity](https://doi.org/10.1145/3858063.3858833) (Chionas et al.; ICAIF 2026).
   - What it does: vectorised CL-AMM simulation environments for RL.
   - How it differs: a simulator rather than a log-based estimator. It could serve as a ground-truth testbed for an OPE study.

Adjacent: [Optimal Dynamic Fees in Automated Market Makers](https://arxiv.org/abs/2506.02869) (Baggiani et al.; arXiv 2025), which uses stochastic control with exogenous flows. Also [Dynamic Service Fee Pricing under Strategic Behavior: Actions as Instruments](https://doi.org/10.52202/079017-1695) (Ai, Simchi-Levi, Zhu; NeurIPS 2024), an online fee-pricing method that uses the fee as an instrument under strategic response and is methodologically reusable.

## Delta statement

No paper estimates the value of counterfactual AMM fee rules from logged on-chain data using OPE or doubly-robust estimators. All current evaluation is stochastic control, ABMs or simulators. The single causal study covers only an LP-side protocol-fee shock. The candidate's novelty is real, but the closest author has argued in print that v3 logs lack the variation (overlap) OPE needs.

## Verdict: NOVEL (with a serious identification caveat; medium novelty)

No OPE or doubly-robust evaluation of AMM fee policies exists in any of the searches. However, as worded ("logged on-chain swaps", implicitly Uniswap v2/v3), the idea fails on **overlap**: the fee within a pool is constant, so any dynamic-fee policy is off-support. Wang (2607.08525, 2607.10960) states this explicitly and switches to simulation. A reviewer will raise this immediately.

**Sharper version (NOVEL; makes the idea identifiable):** *Off-policy evaluation of dynamic-fee rules on AMMs whose fee already varies with state.* The data would be Uniswap v4 dynamic-fee hook pools, Trader Joe Liquidity Book's volatility-accumulator variable fee, or Curve-style dynamic fees. The logging fee is a known, deterministic function of state, so estimate target-policy value with continuous-treatment, kernel-smoothed doubly-robust OPE, plus regression discontinuities at fee-schedule kinks, using short-horizon per-swap outcomes (fee revenue minus a CEX-markout LVR proxy). Validate estimator bias against ground truth in a closed-loop simulator (SAiFE-gym or Wang's simulator).

Extra query 9 and the v4/LB query (6) found no empirical work on these state-dependent fee pools beyond Ma et al.'s study of hook charges, which is a measurement and security study. Remaining risks: thin liquidity in v4 hook pools, and whether long-horizon LP-liquidity response can be handled (probably not; restrict to short-horizon arbitrage response and say so).

## Feasibility

- **Data:**
  - Uniswap v3 and v4 and Trader Joe swap events through public RPC, Google BigQuery public crypto datasets, or Dune.
  - CEX reference prices from Binance public dumps (data.binance.vision).
  - None of these hosts was reachable from this sandbox, so availability is not checked here. All are widely used in the cited papers.
- **Compute:** CPU plus modest GPU for nuisance models (gradient boosting or small MLPs).
- **Effort:** about 6–8 person-months. Event decoding, LVR markouts and v4 hook-fee reconstruction are substantial data engineering.
- **Skills gap:**
  - OPE theory (IPS, DR, continuous-action kernels), AMM mechanics (concentrated liquidity, LVR), and causal inference.
  - The OPE material is new to the student but well documented. CFA L1 does not cover AMMs.
- **Main risk:** the sharper version depends on enough dynamic-fee pools with meaningful volume. Check Dune for v4 dynamic-fee hook volume before committing; this was not checked here.
- **Feasibility score: 2.5/5** (3 if v4 hook volume turns out to be adequate).

## Venue fit

The KDD Applied Data Science track (log-based policy evaluation is a KDD staple, and on-chain data is a novel domain). ICAIF is the most natural venue. WWW (web3 track) is another option. NeurIPS or ICML only with a genuinely new OPE estimator for deterministic, state-indexed logging policies with strategic responders.
