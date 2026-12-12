# Phase 4 brief template — deep dive (one subagent per survivor)

Fill in {NN}, {slug}, {screening_files}.

---
[Paste common_rules.md here]

TASK: deep dive on direction `{slug}`. Read first: {screening_files} (in research_directions/02_screening/) and the
relevant area file(s) in research_directions/00_landscape/. The sharpened idea in the screening file is the starting point;
you may refine it but must keep the novelty delta.

Create research_directions/directions/{NN}_{slug}/ with:
1. proposal.md — EXACTLY this template:
   # <Title>
   **One-line pitch:**
   **Area(s):**                **Contribution type:** (a–g)
   **Target venues + 2027 deadlines:** (verify dates on official sites; if a 2027 date is not yet announced, give the 2026
   date and say "2027 TBA, expect ~<month>")
   ## Problem & motivation          (why it matters, for finance AND for ML)
   ## Gap in the literature         (cite the closest work; what exactly is missing)
   ## Proposed approach             (method/formulation in enough detail to start; key equations if relevant)
   ## Why this should work          (intuition, preliminary evidence, theory)
   ## Novelty delta                 (table: closest 3–5 papers vs this work, on 4–6 dimensions)
   ## Data                          (specific public datasets with links, licences, access cost; [WRDS] flags)
   ## Experiments & evaluation      (baselines, metrics, statistical tests, leakage/look-ahead safeguards, transaction
                                     costs if trading, out-of-sample & regime splits)
   ## Expected results & what would count as failure
   ## Risks & mitigations
   ## Compute & timeline            (milestones to a first submittable result; month-by-month for 6–9 months)
   ## Skills to learn + reading list (5–10 papers/textbook chapters, in reading order)
   ## Scores                        (Phase 6 rubric, 1–5 each with one-line justification: Novelty ×2, Significance,
                                     Feasibility ×1.5, Venue fit, Risk (higher=lower risk), Time to first result; weighted total /37.5)
2. related_work.md — ≥15 annotated papers (verified), grouped by theme, each: [Title](link) (venue, year) — what it does —
   relation to this direction. Include the 3–5 closest from screening.
3. novelty_check.md — search log (≥8 queries, ≥3 sources; include the screening queries and ≥4 NEW ones run today, ≥2
   restricted to the last 6 months), forward/backward traversal on the 2 closest papers, "closest 3–5 papers" comparison
   table, verdict (NOVEL / novelty: medium / etc.).
4. references.bib — BibTeX for every paper cited in the four files, built from `lit.py verify` output (arXiv: @misc with
   eprint; DOI: @article/@inproceedings with doi).

Be honest: mark [unverified] claims, say "novelty: medium" when true, and flag infeasibility clearly.
Return to the lead: title, one-line pitch, contribution type, your rubric scores, and any new threat paper found.
