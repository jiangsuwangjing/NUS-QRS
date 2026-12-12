# probe-order-collusion-test — Re-screening (sharpened from financial-collusion-detection)

**Sharpened idea:** A trading venue injects small, randomised probe orders, which shift one dealer's fills and inventory. It then tests whether rival learning market makers respond with a punish-and-reward pattern in their quotes, the signature of reward–punishment collusion. The test is randomisation-based or anytime-valid, so its false-alarm rate is guaranteed. It is benchmarked in ABIDES or JaxMARL-HFT on dealer populations with known ground truth: collusive, learning-failure, no-threat and competitive.

## Search log

All queries are new and target the delta: probes or interventions, a punishment-response signature, error control, and dealers. They do not repeat queries 1–9 of the first screening.

| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API (relevance) | `(collusion OR collusive OR supracompetitive) AND ("randomized experiment" OR randomised OR "randomization inference" OR "e-value" OR "anytime-valid" OR "sequential test" OR "false alarm" OR "type I error")` | 1 | 0 (2510.04303, steganographic collusion between LLM agents) |
| 2 | arXiv API (sort=submittedDate) | `(collusion OR "tacit collusion" OR "algorithmic collusion") AND (test OR testing OR detection OR audit) AND (punishment OR "reward-punishment" OR "impulse response" OR deviation)` | 17 | de Moraes & De-Losso 2610.21867, Eschenbaum & Meylahn 2608.07098 and Tran & Yu 2610.28787 (all known); new: Sivachandran & Paleja 2609.20548 (mitigating *retaliatory* collusion, which is mitigation, not a test) |
| 3 | OpenAlex (from 2024-01-01) | `regulator experiment intervention detect algorithmic collusion black-box audit pricing algorithms statistical test` | 114 | 0 (legal and policy papers) |
| 4 | WebSearch (site:papers.ssrn.com) | `testing algorithmic collusion experiment price cut probe punishment response regulator audit pricing algorithms randomized` | 10 | **Hartline et al. 2401.15794 and 2501.09740** (statistical audit tests with guarantees); Hespanhol & Aswani 2003.09967 (hypothesis test for collusion, observational) |
| 5 | WebSearch (general) | `"probe orders" OR "test orders" detect tacit collusion market makers learning algorithms spreads exchange experiment` | 10 | Foscari et al. 2510.15995 (persistent overpricing by adaptive market agents, with no test); lab experiments on HFT and preferencing (human subjects, not ML) |
| 6 | arXiv API (sort=submittedDate) | `("market maker" OR "market makers" OR "market making" OR dealer OR dealers) AND (collusion OR collusive OR "supra-competitive" OR tacit)` | 7 | **BATTLE 2612.07868** (Dec 2026: collusive versus competitive basins set by initialisation, with regulatory discussion but no detection test); 2510.25929 (known) |
| 7 | OpenAlex (from 2025-06-01) | `detecting tacit collusion among reinforcement learning market makers from quotes hypothesis test intervention exchange` | 14 | 0 |
| 8 | arXiv API (sort=submittedDate) | `("e-value" OR "e-process" OR "anytime-valid" OR "randomization test" OR interventional) AND (audit OR auditing OR detect) AND ("multi-agent" OR pricing OR "market making" OR collusion OR algorithms)` | 615 | 0 direct; 2611.27368 (testing coordination failures in cooperative MARL) is tangential |
| 9 | WebSearch (site:openreview.net) | `auditing collusion multi-agent reinforcement learning interventional test e-values anytime-valid black-box agents pricing` | — | **Not run:** the shared WebSearch budget was exhausted |

Sources used: arXiv API, OpenAlex, and WebSearch (SSRN-restricted and general). Queries 2, 6, 7 and 8 are restricted to recent work. Semantic Scholar was not used.

## Citation traversal

- **de Moraes & De-Losso 2610.21867 (ICAIF 2026).**
  - *Forward citations (1):* 2610.31693 ("When AI Gets Cheaper, Do Prices Follow?"), which is about pricing delays, not detection.
  - *Backward references (23):*
    - Calvano et al. (AER 2020), whose impulse-response deviation experiment is the origin of the punish-and-reward signature.
    - Calvano et al. "Algorithmic collusion: Genuine or spurious?" (IJIO 2023).
    - **Epivent & Lambin, "On algorithmic collusion and reward–punishment schemes" (Economics Letters 2024).**
    - Klein (RAND 2021); "Artificial Collusion" (Management Science 2026); Green & Porter (1984).
  - None is a black-box interventional test. Several argue that the reward–punishment signature is **not** a clean identifier of collusion. This bears directly on the sharpened idea.
- **ACE-RL (ICAIF 2026), forward citations:** 0, so nobody has yet built a detection test on it. Its backward references were traversed in the first screening.

## Closest prior work

1. [Algorithmic Collusion Without Deterrence: Auditing the Punishment Mechanism in Q-Learning Pricing Agents](https://arxiv.org/abs/2610.21867) (de Moraes & De-Losso; ICAIF 2026).
   - *What it does:* white-box audits of frozen Q-learning pricing policies. It shows that impulse-response "punishment" does not identify a collusive mechanism.
   - *How the sharpened idea differs:* black-box, venue-side probes on live learning *dealers*, with error control. This paper is also the main threat: it warns that the probe test's signature may not mean collusion.
2. [ACE-RL: Counterfactual Audit Signals for Policy-Level Governance of Autonomous Market Makers](https://doi.org/10.1145/3858063.3858910) (Wu, Cai, Wang; ICAIF 2026).
   - *What it does:* counterfactual edits of a shadow-copy state are used to compute audit signals that *train* dealers in a ten-dealer ABIDES market.
   - *How it differs:* it needs policy or state access and is a governance and training method, not a statistical detection test from quotes.
3. [Regulation of Algorithmic Collusion](https://arxiv.org/abs/2401.15794) (Hartline, Long, Zhang; CSLAW 2024), and [Regulation of Algorithmic Collusion, Refined: Testing Pessimistic Calibrated Regret](https://arxiv.org/abs/2501.09740) (Hartline, Wang, Zhang; ACM CS&Law 2025).
   - *What they do:* define a calibrated-regret notion of non-collusion and give a statistical audit test with guarantees, run on an algorithm's own pricing data.
   - *How it differs:* observational rather than interventional, single-seller pricing, and it certifies non-collusion rather than detecting a punishment response. This is the closest "test with guarantees".
4. [Artificial Intelligence, Algorithmic Pricing, and Collusion](https://doi.org/10.1257/aer.20190623) (Calvano, Calzolari, Denicolò, Pastorello; AER 2020).
   - *What it does:* forces one agent to deviate and traces the rivals' punish-then-return impulse response.
   - *How it differs:* white-box forced deviation in Bertrand pricing, with no hypothesis test and no error control. The sharpened idea is a black-box, randomised, venue-implementable analogue for dealers.
5. [Collusion with Competitive Marginals: Price-Level Audits Are Blind by Construction](https://arxiv.org/abs/2607.26385) (Xu et al.; arXiv preprint 2026).
   - *What it does:* proves that single-agent price-level tests have power equal to their size against copula-coupled collusion.
   - *How it differs:* this is the impossibility result for observational tests that motivates an interventional, joint-response test. It does not build one.

Also relevant (all verified):
- [On algorithmic collusion and reward–punishment schemes](https://doi.org/10.1016/j.econlet.2024.111661) (Epivent & Lambin; Economics Letters 2024).
- [Algorithmic collusion: Genuine or spurious?](https://doi.org/10.1016/j.ijindorg.2023.102973) (Calvano et al.; IJIO 2023).
- [Algorithmic Collusion Without Threats](https://arxiv.org/abs/2409.03956) (Arunachaleswaran et al.; arXiv 2024). These form a no-threat class that a probe test is blind to by design.
- [BATTLE](https://arxiv.org/abs/2612.07868) (Chen, Xu, Zhang, Zhong; arXiv preprint, December 2026).
- [The Invisible Handshake: Persistent Overpricing by Adaptive Market Agents](https://arxiv.org/abs/2510.15995) (Foscari et al.; arXiv preprint 2025).
- [Hypothesis Testing Approach to Detecting Collusion in Competitive Environments](https://arxiv.org/abs/2003.09967) (Hespanhol & Aswani; arXiv preprint 2020).

## Delta statement

No paper gives a **black-box, venue-implementable interventional test** for collusion among learning dealers. Such a test would use randomised probe orders, read the rivals' quote responses, and control the false-alarm rate through randomisation inference or e-values. Nor has any such test been benchmarked against ground-truth collusive, learning-failure, no-threat and competitive dealer populations, including an honest map of which classes are undetectable.

## Verdict: NOVEL (novelty: medium)

- **Why novel:** after 8 further targeted queries and citation traversal, the black-box probe-order test still has no precedent.
  - The nearest work is white-box: Calvano-style forced deviations, and de Moraes & De-Losso's audits of frozen policies.
  - Or it is observational with guarantees: Hartline et al.
  - Or it is shadow-state training: ACE-RL.
- **Why only medium, part 1 — the signature is contested:** the punish-and-reward pattern is challenged as an identifier of collusion by de Moraes & De-Losso, Epivent & Lambin, and Calvano et al. (2023). The paper must therefore claim "detects reward–punishment responsiveness, calibrated against learning-failure and no-threat controls", not "detects collusion".
- **Why only medium, part 2 — the null is subtle:** a probe moves one dealer's inventory, and *competitive* rivals may also re-quote in response. The null must be "competitive best response", estimated from the competitive control population, not "no response".
- **Scooping risk:** the ACE-RL/SOFA group (ICAIF 2026) works in the same ABIDES ten-dealer setup.

## Feasibility

- **Simulators:**
  - ABIDES (public JPMorgan fork, https://github.com/jpmorganchase/abides-jpmc-public; GitHub returned 403 through this sandbox's proxy, so not opened).
  - [JaxMARL-HFT](https://doi.org/10.1145/3768292.3770416) (Mohl et al.; ICAIF 2025). It runs on a GPU and is preferable on one consumer GPU.
- **Data:** none needed. The study is fully synthetic, because public data has no collusion labels. No [WRDS] needed. LOBSTER (paid) would only add realism to background order flow.
- **Compute:**
  - Training 20–50 dealer populations (Q-learning or independent PPO), with seeds, fits one consumer GPU in JaxMARL-HFT.
  - Probe experiments are cheap once the policies are trained, or can run online during learning.
- **Effort:** about 5–6 person-months.
- **Skills gap:** steep for a first paper.
  - Multi-agent RL engineering, and constructing the four ground-truth populations, especially the no-threat and learning-failure classes.
  - Repeated-game concepts (folk theorem, trigger strategies).
  - Randomisation inference or e-values. The basic probability background needs topping up here.
- **Feasibility score: 3/5.**

## Venue fit

- **ICAIF (primary):** ACE-RL, SOFA and de Moraes & De-Losso all appeared at ICAIF 2026, so the reviewers know the problem.
- **AAMAS or IJCAI:** fit if framed as black-box auditing of learning agents.
- **ACM EC:** only with a formal identification result, i.e. which collusion classes are probe-detectable and an impossibility for the no-threat class.
- **KDD or CIKM:** weak fit without real data.
