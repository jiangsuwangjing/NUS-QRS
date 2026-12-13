# Phase 6 — scoring and selection (2026-12-13)

Rubric from METHOD.md: Novelty ×2, Significance, Feasibility ×1.5, Venue fit, Risk (higher = lower risk), Time to first result; max 37.5.
The lead re-scored every direction **after** its Phase 5 review (fresh Reviewer-2 subagent; review score /10 in the last column).
Where an author revision already ran, its post-review score was used. Deep-dive (pre-review) scores were 23.0–27.0 and are not used for ranking.

| Rank | NN | slug | Area(s) | N | S | F | V | R | T | **Total** | Review /10 | Decision |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 01 | graph-placebo-test | industry/firm + stats | 2.5 | 3 | 3 | 4 | 3 | 4 | **23.5** | 5 (6–7 ICAIF) | keep |
| 2 | 08 | hedging-benchmark-power | derivatives | 3 | 3 | 4 | 3 | 3 | 4 | **25.0** | 5 | keep |
| 3 | 13 | sbi-misspecified-abm | generative/simulation | 3 | 3 | 4 | 4 | 2 | 4 | **25.0** | 5 (3 NeurIPS) | keep |
| 4 | 05 | post-publication-survival-audit | stats + asset pricing | 3 | 3 | 4 | 4 | 3 | 3 | **25.0** | 5 (6 ICAIF) | keep |
| 5 | 02 | edgar-supply-chain-graph | industry/firm | 3 | 3 | 4 | 4 | 3 | 3 | **25.0** | 5 (~7 rescoped) | keep |
| — | 16 | report-judge-validity | NLP/LLM agents | 2 | 3 | 3 | 4 | 2 | 4 | **21.5** | 5 | dropped after author revision (Karvetski et al. 2606.30987 narrows novelty to medium-low) |
| 7 | 07 | portfolio-cross-paradigm-bench | portfolio | 2.5 | 3 | 3.5 | 4 | 3 | 3 | **23.25** | 4 (6 ICAIF) | keep |
| 8 | 11 | lob-wilds-natural-shift | microstructure | 3 | 3 | 3 | 4 | 3 | 4 | **24.5** | 5 (6–7 ICAIF) | keep |
| 9 | 15 | memorisation-home-bias | NLP/LLM | 3 | 3 | 4 | 4 | 2 | 4 | **25.0** | 5 | keep |
| 10 | 12 | adverse-selection-conformal-quoting | microstructure + stats | 2 | 3 | 4 | 3 | 2 | 4 | **22.0** | 5 (6–7 fixed) | keep (diversity tiebreak, see below) |
| 11→in | 03 | pit-twin-firm-similarity | industry/firm + NLP | 3 | 3 | 3 | 4 | 3 | 3 | 23.5 (pre-revision) | 5 | **brought in** to replace 16; revision pending |
| 12 | 14 | llm-sim-leakage-protocol | generative/sim + NLP | 2 | 4 | 3 | 4 | 3 | 4 | 23.5 | 5 | drop |
| 13 | 17 | agent-eval-power-audit | LLM agents + stats | 2 | 3 | 3 | 4 | 3 | 4 | 22.5 | 4 | drop |
| 14 | 04 | conformal-fdr-stock-selection | stats + asset pricing | 2 | 3 | 4 | 3 | 2 | 4 | 22.0 | 3 (5 ICAIF) | drop |
| 15 | 10 | rashomon-capital-arbitrage | risk | 2 | 4 | 3 | 4 | 2 | 3 | 21.5 | 4 | drop |
| 16 | 19 | probe-order-collusion-test | market integrity | 2 | 3 | 3 | 3 | 2 | 4 | 20.5 | 4 | drop |
| 17 | 18 | ncl-llm-forecasters | market design + LLM | 3 | 3 | 2 | 3 | 2 | 3 | 20.0 | 4 | drop |
| 18 | 06 | factor-zoo-concept-probes | asset pricing [WRDS] | 2 | 3 | 3 | 3 | 2 | 3 | 19.5 | 4 | drop |
| — | 09 | arb-free-conformal-iv | derivatives + stats | — | — | — | — | — | — | 22.0 (pre-review) | — | dropped in Phase 4: TAKEN (ICAIF 2026 ArbCal) |

## Main reasons for the post-review changes
- **03:** the review found the proposal mischaracterised Brini (arXiv 2611.14325), which already measures a vintage look-ahead premium on a similarity task; the d = 0 identification error and survivorship in Stooq lower Feasibility and Time.
- **04:** the method reduces to a trailing hit-rate gate that uses no test-date information (Novelty 3→2, Risk 3→2).
- **06:** T1 is circular, placebos are not a null, A-share data are price-only, US needs WRDS.
- **10:** G1 is vacuous at realistic n and is already Fisher–Rudin–Dominici (JMLR 2019) Prop. 7; the capital-convexity claim is false.
- **14:** four 2026 neighbours (2611.22177, 2610.39939, 2603.17692, 2610.18602) cover every test ingredient; label-swap test confounded.
- **16:** Karvetski et al. (arXiv 2606.30987) already show LLM-scored rationale quality predicts realised accuracy; the leaky-judge arm needs redesign (Risk 3→2).
- **17:** SSRN 7729500 (Chowdhury & Sadat 2026) pre-empts the noise-band audit; logs too thin to estimate scaffold effects.
- **18:** λ=1 reward is linear (drives reports to 0/1); Prop. 1 false for standard MSR; compute 3–5× underestimated.
- **19:** a reallocation probe leaves quotes unchanged, so quote-watching rivals cannot react; the null is not the competitive null.

## Selection and diversity constraints (METHOD.md)
- **Tiebreak for slot 10.** 03 and 14 tie at 23.5, 0.5 above 12. Both would be the second and third "LLM look-ahead / memorisation audit" in the set (with 15), so they add little diversity. 12 is the only contribution-type (a) *method* with a guarantee and the second microstructure/stats paper. We therefore take 12 and record 03 as the first reserve (it can replace 12 if alex prefers an LLM-text direction).
  *Update after 12's author revision (2026-12-13):* 12 fell to 22.0 (Risk 3→2 after the guarantee was restated for clipped markout with a per-day budget). 03's 23.5 is a post-review estimate *without* a revision; every revision so far lowered scores by 1.0–2.0, so 03 would likely land near 22–22.5. The gap is within scoring noise, and we keep 12 for diversity. This is the most marginal choice in the set and is flagged in README.md.
- **≥6 of 12 areas:** industry/firm (01, 02), statistics/methods (01, 05, 12), asset pricing (05), derivatives (08), generative/simulation (13), NLP/LLM (15, 16), LLM agents (16), portfolio (07), microstructure (11, 12) → **9 areas** ✓. Not covered: risk (10 dropped), market integrity (19 dropped), TS forecasting (no survivor).
- **≤2 mainly LLM-agent directions:** 16 only (15 is an LLM memorisation audit, not an agent system) ✓.
- **≥1 industry/firm:** 01, 02 ✓.  **≥1 statistics/methods:** 01, 05, 12 ✓.
- **≥2 feasible on one GPU with fully public data:** 01, 05, 08, 11, 12, 13 (all public; 02 public with optional [WRDS] check) ✓. No selected direction needs WRDS.

Dropped folders moved to `02_screening/dropped_deep_dives/` and logged in `02_screening/rejected.md`.

## Update 2026-12-13 (after author revisions)
Author revisions lowered every score (by 0.5–5.5 points). 16 fell to 21.5, below the reserve 03 and below 12, so 16 was dropped and 03 brought back from `dropped_deep_dives/`; 03 then received its own author revision. Without 16 the set has **0 LLM-agent directions** (cap ≤2 ✓) and still covers 8 areas. Final ranks are in README.md.

## Final ranking and renumbering (2026-12-13, after all revisions and Phase 7)
03 was revised (23.5 → 22.0) and stays in at slot 10. It still beats 16 (21.5). 14 (23.5) was never revised and stays dropped
for the reasons above. Final folders were renumbered by total score. Ties at 25.0 were broken by Risk, then Time to first
result, then reviewer score; 13 was placed above 15 because 15's HKEX constituent data are still unverified. The tie at 22.0
went to the old 12 (data check passes in full; only new-method direction).

| New # | Old # | slug | Total |
|---|---|---|---|
| 01 | 08 | hedging-benchmark-power | 25.0 |
| 02 | 02 | edgar-supply-chain-graph | 25.0 |
| 03 | 05 | post-publication-survival-audit | 25.0 |
| 04 | 13 | sbi-misspecified-abm | 25.0 |
| 05 | 15 | memorisation-home-bias | 25.0 |
| 06 | 11 | lob-wilds-natural-shift | 24.5 |
| 07 | 01 | graph-placebo-test | 23.5 |
| 08 | 07 | portfolio-cross-paradigm-bench | 23.25 |
| 09 | 12 | adverse-selection-conformal-quoting | 22.0 |
| 10 | 03 | pit-twin-firm-similarity | 22.0 |

Old numbers in the tables above (and in review/novelty files written before renumbering) refer to the Phase 4 numbering.
