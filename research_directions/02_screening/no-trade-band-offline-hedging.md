# no-trade-band-offline-hedging — Novelty screening

**Idea:** An offline-RL hedger with a learned no-trade band, regularised toward Whalley–Wilmott (WW) and trained on real crypto option quotes (gap GM-E4). The idea is to give a learned hedger a built-in "sit still" bias, so it stops over-trading on real Deribit data, where all deep hedgers so far lose to WW ([2608.29025](https://arxiv.org/abs/2608.29025)). "Offline RL" here means learning from logged real paths (e.g., CQL/IQL or behaviour regularisation toward WW) rather than from a simulator.

## Search log
| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(all:"no-trade" OR all:"no trade region" OR all:"no-transaction" OR all:"hedging band" OR all:"Whalley") AND all:hedging AND (all:neural OR all:"reinforcement learning" OR all:"deep hedging")` | 85 (top 25) | 6 (NTBN 2103.01775; WW-NTBN 2603.29994; BTC study 2608.29025; IV-surface deep hedging 2504.06208; light-data model-free hedging 2505.22836; 2605.21696) |
| 2 | arXiv API | `("offline reinforcement learning" OR "batch reinforcement learning" OR "offline RL" OR "conservative Q-learning" OR "implicit Q-learning" OR "decision transformer") AND (hedging OR option OR derivatives)` | 194 (top 25) | 0 (all generic offline-RL papers; no offline-RL hedging paper) |
| 3 | arXiv API (sort=submittedDate) | `all:hedging AND ("transaction costs" OR "no-trade" OR band) AND (learning OR neural)` | 112 (top 25) | 6 (2611.32790; 2611.10956; 2610.07162; 2608.29025; 2607.25258; 2603.10137) |
| 4 | OpenAlex (from 2023-01-01) | offline reinforcement learning option hedging historical data transaction costs | 205 (top 15) | 1 (Deep hedging 0DTE, JFS 2026); the rest were surveys or generic RL |
| 5 | OpenAlex (from 2025-06-01) | no-transaction band neural network hedging real market data | 498 (top 15) | 3 (2603.29994; 2608.29025; 2603.10137) |
| 6 | WebSearch (Google-style) | offline reinforcement learning option hedging "no-transaction band" OR "no-trade region" historical option quotes | 10 | 3 (2504.06208; 2510.09247; 2601.01709); nothing on offline RL |
| 7 | WebSearch-SSRN | site:papers.ssrn.com deep hedging no-trade band real option data Deribit OR "historical data" offline | 10 | 2 (2608.29025; 2603.29994), both via arXiv; no SSRN-only hit |
| 8 | arXiv API | `all:"empirical deep hedging" OR (ti:hedging AND all:"real data" AND all:"transaction costs" AND all:neural)` | 2 | 2 (2605.21696; 2608.29025) |
| 9 | arXiv API (sharper version) | `("safe policy improvement" OR "residual policy" OR "baseline policy" OR "policy improvement guarantee") AND (hedging OR option AND "transaction costs")` | 2 | 0 |
| 10 | OpenAlex (from 2024-01-01, sharper version) | safe policy improvement over Whalley-Wilmott hedging bootstrap guarantee learned residual band | 1 | 1 (Conformal Trust Control, ICAIF 2026) |
| 11 | arXiv API (sort=submittedDate) | `(Deribit OR "bitcoin options" OR "crypto options") AND hedging` | 9 | 2 (2608.29025; repair risk 2611.00958) |

## Citation traversal
- **Bridging Stochastic Control and Deep Hedging: Structural Priors for No-Transaction Band Networks ([2603.29994](https://arxiv.org/abs/2603.29994))**
  - Backward (17 refs): all classical or base works: Leland 1985, Hodges–Neuberger, Davis et al. 1993, Whalley–Wilmott 1997, Kallsen–Muhle-Karbe, Buehler et al. deep hedging, Imaki et al. NTBN, deep hedging under rough volatility. Nothing closer.
  - Forward (1): Robust Hedging Valuation Adjustment ([2607.25258](https://arxiv.org/abs/2607.25258)). Not closer.
- **Deep Hedging Under Realistic Market Frictions … Bitcoin Options ([2608.29025](https://arxiv.org/abs/2608.29025))**
  - Backward (9 refs): classical only.
  - Forward: none yet.
  - Full text: the authors propose "a learned threshold or gating mechanism" as "a natural next step for future work". They also state that the free Deribit data gives "one real trading day per calendar month", which leaves only 16 test days.
- **Extra hop: forward citations of the No-Transaction Band Network (JFDS 2023 / [2103.01775](https://arxiv.org/abs/2103.01775); 26 citing works).** This hop gave the most important finds:
  - FNUG (ICAIF 2026)
  - No-Transaction Band Action Parameterization in DRL (ENIAC 2026)
  - Distributional Deep Hedging ([2611.26652](https://arxiv.org/abs/2611.26652))
  - Deep Hedging for multiple BTC options (TJSAI 2024, [doi](https://doi.org/10.1527/tjsai.39-4_fin23-h))
  - Rethinking Synthetic Scenario Realism ([2608.20842](https://arxiv.org/abs/2608.20842))
- **FNUG's backward refs (27):** these led to Empirical deep hedging ([QF 2022](https://doi.org/10.1080/14697688.2022.2136037)), which trains DRL directly on real intraday SPX quotes, and to Learning sequential option hedging models from market data ([JBF 2021](https://doi.org/10.1016/j.jbankfin.2021.106277)).

## Closest prior work
1. [Bridging Stochastic Control and Deep Hedging: Structural Priors for No-Transaction Band Networks](https://arxiv.org/abs/2603.29994) (arXiv preprint, 2026; Arzel & Lehdili)
   - What it does: WW-NTBN, a no-transaction-band network whose half-width starts at the Whalley–Wilmott formula and learns only a residual correction, with a differentiable soft clamp.
   - How it differs: trained and tested only on simulated GBM paths. There are no real quotes and no offline RL. The "learned band regularised toward WW" part of the idea is already this paper.
2. [Deep Hedging Under Realistic Market Frictions: A Regime-Conditional Empirical Study … on Bitcoin Options](https://arxiv.org/abs/2608.29025) (arXiv preprint, 2026; Kumar)
   - What it does: Deribit BTC options, 2020–24. No deep hedger beats WW. The authors blame the lack of a structural no-trade mechanism.
   - How it differs: diagnosis only. It tests no band architecture, and its data is thin (first-of-month days only).
3. [FNUG: Factor-Neutral Update Gating for Anchored Option Hedging](https://doi.org/10.1145/3858063.3858697) (ACM ICAIF, 2026; Zhong, Ouyang, Wu)
   - What it does: a learned hedge update anchored to a least-squares delta-vega hedge and scaled by a trust gate to stop over-trading. Trained and evaluated on real SPX quotes (2018–25) with spreads and costs, using paired moving-block bootstrap tests.
   - How it differs: the anchor is delta-vega, not WW, and the gate is not a no-trade band. The data is SPX, not crypto. Still, "inaction-biased learned hedger on real quotes, with bootstrap tests" is already at ICAIF.
4. [Conformal Trust Control for Learned Sequential Policies under Regime Shift](https://doi.org/10.1145/3858063.3858769) (ACM ICAIF, 2026; Li, Guo, Luk)
   - What it does: anchors a learned hedging residual to a trusted fallback policy and scales it by a conformal-risk-control trust factor. Tested on SPX weekly options across 2018/2020/2022/2024 regimes; zero trust recovers the fallback exactly.
   - How it differs: the fallback is not WW, the data is not crypto, and there is no no-trade band. It already covers the "safe improvement over a classical rule" angle.
5. [No-Transaction Band Action Parameterization in Deep Reinforcement Learning for Option Hedging under Transaction Costs](https://doi.org/10.5753/eniac.2026.31528) (ENIAC, 2026) and [No-Transaction Band Network](https://arxiv.org/abs/2103.01775) (arXiv preprint, 2021; JFDS 2023)
   - What they do: band action spaces for SAC (ENIAC) and for deep hedging (NTBN). They reduce trading, costs and tail risk relative to direct position actions.
   - How they differ: both are simulation studies. The ENIAC paper notes that simple hedging strategies stay competitive.

## Delta statement
None of these papers trains a WW-anchored learned no-trade band on real crypto option episodes, and none tests whether it closes the gap to WW reported in [2608.29025](https://arxiv.org/abs/2608.29025). The delta is a dataset and pipeline change applied to an existing architecture (WW-NTBN). It adds no new method.

## Verdict: INCREMENTAL
- **Every component is published.** WW-anchored band networks exist ([2603.29994](https://arxiv.org/abs/2603.29994)), and band action spaces for RL hedging exist (ENIAC 2026). Anchored, gated learned hedgers trained on real quotes with block-bootstrap tests were accepted at ICAIF 2026 (FNUG; Conformal Trust Control). "Try a learned threshold on the BTC data" is the stated future work of [2608.29025](https://arxiv.org/abs/2608.29025).
- **The offline-RL framing is weak, and a reviewer will attack it.** With no market impact, prices evolve the same way whatever the hedger does, so any policy can be scored exactly on logged paths. Direct policy optimisation on historical paths is therefore enough, as in Empirical deep hedging (QF 2022), FNUG and [2505.22836](https://arxiv.org/abs/2505.22836). CQL/IQL would solve a problem that does not exist here.
- **Sharper version:** I tested "safe policy improvement over WW", where the learned band is deployed only when a certified bound says it beats WW (queries 9–10). Conformal Trust Control (ICAIF 2026) already covers this. A cost-state-conditioned band, with width driven by live Deribit spreads, is a plug-in extension of WW with time-varying λ and is not NOVEL either.
- **Recommendation:** fold this idea into `hedging-reality-check` as one method arm (WW-NTBN trained on real paths) rather than pursue it as its own paper.

## Feasibility
- **Data:**
  - Deribit BTC/ETH options. Free first-of-month snapshots via Tardis ([docs](https://docs.tardis.dev/historical-data-details/deribit)) are too thin on their own: [2608.29025](https://arxiv.org/abs/2608.29025) had only 16 test days.
  - Deribit public trades endpoint ([docs](https://docs.deribit.com/api-reference/market-data/public-get_last_trades_by_currency_and_time.md)): returns `iv`, `mark_price` and `index_price` per trade. How far back it goes for expired instruments still needs checking.
  - SPX alternative: OptionMetrics [WRDS].
- **Compute:** CPU or one consumer GPU is plenty, since the models are small MLPs.
- **Effort:** about 3 person-months.
- **Skills gap:**
  - P&L accounting for Deribit inverse (coin-margined) options is a known pitfall.
  - WW and Leland implementations.
  - Block bootstrap.
  - Offline RL is not needed.
- **Feasibility score: 4/5** (easy to execute; the problem is novelty, not feasibility).

## Venue fit
ACM ICAIF is the only realistic venue, as a short empirical method paper, and it would sit next to FNUG and Conformal Trust Control. It is not strong enough for KDD/NeurIPS on its own.
