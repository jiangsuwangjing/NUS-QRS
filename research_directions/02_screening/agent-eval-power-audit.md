# agent-eval-power-audit — Re-screening (sharpened from agent-eval-power)

**Sharpened idea:** A cross-benchmark power audit of LLM-trading-agent evaluation. Fit one random-effects model with a common-day shock to the released per-day logs of StockBench, LiveTradeBench, DeepFund, Agent Market Arena, AI-Trader and rta-bench-1. Report each benchmark's minimum detectable Sharpe/alpha difference and the share of published pairwise claims ("agent A beats agent B") that survive. Add a paired, factor-adjusted e-process for anytime-valid agent-vs-agent comparison in live arenas.

## Search log
All queries are new and aimed at the sharpened delta: the cross-benchmark re-analysis, the survival rate of published claims, minimum detectable effects, and paired factor-adjusted sequential tests. The first screening's 11 queries were not repeated.

| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API, sort=submittedDate | `("minimum detectable" OR "detectable difference" OR "statistical power" OR underpowered) AND ("trading agent(s)" OR "LLM agents") AND (Sharpe OR alpha OR returns OR benchmark)` | 1 | 0 (off-topic) |
| 2 | arXiv API, sort=submittedDate | `(StockBench OR LiveTradeBench OR DeepFund OR "Agent Market Arena" OR "AI-Trader") AND (reanalysis OR "re-analysis" OR significance OR noise OR "random effects" OR audit OR replicat*)` | 3 | 0 (only the benchmark papers themselves: 2510.02209, 2505.11065) |
| 3 | OpenAlex, from 2025-06-01 | `reanalysis of LLM trading agent leaderboards how many published performance differences are statistically significant` | 20 shown | 0 (generic agent and evaluation papers) |
| 4 | arXiv API, sort=submittedDate | `(LLM OR "language model") AND (trading OR investing OR portfolio) AND ("e-process" OR "e-value" OR "confidence sequence" OR "anytime-valid" OR "sequential test") AND (agent OR agents OR compar*)` | 7 | 2, both already known (2609.27051, an anytime-valid referee for factor-mining agents; 2612.17256, generic LLM evaluation). Neither compares agents' returns. |
| 5 | arXiv API, relevance | `("factor-adjusted" OR "factor model" OR "control variate" OR "common shock" OR "market factor") AND ("paired test" OR "paired comparison" OR pairwise) AND (Sharpe OR alpha OR strategies) AND ("multiple testing" OR sequential OR e-value)` | 3 | 0 |
| 6 | OpenAlex, from 2025-06-01 | `variance components random effects common day shock LLM trading agents benchmark power seeds` | 148 (top 20 read) | 0 direct. Marginal: 2605.19337 (agentic-trading survey); SSRN 7758678 (validation of LLM strategy search) |
| 7 | Semantic Scholar | `statistical power analysis LLM trading agent benchmarks minimum detectable Sharpe difference` | 5 | 0 trading. One generic power-aware evaluation toolkit (LREC 2026) [unverified, not cited] |
| 8 | WebSearch-SSRN | `site:papers.ssrn.com LLM trading agents benchmarks reanalysis statistical power published claims survive` | 10 | 2 (2605.16895 "The Alpha Illusion", which is new; 2505.07078, already known) |
| 9 | WebSearch-OpenReview | `site:openreview.net trading agent benchmark "minimum detectable" OR "power analysis" OR "e-process" LLM agents comparison 2026` | 10 | 0 new (benchmark papers only: 2510.11695, 2602.18481, 2512.10971, 2510.02209) |
| 10 | WebSearch (Google-style) | `"LiveTradeBench" OR "StockBench" OR "Agent Market Arena" leaderboard differences not statistically significant re-analysis seeds bootstrap 2026` | 10 | 1, already known (2610.05077, where execution assumptions flip short-horizon Sharpe rankings) |

Sources: arXiv API, OpenAlex, Semantic Scholar, WebSearch (SSRN, OpenReview, Google-style). Recent-only queries: #1, #2 and #4 (sorted by submission date) and #3 and #6 (from 2025-06-01).

## Citation traversal
- **The Alpha Illusion (2605.16895, new closest find).** Forward citations (13) include three relevant papers:
  - *Indistinguishable from Chance: Auditing LLM-Generated Trading Strategies Against Exposure-Matched Nulls* (Research Square 2026, doi:10.21203/rs.3.rs-11272412/v1). It tests single strategies against exposure-matched nulls.
  - *The Grid Is the Alpha* (ICAIF 2026), on effective multiplicity.
  - *Inside the Trading Loop* (2611.11657). It runs paired-bootstrap comparisons inside one system, and all of its intervals include zero.

  None of them pools several benchmarks, estimates variance components or re-tests published leaderboard claims. Backward references: Lo (2002) on the Sharpe standard error, StockBench, Agent Market Arena, FinBen and Agent Trading Arena. These are the papers whose claims the audit would re-test, not competitors.
- **rta-bench-1 (2611.19530).** Forward citations are still only 2 (2612.10760 QBX; 2611.22177), so nothing new since the first screening.
- **Execution-realism evidence audit (2606.08285).** Forward citations (14) include the 91-paper "Short Windows" audit (2611.18934 / SSRN 7687481) and "What survives honest evaluation?" (2608.27734). Both are about reporting practices or strategy discovery. Neither re-tests agent-vs-agent gaps across benchmarks.

## Closest prior work
1. [LLM Trading Agents Earn Beta, Not Alpha: A Look-Ahead-Free Benchmark](https://arxiv.org/abs/2611.19530) (arXiv preprint, Nov 2026; J. Wang). One benchmark with seed-noise evidence and alpha/beta splits; no alpha is significant. *Differs:* it covers a single benchmark and has no variance-component model, no minimum-detectable-effect calculation, no re-testing of other leaderboards' claims and no paired sequential test.
2. [The Alpha Illusion: Reported Alpha from LLM Trading Agents Should Not Be Treated as Deployment Evidence](https://arxiv.org/abs/2605.16895) (arXiv preprint, May 2026; Ye et al.). A position paper. It argues from Lo's Sharpe standard error and the problem of short windows, and proposes validity protocols P1–P6. *Differs:* it argues but does not measure. It has no pooled variance model, no per-benchmark minimum detectable effect and no count of surviving claims.
3. [Short Windows, Unmodelled Costs, Unknown Cutoffs: A Pre-Registered Evidence Audit of 91 LLM Trading Papers](https://arxiv.org/abs/2611.18934) (arXiv preprint / SSRN, Nov 2026; H. Zhang). Counts reporting practices such as window length, costs and cutoffs. *Differs:* it codes what papers report and does not re-test any reported gap on the raw logs.
4. [Can We Stop the Backtest Yet? Anytime-Valid Promotion Tests for Adaptive Financial Research Agents](https://arxiv.org/abs/2611.03384) (ICAIF 2026; Benhamou et al.). An e-process promotion gate that tests each strategy against a nonpositive-mean null. *Differs:* it does not compare agents pairwise, has no common-day-shock pairing, and its power analysis is not calibrated to variance components.
5. [Anytime-Valid LLM Leaderboards via Benchmark-weighted and Block-Factorized e-Processes](https://arxiv.org/abs/2609.32248) (arXiv preprint, Sep 2026; Gao et al.). Generic pairwise anytime-valid leaderboard certification. *Differs:* it assumes bounded, roughly i.i.d. task scores. It has no heavy-tailed, autocorrelated returns with a shared market shock and no factor control variates.

Also relevant: "Style Is Not Selection Skill" (NeurIPS 2026 EconML workshop; confirmed in the first screening via the NeurIPS virtual page) concludes there is "no detectable selection at the available power" for 8 systems but runs no formal power audit. [Measuring all the noises of LLM Evals](https://arxiv.org/abs/2512.21326) (arXiv preprint, Dec 2025; S. I. Wang) decomposes noise for generic QA evaluations.

## Delta statement
No paper pools the per-day, per-run logs of several public LLM-trading benchmarks into one random-effects model with a common-day shock and uses it to (i) give each benchmark a minimum detectable Sharpe/alpha gap, (ii) count how many published pairwise claims survive, and (iii) calibrate a paired, factor-adjusted e-process for live arenas. The position paper (2605.16895) and the evidence audit (2611.18934) make the argument or count reporting practices, but neither does the measurement.

## Verdict: NOVEL — novelty: medium
None of the 10 new queries or the traversals found a cross-benchmark re-analysis or a count of surviving claims. The closest new paper (2605.16895) is a position paper that makes the qualitative argument without data. The contribution is mostly empirical and measurement-driven: the statistics are known (mixed models, HAC, testing by betting). A reviewer may say "known statistics applied to agent leaderboards", so the headline numbers (minimum detectable effect per benchmark, survival share) and a reusable power calculator have to carry the paper. **Main risks:**
- The paper depends on benchmarks actually releasing per-day, per-run logs.
- Crowding is fast: at least six evaluation-critique papers on LLM trading appeared between May and Nov 2026, and an rta-bench-1 or PROMOTE follow-up could take this. Aim for an early-2027 submission.

## Feasibility
- **Data (public, but log availability unconfirmed):**
  - rta-bench-1 code, frozen markets and leaderboard: https://github.com/jackson-cmd/risk-aware-trading (named in the arXiv comment of 2611.19530).
  - [StockBench](https://arxiv.org/abs/2510.02209), [LiveTradeBench](https://arxiv.org/abs/2511.03628), [DeepFund](https://arxiv.org/abs/2505.11065), [Agent Market Arena](https://arxiv.org/abs/2510.11695) and [AI-Trader](https://arxiv.org/abs/2512.10971): each paper points to code or a live leaderboard.
  - Factor returns from the Ken French library. Its host (mba.tuck.dartmouth.edu) was **blocked from this sandbox**; GitHub and HuggingFace were not reachable either (first screening), so no repository was opened.
  - **Week-1 gate:** confirm that at least 3 benchmarks publish per-day returns per agent and per run. Fallback: digitise daily equity curves from the live-arena sites, and generate extra seeds by running rta-bench-1 with a local 7–8B model.
- **Compute:** CPU for the mixed models, bootstrap and simulation. Optional seed generation takes about 10–50 GPU-hours on one consumer GPU.
- **Effort:** about 4–5 person-months: 1 for data wrangling, 2 for the model, minimum-detectable-effect and e-process work, 1–2 for writing.
- **Skills gap:** crossed random effects and generalizability theory, HAC/block bootstrap, and e-processes (testing by betting). All are learnable from Ramdas et al.'s tutorials and the `confseq` package. CFA L1 covers the factor/alpha regressions.
- **[WRDS]:** not needed.
- **Feasibility score: 3/5.** It becomes 4/5 if the week-1 log check passes; with no logs, the paper falls back to a single benchmark plus your own runs, which is weaker.

## Venue fit
ICAIF (main track). Evaluation-rigour papers are landing there: PROMOTE and The Grid Is the Alpha are ICAIF 2026. KDD Datasets & Benchmarks or NeurIPS Datasets & Benchmarks fit if the release is a "power calculator + re-analysis" artifact. CIKM applied is a fallback.
