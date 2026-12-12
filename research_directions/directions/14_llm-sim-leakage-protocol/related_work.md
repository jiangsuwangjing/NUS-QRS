# Related work — llm-sim-leakage-protocol (14)

All entries were verified on 2026-12-12 from fetched arxiv.org/abs pages (the arXiv API returned 429), from `lit.py verify` (Crossref), or from the PMLR page or PDF. Venues come from the arXiv comment field, Crossref or the publisher page. "arXiv preprint" means no venue was found. ★ marks the closest papers from screening.

## A. LLM multi-agent market simulators (the subjects of the audit)
1. ★ [TwinMarket: A Scalable Behavioral and Social Simulation for Financial Markets](https://arxiv.org/abs/2502.01506) (arXiv preprint, 2025; Yang et al.)
   - *What it does:* simulates BDI-driven LLM investors on a social network in the A-share market. The main validation uses GPT-4o agents from 2023-06-15 for five months.
   - *Leakage handling:* App. E.6 manages leakage with relative time and neutral identifiers. It argues from a social-interaction ablation that leakage "has a negligible impact".
   - *Relation:* primary subject. Its safeguards become treatments that we evaluate. MIT-licensed code.
2. ★ [MarketSim: Simulating Stock Markets with Large-Scale Generative Agents](https://proceedings.mlr.press/v306/piao26b.html) (ICML 2026, PMLR 306; Piao et al.)
   - *What it does:* runs more than 15k agents in a nanosecond-resolution continuous double auction, with 3 shock scenarios (Oct 2024 – May 2025), 5 stylized facts and 5 price metrics.
   - *Leakage handling:* chooses windows "to mitigate the risk of LLM data leakage" (full text §4). DeepSeek-R1 is the main backbone; Qwen3-8B and Llama-3.1-8B are generalisation variants.
   - *Relation:* replication target. Its window-choice argument is what our test checks.
3. ★ [When AI Meets Finance (StockAgent): Large Language Model-based Stock Trading in Simulated Real-world Environments](https://arxiv.org/abs/2407.18957) (ACM TIST, 2024; Zhang et al.)
   - *What it does:* an LLM-agent trading simulator with anonymised stocks "to avoid test set leakage".
   - *Relation:* an example of untested anonymisation. Optional fourth subject.
4. [Can Large Language Models Trade? Testing Financial Theories with LLM Agents in Market Simulations](https://arxiv.org/abs/2504.10789) (arXiv preprint, 2025; Lopez-Lira)
   - *What it does:* an open order-book simulator with heterogeneous LLM traders and a fictitious dividend asset.
   - *Relation:* first testbed. Its fictitious asset is our no-memory floor (Arm 3a).
5. [Simulating Financial Market via Large Language Model based Agents](https://arxiv.org/abs/2406.19966) (arXiv preprint, 2024; Gao et al.; ASFM)
   - *What it does:* LLM agents with a real order-matching system that reproduce market principles.
   - *Relation:* another simulator whose realism claims could be audited.
6. [Agent-Based Simulation of a Financial Market with Large Language Models](https://arxiv.org/abs/2510.12189) (arXiv preprint, 2025; Hashimoto et al.)
   - *What it does:* an LLM ABM whose agents show loss aversion and path dependence, and that preserves stylized facts.
   - *Relation:* evidence that stylized facts are the standard realism yardstick (H1 targets them).
7. [StockSim: A Dual-Mode Order-Level Simulator for Evaluating Multi-Agent LLMs in Financial Markets](https://arxiv.org/abs/2507.09255) (arXiv preprint, 2025; Papadakis et al.)
   - *What it does:* an order-level simulator for evaluating LLM agents.
   - *Relation:* possible additional subject; it does not measure leakage.
8. [Shared Perception, Individual Decisions: A Controllable and Scalable Financial Market Simulation](https://arxiv.org/abs/2611.18613) (arXiv preprint, 2026; Cao et al.; SUM)
   - *What it does:* separates LLM perception from utility-based decisions.
   - *Relation:* a hybrid design. Under our protocol its leakage would enter only through the perception channel, which makes for a useful contrast.
9. [Why Better Models Can Create Riskier Systems: Evidence from LLM Agents in Financial Markets](https://arxiv.org/abs/2609.04373) (arXiv preprint, 2026; Ross, So, De Simone, Pozniak, Lo)
   - *What it does:* shows that more capable LLM traders behave in a more correlated way.
   - *Relation:* a crowd-metric claim (correlation) that the protocol can audit for leakage.
10. [Macro Control and Capability Evaluation of Black-Box World Models: A Two-Regime Framework for LLM-Agent Markets](https://arxiv.org/abs/2611.19311) (arXiv preprint, 2026; Niu et al.)
    - *What it does:* evaluates LLM-agent markets in two regimes (DeepSeek-Chat agents).
    - *Relation:* an evaluation framework for simulators. Its full text mentions "contamination" only for cross-agent messages, not for pretraining leakage.

## B. Validity of LLM social and market simulation
11. [LLM-Based Social Simulations Require a Boundary](https://arxiv.org/abs/2506.19806) (ICML 2026 Position; Wu et al.)
    - *What it does:* argues that validation depth falls short, and identifies the "average persona" problem.
    - *Relation:* ML-side motivation; our test is a concrete validation tool.
12. [The Butterfly Effect in LLM Social Simulations: From Architecture Sensitivity to Robustness Audits](https://arxiv.org/abs/2610.28981) (arXiv preprint, 2026; Ye et al.)
    - *What it does:* shows that simulation outcomes are sensitive to unaudited design choices.
    - *Relation:* a sister audit, for sensitivity rather than memory.
13. [Beyond Behavioral Accuracy: Evaluating Individual-Level Fidelity in LLM Investor Simulation](https://arxiv.org/abs/2610.26524) (arXiv preprint, 2026; He et al.)
    - *What it does:* measures individual-level fidelity of simulated investors.
    - *Relation:* the closest forward citation of TwinMarket. It does not address leakage.
14. [LLM Agents Do Not Replicate Human Market Traders: Evidence From Experimental Finance](https://arxiv.org/abs/2502.15800) (arXiv preprint, 2025; Henning et al.)
    - *What it does:* runs lab-style asset markets with no real history and compares LLM agents with human traders.
    - *Relation:* shows that fictitious-asset markets are a leak-free benchmark design (Arm 3).

## C. Leakage and look-ahead in LLM financial agents (agent level; crowded)
15. ★ [AlphaLeak: What 'Blind' LLM Trading Benchmarks Still See](https://doi.org/10.1145/3858063.3858725) (ICAIF 2026; Sung et al.)
    - *What it does:* shows that anonymised or blind benchmarks still leak.
    - *Relation:* the reason masking is a treatment to evaluate, not a remedy.
16. [Profit Mirage: Revisiting Information Leakage in LLM-based Financial Agents](https://arxiv.org/abs/2510.07920) (arXiv preprint, 2025; Li et al.)
    - *What it does:* shows that agent returns vanish after the knowledge cutoff, and introduces FinLake-Bench.
    - *Relation:* the agent-level analogue of our question.
17. [From Knowing to Doing: A Memory-Controlled Benchmark for LLM Trading Agents on Stock Markets](https://arxiv.org/abs/2605.28359) (arXiv preprint, 2026; Zhu et al.; KTD-Fin)
    - *What it does:* data-side masking and Barra attribution, CSI300 2024–26.
    - *Relation:* a masking protocol for single agents.
18. [LLM Trading Agents Earn Beta, Not Alpha: A Look-Ahead-Free Benchmark](https://arxiv.org/abs/2611.19530) (arXiv preprint, 2026; Wang)
    - *What it does:* a look-ahead-free agent benchmark.
    - *Relation:* agent level, returns only.
19. [Look-Ahead-Bench: a Standardized Benchmark of Look-ahead Bias in Point-in-Time LLMs for Finance](https://arxiv.org/abs/2601.13770) (arXiv preprint, 2026; Benhenda)
    - *What it does:* benchmarks look-ahead bias in PIT LLMs.
    - *Relation:* a forecast-level benchmark.
20. [Auditing Future-Memory Use in Point-in-Time Language Agents](https://arxiv.org/abs/2610.18602) (arXiv preprint, 2026; Ye)
    - *What it does:* uses closed-book recall probes and real vs anonymised identity runs. It finds that recalled future facts did not shift agent choices in the predicted direction.
    - *Relation:* the closest *design* to our label-swap arm, but for single agents and choices. Its null-ish result is a caution: memory may not translate into behaviour. Our test lets the data decide.
21. [Short Windows, Unmodelled Costs, Unknown Cutoffs: A Pre-Registered Evidence Audit of 91 LLM Trading Papers](https://arxiv.org/abs/2611.18934) (arXiv preprint, 2026; Zhang)
    - *What it does:* finds that 98% of at-risk papers have no leakage control.
    - *Relation:* motivation; simulator papers are outside its scope.

## D. Measuring memorisation and temporal leakage (methods we build on)
22. ★ [Temporal Leakage in LLM Backtesting: Measurement, Validation, and Adjusted Scores](https://arxiv.org/abs/2608.02985) (TMLR 2026; Zhang & Stadie)
    - *What it does:* proves that pre/post-cutoff comparison is uninformative, uses a known cutoff plus a matched clean control, and validates with planted-leakage twins.
    - *Relation:* methodological parent of our vintage-DiD arm and planted-leak calibration.
23. [The Memorization Problem: Can We Trust LLMs' Economic Forecasts?](https://arxiv.org/abs/2504.14765) (arXiv preprint, 2025; Lopez-Lira, Tang, Zhu)
    - *What it does:* exact recall of pre-cutoff market data; masking fails.
    - *Relation:* the reason memory can enter simulators.
24. [Reading or Remembering? Measuring Temporal Contamination in Language Models](https://arxiv.org/abs/2611.21554) (arXiv preprint, 2026; V, R., Senthilkumar)
    - *What it does:* compares modern models with chronologically consistent ones, using exact counts in an open pretraining corpus.
    - *Relation:* the source of our PIT-reference and corpus-count ideas. It covers FOMC forecasting, not simulators.
25. [Detecting Lookahead Bias in LLM Forecasts](https://arxiv.org/abs/2512.23847) (arXiv preprint, 2025; Gao, Jiang, Yan)
    - *What it does:* the LAP statistic.
    - *Relation:* an alternative per-item memory score that could serve as a dose variable.
26. [LLMs Don't Know What They Know: Benchmarking Temporal Self-Knowledge for Financial Backtesting](https://arxiv.org/abs/2611.06808) (arXiv preprint, 2026; Qian et al.)
    - *What it does:* shows that self-reported cutoffs are unreliable.
    - *Relation:* why we never use self-reported cutoffs.
27. [FinCutBench: A Continually Updated Benchmark for Measuring the Temporal Boundaries of LLM Financial Knowledge](https://arxiv.org/abs/2611.11588) (arXiv preprint, 2026; Li et al.)
    - *What it does:* estimates a model's empirical financial knowledge boundary.
    - *Relation:* the method for estimating Qwen3-8B's undocumented cutoff.
28. [Can Prompts Rewind Time for LLMs? Evaluating the Effectiveness of Prompted Knowledge Cutoffs](https://arxiv.org/abs/2510.02340) (EMNLP 2025; Gao et al.)
    - *What it does:* shows that "as-of" prompts fail on causally related knowledge.
    - *Relation:* rules out prompt-based fixes as a control.
29. [MemGuard-Alpha: Limits of Membership Inference for Detecting and Filtering Memorization-Contaminated Signals in LLM-Based Financial Forecasting](https://arxiv.org/abs/2603.26797) (arXiv preprint, 2026; Roy & Roy)
    - *What it does:* finds membership inference near chance.
    - *Relation:* why we use behavioural contrasts rather than MIA.
30. [Look-Ahead Bias and Point-in-Time Modeling in LLM-Based Financial Forecasting: A Survey](https://arxiv.org/abs/2612.13003) (arXiv preprint, Dec 2026; Wu & Yang)
    - *What it does:* surveys the field and lists open questions.
    - *Relation:* it does not mention market simulators, which confirms the gap.

## E. Point-in-time models and corpus tools (infrastructure)
31. [Chronologically Consistent Large Language Models](https://arxiv.org/abs/2502.21206) (arXiv preprint, 2025; He, Lv, Manela, Wu)
    - *What it does:* ChronoBERT and ChronoGPT with annual vintages; instruct checkpoints are on Hugging Face (manelalab).
    - *Relation:* vintage ladder.
32. [DatedGPT: Preventing Lookahead Bias in Large Language Models with Time-Aware Pretraining](https://arxiv.org/abs/2603.11838) (arXiv preprint, 2026; Yan et al.)
    - *What it does:* 1.3B models with annual cutoffs from 2013 to 2024, with instruct versions on Hugging Face.
    - *Relation:* vintage ladder.
33. [2 OLMo 2 Furious](https://arxiv.org/abs/2501.00656) (COLM 2025, short version; OLMo Team et al.)
    - *What it does:* a fully open model with open training data.
    - *Relation:* lets us measure exposure doses directly in the corpus.
34. [Infini-gram: Scaling Unbounded n-gram Language Models to a Trillion Tokens](https://arxiv.org/abs/2401.17377) (COLM 2024; Liu et al.)
    - *What it does:* an n-gram count engine with an API index over OLMo-mix-1124.
    - *Relation:* the tool for corpus counts.
35. [FNSPID: A Comprehensive Financial News Dataset in Time Series](https://arxiv.org/abs/2402.06698) (arXiv preprint, 2024; Dong, Fan, Peng)
    - *What it does:* a financial news dataset aligned with prices.
    - *Relation:* the news source for pre-cutoff windows.
36. [Empirical properties of asset returns: stylized facts and statistical issues](https://doi.org/10.1080/713665670) (Quantitative Finance, 2001; Cont)
    - *What it does:* the canonical list of stylized facts.
    - *Relation:* defines our distributional metric family.
