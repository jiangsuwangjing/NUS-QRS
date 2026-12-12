# report-judge-validity — Re-screening (sharpened from report-judge-validation)

*(Written by the R1 re-screening subagent; saved by the lead because the subagent's Write call was refused.)*

**Sharpened idea:** A large-N, per-report criterion-validity study. Thousands of LLM-written earnings notes on earnings events after the writer's and judges' knowledge cutoffs are scored by three judge families on FinRpt/FinResearchBench-style rubrics. Pre-registered regressions of judge scores (overall and per rubric item) on the realised accuracy of each note's own calls (EPS error, direction hit, abnormal-return sign/magnitude), with controls and event fixed effects. Output: an outcome-calibrated judge (rubric weights fit to outcomes) shown to reorder existing leaderboards.

## Search log
The first screening's 11 queries are not repeated; these target per-report criterion validity and outcome-calibrated judges.

| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API (sort=submittedDate) | `("LLM-as-a-judge" OR "LLM judge" OR "judge scores" OR rubric) AND (earnings OR "stock return" OR "abnormal return" OR "forecast error" OR EPS) AND (report OR note OR analysis)` | 11 | 1 known: FinAuditor 2612.08550; 2604.27374 tangential |
| 2 | arXiv API | `("outcome-grounded" OR "outcome-based evaluation" OR "outcome-aligned" OR "outcome-calibrated" OR "grounded in realized" OR "verifiable outcomes") AND (judge OR evaluator OR "reward model") AND (financial OR finance OR forecast OR investment)` | 7 | 0 (TradeCraft 2612.09395, NovaHarness 2612.07186 are about agent process) |
| 3 | arXiv API (sort=submittedDate) | `(judge OR evaluator) AND ("criterion validity" OR "predictive validity" OR "construct validity" OR "external validity") AND ("research report" OR "deep research" OR analyst OR financial)` | 9 | 1: 2609.11144 |
| 4 | OpenAlex (from 2025-06-01) | `LLM judge scores equity research report predict realized returns earnings forecast accuracy validity` | 77 | 3 adjacent: EPSBench 2610.38293; SWELL 2612.11667; doi:10.2139/ssrn.7519558 |
| 5 | OpenAlex (from 2025-06-01) | `outcome-grounded evaluation financial analysis LLM generated reports leaderboard ranking realized market outcomes` | 190 | 2: ValueBlindBench 2604.25224; Prophet Arena 2510.17638 |
| 6 | WebSearch-OpenReview | `site:openreview.net LLM judge rubric scores validated against realized outcomes financial reports earnings returns "predictive validity"` | 10 | 3: ValueBlindBench; FinReasoning 2603.19254; 2607.28840 |
| 7 | WebSearch-ACL | `site:aclanthology.org 2026 LLM-as-a-judge financial report evaluation correlation with stock returns realized earnings outcome-based judge` | 10 | 0 new |
| 8 | arXiv API (sort=submittedDate) | `(rationale OR reasoning OR report) AND (judge OR rubric) AND (Brier OR "forecast accuracy" OR "realized returns" OR resolved) AND (LLM OR "language model")` | 98 | 2: 2611.22338; 2611.27286 |
| 9 | OpenAlex forward cites of FinRpt 2511.07322 | — | 16 | 2 (judge vs human only) |

## Citation traversal
- **ValueBlindBench (2604.25224):** forward 4 citers (2610.29477, 2609.29709, 2607.10972, 2605.19337); backward 8 refs. None regresses judge scores on realised outcomes; the paper explicitly scopes outcome validation out ("not a claim to measure true investment skill").
- **Investor's Last Exam (2610.38342):** forward only Report2Alpha-Bench (2611.27635).
- **Deep FinResearch Bench (2604.21006):** forward 4 citers; none tests judge-score validity against outcomes.

## Closest prior work
1. [Investor's Last Exam](https://arxiv.org/abs/2610.38342) (Jiang et al., arXiv, Oct 2026) — per-model aggregates of research quality vs forecast accuracy; no per-report regression, no outcome-calibrated judge.
2. [ValueBlindBench](https://arxiv.org/abs/2604.25224) (Chang, Zhu & Chen, arXiv 2026, submitted to IEEE CIFEr 2026) — pre-registered inter-judge agreement gate *before* returns are observable; this idea is its post-realisation complement.
3. [Human Agreement and Return Association Are Not Interchangeable Criteria](https://arxiv.org/abs/2609.11144) (arXiv, Sep 2026) — same validity concept for sentiment instruments; precedent to cite.
4. [FinAuditor](https://arxiv.org/abs/2612.08550) (Findings of EACL 2027) and [Earnings2Insights](https://doi.org/10.18653/v1/2025.finnlp-2.17) (FinNLP 2025) — team-level, tiny n.
5. [Deep FinResearch Bench](https://arxiv.org/abs/2604.21006) (arXiv, Apr 2026) — judged rigour and accuracy reported side by side, not linked.

## Delta statement
No paper tests, report by report and at scale with event fixed effects, whether LLM-judge rubric scores predict the realised accuracy of that report's own calls, nor builds an outcome-calibrated judge and shows it reorders leaderboards.

## Verdict: NOVEL (novelty: medium)
Not found in 9 new queries and 3 traversals. Medium because "judged quality ≠ outcome accuracy" is already suggested per model/team/instrument; a well-powered, pre-registered null is the likely result. Hard constraint: every writer and judge cutoff must precede the events.

## Feasibility
EDGAR 8-K Item 2.02 / EX-99.1, XBRL company-facts API, Stooq/yfinance prices (hosts not opened from sandbox); I/B/E/S consensus [WRDS] optional — the note's own EPS call vs realised EPS needs no consensus. ~6–9k notes from local 7–14B writers, three open judge families: a few GPU-days. ~4–5 person-months; binding constraint is waiting for post-cutoff earnings seasons. **4/5** (3/5 if consensus controls deemed essential).

## Venue fit
ACL/EMNLP (main or Findings), ICAIF, KDD D&B/ADS, NeurIPS D&B if the reordering result is strong.
