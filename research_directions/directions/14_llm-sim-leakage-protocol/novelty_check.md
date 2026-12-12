# Novelty check — llm-sim-leakage-protocol (Phase 4, 2026-12-12)

**Claim checked:** a simulator-level leakage-gap estimand and test for LLM multi-agent market simulators. It has three parts:
- (1) an exact sign-flip permutation test on matched label-swapped replays, run as a difference-in-differences between pre- and post-cutoff windows;
- (2) a DiD across point-in-time (PIT) model vintages, using a clean control window;
- (3) a synthetic or fictitious-asset floor with planted-leak size and power calibration.

It is applied to path, stylized-fact and crowd realism metrics of 3 open simulators. It tests the dissociation hypothesis H1: memory inflates path tracking but not stylized facts.

## Search log
Queries 1–9 are from Phase 3 screening (`02_screening/llm-sim-leakage-protocol.md`). Queries 10–19 were run today.

| # | date | source | query | hits | relevant |
|---|---|---|---|---|---|
| 1 | screening | arXiv API | (LLM) AND ("market simulation" OR "market simulator" OR "multi-agent market") AND (memorization OR leakage OR look-ahead OR contamination OR "knowledge cutoff") | 1 | 0 |
| 2 | screening | arXiv API (by date) | LLM AND (look-ahead OR temporal leakage OR memorization OR knowledge cutoff) AND (anonymiz* OR counterfactual OR masking OR post-cutoff) | 71 | 3, all at agent or forecast level |
| 3 | screening | arXiv API (by date) | LLM AND (agent-based OR multi-agent) AND market simulation AND (stylized facts OR realism OR validation) | 48 | 0 leakage protocols |
| 4 | screening | OpenAlex ≥2024 | LLM agent stock market simulation test set leakage fictional stocks memorization historical replay | 0 | — |
| 5 | screening | OpenAlex ≥2025-06 | LLM market simulator realism look-ahead post-cutoff emergent | 7 | surveys only |
| 6 | screening | WebSearch | LLM multi-agent stock market simulation memorization leakage anonymized tickers counterfactual post-cutoff | 10 | TwinMarket, StockAgent, Profit Mirage, KTD-Fin |
| 7 | screening | WebSearch (ACL) | site:aclanthology.org LLM agents simulate stock market leakage look-ahead | 10 | Look-Ahead-Bench, FinCAD, StockBench |
| 8 | screening | arXiv API | (counterfactual OR perturbed OR renamed OR entity masking) AND financial AND (memorization OR leakage) | 2 | agent or forecast level |
| 9 | screening | Semantic Scholar | LLM market simulation memorization leakage emergent stylized facts | 1 | 0 |
| 10 | **today** | OpenAlex **≥2026-06-01** | LLM agent market simulation memorization leakage stylized facts knowledge cutoff | 4 | 0 (survey 2611.40358; 2602.14233) |
| 11 | **today** | OpenAlex **≥2026-06-01** | large language model agents simulated stock market post-cutoff counterfactual news emergent price dynamics | 3 | 0 |
| 12 | **today** | OpenAlex ≥2025-01 | contamination memorization LLM agent-based simulation validation historical replay | 126 | StockSim 2507.09255 (simulator, no leakage test); KTD-Fin; Beta-not-Alpha; OpenPM; no simulator-level test |
| 13 | **today** | arXiv API (by date) | ("market simulation" OR "market simulator" OR "multi-agent market") AND LLM AND (leakage OR memorization OR contamination OR cutoff) | — | **HTTP 429, not run** |
| 14 | **today** | OpenAlex **≥2026-06-01** | point-in-time language model vintages chronologically consistent agents simulation market | 41 | 0 |
| 15 | **today** | Semantic Scholar | LLM agent market simulator realism memorization post-cutoff | — | **HTTP 429, not run** |
| 16 | **today** | WebSearch | LLM multi-agent stock market simulator memorization knowledge cutoff stylized facts leakage audit 2026 | 10 | none audits simulator stylized facts for leakage |
| 17 | **today** | WebSearch | MarketSim generative agents price tracking post-cutoff / data leakage / training cutoff ICML 2026 | 10 | MarketSim pages; no leakage measurement |
| 18 | **today** | WebSearch | LLM agent-based market simulation fictional assets counterfactual history memorization emergent behaviour test | 10 | Lopez-Lira, ASFM, 2502.15800, 2510.12189; none tests memorisation |
| 19 | **today** | WebSearch (extended, **recent**) | arxiv 2026 LLM market simulation stylized facts agents Nov–Dec 2026 leakage-controlled evaluation simulator | 9 | KTD-Fin, 2609.29701; no simulator-level test |
| 20 | **today** | WebSearch (OpenReview) | site:openreview.net LLM agent financial market simulation data leakage memorization validation emergent | 10 | TwinMarket OpenReview PDF; 2611.37177 (obfuscated futures data, agent level) |

**Sources used:** arXiv API, OpenAlex, Semantic Scholar, WebSearch (general, ACL Anthology, OpenReview), and full text of the subject papers (arXiv HTML for TwinMarket and 2611.19311; the PMLR PDF for MarketSim, read via PDFKit).

## Full-text checks of the subjects
- **MarketSim (PMLR v306 PDF).**
  - §4: "To mitigate the risk of LLM data leakage, we choose three real-world shock events from late 2024 to early 2025."
  - Primary backbone DeepSeek-R1; Qwen3-8B and Llama-3.1-8B are used "for generalizability".
  - Table S3 windows: Oct 21–23 2024 (LMT), Jan 24–28 2025 (DeepSeek), Feb–May 2025 (tariffs, earnings).
  - No measurement of leakage. **This corrects the screening note:** MarketSim *does* mention leakage, but only as a reason for choosing windows.
  - Repo: github.com/tsinghua-fib-lab/MarketSim, which exists (HTTP 200).
- **TwinMarket (arXiv HTML).**
  - §4: agents "powered by GPT-4o", with the simulation running "from 2023-6-15" for five months.
  - App. E.6 lists the safeguards (relative time, neutral identifiers, ablation).
  - App. B.2.3 claims leakage "has a negligible impact" based on the social-interaction ablation.
- **2611.19311.** "Contamination" refers only to cross-agent messages.

## Citation traversal (2 closest papers)
**TwinMarket 2502.01506.**
- *Forward (OpenAlex, 93 citing works, newest 25 read):* 2611.40358 (observability survey), 2611.19299/2611.19311, 2611.08932 (ODD+LLM reproducibility spec), 2610.28981 (Butterfly Effect), 2610.26524 (individual fidelity), MarketSim (ICML 2026), 2602.14233 (bias position paper, ICML 2026), 2609.19705 (robustness of trading schemes).
- None measures memorisation in simulator outputs.
- *Backward:* the screening traversal found only LLM-agent, ABM and social-simulation references; there is no leakage method.

**Lopez-Lira 2504.10789** (used instead of MarketSim, which has no DOI or arXiv id for OpenAlex traversal).
- *Forward (69 citing works, newest 25 read):* 2612.04972 (look-ahead-free Nasdaq-100 forecasts, single model), 2611.40358, ICAIF '26 "Division of Research", 2610.37705, 2506.19806, 2609.19705, CIFEr '26 pseudocode market simulation, 2609.29701, 2606.08285 (execution-realism audit).
- None measures leakage at the simulator level.

**Methodological parent 2608.02985 (TMLR 2026).** Abstract reviewed. It covers per-question backtests and planted-leak twins. Not simulators.

## Closest 3–5 papers
| Paper | What it does | Overlap | Delta |
|---|---|---|---|
| TwinMarket 2502.01506 | A-share LLM simulator | Discusses leakage; masking safeguards | Asserts rather than measures; the ablation targets another component; no test or estimand |
| MarketSim, ICML 2026 | 15k-agent CDA simulator | Chooses windows for leakage; multiple backbones | No measurement; DeepSeek-R1 cutoff undocumented; backbones not tied to cutoffs |
| Temporal Leakage, TMLR 2026 (2608.02985) | Leakage estimators for LLM backtests | Clean-control identification; planted twins | Per-question forecasts; no multi-agent aggregates, label-swap test or stylized-fact dissociation |
| Auditing Future-Memory Use 2610.18602 | Real vs anonymised identity runs for PIT agents | Closest design to Arm 1 | Single agents, choice metrics; no simulator, no permutation DiD across cutoff |
| AlphaLeak, ICAIF 2026 | Blind benchmarks still leak | Masking insufficiency | Agent returns only |

## Verdict: **NOVEL, novelty: medium**
- **Open:** no paper measures how much of an LLM market simulator's realism comes from memory, and no paper tests whether stylized facts or path metrics are leak-sensitive.
- **Reused:** the identification ingredients (clean controls, PIT references, identity anonymisation, planted leaks) all exist in the crowded 2025–26 agent and forecast literature. The novelty is the simulator-level estimand, the exact label-swap DiD test and the H1 dissociation finding, not a new identification idea.
- **New fact vs screening:** MarketSim's full text explicitly considers leakage when choosing its windows. The contribution must therefore be framed as "the first *measurement* and *test*", not "the first to raise the issue".
- **No new threat paper found.** Closest new item: 2610.18602 (single-agent design overlap).
