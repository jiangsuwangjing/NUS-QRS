# STATUS — live progress tracker

**Read this first after any context compaction. Never redo completed work.**

| Field | Value |
|---|---|
| Current phase | Phase 1 — Landscape and gap mining (starting) |
| Last updated | 2026-12-12 |
| Branch | `claude/project-thread-htaumy` |
| Areas done (Phase 1) | 0 / 12 |
| Candidates generated | 0 |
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
- WebSearch: works (general web incl. arXiv, SSRN, ACM DL, OpenReview, Google Scholar results).
- WebFetch on `https://api.openalex.org/works?...`: works (search, `filter=cites:Wxxx` forward citations, `referenced_works` backward).
- WebFetch on `https://arxiv.org/abs/<id>` and `https://arxiv.org/html/<id>`: works (verification).
- arXiv API (`export.arxiv.org`), arXiv search page, Semantic Scholar API/site, dblp API: blocked (robots or proxy). Use OpenAlex + WebSearch instead.

## Phase log
- [x] Phase 0: folder structure, STATUS, METHOD created.
- [ ] Phase 1: 12 area files + gaps_master.md
- [ ] Phase 2: candidates.md (40+)
- [ ] Phase 3: screening notes + rejected.md
- [ ] Phase 4: deep dives (15–20)
- [ ] Phase 5: adversarial reviews
- [ ] Phase 6: scoring + selection of 10
- [ ] Phase 7: verification + README

## Next actions
1. Launch Phase 1 wave A (areas 1–6), then wave B (areas 7–12).
