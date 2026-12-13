# Novelty check — report-judge-validity (Phase 4, 2026-12-12)

**Claim being checked:** a large-N, *per-report*, pre-registered criterion-validity study. It asks whether LLM-judge rubric scores (overall, per item, per judge family; full vs calls-masked) for LLM-written earnings notes predict the realised accuracy of each note's own calls (EPS error, YoY direction, CAR sign), with event fixed effects. The study has two more parts. (i) A **leaky-judge** contrast: judges whose cutoff postdates the events, compared on a retrospective window vs a prospective one. (ii) An **outcome-calibrated judge**, with the leaderboard reordering it produces measured. The leaky-judge arm is new relative to the screening notes.

## Search log
Queries 1–20 are from Phase 3 screening (`02_screening/report-judge-validation.md`, 11 queries) and the Phase 3b re-screen (`report-judge-validity.md`, 9 queries), summarised here. Queries 21–28 were run today.

| # | date | source | query | hits | relevant |
|---|---|---|---|---|---|
| 1–11 | screening | arXiv API, OpenAlex, WebSearch-SSRN, WebSearch, WebSearch-ACL, OpenAlex cites | judge/rubric × equity/analyst/investment report × outcomes; Earnings2Insights; forward cites of Earnings2Insights | — | ILE 2610.38342, FinAuditor 2612.08550, Earnings2Insights, Deep FinResearch 2604.21006, FinRpt, FinResearchBench II, 2611.22338 |
| 12–20 | re-screen | arXiv API, OpenAlex, WebSearch-OpenReview, WebSearch-ACL, OpenAlex cites | outcome-grounded/calibrated judge; criterion/predictive validity × report/analyst; forward cites of FinRpt | — | ValueBlindBench 2604.25224, 2609.11144, EPSBench 2610.38293 (adjacent) |
| 21 | **today**, last 6 months | OpenAlex from 2026-06-01 | LLM judge scores financial report validity realized stock returns earnings outcome | 86 (top 15 read) | 0 new threats (EPSBench, FinCutBench, FinAuditor, Agent Policy-Value Audit ICAIF 2026: none tests judge→outcome) |
| 22 | **today**, last 6 months | OpenAlex from 2026-06-01 | outcome-calibrated LLM evaluator rubric weights predictive validity real-world outcomes | 1,331 (top 15 read) | 1 adjacent: *Beyond Static Leaderboards: Predictive Validity…* 2606.19704 (position paper; "predictive validity" = in- vs out-of-sample rank correlation, not judge vs outcome) |
| 23 | **today** | WebSearch | LLM-as-a-judge scores equity research reports do not predict realized returns earnings forecast accuracy 2026 | 10 | 0 (2502.20489, 2412.01069: human/GPT reports vs returns, no judge) |
| 24 | **today** | WebSearch | arXiv 2026 "LLM judge" "predictive validity" forecasting rationales judged vs Brier score resolved questions | 10 | 1 framing: *Reliability without Validity* 2606.19544 (suggests Brier calibration as future work, does not run it) |
| 25 | **today**, last 6 months | WebSearch | outcome-grounded evaluation LLM financial analyst notes earnings announcements judge reward model calibrated to realized outcomes Nov/Dec 2026 | 10 | 0 new (2610.24268 links LLM outputs to CARs/EPS but has no judge; 2410.01039 human agreement only) |
| 26 | **today**, last 6 months | arXiv API, sort=submittedDate | `abs:"LLM judge" AND abs:(earnings OR returns OR analyst) AND abs:(validity OR outcome)` | 24 | 0 (off-domain judge-validation papers, e.g. 2611.20955 safety judges) |
| 27 | **today** | OpenAlex forward cites of ValueBlindBench (2604.25224) | — | 4 | 1 new adjacent: **RouteCast 2607.10972** (delayed ground truth, n = 21 venture cases, blind vs identity-exposed LLM judge AUC). The others (2610.29477, 2609.29709, 2605.19337) are not threats |
| 28 | **today** | OpenAlex forward cites of ILE (2610.38342) and FinAuditor (2612.08550) | — | 1 / 0 | 0 (only Report2Alpha-Bench 2611.27635, which scores factor pools) |
| 29 | **today** | arXiv abs page read | 2611.22338 abstract (flagged in screening) | 1 | Not a threat: "evaluation validity" = input/reference/grading integrity with expert review, no market-outcome criterion |

Sources used today: OpenAlex (search and citation graph), arXiv API, arXiv abs pages, WebSearch. Over both phases that is ≥4 sources and 9 new queries today, 5 of them limited to the last 6 months (21, 22, 25, 26, 27).

## Forward / backward traversal on the 2 closest papers
**Investor's Last Exam (2610.38342):**
- Forward (OpenAlex, today): 1 citer, Report2Alpha-Bench (2611.27635), which is quant-research scoring and not a threat.
- Backward (screening): LLM-Rubric, RubricBench, ForecastBench, "Pitfalls in Evaluating LM Forecasters", FinDeepForecast, FinBench. None validates a judge against per-report outcomes.

**ValueBlindBench (2604.25224):**
- Backward (8 refs, today): Landis–Koch κ, MT-Bench, Cronbach–Meehl construct validity, G-Eval, Lo's Sharpe statistics, HELM, Bailey et al. backtest overfitting, "Human Feedback is not Gold Standard". None is a finance judge-outcome study.
- Forward (4, today): TenetBench, *Three Ways Classical Test Theory Can Mislead About LLM Judges* (2609.29709), RouteCast (2607.10972) and *Agentic Trading* survey (2605.19337). RouteCast is the only one that relates a judge to realised outcomes: n = 21, venture domain, no event fixed effects, no calibrated judge. It is the precedent for the leaky-judge arm and must be cited.

**FinAuditor (2612.08550)**, extra check: forward 0 (published 5 Dec 2026).

## Closest 3–5 papers
| Paper | Unit | Outcome criterion | N | Judge-cutoff leakage | Calibrated judge / reordering |
|---|---|---|---|---|---|
| ILE (2610.38342, arXiv 2026) | per model | forecast + simulated returns | 86 tasks | frozen info set for agents only | ✗ |
| FinAuditor (2612.08550, Findings EACL 2027) | per team | team ranking | 12 | ✗ | ✗ |
| Deep FinResearch Bench (2604.21006, arXiv 2026) | per report, not linked | accuracy reported separately | small | ✗ | ✗ |
| ValueBlindBench (2604.25224, arXiv 2026) | per rationale | none (agreement gate) | 1,100 | ✗ | ✗ |
| RouteCast (2607.10972, arXiv 2026) | per case | venture outcomes (AUC) | 21 | identity exposure | ✗ |
| **This work** | per note, event FE | EPS / direction / CAR | ~9k | ✓ pre- vs post-cutoff × W1/W2 | ✓ |

## Verdict: NOVEL (novelty: medium)
No paper found tests, per report, at scale and with event fixed effects, whether LLM-judge rubric scores predict the realised accuracy of a financial note's own calls. None measures how a judge's post-event training cutoff inflates its apparent validity, and none fits an outcome-calibrated judge and quantifies the leaderboard reordering. Novelty is **medium**:
- "judged quality ≠ predictive accuracy" is already suggested per model (ILE), per team (FinAuditor/Earnings2Insights) and per instrument (2609.11144);
- the econometrics are standard;
- the likely headline (weak or null validity for return calls) is partly expected.

The prospective pre-registered season and the leaky-judge contrast are the most defensible novel parts.

**New items found today (no killers):** RouteCast 2607.10972 (adjacent precedent), *Reliability without Validity* 2606.19544 (framing), *Beyond Static Leaderboards* 2606.19704 (different notion of predictive validity), and 2611.22338, now confirmed not to be outcome validity.

**Gaps in this check:** Semantic Scholar was not queried, because it is rate-limited without a key. SSRN was covered only via WebSearch in screening. The Phase 5 reviewer should run one SSRN/finance-journal search for "LLM grading of analyst reports vs forecast accuracy" (accounting literature).

## Post-review update (2026-12-13)
The Phase 5 reviewer found **Karvetski et al., arXiv 2606.30987** (verified), which this check missed: a pre-registered, 55k-pair study showing that LLM-scored rationale markers predict realised forecast accuracy, with an outcome-fitted composite and post-cutoff transfer. The generic "criterion validity of LLM text judges against delayed outcomes" claim above is therefore **pre-empted**. Revised verdict: **novelty: medium-low**. The remaining delta is domain-specific: finance-benchmark rubric judges (vs EQM-style markers) on LLM-written earnings notes, event fixed effects, a judge-own-forecast control, and a writer-leaderboard audit. HindsightBench (2607.18867) shows effective cutoffs can trail vendor dates by up to 8 months; the leaky-judge arm is now a conditional, within-judge pilot. Also added: WorldReasoner 2606.11816, Simulated Ignorance Fails 2601.13717, Pitfalls 2506.00723, Strategic Foresight 2602.01684, Quality Without Usefulness 2605.26770.
