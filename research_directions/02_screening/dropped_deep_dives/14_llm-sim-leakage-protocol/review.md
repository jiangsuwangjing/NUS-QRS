# Phase 5 review — 14 llm-sim-leakage-protocol ("Remembered or Emergent?")

**Reviewer 2. Venue: ACM ICAIF 2027 (secondary: EMNLP 2027 via ARR). Date: 2026-12-13.**
**Verdict: no killing paper found. Score 5/10, Weak reject as written; Weak accept is reachable with the changes below.**

## Summary
The proposal defines a simulator-level "leakage gap" Λ for LLM multi-agent market simulators and estimates it in three arms:
- (1) a label-swap sign-flip permutation test on matched entity pairs, with a pre/post-cutoff difference-in-differences;
- (2) a DiD across point-in-time model vintages (DatedGPT, ChronoGPT);
- (3) a fictitious-asset or bootstrapped-path floor.

It calibrates size and power with planted oracle leaks and tests H1: memory inflates path metrics but not stylized facts. It applies the protocol to the Lopez-Lira simulator, TwinMarket and MarketSim, with StockAgent optional.

The question is good and, as far as I can find, open. As written, though, the main test has a confound that the proposed DiD does not clearly remove. The planted-leak calibration targets the wrong channel. One of the two headline subjects (TwinMarket) cannot run the main arm. The scope is too large for one undergraduate in about 7 months.

## Novelty attack

### Search log (independent of novelty_check.md; 2026-12-13)
| # | Source | Query / action | Result |
|---|---|---|---|
| 1 | WebSearch | LLM agent-based market simulation memorization "knowledge cutoff" stylized facts emerge or remembered 2026 | No test of stylized facts against memory. Hits: 2504.10789, 2504.14765, 2602.07023, 2608.11215 |
| 2 | WebSearch | generative agent simulation data contamination historical replay counterfactual entity swap memorization multi-agent | HumanStudy-Bench 2602.00685 and FutureSim 2605.15188 (other domains). Nothing on markets |
| 3 | WebSearch (extended) | arxiv 2026 "market simulation" LLM agents leakage memorization fictitious counterfactual news simulator validity | **2611.22177**, **2610.39939**, 2605.19337, 2609.19705 |
| 4 | WebSearch (extended) | "MarketSim" OR "TwinMarket" leakage audit / re-evaluation 2026 | No independent audit. TwinMarket is in **NeurIPS 2025** proceedings |
| 5 | WebSearch | LLM ABM look-ahead post-cutoff replay EconAgent memorization test | 2601.07992 ("fake date" prompt test, macro forecasts), 2512.23847 |
| 6 | arXiv search UI (newest first) | market simulation LLM memorization | Nothing relevant (2608.30110 is nowcasting) |
| 7 | arXiv search UI | simulator LLM agents look-ahead | Nothing relevant |
| 8 | arXiv search UI | multi-agent market simulation contamination / stylized facts LLM agents leakage | 0 hits |
| 9 | arXiv search UI | LLM market simulation knowledge cutoff; agent-based market simulation LLM validation | Nothing relevant (2606.29556 persona-bot Monte Carlo, no leakage) |
| 10 | arXiv search UI | generative agents stock market simulation (25 newest) | 2610.27100 (LOB-Impact, not LLM), 2607.27063 (non-LLM ABM). No leakage test |
| 11 | arXiv search UI | anonymized ticker LLM memorization | 2605.28359 (KTD-Fin, already cited), **2603.17692** |
| 12 | arXiv search UI | LLM simulation training data leakage historical events; LLM social simulation memorization | Nothing relevant |
| — | OpenAlex via lit.py | 6 queries | **HTTP 429 / empty JSON, not run.** Semantic Scholar not tried, because it is rate-limited |
| — | Forward citations | TwinMarket and MarketSim via WebSearch (#4). The proposal's own OpenAlex traversal is in novelty_check.md | No simulator leakage audit found |

Every id below was verified from its fetched arxiv.org/abs page (title, authors, date).

### Findings: new neighbours the proposal does not cite
1. **Wang, J., "The Only Edge Was Memorized in Training: LLM Trading Agents Around Earnings and Bad News"** (arXiv 2611.22177, 17 Nov 2026).
   - Every decision is run with and without the stock name. Given only ticker and dates, a GPT model calls announcement direction 59.2% of the time before its cutoff and 53.3% after.
   - This is agent level, not simulator level, so it does not kill the idea. It does two things to the proposal:
     - (a) a name on/off contrast with a pre/post-cutoff split already exists for single agents, so the label-swap DiD is a port, not a new identification idea;
     - (b) it gives an **effect-size prior**: about 6 percentage points of directional memory for a frontier model. That should drive the power analysis. For 8B and 1.3B models the effect is probably smaller.
2. **Lee et al., "Can LLMs Ignore What They Know? Measuring Knowledge Leakage in Persona-Based User Simulation"** (arXiv 2610.39939, 29 Oct 2026).
   - Pairs real items with fabricated twins matched in surface form and treats the paired difference as a leakage contrast in *simulation* outputs.
   - This is the closest *methodological* prior for "paired twin contrast as a leakage estimand in LLM simulation". The proposal must cite it and set itself apart: market domain, aggregate emergent metrics, multi-agent interaction.
3. **Jeon & Lee, "Can Blindfolded LLMs Still Trade? An Anonymization-First Framework for Portfolio Optimization"** (arXiv 2603.17692, Mar 2026). Another agent-level anonymisation study, for the related-work table.
4. **Ye, "Auditing Future-Memory Use in Point-in-Time Language Agents"** (arXiv 2610.18602; the known neighbour).
   - It already uses **paired real-versus-anonymised identity runs with max-T sign-flip p-values**, and finds that memory did *not* move behaviour as predicted.
   - So "exact sign-flip test on real vs anonymised labels" is not new as a test. The only new elements are the unit (a simulator run) and the metric families (path, stylized facts, crowd).
5. TwinMarket is **NeurIPS 2025** (proceedings.neurips.cc page title confirmed). related_work.md lists it as "arXiv preprint". Fix this; it also strengthens the motivation.

**Novelty verdict:** not killed. No paper measures memory in LLM market-*simulator* outputs or tests whether stylized facts are leak-sensitive.
- But every ingredient is now published in an adjacent unit: name on/off with a cutoff split (2611.22177), real/anonymised sign-flip (2610.18602), real/fabricated twins in simulation (2610.39939), clean-control DiD and planted twins (2608.02985).
- Novelty is **medium-low**. The paper's selling point must be the *finding* (H1 dissociation plus an audit that changes a published claim), not the test.

## Evaluation attack
1. **The label-swap arm is confounded by incoherence, not just by memory (the main flaw).**
   - The swapped replay feeds j's inputs under i's name. j's real news names j's products, executives and competitors.
   - Either (a) the agents see "Company i" alongside news about j, which is out of distribution, or (b) you rewrite entity mentions, which is a lossy NLP step that leaves residue (AlphaLeak and 2504.14765 show re-identification).
   - Both make the swapped arm worse for reasons unrelated to memory, so D_p > 0 under "no memory". The sign-flip test is then exact for the wrong null.
   - The pre/post-cutoff DiD removes this only if the incoherence penalty is the same across eras. But pre-cutoff windows use FNSPID news (≤2023) and post-cutoff windows use Finnhub/GDELT (2025–26): different sources, styles and densities. Era, news source and memory are therefore collinear.
   - *Required:* use the same news source in both eras (Finnhub/GDELT can be pulled for 2019–2023), and add a **swap-within-post-cutoff placebo** that measures the incoherence penalty directly.
2. **TwinMarket cannot run Arm 1.** Its released `data/stock_profile.csv` contains 10 synthetic sector indices (TLEI, MEI, FSEI, …), one per sector, already with invented tickers.
   - There are no same-sector matched entities to swap, and labels are not the memory channel. The channels are dates and news content (`sorted_impact_news.pkl`), and the trading calendar runs 2022-12 to 2025-01.
   - For TwinMarket the only workable designs are date shifting, news-content counterfactuals and the vintage ladder. Re-scope it explicitly.
3. **The planted leak calibrates the wrong channel.**
   - Pasting the true future close path into d% of prompts is a context leak that any path metric will detect at tiny d. Power curves built on it will overstate power against real *parametric* memory, which is fuzzy (direction or a headline, about 6pp per 2611.22177).
   - *Required:* plant memory **in the weights**. QLoRA-fine-tune the 1–8B backbone on synthetic news and outcome text about fictitious firms or events at controlled exposure counts, then run the simulator on those events. This fits one consumer GPU, gives a realistic dose–response, and is the strongest novel methodological piece the paper could have.
4. **Path metrics are dominated by anchoring, so Λ may be unidentifiable from noise.**
   - MarketSim is built on ABIDES. The repo shows 12k noise agents, value, momentum and market-maker agents, and an `LLMChangedOracle` that sets the fundamental from LLM output plus real opening prices.
   - Over 1–10-day windows, a 3.48% MAPE is roughly what a no-change path achieves for large caps. Any memory signal passes through one LLM-set fundamental and is diluted by thousands of non-LLM agents.
   - The naive and GARCH baselines are right. Additionally, report Λ **as a fraction of skill over no-change**, and run the planted (weight) leak *through the full simulator*, not on the LLM alone.
5. **Statistical units.**
   - The DiD compares 6 pre-cutoff with 6 post-cutoff windows. The effective sample size for the era contrast is 12 clusters, not 100+ pairs.
   - Permuting pairs across strata ignores shared window shocks. Use window-level (cluster) randomisation inference, or wild cluster bootstrap with 12 clusters, and state the minimum achievable p.
   - Holm "across metrics" plus BH "across the grid" plus three arms plus four simulators plus several models means a large number of tests. Pre-register **one primary contrast** (path MAPE vs kurtosis/ACF on one simulator and one model) and treat the rest as exploratory.
6. **Vintage ladder (Arm 2) is likely null by construction.**
   - 1.3B PIT models trained on limited corpora are unlikely to memorise stock-specific 5–10-day paths, and they can barely act as agents (the proposal admits this).
   - A null Λ_DiD here is uninformative: no memory and no capability look the same.
   - The capability bracket also assumes additive capability gains across windows. Demote Arm 2 to an appendix or drop it.
7. **Cutoffs.** Qwen3-8B's empirical cutoff via FinCutBench-style probes adds a generated regressor. Propagate its uncertainty, or exclude Qwen3 from causal claims.
8. Survivorship and transaction costs are not relevant here, since there is no strategy. Regime: all post-cutoff windows fall in 2025–26 (tariff shock, DeepSeek), which are high-volatility, news-dense regimes unlike the pre-2023 windows. This is another era confound. Match windows on realised volatility and news density.

## Feasibility attack
- **Data (checked with curl, 2026-12-13).** All seven links return HTTP 200: the GitHub repos for Lopez-Lira, TwinMarket and MarketSim, `datedgpt/*-instruct` (all 12 vintages 2013–2024 exist, about 1.35B parameters, **no licence field** in the HF API), ChronoGPT-instruct 1999–2024, and FNSPID.
  - MarketSim ships `Data/` for its own scenarios and `llm_cache.json`, and needs a DeepSeek API key by default. Its default scale (15k agents, nanosecond CDA) is CPU-heavy. Running at reduced scale means auditing a different simulator from the published one.
  - TwinMarket ships its data (news pkl, 1000-user db). The data is usable, but see Evaluation point 2.
- **Compute.** Roughly 2,000 small runs plus 600 8B runs is plausible on one 4090 *if* runs are about 15 minutes. That figure is unbenchmarked.
  - MarketSim at faithful scale, or TwinMarket at 1,000 agents × 5 months, will not fit. Reduced-scale ports weaken the "audit of published claims" story, which is the paper's main hook.
- **Scope.** There are 3 arms × 3–4 simulators × 5 models, plus pre-registration, a package and two venues, for a solo undergraduate in M1–M8 who must also learn randomisation inference and DiD. This is over-scoped by about 2×. The profile (basic probability) can handle sign-flip tests, but cluster-level inference and TOST across a grid need supervision.
- **Theory.** No proofs are required, which suits the profile.

## Score & recommendation
| Criterion | Assessment |
|---|---|
| Novelty | Medium-low. The unit and the H1 finding are new; every test ingredient exists in adjacent work (2610.18602, 2611.22177, 2610.39939, 2608.02985) |
| Soundness | Main arm confounded (incoherence × era × news source). Planted-leak calibration targets the wrong channel |
| Significance | Good if a published claim (MarketSim path tracking) moves materially. Weak if the result is "Λ≈0 with wide CIs" |
| Feasibility | Doable only after cutting scope (one or two simulators, drop Arm 2) |
| Venue fit | ICAIF: good. EMNLP/ARR: weak, because there is no language-side contribution unless the entity-rewriting and weight-planting pieces become the core |

**Score: 5/10, Weak reject (as proposed).** With changes 1–3 below this becomes a credible ICAIF Weak accept (6–7).

## Required changes (ranked)
1. **Replace the oracle-prompt planted leak with a weight-level planted memory.** QLoRA-fine-tune the backbone on synthetic news and outcomes for fictitious events at controlled exposure counts, and run it through the full simulator. Use this both to calibrate power realistically (set the prior from 2611.22177's ~6pp) and as the paper's main methodological novelty.
2. **Fix the label-swap identification.**
   - Use one news source across eras.
   - Add a post-cutoff swap placebo to measure the incoherence penalty.
   - Do the inference at the window or cluster level and pre-register one primary contrast.
   - Drop Arm 1 for TwinMarket, which has synthetic sector indices, and use date or news counterfactuals there.
3. **Cut scope and update related work.**
   - Lopez-Lira sim (fictitious floor plus planted memory) plus MarketSim at its own released scenarios as the one "published claim" audit. Demote the vintage ladder to an appendix.
   - Cite and set the work apart from 2611.22177, 2610.39939, 2603.17692 and 2610.18602's sign-flip design.
   - Correct TwinMarket's venue to NeurIPS 2025.

## Author response

*Lead (2026-12-13):* No point-by-point revision was made. In Phase 6 this direction was re-scored at 23.5/37.5 after this review and was **not selected** for the final 10 (see `research_directions/03_selection/scores.md`). The reviewer's points are accepted as the main reasons; the folder was moved to `02_screening/dropped_deep_dives/` and kept as a record.
