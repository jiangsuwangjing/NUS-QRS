# Do LLM Judges Know a Good Call? Pre-Registered Criterion Validity of Judge Scores for Financial Research Notes on Post-Cutoff Earnings Events

**One-line pitch:** We generate ~9k LLM-written earnings notes on events that fall after every writer's and judge's training cutoff, score them with four open-weight judge families on FinRpt-style rubrics, and test report by report, with event fixed effects, whether judge scores predict whether each note's own calls come true. The calls are EPS error, YoY direction and abnormal-return sign. The last earnings season is pre-registered and run prospectively. We then fit an outcome-calibrated judge, show how far it reorders a writer leaderboard, and use post-cutoff "leaky" judges to measure how much outcome knowledge inflates judge validity.

**Area(s):** NLP/LLM agents (evaluation of financial-analysis agents) + statistics (measurement validity, pre-registration)
**Contribution type:** (f) evaluation / measurement-validity study (primary) + (d) a released benchmark of notes, judge scores and realised outcomes. The method is not a new agent. Under the LLM-agent cap, this direction should be read as a measurement-science paper.

**Target venues + 2027 deadlines:**
- **EMNLP 2027 via ARR (primary):** 2027 TBA, expect ~May 2027. aclrollingreview.org/dates (checked 2026-12-12) lists ACL 2027 at **4 Jan 2027**, which is too early, and does not yet list the EMNLP 2027 cycle.
- **ACM ICAIF 2027:** 2027 TBA, expect ~early Aug 2027 (2026: 2 Aug, extended to 9 Aug).
- **NeurIPS 2027 E&D:** expect ~early May 2027. **KDD 2028 cycle 1:** expect ~late Jul 2027.

## Problem & motivation
**Finance.** Benchmarks for LLM research agents in finance rank systems with rubric-applying LLM judges: FinRpt ([2511.07322](https://arxiv.org/abs/2511.07322)), FinResearchBench II ([2607.12252](https://arxiv.org/abs/2607.12252)), FinDeepResearch ([2510.13936](https://arxiv.org/abs/2510.13936)), FinReportBench ([2608.04374](https://arxiv.org/abs/2608.04374)) and FinAuditor ([2612.08550](https://arxiv.org/abs/2612.08550)). A judge that rewards fluent text, whether or not the note's calls come true, selects persuasive agents rather than accurate ones. Investor's Last Exam ([2610.38342](https://arxiv.org/abs/2610.38342)) reports that frontier models "fail to translate overall research capability into predictive performance". That is a per-model finding. Nobody knows whether, *within* an event, the note a judge rates higher is the one that turns out right.

**ML.** LLM judges are validated almost only against humans (MT-Bench [2306.05685](https://arxiv.org/abs/2306.05685), G-Eval [2303.16634](https://arxiv.org/abs/2303.16634), LLM-Rubric [2501.00274](https://arxiv.org/abs/2501.00274), [2406.12624](https://arxiv.org/abs/2406.12624)). Recent work warns that reliability is not validity ([2606.19544](https://arxiv.org/abs/2606.19544); [2609.29709](https://arxiv.org/abs/2609.29709)), and that human agreement and outcome association are different criteria ([2609.11144](https://arxiv.org/abs/2609.11144)). Finance is a rare domain where open-ended text has an *external, objective, delayed* criterion: earnings are announced on a calendar and prices are observed. That makes it a clean testbed for **criterion validity** of judges. General evaluation work ignores one twist: a judge trained after the events can "know" the outcome, which contaminates its apparent validity. We turn that confound into a measurement.

## Gap in the literature
- **ILE (2610.38342):** compares research-quality and forecast-accuracy scores *per model* over 86 assignments. It runs no per-report regression of judge score on outcome and fits no outcome-calibrated judge.
- **Deep FinResearch Bench ([2604.21006](https://arxiv.org/abs/2604.21006)):** reports judged rigour beside valuation and forecast accuracy, but never links the two.
- **Earnings2Insights ([FinNLP 2025](https://doi.org/10.18653/v1/2025.finnlp-2.17)) and FinAuditor:** the criterion is a team ranking. FinAuditor's correlations rest on n = 12 teams, and every 95% CI includes 0.
- **ValueBlindBench ([2604.25224](https://arxiv.org/abs/2604.25224)):** a pre-registered agreement gate *before* returns are observable. It explicitly does not claim to measure investment skill. Our study is its post-realisation complement.
- **[2611.22338](https://arxiv.org/abs/2611.22338):** its "evaluation validity" means input and grading integrity checked by experts, not outcome criteria.
- **RouteCast ([2607.10972](https://arxiv.org/abs/2607.10972)):** venture strategy, n = 21. A blind LLM judge reached AUC 0.678 and an identity-exposed judge 0.761. This is precedent for our "leaky judge" arm.
- **Outcome-scored forecasting benchmarks** (EPSBench [2610.38293](https://arxiv.org/abs/2610.38293), FinForesight [2611.01621](https://arxiv.org/abs/2611.01621), FinDeepForecast [2601.05039](https://arxiv.org/abs/2601.05039), [2610.24268](https://arxiv.org/abs/2610.24268)) score the *forecasts*, never whether a text judge tracks them.

**Missing:** a large-N, per-report, pre-registered test of whether LLM-judge rubric scores (overall, per item, per judge family) predict the realised accuracy of each note's own calls, with event fixed effects. Also missing are an outcome-calibrated judge with a measured leaderboard reordering, and a quantified judge-leakage effect from judges whose cutoff postdates the events.

## Proposed approach
**Events.** US quarterly earnings releases (8-K Item 2.02 with EX-99.1) for ~1,000 large and mid-cap firms, in two windows:
- **Retrospective window W1:** Jan–Nov 2026, ≈3 seasons, ~2,000–2,500 events.
- **Prospective, pre-registered window W2:** the Q4-2026 season, Jan–Mar 2027, ~800 events. The protocol, models, prompts and analysis code are frozen on OSF before the first W2 announcement.

**Cutoff gate (hard constraint).** Every writer and judge in the main analysis must have been *released* before 2025-06. The candidates are Qwen2.5 7B/14B/32B ([2412.15115](https://arxiv.org/abs/2412.15115)), Llama-3.1-8B ([2407.21783](https://arxiv.org/abs/2407.21783)), Gemma-3 12B/27B ([2503.19786](https://arxiv.org/abs/2503.19786)) and OLMo-2 7B/13B ([2501.00656](https://arxiv.org/abs/2501.00656)). OLMo-2's corpus is open, which allows document-level contamination checks. Vendor cutoffs are unreliable ([2611.06808](https://arxiv.org/abs/2611.06808)), so each model must also pass a **measured-boundary probe**: recall of actual GAAP EPS for 200 firm-quarters disclosed in 2026, FinCutBench-style ([2611.11588](https://arxiv.org/abs/2611.11588), which itself uses Qwen2.5 as its pre-window control). A model is admitted only if its recall is no better than a seasonal-random-walk guess.

**Notes (writers).** Each event gets a frozen point-in-time packet: 8 quarters of XBRL facts as of t−1 (filtered by filing date), the previous press release, a 10-Q MD&A excerpt, and prices to t−1. There is no web access. Two note types:
- **Preview note** (written before the release). Calls: EPS point forecast with an 80% interval, YoY EPS direction, and the sign of the announcement-window abnormal return CAR[0,+1].
- **Reaction note** (written after EX-99.1 is released, before the next open). Calls: a Buy/Hold/Sell rating and the sign of the post-announcement drift CAR[+2,+20].

Each note ends with a JSON call block. Six writer configurations (3 families × {plain, analyst-persona CoT}) each produce 1–2 samples at T = 0.7, giving ~9k notes.

**Judges.** There are four open families: Qwen2.5-32B-AWQ, Gemma-3-27B (4-bit), OLMo-2-13B and Llama-3.1-8B. They use a 9-item rubric adapted from FinRpt and FinResearchBench II: factual accuracy against the packet, evidence grounding, reasoning coherence, valuation logic, risk discussion, specificity/falsifiability, clarity, internal consistency and an overall score. Scoring is 1–10 with item rationales, under two conditions: **(a) full note** and **(b) calls-masked note** (call block and conclusion numbers redacted). The masked condition separates reasoning quality from the judge agreeing with the call. Judges never see outcomes.

**Leaky-judge arm.** Two judges whose cutoff *postdates* W1 are added: a recent open model and one frontier API judge. Their validity on W1 is compared with the pre-cutoff judges on the *same notes*. W2 is the placebo, because it is scored (and timestamped) before the announcements, so no judge can know those outcomes.

**Outcomes.**
- **EPS:** realised GAAP diluted EPS from the subsequent 10-Q/10-K XBRL facts, with a scaled absolute error |ÊPS − EPS|/P_{t−1} and 80% interval coverage.
- **Direction:** YoY direction hit.
- **Returns:** FF3 abnormal returns (estimated on [−250, −30]), scored by sign hit and signed CAR. A rating is correct if CAR[+2,+20] has its sign and exceeds ±1%.

**Estimands.** For note r on event e, by writer w, scored by judge j:

Acc_r = α_e + δ_w + β_j · S_{r,j} + γ′X_r + ε_r,

with event fixed effects α_e, controls X_r (length, number count, hedging rate, packet-number match rate, stated confidence) and two-way clustering by firm and date. H1: β_j > 0 for the overall score. Secondary: per-item β (BH-FDR over items × judges × outcomes), full vs masked β, family heterogeneity, and the leakage contrast Δ_leak = β_post-cutoff − β_pre-cutoff on W1 vs W2. TOST with |partial ρ| < 0.05 certifies nulls as practically zero.

**Outcome-calibrated judge.** Two variants are fit:
- (i) **Linear reweighting:** item weights w fit by cross-fitted logistic or ordinal regression of outcome hit on item scores, using a time split (fit on W1 seasons 1–2, test on season 3 and on W2).
- (ii) **Small reward model:** a LoRA fine-tune of Qwen2.5-7B on (calls-masked note → realised hit) pairs, with the same time split.

Both are compared with the raw judge on held-out AUC and Brier score. **Leaderboard reordering:** writer configurations are ranked by the raw judge, the calibrated judge and realised accuracy, and the rankings compared by Kendall τ with event-bootstrap CIs.

## Why this should work
- **Variance on both sides.** Persona and sampling variation across families gives within-event differences in text and calls. EPSBench and FinCutBench show that model EPS calls vary widely and are often wrong.
- **Power.** Within-event effective n ≈ 6k, while partial ρ = 0.05 needs n ≈ 2.5k for 80% power (one-sided α = 0.05). A null is therefore informative.
- **Mechanisms in both directions.** For positive validity: grounded, consistent notes make fewer arithmetic errors, so their EPS calls should be closer. For null or negative validity: judges reward verbosity and confidence (ValueBlindBench: −2.81 points for terse-correct rationales), and return signs are near coin flips. We expect β > 0 for EPS, via the grounding items, and β ≈ 0 for returns. That would be the headline: "judges detect diligence, not foresight."
- **The leaky arm has a known direction.** β should be inflated on W1 but not on W2 (cf. RouteCast).

## Novelty delta
| | Per-report unit | Outcome criterion | Event FE / controls | Large N | Pre-registered, prospective | Judge-cutoff leakage measured | Outcome-calibrated judge |
|---|---|---|---|---|---|---|---|
| ILE (2610.38342) | ✗ (per model) | ✓ forecast + simulated returns | ✗ | 86 tasks | ✗ | frozen info set for agents, not judges | ✗ |
| Deep FinResearch Bench (2604.21006) | ✗ | ✓ side by side | ✗ | small | ✗ | ✗ | ✗ |
| FinAuditor (2612.08550) / Earnings2Insights | ✗ (per team) | team ranking / human decision returns | ✗ | n = 12 teams | ✗ | ✗ | ✗ |
| ValueBlindBench (2604.25224) | per rationale | ✗ (agreement only) | ✗ | 1,100 | ✓ (agreement gate) | ✗ | ✗ |
| RouteCast (2607.10972) | ✓ | ✓ venture outcomes | ✗ | 21 | ✓ ablation | partial (identity exposure) | ✗ |
| **This work** | ✓ | ✓ EPS / direction / CAR | ✓ | ~9k notes | ✓ (Q4-2026 season) | ✓ (pre- vs post-cutoff judges, W1 vs W2) | ✓ + reordering τ |

## Data
All links checked on 2026-12-12.
- **SEC EDGAR full index** (8-K filings, Item 2.02 / EX-99.1): [sec.gov/Archives/edgar/full-index/](https://www.sec.gov/Archives/edgar/full-index/2026/QTR3/). Link checked 2026-12-12: **OK**. 2026 QTR4 `form.idx` lists 13,194 8-K filings. Public domain, free; a declared User-Agent is required.
- **EDGAR full-text search** (to filter Item 2.02): [efts.sec.gov/LATEST/search-index](https://efts.sec.gov/LATEST/search-index?q=%22Item%202.02%22&forms=8-K). GET checked 2026-12-12: **OK** (1,402 hits for Oct 2026). A HEAD request returns 403, which is expected.
- **XBRL company facts API** (EPS, point-in-time via `filed` dates): [data.sec.gov/api/xbrl/companyfacts/](https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json). GET checked 2026-12-12: **OK** (3.9 MB for AAPL). **Submissions API** [data.sec.gov/submissions/](https://data.sec.gov/submissions/CIK0000320193.json): **OK**.
- **Daily prices:** Yahoo chart endpoint [query1.finance.yahoo.com/v8/finance/chart/](https://query1.finance.yahoo.com/v8/finance/chart/AAPL?range=5d&interval=1d). Link checked 2026-12-12: **OK**. Unofficial, so only CARs are released, never raw prices.
- **Fama–French factors:** [Ken French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html). Link checked 2026-12-12: **OK**. Free.
- **Open-weight models (Hugging Face):** [Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) (Apache-2.0), [OLMo-2-7B-Instruct](https://huggingface.co/allenai/OLMo-2-1124-7B-Instruct) (Apache-2.0), [Gemma-3-12B-it](https://huggingface.co/google/gemma-3-12b-it) and [Llama-3.1-8B-Instruct](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct) (gated). Links checked 2026-12-12: **OK**. Vendor cutoffs were not readable [unverified], so the probe is mandatory.
- **Earnings2Insights** ([ACL Anthology](https://aclanthology.org/2025.finnlp-2.17/)). Link checked 2026-12-12: **OK**. Used only for an auxiliary human-vs-judge check: its 2024 events predate the judges' cutoffs.
- **Optional [WRDS]:** I/B/E/S consensus as an extra benchmark and control. It is not required, because each note's own call is scored against realised EPS, and a seasonal-random-walk benchmark replaces consensus.

## Experiments & evaluation
- **Look-ahead safeguards:** release-date gate plus measured-boundary probe for every model; packets built from EDGAR `filed`/`acceptanceDateTime` stamps; first-filed XBRL values (no restatements); prices to t−1; W2 notes and scores hashed and committed before outcomes exist.
- **Baselines for "what predicts accuracy":** note length, stated confidence, packet-number match rate, a seasonal-random-walk call, a cross-fitted embedding ridge, and a human micro-study (150 notes, 2 finance-literate raters).
- **Statistics:**
  - two-way clustered SEs and wild-cluster bootstrap by date;
  - BH-FDR across item × judge × outcome;
  - TOST equivalence;
  - Kendall τ with event bootstrap;
  - judge-family heterogeneity by interaction terms;
  - the leakage contrast as a difference-in-differences (judge cutoff × window).
- **Splits:** time-ordered calibration (seasons 1–2 → season 3 → W2). There is no random split anywhere.
- **Robustness:** market-model CAR, dropping events with concurrent 8-K items, size splits, preview vs reaction notes, rubric-prompt paraphrases.
- **Transaction costs:** no trading claim. An illustrative high-score-note portfolio is reported with 10 bps per side.

## Expected results & what would count as failure
- **Expected:** modest validity for EPS error and direction (partial ρ ≈ 0.05–0.15, via grounding items); return-call validity TOST-equivalent to 0; families disagree in validity even when they agree in scores; masked β < full β; Δ_leak > 0 on W1 and ≈ 0 on W2; the calibrated judge gains a few AUC points and reorders writers (τ ≈ 0.3–0.6).
- **Failure:** (a) near-identical calls within events, leaving no outcome variance (visible in the pilot; add families and personas); (b) the probe shows pre-2025 models know 2026 EPS, which would leave W2 only (~800 events, still powered for H1); (c) effects both null and non-equivalent, i.e. underpowered (unlikely at N ≈ 9k).

## Risks & mitigations
| Risk | Severity | Mitigation |
|---|---|---|
| Scoop by the ILE / FinAuditor / ValueBlindBench groups | High | arXiv the pre-registration in Jan 2027; the prospective W2 season and leaky-judge arm are hard to copy fast |
| "Just a correlation study" | Medium | Pre-registration, TOST, leakage DiD, calibrated judge with reordering; release the dataset |
| Open 7–14B writers are weaker than production agents | Medium | The question is about *judges*. Add one API writer on W2 only, where events postdate its cutoff (≤ $50) |
| Persona variation is artificial | Medium | Robustness check using same-prompt sampling variation only |
| LLM-agent cap in the final 10 | Medium | Framed as measurement science, applicable to any report generator |

## Compute & timeline
**Compute.** One 24 GB GPU with vLLM: generation ~8M output tokens (~10–15 GPU-h); judging 4 judges × 2 conditions × 9k notes × ~2.5k tokens ≈ 180M prefill (~40–70 GPU-h, 4-bit 27–32B); LoRA ~10 GPU-h. Total < 150 GPU-h.
**API cost.** Leaky-arm frontier judge: ≈ 45M in / 7M out tokens, ≈ $240 at ~$3/$15 per M tokens (prices [unverified]); a cheaper tier costs ~$30–60. Budget ≤ $300.

**Timeline.**
- **Dec 2026–Jan 2027 (M1):**
  - EDGAR 8-K Item 2.02 crawler, PIT XBRL packets, CAR pipeline;
  - measured-boundary probe on all models;
  - pilot of 300 events;
  - **OSF pre-registration and arXiv protocol note before ~20 Jan 2027**, when W2 announcements start.
- **Jan–Feb (M2):** generate W1 notes; run judges; **first result** (H1 on W1 seasons 1–2). During W2, generate and score notes *before* each announcement, in daily batches.
- **Mar (M3):** W1 full analysis, per-item FDR, calls-masked arm, leaky-judge arm on W1.
- **Apr (M4):** W2 outcomes realise (CAR[+20] by ~end-April). Pre-registered confirmatory analysis.
- **May (M5):** outcome-calibrated judge, reordering, human micro-study, write-up. **EMNLP 2027 ARR submission (~May).**
- **Jun–Jul (M6–M7):** second prospective season (Q1-2027), API-writer arm, ICAIF 2027 / KDD 2028 version.

## Skills to learn + reading list
Skills: event-study CARs, two-way-clustered FE regression, TOST, pre-registration, vLLM/LoRA, EDGAR/XBRL parsing.

Reading order:
1. Zheng et al., MT-Bench judge (2306.05685): judge biases.
2. Hashemi et al., LLM-Rubric (2501.00274): the template for the calibrated judge.
3. Norman et al. (2606.19544) and Aravinthakshan et al. (2609.11144): reliability vs validity.
4. FinRpt (2511.07322) and FinResearchBench II (2607.12252): the rubrics being audited.
5. ILE (2610.38342): the closest per-model finding.
6. ValueBlindBench (2604.25224): pre-registered judge gating.
7. FinCutBench (2611.11588) and Qian et al. (2611.06808): measuring cutoffs.
8. EPSBench (2610.38293): EPS-forecast scoring.
9. Kim, Muhn & Nikolaev (2407.17866): EPS direction from financial statements.
10. An event-study chapter (CAR estimation) from any empirical-finance textbook.

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 3 | The per-report, pre-registered criterion-validity design plus leaky-judge measurement is unclaimed. But "judged quality ≠ predictive accuracy" is already suggested per model (ILE) and per team (FinAuditor), so novelty is medium |
| Significance | 4 | It bears on every LLM-judged finance benchmark and, more generally, on judge validation with delayed ground truth |
| Feasibility (×1.5) | 4 | All data are free and checked today; open models fit on one GPU; API spend ≤ $300. The binding constraint is the calendar (W2 outcomes by end-April) |
| Venue fit | 4 | EMNLP/ACL evaluation track and ICAIF are a direct fit; NeurIPS E&D is plausible |
| Risk (higher = lower risk) | 3 | Scoop risk from active groups. A null result needs good framing; open-writer realism may be questioned |
| Time to first result | 4 | W1 events already exist, so H1 on 2026 events is possible within ~6–8 weeks |
| **Weighted total** | **27.0 / 37.5** | 3×2 + 4 + 4×1.5 + 4 + 3 + 4 |
