# STATUS — live progress tracker

**Read this first after any context compaction. Never redo completed work.**

| Field | Value |
|---|---|
| Current phase | Phase 1 — Landscape and gap mining (starting) |
| Last updated | 2026-12-12 |
| Branch | `claude/project-thread-htaumy` |
| Areas done (Phase 1) | 6 / 12 (asset_pricing, ts_forecasting, microstructure, portfolio, derivatives, risk) |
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
- 2026-12-12 ~10:45Z: alex approved allowlisting export.arxiv.org, arxiv.org, api.openalex.org, api.semanticscholar.org, api.crossref.org, doi.org.
- Helper CLI `tools/lit.py` (copy at /home/user/tools/lit.py): arxiv / openalex / s2 / cites / refs / text / verify. Use via Bash: `python3 -I /home/user/tools/lit.py ...`.
- Semantic Scholar: no key, frequent 429s; helper backs off. WebFetch has a shared ~100/hour budget: use it sparingly.
- Wave A (6 areas) ran before the allowlist: many papers there are title/link-level only and must be re-verified in Phase 3/7.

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
1. Phase 1 wave B (areas 7–12) running.
2. Then merge into gaps_master.md.
