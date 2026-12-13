# Do Finance-Benchmark Judges Know a Good Call? A Pre-Registered Audit of Rubric-Judge Validity on LLM-Written Earnings Notes

**One-line pitch:** Karvetski et al. (2606.30987) showed that LLM-scored rationale markers predict the accuracy of *human geopolitical* forecasts. We ask the question finance leaderboards depend on: do the *holistic rubric judges* used by FinRpt-style benchmarks predict whether *LLM-written earnings notes* get their own calls right? We test this report by report with event fixed effects, control for the judge's own forecast, pit the rubric judge against an EQM-style marker judge, and confirm the result on the pre-registered prospective Q4-2026 season.

**Area(s):** NLP/LLM evaluation (financial-report benchmarks) + statistics (criterion validity, pre-registration)
**Contribution type:** (f) evaluation / measurement-validity study (primary) + (d) a released dataset of notes, judge scores and realised outcomes. This is a domain replication-and-extension of 2606.30987, not a new generic method.

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027 (co-primary):** 2027 TBA, expect ~early Aug 2027 (2026: 2 Aug, extended to 9 Aug).
- **EMNLP 2027 via ARR (co-primary, Findings realistic):** 2027 TBA, expect ~May 2027. aclrollingreview.org/dates (checked 2026-12-12) lists ACL 2027 at 4 Jan 2027, which is too early.
- **KDD 2028 cycle 1:** expect ~late Jul 2027.

## Problem & motivation
**Finance.** Benchmarks for LLM research agents in finance rank systems with rubric-applying LLM judges: FinRpt ([2511.07322](https://arxiv.org/abs/2511.07322)), FinResearchBench II ([2607.12252](https://arxiv.org/abs/2607.12252)), FinDeepResearch ([2510.13936](https://arxiv.org/abs/2510.13936)), FinReportBench ([2608.04374](https://arxiv.org/abs/2608.04374)) and FinAuditor ([2612.08550](https://arxiv.org/abs/2612.08550)). If a judge rewards fluent notes whether or not their calls come true, the leaderboard selects persuasive agents rather than accurate ones. Investor's Last Exam ([2610.38342](https://arxiv.org/abs/2610.38342)) finds, *per model*, that research capability does not translate into predictive performance. Nobody has tested whether, *within an event*, the note a finance-benchmark judge rates higher is the one that turns out right.

**ML.** Most judge validation uses human agreement (MT-Bench [2306.05685](https://arxiv.org/abs/2306.05685), G-Eval [2303.16634](https://arxiv.org/abs/2303.16634), LLM-Rubric [2501.00274](https://arxiv.org/abs/2501.00274)). Reliability is not validity ([2606.19544](https://arxiv.org/abs/2606.19544); [2609.11144](https://arxiv.org/abs/2609.11144)). The outcome-criterion route has now been opened: Karvetski et al. ([2606.30987](https://arxiv.org/abs/2606.30987)) show in a pre-registered study of 55k human forecast–rationale pairs that LLM-scored Explanation Quality Markers (EQMs) predict accuracy. Two questions remain open. Does this transfer to (i) *LLM-written* text, whose quality variance comes from different failure modes, and (ii) the *holistic rubric judges* that benchmarks actually deploy? Finance supplies a calendar-driven, objective criterion.

## Gap in the literature
- **Karvetski et al. (2606.30987):** this paper owns the generic result (marker judges predict accuracy, outcome-fitted LASSO composite, length bias, post-cutoff transfer). Its texts are human geopolitical rationales. It uses no benchmark rubric judge and no event fixed effects, and it does not ask whether judge-ranked *systems* are ranked by accuracy.
- **ILE (2610.38342):** per-model only (86 assignments).
- **Deep FinResearch Bench ([2604.21006](https://arxiv.org/abs/2604.21006)):** reports judged rigour beside accuracy but never links the two.
- **FinAuditor / Earnings2Insights ([FinNLP 2025](https://doi.org/10.18653/v1/2025.finnlp-2.17)):** team-level criterion, n = 12; every CI includes 0.
- **ValueBlindBench ([2604.25224](https://arxiv.org/abs/2604.25224)):** a pre-registered agreement gate *before* returns exist. It explicitly does not claim to measure skill.
- **WorldReasoner ([2606.11816](https://arxiv.org/abs/2606.11816)):** scores outcome, evidence and reasoning axes side by side. It does not test whether reasoning scores predict outcomes per item.
- **RouteCast ([2607.10972](https://arxiv.org/abs/2607.10972))** (n = 21 venture cases) and **Quality Without Usefulness ([2605.26770](https://arxiv.org/abs/2605.26770))** (XAI narratives): adjacent, small, non-finance.

**Missing:** a per-note, event-fixed-effects test of whether *finance-benchmark rubric judges* track the realised accuracy of *LLM-written* notes. It must separate rubric validity from the judge's own forecasting. It must compare the rubric judge with an EQM-style marker judge, and check whether judge-ranked writer leaderboards match accuracy-ranked ones.

## Proposed approach
**Events.** US quarterly earnings releases (8-K Item 2.02 + EX-99.1) for large and mid-cap firms.
- **W1 (retrospective):** Jan–Nov 2026. A stratified sample of 400 events per season gives 1,200 events.
- **W2 (prospective, pre-registered):** the Q4-2026 season, Jan–Mar 2027, ~800 events. Protocol, models, prompts and code are frozen on OSF, following 2606.30987's pre-registration structure.

**Cutoff gate.** W1 writers and judges must be *released* before 2025-06 and pass an EPS-recall boundary probe (200 firm-quarters from 2026, FinCutBench-style [2611.11588](https://arxiv.org/abs/2611.11588)). The candidates are Qwen2.5 7B/14B/32B ([2412.15115](https://arxiv.org/abs/2412.15115)), Llama-3.1-8B ([2407.21783](https://arxiv.org/abs/2407.21783)), Gemma-3 12B/27B ([2503.19786](https://arxiv.org/abs/2503.19786)) and OLMo-2 7B/13B ([2501.00656](https://arxiv.org/abs/2501.00656)). Vendor cutoffs are unreliable ([2611.06808](https://arxiv.org/abs/2611.06808); [2607.18867](https://arxiv.org/abs/2607.18867)). Any model is admissible on W2, because its events postdate every cutoff.

**Notes.** Each event gets a frozen point-in-time packet: 8 quarters of XBRL facts filtered by `filed` < t, the prior press release, a 10-Q MD&A excerpt, and prices to t−1. There is no web access.
- **Preview note:** a GAAP diluted EPS point forecast with an 80% interval, YoY direction, and the sign of CAR[0,+1].
- **Reaction note:** a rating and the sign of CAR[+2,+20].

**Writers:** 12 configurations (6 open models × {plain, analyst-persona CoT}), one sample each at T = 0.7. On W2 we add a frontier API writer and a 2026 open-weight ≥27B writer, giving 14 configurations.
**Counts:** 12 notes per event × note type, so 2 × 12 × 1,200 = 28.8k notes on W1 and 2 × 14 × 800 = 22.4k on W2.

**Judges.**
- **Rubric judges:** four pre-cutoff families (Qwen2.5-32B-AWQ, Gemma-3-27B 4-bit, OLMo-2-13B, Llama-3.1-8B) apply a 9-item FinRpt/FinResearchBench-II rubric, scored 1–10 with JSON output.
  - Condition (a), full note: all four judges.
  - Condition (b), calls-masked note (call block, numbers and directional adjectives redacted): the two large judges, preview notes only.
- **Marker judge (new baseline):** the two large judges score ~30 EQM-style reasoning markers adapted to earnings notes (preview notes). Following 2606.30987, the markers are combined by a LASSO fitted on W1 seasons 1–2 and then frozen.
- **Judge's own forecast:** each judge also forecasts EPS and direction from the packet alone (one call per event per judge).

**Outcomes.**
- **Realised EPS:** GAAP diluted EPS parsed from the **EX-99.1** income-statement table. Parsing is regex-first with LLM fallback; disagreements and a 5% random sample are hand-checked. Q1–Q3 values are cross-checked against 10-Q XBRL. Q4 is never derived as FY − 9M.
- **EPS error:** scaled absolute error |ÊPS − EPS|/P_{t−1}, plus 80% interval coverage.
- **Direction:** YoY direction hit.
- **Returns:** CARs from a market model (S&P 500, estimated on [−250, −30]), with FF3 as a robustness check.

**Estimand.** For note r on event e, by writer w, scored by judge j:

Acc_r = α_e + δ_w + β_j S_{r,j} + λ_j A_{r,j} + γ′X_r + ε_r.

- A_{r,j} is the note's agreement with judge j's own forecast (|ÊPS_r − ÊPS_j|/P, or a direction-match indicator).
- X_r contains length, number count, hedging rate, packet-number match rate, stated confidence and a same-family indicator.
- SEs are two-way clustered by firm and announcement date.

**Confirmatory hypotheses** (pre-registered, Holm-adjusted across the three; tested on W2, with W1 reported as replication):
- **H1:** the pooled overall rubric score (z-averaged over the four judges, full condition) predicts lower EPS error on preview notes (β < 0), net of A and X.
- **H2:** H1 holds in the calls-masked condition.
- **H3:** the frozen marker composite has incremental validity over the rubric score for EPS error (nested-model partial ρ > 0).

Everything else is **exploratory** and BH-FDR-adjusted within families: per-item and per-judge β, direction and CAR outcomes, and reaction notes.

**Leaderboard audit.** On W2's 14 writers, we rank writers by rubric score, by marker score and by realised accuracy. We report pairwise rank-flip probabilities (event bootstrap) plus Kendall τ with its CI. τ alone is too noisy at k = 14.

**Outcome-calibrated judge (exploratory).** Item reweighting and a LoRA reward model (Qwen2.5-7B, calls-masked note → EPS-error tercile or direction hit; no return targets). Both use a time split: W1 seasons 1–2 → season 3 → W2.

**Leakage pilot (conditional, exploratory).** For two 2026-generation open judges, we run the EPS-recall probe monthly over Jan–Nov 2026 (50 firm-quarters per month) to estimate each judge's effective boundary b_j. Leakage is then estimated *within judge*: β on W1 events before b_j vs after b_j, differenced against the pre-cutoff judges on the same split, with W2 as a placebo. The same-event difference absorbs season mix and judge strength. **Go/no-go:** if no judge has b_j ≥ Mar 2026 (≥ ~1 sampled season, ≈400 events, before the boundary), the arm is reported only as probe results.

## Why this should work
- **Variance.** EPS point forecasts differ across 12 writers on almost every event, so EPS error varies within events even when signs agree. EPSBench ([2610.38293](https://arxiv.org/abs/2610.38293)) reports wide dispersion and poor interval coverage for LLM EPS calls.
- **Power (H1).** W2 has 11.2k preview notes (14 × 800). Event FE (800) and writer FE (14) leave ~10.4k residual df. Announcements cluster on ~150 dates in W2 (~220 in W1), so m ≈ 75 notes per date. With a residual intra-date correlation of 0.01–0.03, the design effect is 1.7–3.2 and the effective n is ≈3.5k–6.4k. Holm's first step for one-sided α = 0.05/3 needs n ≈ 8.8/ρ². The minimum detectable partial ρ is therefore ≈0.037–0.050 on W2 alone and ≈0.025–0.035 pooled with W1 (25.6k preview notes). The pilot estimates the actual correlation before freezing.
- **Sign outcomes are underpowered by design.** Only events where writers disagree carry information. At a disagreement rate of 30% (measured in the pilot), W2 retains ~3.4k notes and an effective n of ~1k–2k, so the MDE is ≈0.06–0.09. That is why sign outcomes are exploratory.
- **Mechanism.** Grounded notes make fewer arithmetic errors, so β < 0 for EPS error via grounding items. Judges reward verbosity and confidence (ValueBlindBench: −2.81 points for terse-correct rationales; 2606.30987: human raters overweight length). Expected headline: "rubric judges detect diligence (mostly by flagging bad notes), not foresight"; 2606.30987's asymmetry predicts validity concentrated in the bottom score quintile, which we test.

## Novelty delta
| | Text being judged | Judge type | Unit + event FE | Prospective pre-registration | Controls judge's own forecast | System-leaderboard audit |
|---|---|---|---|---|---|---|
| Karvetski et al. (2606.30987) | human geopolitical rationales | 60 LLM markers + LASSO | per forecast, no FE | ✓ (analysis) | ✗ | ✗ |
| ILE (2610.38342) | agent research output | expert + LLM rubric | per model | ✗ | ✗ | per model, n = 86 tasks |
| FinAuditor (2612.08550) | shared-task reports | tool-augmented judge | per team, n = 12 | ✗ | ✗ | ✗ (CIs include 0) |
| WorldReasoner (2606.11816) | agent forecasts | reasoning-graph scoring | per task, unlinked | ✗ | ✗ | axes reported separately |
| ValueBlindBench (2604.25224) | investment rationales | rubric judges | per rationale, no outcome | ✓ (agreement gate) | ✗ | ✗ |
| **This work** | LLM-written earnings notes | benchmark rubric **vs** EQM-style markers | per note, event FE | ✓ (Q4-2026 season) | ✓ | ✓ rank-flip probabilities, 14 writers |

## Data
All links checked 2026-12-12/13; no WRDS needed.
- **SEC EDGAR** [full index](https://www.sec.gov/Archives/edgar/full-index/2026/QTR4/) and [full-text search](https://efts.sec.gov/LATEST/search-index?q=%22Item%202.02%22&forms=8-K) (8-K Item 2.02, EX-99.1). **OK**. Public domain; User-Agent required.
- **XBRL companyfacts / submissions APIs:** [data.sec.gov/api/xbrl/companyfacts/](https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json). **OK**. Used for packets (`filed`-filtered) and for the Q1–Q3 cross-check.
- **Daily prices:** [Yahoo chart endpoint](https://query1.finance.yahoo.com/v8/finance/chart/AAPL?range=5d&interval=1d). **OK**. Unofficial; only CARs released.
- **Fama–French factors** (robustness only; updates lag): [Ken French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html). **OK**.
- **Models:** open weights on Hugging Face, e.g. [Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct), [OLMo-2-7B-Instruct](https://huggingface.co/allenai/OLMo-2-1124-7B-Instruct). **OK**.

## Experiments & evaluation
- **Look-ahead safeguards** (all splits time-ordered): release-date gate plus boundary probe for every model; packets built from `filed`/`acceptanceDateTime` stamps; first-filed values; W2 notes and scores hashed and committed to a public repository before each announcement.
- **Baselines** for "what predicts accuracy": length, stated confidence, packet-number match rate, judge-agreement A alone, a seasonal-random-walk call, a cross-fitted embedding ridge, the marker judge, and a human micro-study (150 notes, 2 raters).
- **Statistics:** two-way clustered SEs with a wild-cluster bootstrap by date; Holm adjustment for H1–H3; BH-FDR for exploratory families; TOST (|partial ρ| < 0.05) for EPS outcomes only, a bound justified by the MDE above; rank-flip probabilities.
- **External validity of the writers:**
  - re-estimate H1 excluding notes with packet-number or arithmetic errors, which tests "beyond obvious failures";
  - estimate H1 separately on the two strong W2 writers;
  - test score-quintile asymmetry.
- **Robustness:** FF3 CARs, concurrent-8-K exclusion, size splits, prompt paraphrases, sampling-only (no persona) variation.
- **Transaction costs:** none (no trading claim).

## Expected results & what would count as failure
- **Expected:**
  - H1 holds with modest size (partial ρ ≈ 0.04–0.10), concentrated in the bottom quintile and attenuated but non-zero after A;
  - H2 is weaker than H1;
  - H3 favours markers, giving a small but significant increment;
  - return-sign validity sits near 0;
  - rubric-ranked and accuracy-ranked leaderboards disagree on ≥25% of writer pairs.
- **Failure:**
  - (a) the effect disappears once A is controlled, meaning the "judge" is merely a forecaster. That is publishable as a negative result, but weaker;
  - (b) the probe shows pre-2025 models recall 2026 EPS, leaving W2 only;
  - (c) the W2 pre-registration misses the season start (see Risks).

## Risks & mitigations
| Risk | Severity | Mitigation |
|---|---|---|
| Perceived as incremental over 2606.30987 | High | Lead with the finance-benchmark audit, the rubric-vs-marker comparison and the leaderboard result; cite and adopt its protocol openly |
| Pre-registration slips past ~20 Jan 2027 | High | Freeze a minimal H1–H3 protocol first and add exploratory analyses later. If late, W2 starts at the registration date; registering by 31 Jan loses only ~10% of Q4 events |
| W2 daily operations during the final semester | Medium | Cron-driven pipeline. Preview notes are generated weekly with the packet as of the prior Friday; reaction notes run nightly and auto-hash |
| Weak 7–14B writers | Medium | Two strong W2 writers; failure-excluded re-estimate; claims scoped to the writer pool |
| Masking leaks the call | Medium | Redact directional adjectives too, and treat H2 as secondary to the A-controlled H1 |
| Leakage arm infeasible | Low (now exploratory) | Go/no-go rule above |

## Compute & timeline
**Compute** (one 24 GB GPU, vLLM, prefix caching with notes ordered by event so the rubric and packet are cached):
- generation of 51k notes: ~15M output tokens (~25 GPU-h);
- judging: ~315k calls (205k full-note rubric, 51k masked, 51k marker, 8k own-forecast) with ~0.9k uncached tokens each (~285M) and 80–200 output tokens; ~150 GPU-h for the 27–32B models in 4-bit, plus ~30 GPU-h for the small judges;
- probes and LoRA: ~20 GPU-h.

The total is ≈225 GPU-h. API costs (strong writer on W2, 1.6k notes) are ≤$100 (prices [unverified]).

**Timeline.**
- **Dec 2026–Jan 2027 (M1):** EDGAR crawler, EX-99.1 EPS parser, PIT packets, CARs; boundary probe; 300-event pilot measuring the intra-date correlation and disagreement rate; **OSF registration of H1–H3 by ~20 Jan**.
- **Jan–Feb (M2):** W2 runs live. W1 notes and judging are done, giving the **first result** (H1 on W1 seasons 1–2).
- **Mar (M3):** W1 full analysis, marker LASSO frozen, leakage probe go/no-go.
- **Apr (M4):** W2 outcomes realise (CAR[+20] by late April); confirmatory analysis.
- **May (M5):** leaderboard audit, human micro-study, ARR submission (EMNLP 2027).
- **Jun–Jul (M6–M7):** calibrated judge, optional Q1-2027 replication season, ICAIF 2027 version.

## Skills to learn + reading list
Skills: event-study CARs, two-way-clustered FE regression, Holm/BH, TOST, pre-registration, vLLM/LoRA, EDGAR parsing.

Reading order:
1. Karvetski et al. (2606.30987) and its OSF pre-registration: the template.
2. Zheng et al., MT-Bench (2306.05685): judge biases.
3. Hashemi et al., LLM-Rubric (2501.00274): calibrated judges.
4. Norman et al. (2606.19544) and Aravinthakshan et al. (2609.11144): reliability vs validity.
5. FinRpt (2511.07322) and FinResearchBench II (2607.12252): the rubrics audited.
6. ILE (2610.38342) and ValueBlindBench (2604.25224).
7. HindsightBench (2607.18867) and FinCutBench (2611.11588): effective cutoffs.
8. EPSBench (2610.38293): EPS-forecast scoring.
9. Any textbook event-study chapter (CAR estimation).

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 2 | The generic outcome-validity result belongs to 2606.30987. What remains is a domain extension: benchmark rubric vs marker judges, LLM-written notes, event FE, a judge-forecast control and a leaderboard audit |
| Significance | 3 | Directly relevant to LLM-judged finance leaderboards; the general-ML contribution is now incremental |
| Feasibility (×1.5) | 3 | Data are public and checked; ~225 GPU-h is fine. The January pre-registration and daily W2 operations in the final semester are tight |
| Venue fit | 4 | ICAIF is a direct fit; ARR Findings plausible |
| Risk (higher = lower risk) | 2 | The incremental-novelty perception, a possible "judge = forecaster" null and calendar risk |
| Time to first result | 4 | W1 events exist; H1 on W1 is possible in ~6–8 weeks |
| **Weighted total** | **21.5 / 37.5** | 2×2 + 3 + 3×1.5 + 4 + 2 + 4 |

Pre-review score: 27.0 → post-review: 21.5. Novelty −2 (×2) because 2606.30987 pre-empts the generic claim; significance −1; feasibility −1.5 because the realistic design needs 5× more notes, an EX-99.1 parser and a tight pre-registration date; risk −1. Design fixes (arithmetic, judge-forecast confound, leaky arm) do not restore novelty.
