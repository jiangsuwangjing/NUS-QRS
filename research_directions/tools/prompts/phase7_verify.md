# Phase 7 brief template — verification (per final direction)

---
[Paste common_rules.md here]

For research_directions/directions/{NN}_{slug}/:
1. Extract every arXiv id / DOI / URL cited in proposal.md, related_work.md, novelty_check.md, review.md, references.bib.
   Run `lit.py verify` on every arXiv id and DOI; for other URLs fetch once. Confirm title/authors/year match the claim made.
   Fix or remove anything that fails; log each check in novelty_check.md under "## Phase 7 citation audit" (id | status | fix).
2. Novelty re-check: ≥3 arXiv queries restricted to the last 6 months (sort=submittedDate) on the core idea; log them under
   "## Phase 7 novelty re-check" with verdict.
3. Format check: proposal.md has every template heading; acceptance criteria 1–7 hold (list each with pass/fail).
Return: counts (checked / fixed / removed), any new threat, any criterion failing.
