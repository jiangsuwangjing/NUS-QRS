Extra rules for this run (cloud session, 2026-12-13):
- Repo root: /home/user/NUS-QRS (branch claude/project-thread-htaumy is checked out). Do NOT run git commit/push/checkout; the lead commits.
- Read and follow research_directions/tools/prompts/common_rules.md first.
- Run the helper from the repo root: `cd /home/user/NUS-QRS && python3 -I research_directions/tools/lit.py <cmd>` (verify, arxiv, openalex, cites, refs, text; no args = help). arXiv, OpenAlex, Crossref, Semantic Scholar (often 429) are reachable. Data hosts (sec.gov, GitHub raw, Hugging Face, exchanges) are NOT reachable from this sandbox: keep the existing "link checked 2026-12-12" notes from the local run; do not mark them failed just because you cannot reach them here.
- WebSearch/WebFetch budgets are shared with other agents: prefer lit.py.
- Write only inside the one direction folder you are given. Keep proposal.md ≤ ~2,800 words.
- If the Write/Edit tool refuses, return the content to the lead instead; do not work around it.
- Final reply to the lead: ≤200 words.
