# llm-sim-leakage-protocol — Novelty screening

**Idea:** A protocol that separates emergent from memorised behaviour in LLM market simulators, using counterfactual or renamed assets and post-cutoff periods. (Gap GM-A5, which is G-GS-3 in `00_landscape/generative_simulation.md`.)
*Clarification:* the target is **simulator-level** realism claims: price-tracking error, stylized facts and crowd dynamics in multi-agent LLM markets such as MarketSim, TwinMarket and StockAgent. It is *not* single-agent trading returns, which belong to G-AG-4 and are very crowded. The protocol would define a "leakage gap": the realism metric on real-history replays minus the same metric on (a) post-cutoff windows, (b) entity- and date-masked replays and (c) counterfactual histories.

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(LLM OR "large language model") AND ("market simulation" OR "market simulator" OR "stock market simulation" OR "multi-agent market") AND (memorization OR leakage OR "look-ahead" OR contamination OR "knowledge cutoff")` | 1 | 0 |
| 2 | arXiv API (sort=submittedDate) | `LLM AND ("look-ahead bias" OR "temporal leakage" OR memorization OR "knowledge cutoff") AND (anonymiz* OR counterfactual OR masking OR "post-cutoff" OR "date shift")` | 71 | 2605.24564 (look-ahead mitigation), 2605.28359 (memory-controlled agent benchmark), 2606.05804 (recall-based cutoff prompting). All agent or forecast level |
| 3 | arXiv API (sort=submittedDate) | `(LLM OR "language model") AND (agent-based OR "multi-agent") AND (stock OR market OR trading) AND (simulation OR simulator) AND ("stylized facts" OR realism OR validation)` | 48 | 2609.34510 (backtest-to-live gap), 2606.29556. No leakage protocol for simulators |
| 4 | OpenAlex (from 2024) | `LLM agent stock market simulation test set leakage fictional stocks memorization historical replay` | 0 | — |
| 5 | OpenAlex (from 2025-06-01) | `large language model market simulator realism look-ahead bias post-cutoff evaluation emergent behavior` | 7 | Surveys only (2510.05533, 2605.19337) |
| 6 | WebSearch (general) | `LLM multi-agent stock market simulation memorization leakage anonymized tickers counterfactual news "post-cutoff" simulator realism` | 10 | Profit Mirage 2510.07920, 2605.28359, **TwinMarket 2502.01506**, **StockAgent 2407.18957**, 2504.14765 |
| 7 | WebSearch-ACL | `site:aclanthology.org LLM agents simulate stock market leakage historical data look-ahead` | 10 | Look-Ahead-Bench 2601.13770, 2605.24564, StockBench 2510.02209 |
| 8 | arXiv API (sort=submittedDate) | `(LLM OR "language model") AND (counterfactual OR perturbed OR "synthetic history" OR renamed OR "entity masking") AND (stock OR financial OR market) AND (memorization OR leakage OR "look-ahead")` | 2 | 2510.07920, 2504.14765 (agent and forecast level) |
| 9 | Semantic Scholar | `LLM market simulation memorization leakage emergent stylized facts` | 1 | 0 (bond-market ABM, 2503.00320) |

## Citation traversal
- **TwinMarket 2502.01506**
  - *Full text:* App. E.6, "Management of Potential Data Leaks", relies on *ad hoc safeguards*:
    - temporal abstraction ("Day N", no year markers);
    - an ablation argument that leakage "has a negligible impact" because social interaction dominates.
  - It does not measure leakage.
  - *Forward cites:* "Beyond Behavioral Accuracy" 2610.26524 (individual-level fidelity, not leakage). Nothing closer.
- **Profit Mirage 2510.07920**
  - *Forward cites (60+), a very crowded agent-level literature:*
    - AlphaLeak, ICAIF 2026 (10.1145/3858063.3858725): "blind" LLM benchmarks still leak.
    - Look-Ahead-Bench 2601.13770.
    - "LLM Trading Agents Earn Beta, Not Alpha" 2611.19530.
    - The EMNLP-Findings 2026 temporal-contamination detection paper.
    - "Auditing Future-Memory Use in Point-in-Time Language Agents" 2610.18602.
    - The Dec 2026 survey 2612.13003.
  - Full-text grep of 2611.11657 and 2612.13003 for "market simulat / TwinMarket / StockAgent / stylized" returned **no hits**. The simulator-level question is untouched.

## Closest prior work
- [TwinMarket: A Scalable Behavioral and Social Simulation for Financial Markets](https://arxiv.org/abs/2502.01506) (arXiv preprint, 2025; Yang et al.)
  - *What it does:* an LLM-agent A-share simulator. It reduces leakage by relative-time abstraction and argues from an ablation that leakage is negligible.
  - *Difference:* there is no quantitative leakage test, no post-cutoff or counterfactual comparison, and no leakage-gap statistic.
- [When AI Meets Finance (StockAgent): Large Language Model-based Stock Trading in Simulated Real-world Environments](https://arxiv.org/abs/2407.18957) (ACM TIST; Zhang et al., 2024)
  - *What it does:* uses anonymised "Stock A/B" to "avoid the test set leakage issue".
  - *Difference:* anonymisation is assumed to work rather than tested. AlphaLeak (ICAIF '26) shows that blind benchmarks still leak.
- [MarketSim: Simulating Stock Markets with Large-Scale Generative Agents](https://proceedings.mlr.press/v306/piao26b.html) (ICML 2026, PMLR 306; Piao et al.; verified via the PMLR page)
  - *What it does:* about 15k LLM agents driven by more than 12k real news, policy and earnings documents, reporting a 3.48% price-tracking MAPE.
  - *Difference:* the abstract does not discuss cutoff or leakage, so its realism claim is exactly what the protocol would audit. The full text was not checked.
- [AlphaLeak: What 'Blind' LLM Trading Benchmarks Still See](https://doi.org/10.1145/3858063.3858725) (ICAIF 2026; Sung et al.)
  - *What it does:* shows that anonymised or blind trading benchmarks still leak.
  - *Difference:* it covers agent returns, not emergent market statistics. It undercuts simple renaming as a remedy, so the protocol must go beyond renaming.
- [Temporal Leakage in LLM Backtesting: Measurement, Validation, and Adjusted Scores](https://arxiv.org/abs/2608.02985) (TMLR 2026; Zhang, Stadie)
  - *What it does:* measures temporal leakage and proposes leakage-adjusted scores for LLM backtests.
  - *Difference:* the methodology (adjusted scores) is transferable, but it is applied to single-model backtests, not multi-agent simulators.

## Delta statement
No paper measures how much of an LLM *market simulator's* reported realism comes from memorised history. That means price tracking, stylized facts and crowd dynamics. The measurement would compare post-cutoff windows, masked replays and counterfactual histories, and give a simulator-level leakage-gap statistic plus a validation protocol.

## Verdict: NOVEL (medium; adjacent field is very crowded)
- **Why NOVEL:** the simulator-level formulation is open. TwinMarket and StockAgent only use ad hoc safeguards, and MarketSim (ICML 2026) does not address leakage in its abstract.
- **Risks:**
  - The agent-level leakage literature exploded in 2026 (AlphaLeak, Look-Ahead-Bench, Beta-not-Alpha, temporal-leakage TMLR, a survey). Reviewers will ask "what is new beyond these?" The answer must be *emergent macro statistics*, not returns.
  - A simulator author group could add a post-cutoff ablation at any time.
- **Sharper version:** *"A leakage-gap audit of three open LLM market simulators. Compare realism metrics on real-history replays against (i) windows after the model's documented cutoff, (ii) entity- and date-masked replays and (iii) counterfactual histories (real news with swapped outcomes, or synthetic price paths). Use open-weight models with known cutoffs at several vintages, so that the leakage gap can be regressed on model vintage."*
  - Requirement (iii) matters because AlphaLeak shows that masking alone is insufficient.

## Feasibility
- **Data:** public.
  - Daily prices via yfinance or Stooq.
  - News from GDELT (https://www.gdeltproject.org) or the public FNSPID financial-news dataset [unverified this pass].
  - Simulators: TwinMarket and Lopez-Lira's framework are described as open source [repos not checked, GitHub blocked here].
  - No WRDS needed.
- **Compute:** a significant risk. Hundreds of agents × days × conditions with 7–8B quantised open models on one consumer GPU is slow, roughly 1–3 GPU-weeks per full condition sweep [rough estimate]. Mitigate with fewer agents, shorter windows, or a small API budget.
- **Effort:** about 5–6 person-months.
- **Skills gap:** moderate. It needs LLM-agent engineering (one LLM course), careful experimental design, and model-vintage bookkeeping.
- **Feasibility score: 3/5**, held back by compute and token cost.

## Venue fit
- **ACL/EMNLP (Findings or main), evaluation-methodology track:** best fit. The adjacent leakage papers landed in EMNLP Findings and TMLR.
- **ICAIF:** strong alternative.
- **KDD:** plausible if framed as an evaluation protocol with released tooling.
