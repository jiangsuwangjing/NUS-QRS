# Resources index

Everything gathered during the search (Dec 2026), split so that each person working on one direction has their own pack.

## Per-direction resource packs (one per researcher)

Each `directions/NN_slug/RESOURCES.md` contains: the reading list and skills in order; the closest-prior-work table;
datasets with links, licences and link-check notes; code repositories; venues and 2027 deadlines; a table of every
paper cited in that direction (title, first author, year, link, which file annotates it); extra papers from that idea's
screening notes; links to the relevant area landscapes; how to keep the literature current; and open checks before
starting.

| # | Direction | Papers cited | Extra from screening | Code repos |
|---|---|---|---|---|
| 01 | [Hedging Reality Check: A Rebuildable Multi-Regime Benchmark and Power Design for Deep vs Classical Option Hedging](../directions/01_hedging-benchmark-power/RESOURCES.md) | 69 | 5 | 0 |
| 02 | [EDGAR-SCG: An Open, Point-in-Time US Customer–Supplier Disclosure Graph from SEC Filings, with a Threshold-Aware Temporal Link-Prediction Benchmark](../directions/02_edgar-supply-chain-graph/RESOURCES.md) | 51 | 11 | 1 |
| 03 | [Do Published Stock-Prediction Models Survive Their Own Test Window? A Post-Selection Audit of the Qlib/CS-Venue Model Zoo](../directions/03_post-publication-survival-audit/RESOURCES.md) | 56 | 3 | 4 |
| 04 | [Where Do Market Simulators Break? A Ground-Truth Benchmark for Per-Summary Misspecification Diagnostics, with an Audit of Daily Financial Agent-Based Models](../directions/04_sbi-misspecified-abm/RESOURCES.md) | 67 | 12 | 3 |
| 05 | [Memorisation Home Bias: Do LLMs Leak More Look-Ahead in Their Home Market and Language? Evidence from Bilingual Hong Kong Disclosures](../directions/05_memorisation-home-bias/RESOURCES.md) | 57 | 20 | 3 |
| 06 | [LOB-WILDS: Cause-Labelled Shifts in Crypto Limit-Order-Book Forecasting, with Tick-Rule Natural Experiments](../directions/06_lob-wilds-natural-shift/RESOURCES.md) | 60 | 5 | 1 |
| 07 | [Does the Graph Matter? A Permutation-and-Equivalence Audit of Relational Stock Prediction](../directions/07_graph-placebo-test/RESOURCES.md) | 64 | 0 | 5 |
| 08 | [Which Paradigm Wins Net of Costs, and Under Which Mandate? A Frozen-Protocol, Power-Planned Benchmark of Decision-Focused, End-to-End, Deep-RL and Classical Portfolios](../directions/08_portfolio-cross-paradigm-bench/RESOURCES.md) | 78 | 1 | 4 |
| 09 | [Toxicity-Budgeted Quoting: Distribution-Free Control of Per-Fill Adverse Selection for Market Makers, Robust to Unobserved Queue Position](../directions/09_adverse-selection-conformal-quoting/RESOURCES.md) | 50 | 8 | 1 |
| 10 | [Hindsight in the Peer Set: Event-Level Tests of Look-Ahead in LLM Firm Similarity with Vintage-Twin Encoders](../directions/10_pit-twin-firm-similarity/RESOURCES.md) | 72 | 4 | 1 |

## Shared resources

| What | Where |
|---|---|
| Area landscapes (state of the art 2023–26, quoted open problems, weaknesses, public data and benchmarks, gaps) | [00_landscape/](../00_landscape/) — paper mentions per area below |
| Merged gap list | [00_landscape/gaps_master.md](../00_landscape/gaps_master.md) |
| All 56 candidate ideas | [01_candidates/candidates.md](../01_candidates/candidates.md) |
| 72 screening notes (search logs, closest work, verdicts) | [02_screening/](../02_screening/) |
| Killed ideas and the papers that killed them | [02_screening/rejected.md](../02_screening/rejected.md) |
| 9 dropped deep dives (full proposals, reviews, bibs) | [02_screening/dropped_deep_dives/](../02_screening/dropped_deep_dives/) |
| Papers from all unselected ideas, grouped by idea | [papers_from_unselected_ideas.md](papers_from_unselected_ideas.md) |
| Literature CLI (arXiv / OpenAlex / Semantic Scholar / Crossref search, citation traversal, full-text grep, citation verification) | [tools/lit.py](../tools/lit.py) — run `python3 -I research_directions/tools/lit.py` for help |
| Subagent briefs used for each phase (reusable for future searches) | [tools/prompts/](../tools/prompts/) |
| Method, rubric and sources | [METHOD.md](../METHOD.md) |

| Area landscape | Paper mentions |
|---|---|
| [asset_pricing](../00_landscape/asset_pricing.md) | 59 |
| [derivatives](../00_landscape/derivatives.md) | 59 |
| [gaps_master](../00_landscape/gaps_master.md) | 2 |
| [generative_simulation](../00_landscape/generative_simulation.md) | 85 |
| [industry_firm](../00_landscape/industry_firm.md) | 72 |
| [llm_agents](../00_landscape/llm_agents.md) | 111 |
| [market_integrity](../00_landscape/market_integrity.md) | 88 |
| [microstructure](../00_landscape/microstructure.md) | 58 |
| [nlp_llm_altdata](../00_landscape/nlp_llm_altdata.md) | 83 |
| [portfolio](../00_landscape/portfolio.md) | 65 |
| [risk](../00_landscape/risk.md) | 81 |
| [stats_methods](../00_landscape/stats_methods.md) | 98 |
| [ts_forecasting](../00_landscape/ts_forecasting.md) | 56 |

Totals across the whole search: 1567 distinct arXiv papers and 427 distinct DOIs, plus 42 GitHub repositories.
