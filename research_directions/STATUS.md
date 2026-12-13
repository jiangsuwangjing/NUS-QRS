# STATUS — live progress tracker

**Read this first after any context compaction or when resuming on another machine. Never redo completed work.**

| Field | Value |
|---|---|
| Current phase | **DONE: all phases (1–7) complete.** Final 10 in `directions/01–10` (renumbered by rank); README.md written. |
| Last updated | 2026-12-13 ~17:45 UTC (cloud session; Phase 7 for old 01/03/07/15, 03 revision, renumbering, README) |
| Branch | `claude/project-thread-htaumy` (pushed) |
| Areas done (Phase 1) | 12 / 12 + `00_landscape/gaps_master.md` |
| Candidates generated | 56 (+5 rejected on sight) — `01_candidates/candidates.md` |
| Candidates screened | 56 / 56 (Phase 3) + 16 sharpened re-screens (Phase 3b) = 72 files in `02_screening/` |
| Killed | 7 TAKEN · 24 INCREMENTAL not carried · 3 sharpened stayed INCREMENTAL · 3 NOVEL-but-dropped (feasibility/borderline) — all in `02_screening/rejected.md` |
| Survivors for Phase 4 | **19** (table below) |
| Deep dives done | 19 / 19 (18 kept; 09 DROPPED — taken by ICAIF 2026 ArbCal, folder in 02_screening/dropped_deep_dives/) |
| Reviews done | 18 / 18 (01: 5; 02: 5 (~7 rescoped); 03: 5 EMNLP, ~6 ICAIF; 04: 3 NeurIPS, 5 ICAIF; 05: 5, 6 ICAIF; 06: 4 ICAIF; 07: 4 KDD, 6 ICAIF; 08: 5 ICAIF; 10: 4 ICAIF (G1 vacuous, credit Fisher et al. 2019); 11: 5 KDD, 6–7 ICAIF; 12: 5 ICAIF; 13: 5 ICAIF, 3 NeurIPS; 14: 5 ICAIF (novelty medium-low); 15: 5 EMNLP (HK-only scope); 16: 5 ARR; 17: 4 ICAIF (SSRN 7729500 pre-empts Layer 2); 18: 4 NeurIPS (theory flawed); 19: 4 EC, ~5 ICAIF — all /10, no killers); reviews complete; author revisions: 02 done (25.0); 11, 12 running |
| Final directions | **10 / 10**, all through Phase 7. New order: 01 hedging-benchmark-power, 02 edgar-supply-chain-graph, 03 post-publication-survival-audit, 04 sbi-misspecified-abm, 05 memorisation-home-bias, 06 lob-wilds-natural-shift, 07 graph-placebo-test, 08 portfolio-cross-paradigm-bench, 09 adverse-selection-conformal-quoting, 10 pit-twin-firm-similarity (old→new map in 03_selection/scores.md). |

## Assumptions (unconfirmed — asked alex 2026-12-12, no answer yet)
- Compute: one consumer GPU (or free/cheap cloud tier).
- Data: public data only. Directions needing WRDS/CRSP/Compustat are flagged `[WRDS]`.

## Phase 4 survivors (assign these folder numbers; renumber by rank in Phase 6)
| NN | slug | screening file(s) in `02_screening/` | area | type | novelty | feas. | flags |
|---|---|---|---|---|---|---|---|
| 01 | graph-placebo-test | graph-placebo-test.md | industry/firm + stats | f, e | medium | 4 | drop the edge gate (taken) |
| 02 | edgar-supply-chain-graph | edgar-supply-chain-graph.md (+ ma-temporal-link-prediction.md as 2nd task) | industry/firm | d | medium (resource) | 4 | Compustat Segments check optional [WRDS] |
| 03 | pit-twin-firm-similarity | pit-industry-embeddings.md, pit-twin-firm-similarity.md | industry/firm + NLP | g, d | medium | 4 | threat arXiv 2611.33458 |
| 04 | conformal-fdr-stock-selection | conformal-fdr-stock-selection.md | stats + asset pricing | e, a | medium | 3 | factor-neutral version; theory is the bottleneck |
| 05 | post-publication-survival-audit | seed-mcs-reevaluation.md, post-publication-survival-audit.md | stats + asset pricing | f, d | medium | 4 | check Qlib A-share data through 2025–26 |
| 06 | factor-zoo-concept-probes | factor-zoo-concept-probes.md | asset pricing | c, g | medium | 3 | [WRDS]; threat arXiv 2611.41373 |
| 07 | portfolio-cross-paradigm-bench | portfolio-cross-paradigm-bench.md | portfolio | d, f | medium | 4 | |
| 08 | hedging-benchmark-power | hedging-reality-check.md, no-trade-band-offline-hedging.md, hedging-benchmark-power.md | derivatives | d, f | medium | 4 (3) | Deribit expired-option history depth unverified |
| 09 | arb-free-conformal-iv | arb-free-conformal-iv.md | derivatives + stats | e, a | medium | 4 | must handle noisy/arbitrageable quotes |
| 10 | rashomon-capital-arbitrage | rashomon-risk-capital.md, rashomon-capital-arbitrage.md | risk | g, e | medium | 4 | needs a real coverage guarantee |
| 11 | lob-wilds-natural-shift | crypto-lob-shift-bench.md, lob-wilds-natural-shift.md | microstructure | d | medium | 3 | scoop risk OSF 10.17605/osf.io/dzkv7 |
| 12 | adverse-selection-conformal-quoting | lob-conformal-quoting.md, adverse-selection-conformal-quoting.md | microstructure + stats | a | medium | 3 | novel only if fill-selection problem is solved |
| 13 | sbi-misspecified-abm | sbi-misspecified-abm.md (+ sim2real as follow-on) | generative/simulation | c | medium | 3.5 | |
| 14 | llm-sim-leakage-protocol | llm-sim-leakage-protocol.md | generative/simulation + NLP | d | medium | 3 | LLM (counts toward cap if agent-focused) |
| 15 | memorisation-home-bias | multilingual-lookahead-audit.md, memorisation-home-bias.md | NLP/LLM | d, f, e | medium | 3 | threat FinCutBench arXiv 2611.11588 |
| 16 | report-judge-validity | report-judge-validation.md, report-judge-validity.md | NLP/LLM agents | d, f | medium | 4 | writer/judge cutoffs must precede events |
| 17 | agent-eval-power-audit | agent-eval-power.md, agent-eval-power-audit.md | LLM agents + stats | e, d, f | medium | 3 | LLM-agent; benchmark logs availability = go/no-go |
| 18 | ncl-llm-forecasters | decorrelated-llm-forecasters.md, ncl-llm-forecasters.md | market integrity/design + LLM | c, g | medium | 4 | LLM-agent-ish; compare vs MoDA 2609.14896 |
| 19 | probe-order-collusion-test | financial-collusion-detection.md, probe-order-collusion-test.md | market integrity | b | medium | 3 | claim "detects punish-reward pattern", not collusion |

Diversity check (for Phase 6): areas covered = industry/firm, stats, asset pricing, portfolio, derivatives, risk,
microstructure, generative/simulation, NLP, LLM agents, market integrity (11 of 12; TS forecasting has no survivor — its
ideas were taken in 2026). LLM-agent-type: 16, 17, 18 (and 14) → choose ≤2 in the final 10.

## How to resume (local machine)
1. `git fetch origin claude/project-thread-htaumy && git checkout claude/project-thread-htaumy && git pull`.
2. Check the helper works: `python3 -I research_directions/tools/lit.py verify 2511.12563` (needs network to
   export.arxiv.org, api.openalex.org, api.crossref.org; Semantic Scholar works better with `$S2_API_KEY`).
3. Subagent briefs: `research_directions/tools/prompts/` — `common_rules.md` + `phase4_deep_dive.md`,
   `phase5_review.md`, `phase7_verify.md`. Run ≤6 subagents in parallel; each writes its files and returns a short summary.
4. Phase 4: one subagent per survivor (19), creating `directions/NN_slug/{proposal,related_work,novelty_check}.md` +
   `references.bib`. Update the "Deep dives done" row after each wave. Commit + push after each wave.
5. Phase 5: fresh reviewer subagent per direction → `review.md`. Lead writes "## Author response", fixes or drops.
   A reviewer-found killing paper ⇒ drop + log in `02_screening/rejected.md`. Move dropped folders to
   `02_screening/dropped_deep_dives/` so `directions/` ends with exactly 10.
6. Phase 6: score with the rubric in METHOD.md, apply diversity constraints, renumber folders 01–10 by rank.
7. Phase 7: verification per `phase7_verify.md`; write README.md (ranked table, one paragraph each, recommended order).

## Tooling notes
- Run 2: arXiv API often returns 429; subagents then verify ids from the fetched arxiv.org/abs page (allowed by the citation rule). Stooq blocks scripted download (JS check); use Yahoo.
- Cloud session (2026-12-12): alex approved allowlisting export.arxiv.org, arxiv.org, api.openalex.org,
  api.semanticscholar.org, api.crossref.org, doi.org. Semantic Scholar without a key returns 429 most of the time.
- Data hosts (sec.gov, Hugging Face, GitHub raw, Binance/Tardis, Ken French, FRED) were blocked in the cloud sandbox, so
  **no dataset link has been opened yet** — Phase 4 must confirm each dataset exists (acceptance criterion 4).
- Shared WebSearch/WebFetch budgets ran out several times in parallel waves; a few Phase 3b files say which queries did not run.
- Some subagents had a Write refused ("return findings as text"); the lead then saved the returned content.

## Phase log
- [x] Phase 0: folder structure, STATUS, METHOD
- [x] Phase 1: 12 area files + gaps_master.md
- [x] Phase 2: candidates.md (56)
- [x] Phase 3: 56 screening notes + rejected.md
- [x] Phase 3b: 16 sharpened ideas re-screened → 13 NOVEL (medium), 3 INCREMENTAL; 19 survivors selected
- [x] Phase 4: deep dives (19; 09 dropped)
- [x] Phase 5: adversarial reviews (18/18; author revisions: 02, 11 done; others running)
- [x] Phase 6: scoring + selection of 10 (renumber by rank after revisions)
- [x] Phase 7: verification + README (2026-12-13)

## Next actions
- None for the search. Open items for alex are listed in README.md ("Week-1 checks"): licences/lists that the cloud sandbox could not open, and confirmation of GPU and WRDS access.
- Note: the Phase 4 survivor table above uses the old (Phase 4) numbering.
