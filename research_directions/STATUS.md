# STATUS — live progress tracker

**Read this first after any context compaction. Never redo completed work.**

| Field | Value |
|---|---|
| Current phase | Phase 3 — Novelty screening (wave 1: batches B1–B6) |
| Last updated | 2026-12-12 |
| Branch | `claude/project-thread-htaumy` |
| Areas done (Phase 1) | 12 / 12 |
| Candidates generated | 56 (+5 rejected on sight) |
| Candidates screened | 0 |
| Killed | 0 |
| Surviving (screening) | 0 |
| Deep dives done | 0 |
| Reviews done | 0 |
| Final directions | 0 / 10 |

## Assumptions (unconfirmed — asked alex 2026-12-12)
- Compute: one consumer GPU (or free/cheap cloud tier).
- Data: public data only. Any direction needing WRDS/CRSP/Compustat is flagged `[WRDS]`.

## Tooling notes (what works from this environment)
- 2026-12-12 ~10:45Z: alex approved allowlisting export.arxiv.org, arxiv.org, api.openalex.org, api.semanticscholar.org, api.crossref.org, doi.org.
- Helper CLI `tools/lit.py` (copy at /home/user/tools/lit.py): arxiv / openalex / s2 / cites / refs / text / verify. Use via Bash: `python3 -I /home/user/tools/lit.py ...`.
- Semantic Scholar: no key, frequent 429s; helper backs off. WebFetch has a shared ~100/hour budget: use it sparingly.
- Wave A (6 areas) ran before the allowlist: many papers there are title/link-level only and must be re-verified in Phase 3/7.

## Phase log
- [x] Phase 0: folder structure, STATUS, METHOD created.
- [x] Phase 1: 12 area files + gaps_master.md
- [x] Phase 2: candidates.md (56)
- [ ] Phase 3: screening notes + rejected.md
- [ ] Phase 4: deep dives (15–20)
- [ ] Phase 5: adversarial reviews
- [ ] Phase 6: scoring + selection of 10
- [ ] Phase 7: verification + README

## Next actions
1. Phase 3 screening: wave 1 = batches B1–B6, wave 2 = B7–B11 (batch column in candidates.md).
2. Lead writes rejected.md from screening verdicts, sharpens INCREMENTAL ideas, picks 15–20 survivors.
