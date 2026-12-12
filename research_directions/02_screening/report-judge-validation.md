# report-judge-validation — Novelty screening

*(Written by the B2 screening subagent; saved by the lead because the subagent's Write call was refused.)*

**Idea:** Validate LLM-judge rubric scores of equity research reports against realised outcomes (forecast errors, returns). (gap GM-B10)
*Clarification:* a criterion- or predictive-validity study. Agents write reports or earnings notes at time t, and LLM judges score them on FinRpt- or FinResearchBench-style rubrics. Later outcomes are recorded: EPS forecast error, rating direction accuracy and post-report abnormal return. The study tests whether judge scores, overall and per dimension and judge family, predict those outcomes, and builds an outcome-aligned judge.

## Search log
| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API, sort=submittedDate (abstract field) | `("LLM-as-a-judge" OR "LLM judge" OR rubric OR judge) AND ("research report" OR "equity research" OR "analyst report" OR "investment report" OR "financial report")` | 26 | 6 (2612.08550 FinAuditor; 2611.22338; 2608.04374 FinReportBench; 2607.12252 FinResearchBench II; 2611.10156; 2610.36878) |
| 2 | arXiv API (abstract field) | `("analyst report" OR "research report" OR "equity research") AND (LLM OR "language model") AND (realized OR "future returns" OR "forecast error" OR "earnings surprise" OR outcome)` | 4 | 1 (2611.22338) |
| 3 | arXiv API | `Earnings2Insights OR ("earnings call" AND "investment report" AND "shared task")` | 1 | 1 (2612.08550) |
| 4 | OpenAlex, from 2024-06-01 | `Earnings2Insights shared task investment report generation earnings call evaluation` | 16 | 9 (Earnings2Insights overview plus 8 system papers, FinNLP 2025) |
| 5 | OpenAlex, from 2024-01-01 | `large language model evaluate analyst report quality predicts stock returns forecast accuracy` | 4362 | 2 (2610.24268; Economics Letters 2025 analyst-report sentiment) |
| 6 | arXiv API, sort=submittedDate (abstract field) | `("LLM-as-a-judge" OR "LLM judge" OR "LLM judges") AND ("predictive validity" OR "criterion validity" OR "real-world outcomes" OR "realized outcomes" OR "ground-truth outcomes")` | 2 | 0 |
| 7 | WebSearch-SSRN | `site:papers.ssrn.com large language model scores quality of sell-side analyst reports predicts returns forecast accuracy` | 10 | 3 (2502.20489; 2412.01069; 2610.24268) |
| 8 | WebSearch (general) | `LLM judge scores financial research reports validated against realized returns OR earnings outcomes deep research agent benchmark 2026` | 10 | 4 (2604.21006; 2507.16248; 2510.13936; 2607.12252) |
| 9 | WebSearch-ACL (+ 2 WebFetch: ACL Anthology page and PDF) | `Earnings2Insights: Analyst Report Generation for Investment Guidance Takayanagi FinNLP 2025 evaluation decision accuracy stock return` | 10 | 1 |
| 10 | arXiv API, sort=submittedDate (abstract field) | `("investment report" OR "equity research" OR "analyst report" OR "research report") AND (LLM OR agent) AND (evaluation OR benchmark)` | 50 | 5 (2612.08550; 2611.22338; 2610.38342 ILE; 2611.27635; 2611.04119) |
| 11 | OpenAlex forward cites of Earnings2Insights (10.18653/v1/2025.finnlp-2.17) | — | 8 | 2 (FinAuditor; STIL 2026 judge-vs-human study) |

Sources used: arXiv API, OpenAlex, WebSearch-SSRN, WebSearch (general), WebSearch-ACL. Recent-only queries: #1, #6, #10.

## Citation traversal
- **ILE (2610.38342).** Forward: Report2Alpha-Bench (2611.27635) only, which scores factor pools. Backward: LLM-Rubric (ACL 2024), RubricBench (ACL 2026), ForecastBench (ICLR 2025), "Pitfalls in Evaluating LM Forecasters" (ICLR 2026), FinDeepForecast (EMNLP 2026), FinBench (2607.16229). None validates a judge against outcomes per report.
- **FinAuditor (2612.08550).** Forward: 0. Backward (38): Earnings2Insights, FinRpt (AAAI 2026), "When LLM Judges Inflate Scores" (SIGIR 2026), CheckEval (EMNLP 2025), "From Facts to Insights" (2410.01039). Nothing closer.

## Closest prior work
1. [Investor's Last Exam](https://arxiv.org/abs/2610.38342) (arXiv preprint, Oct 2026; Jiang et al.). 86 expert-designed assignments scoring research quality, forecast accuracy and simulated returns; "strong supporting analysis does not consistently translate into accurate forecasts." *Differs:* per-model comparison only; no per-report judge-score → outcome test; no outcome-calibrated judge. Most threatening.
2. [FinAuditor](https://arxiv.org/abs/2612.08550) (Findings of EACL 2027; Cai et al.). Tool-augmented judge correlated with the Earnings2Insights team ranking; all 95% CIs include 0 (n=12). *Differs:* team-level, tiny n, criterion is a ranking not outcomes.
3. [Earnings2Insights](https://aclanthology.org/2025.finnlp-2.17) (FinNLP 2025; Takayanagi et al.). Human Buy/Sell decisions scored against realised returns, plus Likert ratings and a GPT-4.1 judge. *Differs:* divergence noted qualitatively; no validity analysis.
4. [Deep FinResearch Bench](https://arxiv.org/abs/2604.21006) (arXiv 2026; Haque et al.). LLM-judged rigour plus fair-value MAE and directional accuracy vs realised prices. *Differs:* reported side by side; no test that judge scores predict outcome accuracy.
5. [FinRpt](https://arxiv.org/abs/2511.07322) (AAAI 2026) and [FinResearchBench II](https://arxiv.org/abs/2607.12252) (arXiv 2026). Judges validated against human experts. *Differs:* no outcome criterion.

## Delta statement
No study tests, per report, whether LLM-judge rubric scores predict that report's realised EPS error, direction or abnormal return beyond controls; none builds an outcome-aligned judge and measures leaderboard reordering.

## Verdict: INCREMENTAL (medium)
"Judged quality ≠ predictive accuracy" is already shown per model (ILE), per team (Earnings2Insights, FinAuditor n=12), and side by side (Deep FinResearch Bench). The per-report criterion-validity design is unclaimed.
> *Sharper version:* large-N, per-report criterion-validity study on post-cutoff earnings events, three judge families, pre-registered regressions on realised outcomes; an outcome-calibrated judge that reorders leaderboards. Risk: ILE/FinAuditor groups take this step next.

## Feasibility
EDGAR 8-K Item 2.02 / EX-99.1, XBRL company-facts, Stooq/yfinance prices; I/B/E/S consensus needs [WRDS]. A local 8B model writes 2–5k reports (few GPU-days). ~4–5 person-months. **3/5.**

## Venue fit
ACL/EMNLP (main or Findings), ICAIF, KDD D&B.
