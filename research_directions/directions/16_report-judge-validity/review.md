# Phase 5 review — 16 report-judge-validity (Reviewer 2, ACL/EMNLP 2027 via ARR; ICAIF 2027 secondary)

Reviewed 2026-12-13 by a fresh subagent that did not write the proposal. Files read: proposal.md, related_work.md, novelty_check.md.

**Verdict: NOT KILLED, but a closely related paper the novelty check missed weakens the claim.** Karvetski et al., arXiv 2606.30987 (verified), already ran a pre-registered, large-N test showing that LLM-scored rationale quality predicts the realised accuracy of each forecast. It also includes an outcome-fitted (LASSO) composite, a length confound and post-cutoff transfer. The domain differs: human geopolitical forecasts, not LLM-written finance notes judged by finance-benchmark rubrics. That leaves room for this proposal, but it removes the proposal's "ML" framing.

## Summary
The proposal would generate ~9k earnings notes (preview and reaction) from pre-2025-06 open models (7–14B) on 2026 and Q1-2027 US earnings events. Four open judges would score them on a 9-item FinRpt-style rubric, in full and calls-masked form. The core test regresses each note's realised call accuracy (EPS error, YoY direction, CAR sign) on its judge score, with event and writer fixed effects. Two more arms follow:
- a "leaky judge" difference-in-differences: judges whose cutoff postdates the events, compared on the retrospective window W1 vs the prospective window W2;
- an outcome-calibrated judge (item reweighting and a LoRA reward model), with the leaderboard reordering it causes measured by Kendall τ.

The prospective Q4-2026 season (W2) would be pre-registered on OSF before ~20 Jan 2027.

## Novelty attack

### Search log (independent of novelty_check.md; 2026-12-13)
| # | Source | Query / action | Result |
|---|---|---|---|
| 1 | OpenAlex (lit.py) | "LLM evaluator scores analyst report quality predict forecast accuracy realized earnings", from 2025-06 | API error (JSON decode); no results |
| 2 | OpenAlex (lit.py) | "judge score correlates with ground truth correctness delayed outcomes forecasting rationale quality", from 2026-01 | API error; no results |
| 3 | WebSearch | LLM-as-a-judge scores financial analysis reports predict realized earnings forecast accuracy arXiv 2026 | Adjacent only (2412.01069, 2407.17866, 2610.24268, Fin-RATE 2602.07294, FinNLP 2025 report-judge) |
| 4 | WebSearch | "criterion validity" LLM judge realized outcomes forecasting rationales 2026 | **2606.30987 (Karvetski et al.)**; 2602.01684 Strategic Foresight; ValueBlindBench |
| 5 | WebSearch | does LLM judge rating of forecast rationale quality predict forecast accuracy, Brier, resolved questions | 2606.30987 again; WorldReasoner 2606.11816 |
| 6 | WebSearch (SSRN/accounting, as novelty_check requested) | textual quality of analyst reports, machine-scored, predicts forecast accuracy, LLM grading | 2502.20489, 2411.13813, 2512.19705: report text → returns, no judge. No accounting-literature killer |
| 7 | WebSearch, last 6 months | LLM judge knowledge cutoff hindsight leakage, evaluator knows outcome, inflates validity | HindsightBench 2607.18867, Simulated Ignorance Fails 2601.13717, Pitfalls 2506.00723. None measures leakage *in judges*, but HindsightBench undermines the leaky-arm design (see below) |
| 8 | WebSearch, last 6 months | outcome-grounded reward model, equity research report, realized returns, judge calibration (Nov/Dec 2026) | Future-as-Label 2601.06336, Trade-R1 2601.03948, outcome-based RL 2505.17989: outcome rewards for forecasters, not judges of reports |
| 9 | WebSearch, forward citations | "Explanation Quality Markers" / 2606.30987 citations | No finance follow-up found |
| 10 | arXiv API, sort=submittedDate | `abs:judge AND abs:(rationale OR report OR note) AND abs:(accuracy OR outcome) AND abs:(earnings OR analyst OR forecast)` | 23 hits, none on target (closest: 2605.26770 "Quality Without Usefulness", XAI narratives) |
| 11 | arXiv abs page + lit.py text | Read 2606.30987 abstract, introduction and methods (pre-registration, LASSO composite, post-cutoff Study 4) | See findings |
| 12 | arXiv abs page | Read 2607.18867 abstract | Effective cutoffs precede vendor dates by up to 8 months; date-trigger behaviour is present in 2026-generation models and absent in 2024 open-weight models |

Sources: OpenAlex (failed today), WebSearch (general, SSRN-oriented, forward-citation style), arXiv API, arXiv abs/html pages. Ids were verified with `lit.py verify` (arXiv): 2606.30987, 2606.11816, 2602.01684, 2607.18867, 2601.13717, 2506.00723.

### Findings
1. **Karvetski, Huang, Kučinskas, Flechner, Hu, Tetlock, Karger. "Measuring Judgment Quality in Natural-Language Explanations: Evidence from Forecasting Tournaments", arXiv 2606.30987 (Jun 2026). Not cited in the proposal.** I read the abstract, introduction and methods. The paper:
   - scores 60 rationale-quality patterns with GPT-4o and maps them to a single composite with LASSO (an outcome-fitted judge);
   - tests the composite in a **pre-registered** analysis of **55,463** forecast–rationale pairs;
   - finds a per-forecast correlation with realised accuracy of r = .19 (pre-LLM text methods: r = .06);
   - finds that human ratings overweight length;
   - shows transfer to a dataset collected **after the LLM's knowledge cutoff** (r = .16), explicitly to rule out memorisation.

   This study pre-empts several parts of the proposal: the generic "criterion validity of LLM text judges against delayed outcomes" contribution, the pre-registration selling point, the outcome-calibrated judge variant (i), and the "judges reward length" storyline. The proposal's ML-side claim that judges "are validated almost only against humans" is now false as stated.

   **Not a kill**, for four reasons: the texts are human-written and geopolitical, not LLM-written finance notes; the judges are pattern markers, not the holistic rubric judges used by FinRpt-style benchmarks; it has no event fixed effects; and it has no leaky-judge contrast or leaderboard reordering.
2. **2607.10972 (RouteCast) and 2611.22338** are correctly characterised in the proposal and are not killers.
3. **HindsightBench 2607.18867** does not kill novelty. It does show that vendor cutoffs can be **8 months later** than effective cutoffs, which damages the leaky-judge arm (see the evaluation attack).
4. **WorldReasoner 2606.11816** scores forecasting agents on outcome, evidence and reasoning axes, but does not test whether reasoning scores predict outcomes per item. It is adjacent and should be cited.
5. No finance paper does the per-report judge → outcome regression. The finance-specific gap claimed in novelty_check.md survives.

**Net novelty:** medium-low. The defensible delta is now (a) finance benchmarks' rubric judges audited on the notes those benchmarks generate, (b) the judge-leakage difference-in-differences, and (c) the reordering of a finance leaderboard. The generic measurement contribution belongs to 2606.30987.

## Evaluation attack
1. **The leaky-judge arm is infeasible as specified.**
   - W1 runs Jan–Nov 2026. A judge whose *effective* cutoff postdates W1 would need training data through ~Nov 2026. In Dec 2026 no such model exists.
   - HindsightBench (2607.18867) measures effective cutoffs up to 8 months earlier than vendor dates. A judge released in late 2026 probably "knows" only roughly Q1 2026.
   - So Δ_leak could be estimated only on a slice of W1 (perhaps one season, ~700 events), whose boundary has to be measured with the same EPS-recall probe used for the gate.

   The DiD also confounds "post-cutoff" with "newer and stronger judge". W2 helps only if the judge-strength × window interaction is zero. A stronger judge may reason better on W2 events too, but it might differ by window for reasons unrelated to leakage, such as the Q4 season mix. A within-judge contrast is needed: the same post-cutoff judge on events before vs after its measured boundary.
2. **The note count and the fixed-effects design do not add up.**
   - 6 writer configs × 1–2 samples × 2 note types × ~3,000 events gives 36k–72k notes, not ~9k.
   - At 9k there are ~1.5 notes per event × note type. Event FE plus writer FE then leaves very few degrees of freedom, and the claimed "effective n ≈ 6k" is not justified.
   - For return calls, accuracy varies within an event *only when writers disagree on the sign*. 7–14B models given the same packet will often agree, so the informative sample is the disagreement subset, which is unknown and possibly small.

   The power calculation must use the expected disagreement rate and the two-way cluster design effect. Earnings dates are heavily concentrated, giving roughly 200–250 date clusters.
3. **The full-note β is confounded by the judge's own forecasting.** In the full condition the judge sees the packet and the calls. A judge that forecasts EPS itself and rewards notes that agree with it will show β > 0 even with no rubric validity. That would make it a forecaster, not a quality judge.
   - The calls-masked control leaks, because hedged language and directional adjectives survive redaction.
   - Required controls: the judge's own standalone forecast, and "agreement with the judge's forecast" entered as a covariate.
4. **External validity of the writers.** The benchmarks being audited (FinRpt, FinResearchBench II, FinDeepResearch) rank frontier and deep-research agents. Validity estimated on notes from Qwen2.5-7B, Llama-3.1-8B and OLMo-2 may not transfer, because quality variance is concentrated in obvious failures (arithmetic slips, hallucinated numbers). 2606.30987 found the same asymmetry: scores spot bad forecasters, not good ones. The "single API writer on W2 only" mitigation is too thin to address this.
5. **EPS ground truth for W2 (Q4 season) is harder than claimed.**
   - Q4 standalone diluted EPS is often not XBRL-tagged in the 10-K, which carries full-year and cumulative figures. Q4 = FY − 9M is not valid for EPS, because share counts change.
   - The 10-K arrives up to 60–90 days after the release.
   - Realised EPS should come from the EX-99.1 press-release figure, parsed and spot-checked. A GAAP vs non-GAAP mismatch with the writers' calls is also likely.

   (Checked today: the companyfacts API returns `EarningsPerShareDiluted` rows with `filed` dates, but these are 10-Q/10-K vintages.)
6. **Multiple testing.** The family is 9 items × 4 judges × 2 masking conditions × ≥4 outcomes × 2 note types ≈ 576 tests. BH-FDR across all of them leaves little power for item-level claims. The pre-registration should name 1–3 confirmatory hypotheses (overall score, EPS error, pooled judges) and treat everything else as exploratory.
7. **Calibrated judge and reordering.** With only 6 writer configurations, Kendall τ on a ranking of 6 has a huge bootstrap CI, so "reorders the leaderboard" will be statistically weak. Either add writers (≥12 configurations) or report pairwise rank-flip probabilities. The LoRA reward model trained on "calls-masked note → hit" for return signs will learn near-noise. Restrict it to EPS and direction.
8. **Minor points.**
   - CAR uses FF3. The Ken French library updates with a lag, so use the market model as primary for W2, or confirm the factor update date.
   - Yahoo's chart endpoint is unofficial (it returned 200 today) but acceptable if only CARs are released.
   - The TOST bound |partial ρ| < 0.05 is fine for EPS but should be justified against noise in return signs.

## Feasibility attack
- **Data:** confirmed today with curl. EDGAR 2026 QTR4 form.idx returns 200 (35.8 MB). The companyfacts API returns 200. EFTS Item 2.02 search returns 200. The Yahoo chart endpoint returns 200. The Ken French library returns 200. The Hugging Face pages for OLMo-2-13B, Gemma-3-27B and Qwen2.5-32B-AWQ return 200. Data is fully public, and no WRDS access is needed.
- **Compute:** ~150 GPU-hours on a 24 GB card is plausible at 9k notes. At the 36k–72k notes the design actually implies, judging grows 4–8×. 4 judges × 2 conditions × 72k notes is ~576k judge calls of ~2.5k tokens each (≈1.4B prefill tokens), well over 500 GPU-hours for 27–32B models in 4-bit. The scale must be cut or the plan restated.
- **Timeline:** the critical risk.
  - A solo student must build the 8-K Item 2.02 crawler, point-in-time XBRL packets, the CAR pipeline, a boundary probe for 8+ models, a 300-event pilot and a frozen OSF protocol by ~20 Jan 2027, over the holiday period. Missing that date forfeits the prospective W2, which is the main differentiator.
  - W2 also needs notes generated and scored daily before each announcement throughout Jan–Mar. That is an operations burden during the final undergraduate semester.
  - EMNLP ARR (~May 2027) is reachable only if nothing slips.
- **Skills:** fixed-effects regression with two-way clustering, event studies and TOST are learnable. Reading 2606.30987's pre-registration (OSF) would give a ready template.

## Score & recommendation
**Score: 5/10. Weak reject** in current form at ARR. At ICAIF it would be borderline accept, provided the leaky arm is fixed and 2606.30987 is engaged.

Strengths: a real finance gap, all data public and checked, a prospective pre-registered season, and a timely audit target (LLM-judged finance leaderboards).

Weaknesses:
- The generic contribution is pre-empted by 2606.30987 (uncited).
- The leaky-judge arm is infeasible as stated because of effective cutoffs.
- The note-count and power arithmetic are inconsistent.
- The full-condition β is confounded by the judge's own forecasting.
- Weak 7–14B writers limit the relevance to the benchmarks being audited.
- The January pre-registration deadline is very tight.

## Required changes
1. **Engage 2606.30987 head-on and narrow the claim.** Cite it and remove "judges are validated almost only against humans". Reposition the paper as the *finance-benchmark-rubric* and *LLM-written-note* replication and extension. Adopt its pre-registration structure, and add its EQM-style marker judge as a baseline against the holistic FinRpt rubric judge. That comparison is a new, publishable result in itself.
2. **Redesign the leaky-judge arm around measured cutoffs.**
   - Run the EPS-recall probe monthly on the candidate post-cutoff judges to find each judge's effective boundary b_j.
   - Estimate leakage *within judge*: events before vs after b_j, with W2 as the placebo.
   - Restrict to the W1 slice that falls before b_j, and report its N.
   - If no available judge has b_j ≥ ~Mar 2026, drop the arm, or demote it to a pilot, rather than promise it.
3. **Fix the design arithmetic and identification.**
   - State notes per event × note type, and power the study on the *within-event call-disagreement* subset, with the date-cluster design effect.
   - Add the judge's own standalone forecast and "agreement with the judge" as controls for the full-condition β.
   - Pre-register at most 3 confirmatory hypotheses.
   - Raise writer diversity to ≥12 configurations, including ≥1 stronger model on W2, so that leaderboard reordering is estimable.
   - Take W2 realised EPS from EX-99.1, not from Q4 XBRL.

## Author response
