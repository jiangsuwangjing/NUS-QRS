# Novelty check — probe-order-collusion-test (Phase 4, 2026-12-12/13)

**Claim being checked.** A *venue-side, black-box, interventional* test for **reward–punishment responsiveness** among learning
dealers. The venue injects small randomised, *signed* probe orders (or fill reallocations) that perturb one dealer's fills and
inventory. A randomisation-inference / e-value test checks whether rivals' quotes respond with a punish-then-reward pattern
**beyond the competitive (static best-response) reaction**, with a guaranteed false-alarm rate. Power and blind spots are mapped
on simulated dealer populations with known ground truth (punishment-collusive, learning-failure, no-threat, inventory-driven,
competitive). The claim is detection of the *behavioural signature*, not of collusion or of an agreement.

## Search log
Queries 1–18 come from Phase 3 screening (`02_screening/financial-collusion-detection.md`, q1–9;
`02_screening/probe-order-collusion-test.md`, q1–9), summarised. Queries 19–29 were run for this deep dive.

| # | date | source | query | hits | relevant |
|---|---|---|---|---|---|
| 1–9 | screening | arXiv API, OpenAlex, WebSearch (SSRN, ACM) | collusion × market maker/dealer × detect/test/audit; causal/interventional collusion audits; q-fin collusion; ACE-RL lookup; black-box probe orders | 7–234 each | ACE-RL; Colliard et al.; de Moraes & De-Losso; Gopikrishnan; Xu et al.; Arunachaleswaran et al.; SOFA |
| 10–17 | screening (sharpened) | arXiv API, OpenAlex, WebSearch | collusion × randomised/e-value/anytime-valid; punishment/impulse-response tests; dealers × collusion; e-value audits of multi-agent systems | 1–615 | Hartline et al. ×2; BATTLE; Foscari et al.; Sivachandran & Paleja |
| 18 | screening | WebSearch (OpenReview) | auditing collusion MARL interventional e-values | — | not run (budget) |
| 19 | **today**, ≤6 months | OpenAlex from 2026-06-01 | `probe experiment detect punishment response learning market makers collusion test` | 12 | 1 (SOFA, ICAIF'26: mitigation not detection); rest Zenodo essays / policy |
| 20 | **today**, ≤6 months | OpenAlex from 2026-06-13 | `randomization inference e-value sequential test tacit collusion algorithms regulator` | 19 | 2: **Arslan et al. 2609.35402** (new to this line), Tran & Yu 2610.28787; tangential 2609.26861, 2607.13002 |
| 21 | **today**, ≤6 months | OpenAlex from 2026-06-13 | `venue experiment market makers quote response randomized order flow test collusion dealers` | 3 | 0 new (SOFA; "Spreads Don't Price a Rival Market Maker's Information" ICAIF'26, comparative statics, not detection) |
| 22 | **today** | OpenAlex (title lookup) | `When and How Order-Flow Interventions Work After Dealers Adapt` | 1 relevant | abstract read: venue order-flow *mitigation*, 20 ABIDES populations, no test |
| 23 | **today**, ≤6 months | arXiv API (sort=submittedDate) | `(collusion OR collusive) AND ("market maker(s)" OR dealer OR spread) AND (test OR detect OR probe OR intervention)` | — | **did not run: HTTP 429** |
| 24 | **today**, ≤6 months | arXiv API (sort=submittedDate) | `("tacit collusion" OR "algorithmic collusion") AND (randomized OR "e-value" OR "permutation test" OR "active testing" OR "black-box")` | — | **did not run: HTTP 429** |
| 25 | **today** | WebSearch (general) | `detecting tacit collusion learning market makers probe orders randomized test punishment response 2026` | 10 | 0 new (Foscari et al., Wang et al., law-review pieces) |
| 26 | **today** | WebSearch (OpenReview/NeurIPS) | `auditing collusion reinforcement learning agents interventional test black-box anytime-valid` | 10 | 3 new: **Chen, "Collusion as a Causal Estimand" (NeurIPS'26 FAST workshop)**; **Gauthier, Bach, Jordan 2601.05427**; Colosseum 2602.15198 (cooperative MAS, regret-based) |
| 27 | **today** | `lit.py text` 2609.35402 | `forced-deviation probe | net of the static | abstract` | — | confirmed: Bertrand duopoly, forced-deviation probe, static-best-response correction, pre-registered |
| 28 | **today** | WebSearch | JaxMARL-HFT repository; ACM EC 2027 CFP; AAMAS 2027 CFP | — | logistics only |
| 29 | **today** | WebFetch | neurips.cc/virtual/2026/176283 | 1 | Chen poster: message-channel paraphrase intervention + confidence sequence; Bertrand + LLM agents; no dealers/probes/punishment |

Sources used today: OpenAlex (search, forward/backward citations, abstracts), arXiv abs pages (fetched, for verification and full
text), WebSearch (general + OpenReview/NeurIPS), WebFetch (NeurIPS virtual page). arXiv API search failed (429) twice; Semantic
Scholar was not used (429 in earlier runs).

## Citation traversal (two closest papers)

**ACE-RL (10.1145/3858063.3858910, ICAIF 2026)**
- Forward (OpenAlex, 2026-12-13): **0** citations.
- Backward (35 refs): Calvano 2020; Klein 2021; Green & Porter 1984; Assad et al. 2024; Hartline et al. 2024; Brero et al. "Learning to Mitigate AI Collusion" (NeurIPS 2022); Schlechtinger et al. IJCAI 2024; Deng et al. 2406.02437; Wang/Ventre/Polukarov ICAIF'25; JaxMARL-HFT; ABIDES; safe-RL references (CPO, shielding). None is a black-box interventional test on live dealers.

**de Moraes & De-Losso (2610.21867 / 10.1145/3858063.3858865, ICAIF 2026)**
- Forward: **1** (2610.31693, information delays and algorithmic pricing; not detection).
- Backward (screening): Calvano 2020/2023; Epivent & Lambin 2024; Klein 2021; Green & Porter 1984. None black-box.

**Extra traversal on the new threats.** Tran & Yu 2610.28787: forward 0; backward includes Calvano, Klein, Hartline, Epivent &
Lambin, Colosseum, "Algorithmic collusion with imperfect monitoring" (IJIO 2021), Dou/Goldstein/Ji NBER w34054. Arslan et al.
2609.35402: forward 0. No paper found in either direction applies an interventional punishment test to dealers or from the venue side.

## Closest 3–5 papers vs this work

| Dimension | Calvano et al. 2020 (AER) | de Moraes & De-Losso 2026 (ICAIF) | Tran & Yu 2026 (arXiv) | Arslan et al. 2026 (arXiv) | ACE-RL 2026 (ICAIF) | **This work** |
|---|---|---|---|---|---|---|
| Market | Bertrand pricing | Bertrand pricing | Pricing + trading (LLM, Q) | Bertrand duopoly | 10-dealer ABIDES LOB | Multi-dealer quote markets (stylised + ABIDES) |
| Intervention | Override one agent's price | Override frozen agent's price | Force cheat in cloned market copies | Forced-deviation probe | Edit shadow-copy state | **Venue order-flow probe on live market** (no access to agents) |
| Access needed | White-box | White-box, frozen | Clone agent + market state | White-box | Policy + state | **Black-box: quotes + venue's own order routing** |
| Null / control | None | Selectivity (up vs down deviations) | Counterfactual copies | Static best responder | Validity flags | **Competitive-response null estimated from competitive populations + signed-probe contrast** |
| Error control | None | Descriptive | Descriptive | Pre-registered CIs | n/a (training) | **Randomisation p-value / e-process, size ≤ α; FDR over dealer pairs** |
| Blind-spot map | No | Partly (over-determination) | Partly | Yes (hidden-rival rise missed) | No | **Explicit: no-threat, learning-failure, inventory-driven classes** |

Also close: Chen (NeurIPS'26 FAST workshop) randomises a *message-channel* intervention with a confidence sequence — same statistical
philosophy, different object (communication, not quoting responses). Gauthier–Bach–Jordan give anytime-valid tests against an
equilibrium benchmark — observational, no intervention.

## Verdict: **NOVEL (novelty: medium, trending to medium-low)**

- No paper found gives a venue-implementable, black-box, randomised probe-order test for reward–punishment responsiveness among learning *dealers*, with size control and a population-level blind-spot map.
- But the space tightened in Sep–Dec 2026. Tran & Yu (enforcement audits by forcing cheats in counterfactual copies, pricing **and trading**) and Arslan et al. (forced-deviation probe net of a static best responder, pre-registered) take the conceptual core: "test enforcement by intervention, net of static response". What remains novel is (i) the **venue-side black-box** intervention channel (order flow, not overriding or cloning agents), (ii) **dealer markets with inventory dynamics**, where a probe changes a dealer's state and competitive re-quoting is a real confound, (iii) **formal error control** (randomisation inference/e-values) and (iv) the **blind-spot map**.
- Scoop risk: high-ish. The ACE-RL/SOFA group (UTS) has the ABIDES ten-dealer setup, venue interventions (SOFA) and an audit framing; a "probe test" is a natural next paper for them. Tran & Yu could extend to dealers.
- Framing requirement (from the flag): claim "detects reward–punishment responsiveness, calibrated against competitive, learning-failure and no-threat controls", never "detects collusion".
