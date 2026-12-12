# Common rules for every subagent (paste into each brief)

Context: literature-based research-direction search, AI/ML/statistics for markets. Today is December 2026; 2024–2026 work is
the frontier to beat. Target venues: CORE A/A* (KDD, CIKM, ECML-PKDD, ICDM, NeurIPS, ICML, IJCAI, ACL/EMNLP, ACM EC) or ACM ICAIF.
Researcher: final-year CS/AI undergrad graduating May 2027 (co-author of a NeurIPS 2026 workshop paper; ML up to basic RL and
VAEs; one LLM course; basic probability; CFA Level I; quantitative risk analytics internship at a global bank), mostly solo,
one consumer GPU, public data only unless WRDS is confirmed (see STATUS.md "Assumptions"); wants a first submission in 2027.

TOOLS
- `python3 -I research_directions/tools/lit.py <cmd>` from the repo root (no args = help): arxiv, openalex, s2, cites, refs,
  text (full text of an arXiv paper with regex context), verify (arXiv id or DOI → title/authors/date/venue).
- WebSearch for SSRN, OpenReview, ACM DL, ACL Anthology, Google Scholar-style discovery. WebFetch sparingly.

HARD RULE — NO MADE-UP CITATIONS
Only cite a paper after `lit.py verify` (or a fetched publisher/arXiv/OpenReview/ACL page) confirmed its real title,
authors and year. Never cite from memory. If you cannot confirm it, tag it [unverified]. A fabricated citation is a
critical failure. Take the venue from the verify output or page; if unknown write "arXiv preprint".

Write your output files to the exact paths given. If a write is refused, return the content in your reply instead.
Return only a short summary to the lead.
