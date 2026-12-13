# METHOD — how the search was done

## Goal
Find 10 research directions in AI/ML/statistics applied to markets, each novel enough for a CORE A/A* venue
(KDD, CIKM, ECML-PKDD, ICDM, NeurIPS, ICML, IJCAI, ACL/EMNLP, ACM EC) or ACM ICAIF, and feasible for a solo
final-year undergraduate (one consumer GPU, public data; WRDS unconfirmed) aiming to submit in 2027.
Frontier to beat: work published 2024–2026.

## Sources
| Source | Access route used | Purpose |
|---|---|---|
| OpenAlex | `https://api.openalex.org/works?search=...&filter=from_publication_date:YYYY-MM-DD` | systematic search, forward (`filter=cites:W...`) and backward (`referenced_works`) citation traversal |
| arXiv (q-fin.*, cs.LG, cs.AI, cs.CL, stat.ML, econ.EM) | WebSearch (`site:arxiv.org`) + WebFetch of `arxiv.org/abs/<id>` | discovery and verification |
| Google Scholar / general web | WebSearch | coverage of SSRN, ACM DL, journals |
| SSRN | WebSearch (`site:papers.ssrn.com`) | finance/econ working papers |
| OpenReview | WebSearch (`site:openreview.net`) + WebFetch | ICLR/NeurIPS/ICML submissions |
| ACL Anthology | WebSearch (`site:aclanthology.org`) + WebFetch | NLP venues |
| ACM DL | WebSearch (`site:dl.acm.org`) | KDD, CIKM, ICAIF proceedings |

At the start, the arXiv API, Semantic Scholar and Crossref were blocked by the sandbox network, so wave A of Phase 1
used WebSearch + OpenAlex-through-WebFetch (budget-limited). From 2026-12-12 ~10:45Z these hosts were allowlisted and
all later work uses `tools/lit.py`, a small CLI over the arXiv API, OpenAlex (search + forward/backward citation
traversal), Semantic Scholar (rate-limited, no key) and Crossref (DOI verification). dblp and Google Scholar were not
queried directly; Google-style search goes through WebSearch.

## Citation rule
A paper is cited only after its arXiv/DOI/OpenReview/publisher page was fetched and the title/authors/year
confirmed. Anything not confirmed is marked `[unverified]` and removed before the final list. Phase 7 re-fetches
every link in the final 10 directions.

## Phases
(3b) Sharpened INCREMENTAL ideas were re-screened with ≥8 new queries focused on the sharpened delta.
1. Landscape and gap mining — one subagent per area (12 areas), each writes `00_landscape/<area>.md`; lead merges into `gaps_master.md`.
2. Candidate generation — lead writes ≥40 candidates over contribution types (a)–(g).
3. Novelty screening — subagents, ~5 candidates each; ≥8 queries, ≥3 sources, citation traversal on the 2 closest papers; verdict NOVEL / INCREMENTAL / TAKEN.
4. Deep dives — one subagent per survivor (15–20).
5. Adversarial review — fresh subagent per direction acting as Reviewer 2.
6. Selection — rubric below plus diversity constraints.
7. Verification — citations, 6-month novelty re-check, format check, README.

## Rubric (Phase 6), each 1–5
| Criterion | Weight |
|---|---|
| Novelty (evidence-backed) | ×2 |
| Significance and impact | ×1 |
| Feasibility for this researcher | ×1.5 |
| Venue fit | ×1 |
| Risk (higher = lower risk) | ×1 |
| Time to first result (higher = faster) | ×1 |
Max weighted score = 5×(2+1+1.5+1+1+1) = 37.5.

## Diversity constraints for the final 10
≥6 of 12 areas; ≤2 mainly LLM-agent directions; ≥1 industry/firm analysis; ≥1 statistics/methods;
≥2 feasible on one GPU with fully public data.

## Query log
Each area file, screening note and novelty check holds its own query log (query, source, date, notable hits).

## Phase 3 outcome (2026-12-12)
56 screened → 7 TAKEN, 9 NOVEL (medium), 40 INCREMENTAL. 16 promising INCREMENTAL ideas were sharpened and re-screened →
13 NOVEL (medium), 3 INCREMENTAL. 3 NOVEL ideas were dropped at selection for feasibility or borderline novelty, leaving
19 survivors. No idea reached "high" novelty: 2025–26 output (esp. ICAIF 2026 proceedings, Nov 2026) closed many gaps
the Phase 1 landscape still listed as open.

## Acceptance criteria for each final direction (checked in Phase 7)
The original task gives these criteria only by number; this is how they were applied.
1. `proposal.md` follows the template: every heading is present, it is ≤2,800 words, and it has a Scores section with the weighted total.
2. `related_work.md` has ≥15 annotated papers, each verified, including the closest 3–5.
3. `novelty_check.md` has ≥8 queries over ≥3 sources, ≥2 of them restricted to the last 6 months, forward/backward traversal on the 2 closest papers, a comparison table and a verdict.
4. Every dataset in "## Data" exists: the link was opened in Phase 4–7, and access cost and licence are stated; WRDS needs are flagged.
5. Every citation in the folder passes verification (Phase 7 citation audit); no [unverified] item is used as evidence.
6. A fresh-reviewer `review.md` exists, and its "Author response" addresses every required change.
7. The timeline reaches a first submittable result for a 2027 deadline with one consumer GPU.

## Phase 5–6 outcome (2026-12-13)
18 reviews by fresh subagents found no killing paper; review scores were 3–5/10 as written. Author revisions were run for the 10 selected directions; each lowered or kept its score (by 0–2 points) and cut scope.
