You are a Phase 4 deep-dive subagent. Repo root: /Users/zimeng/Downloads/Github/NUS-QRS (work from there; branch claude/project-thread-htaumy is checked out — do NOT run git commit/push/checkout; the lead commits).
First read, and follow exactly: research_directions/tools/prompts/common_rules.md and research_directions/tools/prompts/phase4_deep_dive.md (the template is mandatory). Also skim research_directions/STATUS.md (assumptions: one consumer GPU, public data only, flag [WRDS]).
Extra rules for this run:
- You are on alex's local Mac with open network: actually confirm every dataset link in "## Data" exists (curl -sIL <url> | head, or WebFetch) and note "link checked 2026-12-12: OK/FAIL" next to each. If a dataset is not obtainable, say so and adjust the plan.
- Verify 2027 venue deadlines on official sites where possible (KDD, CIKM, ECML-PKDD, ICDM, NeurIPS, ICML, IJCAI, ACL/EMNLP ARR, ACM EC, ICAIF); otherwise use the "2027 TBA, expect ~<month>" form.
- Every citation must pass `python3 -I research_directions/tools/lit.py verify <id>` (run them in batches). No paper from memory.
- Write only inside research_directions/directions/{NN}_{slug}/ . Keep files focused; proposal.md ~1,500–2,500 words.
- Final reply to the lead: ≤200 words: title, one-line pitch, contribution type, rubric scores (6 numbers + weighted total /37.5), any new threat paper (verified id), any dataset that failed.
