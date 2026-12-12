# agent-eval-power — Novelty screening

**Idea:** Variance-component model + power analysis + paired sequential (anytime-valid) tests for LLM-trading-agent benchmarks; show most published leaderboard gaps are not significant. `[LLM-agent]` (gap GM-B1)
*Clarification:* (a) decompose daily/period agent returns into backbone, scaffold, seed, prompt paraphrase, market window and universe components (crossed random effects with a common-day shock); (b) turn the estimated components into minimum-detectable Sharpe/alpha gaps and required trading days/runs; (c) give a paired, factor-adjusted e-process so live arenas can stop early with valid error control; (d) re-test published leaderboard gaps with these tools.

## Search log
| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `("statistical power" OR "sample size" OR "variance decomposition" OR "variance components") AND (LLM OR agent) AND (trading OR portfolio OR stock)` | 24 | 2 (2608.27734; 2512.21326) |
| 2 | arXiv API, sort=submittedDate | `("anytime-valid" OR "e-process" OR "e-value" OR "sequential test") AND (trading OR Sharpe OR backtest OR portfolio)` | 58 | 4 (2611.03384 PROMOTE; 2612.17256; 2611.31539; 2609.27051) |
| 3 | arXiv API, sort=submittedDate | `(benchmark OR leaderboard OR arena) AND "trading agent" AND (significance OR noise OR seed OR variance OR reliability)` | 13 | 4 (2611.19530 rta-bench-1; 2610.05077; 2612.09395; 2510.02209) |
| 4 | OpenAlex, from 2025-06-01 | `statistical significance LLM trading agent benchmark evaluation luck skill` | 115 | 3 (2608.27734; SSRN 7190318; SSRN 7757200) |
| 5 | arXiv API | `skill AND luck AND (LLM OR "language model") AND (trading OR investment OR stock)` | 2 | 1 (2611.19530) |
| 6 | arXiv API, sort=submittedDate | `("generalizability theory" OR "variance component" OR "random effects" OR "mixed-effects") AND (LLM OR "language model") AND (evaluation OR benchmark)` | 92 | 1, generic (2611.41619 explanatory IRT, model vs scaffold, coding agents) |
| 7 | WebSearch-SSRN | `site:papers.ssrn.com LLM trading agents statistical significance leaderboard seeds power` | 10 | 3 (2611.18934 evidence audit; 2611.19530; "Style Is Not Selection Skill", NeurIPS 2026 workshop) |
| 8 | WebSearch-OpenReview | `site:openreview.net LLM trading agent benchmark variance seeds statistical power anytime-valid` | 10 | 2 (2611.19530; 2510.11695) |
| 9 | arXiv API, sort=submittedDate | `("control variate" OR "common shock" OR paired) AND ("e-process" OR "confidence sequence" OR "anytime-valid") AND (arena OR leaderboard OR agents)` | 10 | 4, all generic (2609.32248 BB-EDGE; 2609.32211 rank confidence sequences; 2605.30315; 2608.06362 AV-AIVAT) |
| 10 | OpenAlex, from 2025-06-01 | `how many trading days needed to rank LLM trading agents live arena sample size` | 281 | 0 direct (2 marginal: 2611.22177, LiveMACE 2610.09872) |
| 11 | OpenAlex forward cites of 2512.21326 (filtered: finance/agent/power) | — | 3 | 1, generic (2609.33012 all-pairs comparisons) |

Sources used: arXiv API, OpenAlex, WebSearch-SSRN, WebSearch-OpenReview. Recent-only queries: #2, #3, #6, #9 (sorted by submission date), #4, #10 (from 2025-06-01). One WebFetch, on the NeurIPS 2026 virtual page for "Style Is Not Selection Skill".

## Citation traversal
- **rta-bench-1 (arXiv 2611.19530).** Forward citations (2): QBX alpha-mining process benchmark (2612.10760) and "The Only Edge Was Memorized in Training" (2611.22177). Neither does variance or power work, so nothing closer. Backward references (50): classical finance stats (Newey–West HAC; White's Reality Check; Lo, "Statistics of Sharpe Ratios"; Deflated Sharpe) and agent benchmarks (StockBench, LiveTradeBench, DeepFund, AI-Trader, TradeLens, FORESIGHT-9). None decomposes variance or derives sample sizes for agent comparisons. Nothing closer.
- **PROMOTE (arXiv 2611.03384, ICAIF 2026).** Forward citations: 0. Backward references (32): Hansen's SPA test, Romano–Wolf stepwise testing, White's Reality Check, Waudby-Smith & Ramdas (betting confidence sequences), e-backtesting (Management Science 2025), online FDR (SAFFRON, LORD) and Harvey–Liu–Zhu. All are methodological; none is an agent-vs-agent leaderboard test. Nothing closer.
- Extra: forward citations of "Measuring all the noises of LLM evals" (2512.21326) turn up only generic follow-ups (2609.33012, "When Pair Count Is Not the Sample Size"). No trading application.

## Closest prior work
1. [LLM Trading Agents Earn Beta, Not Alpha: A Look-Ahead-Free Benchmark](https://arxiv.org/abs/2611.19530) (arXiv preprint, Nov 2026; Wang). Runs 91 runs of 6 models in three frozen markets. Two seeds of the same model end 5.2 pts apart; no alpha is significant; decisions do no better than random same-sector picks. *Differs:* it uses one benchmark with factor/alpha splits and random nulls. It has no variance-component model, no sample-size or power rules, no paired agent-vs-agent sequential test, and does not re-test other leaderboards.
2. [Can We Stop the Backtest Yet? Anytime-Valid Promotion Tests for Adaptive Financial Research Agents](https://arxiv.org/abs/2611.03384) (ICAIF 2026; Benhamou et al.). Gives a cost-aware e-process "promotion" gate for rules an agent proposes, with FWER control under adaptive births and a simple power calculation. *Differs:* each strategy is tested against a nonpositive-mean null. It does not compare LLM agents with each other, has no common-shock pairing across agents, and does not decompose variance over model, seed, prompt and window.
3. "Style Is Not Selection Skill: Style-Proof Evaluation of LLM Trading Agents" (NeurIPS 2026 EconML workshop poster; Chen, Xu, Chen, Lu, Jin; confirmed from the [NeurIPS virtual page](https://neurips.cc/virtual/2026/169689)). A matched randomisation test separates trading style from selection skill. Across 8 real systems it finds "no detectable selection at the available power". *Differs:* it tests one agent against a random-style null, with no formal power analysis, no variance components and no sequential testing.
4. [Anytime-Valid LLM Leaderboards via Benchmark-weighted and Block-Factorized e-Processes](https://arxiv.org/abs/2609.32248) (arXiv preprint, Sep 2026; Gao et al.). Gives anytime-valid FWER pairwise certification of a generic LLM leaderboard. *Differs:* it assumes bounded scores and iid tasks, so it does not handle heavy-tailed, autocorrelated, cross-sectionally dependent returns with a shared market shock, or factor control variates.
5. [Measuring all the noises of LLM Evals](https://arxiv.org/abs/2512.21326) (arXiv preprint, Dec 2025; Wang). A generic decomposition of evaluation noise with a paired analysis, for QA benchmarks. *Differs:* not about trading returns or arenas.
- Also relevant: [Short Windows, Unmodelled Costs, Unknown Cutoffs: evidence audit of 91 LLM trading papers](https://arxiv.org/abs/2611.18934) (arXiv preprint 2026; Zhang). It counts reporting practices but does not re-test any reported gap. [SOTA or Luck? Winner's curse in LLM leaderboards](https://arxiv.org/abs/2611.22227) (arXiv 2026) is generic.

## Delta statement
No paper fits a variance-component model to LLM-trading-agent returns (backbone × scaffold × seed × prompt × window, with a common-day shock) and turns it into minimum-detectable-gap and required-days rules plus a paired, factor-adjusted anytime-valid test. No paper applies that machinery across the public trading leaderboards to measure how many published gaps survive.

## Verdict: INCREMENTAL
Every ingredient exists. Generic LLM evaluation has noise decomposition and anytime-valid leaderboards. Finance has e-process promotion (PROMOTE), single-benchmark seed-noise evidence (rta-bench-1) and style-proof tests with a "no detectable selection at available power" conclusion. A reviewer could call the plain version "known statistics applied to a new domain", so novelty is **medium**. The cross-benchmark re-analysis is still open, and a sharper version can be **NOVEL**:
> *Sharper version:* "A cross-benchmark power audit: fit a crossed random-effects model with common-day shocks to the released per-day logs of every public LLM-trading leaderboard (StockBench, LiveTradeBench, DeepFund, Agent Market Arena, AI-Trader, rta-bench-1), report each benchmark's minimum detectable Sharpe/alpha gap and the share of published pairwise claims that survive, and derive a paired factor-control-variate e-process whose expected stopping time follows from the estimated components, released as a power calculator for benchmark designers."
Extra queries on the sharper version (#9, #10) found no finance-specific paired e-process and no cross-benchmark re-analysis. **Main risk:** an rta-bench-1 follow-up or a PROMOTE extension could cover this in early 2027, so speed matters.

## Feasibility
- **Data (public):** rta-bench-1 frozen markets, code and leaderboard (GitHub `jackson-cmd/risk-aware-trading`, named in arXiv 2611.19530's comment field). Released code and logs of [StockBench](https://arxiv.org/abs/2510.02209), [LiveTradeBench](https://arxiv.org/abs/2511.03628), [DeepFund](https://arxiv.org/abs/2505.11065) (NeurIPS 2025 D&B), [Agent Market Arena](https://arxiv.org/abs/2510.11695) and [AI-Trader](https://arxiv.org/abs/2512.10971). Free daily prices (Stooq or yfinance) and Ken French factors. *Caveat:* GitHub, HuggingFace and sec.gov were not reachable from this sandbox, so the repos and logs were confirmed only through the papers' metadata. Whether **per-day, per-run** logs are actually published is the key risk. Fallback: generate your own seeds by running rta-bench-1 with a local 7–8B model.
- **Compute:** most of the work is statistics and simulation (CPU). The optional seed generation runs a local 8B model on one consumer GPU (tens of GPU-hours).
- **Effort:** about 4–5 person-months. The effort goes into the statistics (mixed models, HAC, block bootstrap, testing by betting and e-processes), not engineering.
- **Skills gap:** random-effects or generalizability theory and e-process theory are new for someone with basic probability. Ramdas et al.'s tutorials and existing libraries (`confseq`) shorten this. CFA L1 helps with factor or alpha regressions.
- **[WRDS]:** not needed.
- **Feasibility score: 4/5**

## Venue fit
ICAIF (main track; the audience cares about evaluation rigour, and PROMOTE and The Grid Is the Alpha appeared there). KDD Applied Data Science or Datasets & Benchmarks and NeurIPS Datasets & Benchmarks also fit if the result ships as a reusable "power calculator plus re-analysis" artifact. CIKM applied is a fallback.
