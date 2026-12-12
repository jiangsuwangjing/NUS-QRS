# financial-collusion-detection — Novelty screening

**Idea:** Causal, intervention-based detection of collusion among learning market makers from observable quotes (gap GM-J1).
*Clarification:* an outside party (a venue or regulator) sees only quotes and trades, not policies or chain-of-thought. It can *intervene*, for example by injecting randomised probe orders or perturbing one dealer's fills. The goal is a test that separates reward-punishment (collusive) strategies from supra-competitive spreads that arise without coordination ("harm without agreement" or failure to learn), with error control. Ground truth comes from simulation: ABIDES or JaxMARL-HFT with RL dealers.

## Search log

| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(collusion OR collusive) AND ("market maker" OR "market making" OR dealer OR "limit order book" OR spread) AND (detect* OR test* OR audit*)` (relevance) | 7 | 0 (shill bidding, peer review, crypto secret sharing) |
| 2 | arXiv API (sort=submittedDate) | `collusion AND (causal OR interventional OR counterfactual OR randomized OR "do-intervention") AND (detect* OR audit* OR test*)` | 34 | 6: Gopikrishnan 2612.08633; Lee & Park 2609.18346; de Moraes & De-Losso 2610.21867; Tran & Yu 2610.28787; Luo et al. 2602.17203; Molinari & Bettineschi 2611.02153 |
| 3 | OpenAlex (from 2022-01-01) | `algorithmic collusion market makers reinforcement learning bid-ask spreads detection` | 39 | 3: **ACE-RL (ICAIF 2026)**; Jafree et al. 2510.27334; Xu et al. 2607.26385 |
| 4 | OpenAlex (from 2025-06-01) | `testing for algorithmic collusion counterfactual experiment pricing algorithms audit` | 234 | 5: de Moraes & De-Losso (ICAIF'26); Xu et al. 2607.26385; Colosseum 2602.15198; Garra 2609.13037; ACE-RL |
| 5 | arXiv API (sort=submittedDate) | `(collusion OR "supra-competitive" OR supracompetitive OR "tacit coordination") AND (cat:q-fin.TR OR q-fin.GN OR q-fin.CP OR econ.GN OR econ.TH)` | 117 | 6: Koulouris & Campajola 2610.00619 and 2605.20348; Eschenbaum & Meylahn 2608.07098; Imhof et al. 2606.30470; Conjeaud et al. 2608.01406; Bichler et al. 2610.21711 |
| 6 | WebSearch-SSRN | `site:papers.ssrn.com algorithmic collusion electronic markets market makers tick size reinforcement learning spreads Cartea` | 10 | 4: Cartea/Chang/Penalva SSRN 4105954; Cont & Xiong (Math. Finance); Han 2206.05410; Foscari et al. 2510.15995 |
| 7 | WebSearch (ACM) | `"ACE-RL" "Counterfactual Audit Signals" autonomous market makers ICAIF 2026` | 10 | 1: Wang/Ventre/Polukarov 2510.25929 (ACE-RL abstract then retrieved through the OpenAlex API) |
| 8 | OpenAlex (from 2024-01-01), sharper version | `black-box randomized probe orders test collusion learning market makers quotes regulator experiment` | 7 | 1: SOFA order-flow interventions (ICAIF 2026), which is mitigation, not detection |
| 9 | arXiv API (sort=submittedDate), sharper version | `(collusion OR collusive OR tacit) AND ("black-box" OR probe OR randomization OR "impulse response") AND (quotes OR "market maker(s)" OR pricing)` | 15 | 3: de Moraes & De-Losso; Arunachaleswaran et al. 2409.03956 (collusion *without threats*); Douglas et al. 2411.16574 |

The searches used 4 kinds of source: arXiv API, OpenAlex, WebSearch restricted to SSRN, and a general WebSearch for the ACM paper, with abstracts retrieved through the OpenAlex API. Queries 2, 4, 5, 8 and 9 were restricted to recent work.

## Citation traversal

- **ACE-RL (Wu, Cai, Wang; ICAIF 2026), backward references.**
  - Found: Calvano et al. (AER 2020); Klein (RAND 2021); Assad et al. (JPE 2024, German gasoline); Wang/Ventre/Polukarov (ICAIF'25, MARL market making "without collusion"); JaxMARL-HFT (ICAIF'25); ABIDES; Schlechtinger et al. (IJCAI 2024, *By Fair Means or Foul*); Brero et al. (NeurIPS 2022, *Learning to Mitigate AI Collusion*); Deng et al. 2406.02437.
  - Nothing closer than ACE-RL itself.
- **Cont & Xiong (Mathematical Finance 2023), forward citations (37).**
  - Found **Colliard, Foucault, Lovo (RFS 2026)**: Q-learning market makers fail to learn competitive pricing, and this "leaves identifiable patterns", e.g. spreads respond *asymmetrically to symmetric cost shocks*. That is a quote-based observational screen.
  - Also found, both ICAIF 2026 and from the same group as ACE-RL: *When and How Order-Flow Interventions Work After Dealers Adapt* (Wu, Cai, Li, Wang), an intervention-based *mitigation* (SOFA) in ABIDES; and *Spreads Don't Price a Rival Market Maker's Information* (Oberle, Berriaud, Wattenhofer).
  - Also found: BATTLE (SSRN 7775720), "Pseudo-collusion in a centralized algorithmic financial market" (FRL 2025), and "Algorithmic pricing with independent learners and relative experience replay" (ICAIF'25).
  - None of these is a black-box *interventional detection test* from quotes.

## Closest prior work

1. [ACE-RL: Counterfactual Audit Signals for Policy-Level Governance of Autonomous Market Makers](https://doi.org/10.1145/3858063.3858910) (Wu, Cai, Wang; ICAIF 2026).
   - What it does: learning market makers "may drift into high-margin behavior without explicit agreement". An auditor edits a *shadow copy* of the state and checks for admissible responses, in a ten-dealer ABIDES market. The audit signal is then used to *train* the dealers.
   - How it differs: it is a governance and training method that needs policy or shadow-state access. It does not detect collusion from observable quotes and does not give a statistical test with error control.
2. [Algorithmic Pricing and Liquidity in Securities Markets](https://doi.org/10.1093/rfs/hhag010) (Colliard, Foucault, Lovo; Review of Financial Studies, 2026).
   - What it does: Q-learning market makers sustain non-competitive spreads through limited experimentation. It derives observable signatures, such as asymmetric spread responses and higher rents without adverse selection.
   - How it differs: observational screens with no intervention. It also shows that supra-competitive spreads can come from *learning failure* rather than punishment, which is the confound a causal test must handle.
3. [Algorithmic Collusion Without Deterrence: Auditing the Punishment Mechanism in Q-Learning Pricing Agents](https://doi.org/10.1145/3858063.3858865) (de Moraes & De-Losso; ICAIF 2026).
   - What it does: audits on frozen Q-learning *pricing* policies show that impulse-response "punishment" does not identify a collusive mechanism.
   - How it differs: Bertrand pricing rather than dealer markets, with white-box frozen policies.
4. [Talk Is Not Coordination: Testing LLM-Collusion Detectors Against a Causal Control](https://arxiv.org/abs/2612.08633) (Gopikrishnan; arXiv preprint 2026).
   - What it does: pre-registered tests of five detector families against "talk without action" and "harm without agreement" causal controls.
   - How it differs: LLM pricing agents, a single model and market, and 6 games per condition. Its detectors use messages, not quotes.
5. [Collusion with Competitive Marginals: Price-Level Audits Are Blind by Construction](https://arxiv.org/abs/2607.26385) (Xu et al.; arXiv preprint 2026).
   - What it does: proves that any single-agent price or bid test has power equal to its size against copula-coupled collusion.
   - How it differs: an impossibility result for observational tests. It motivates, but does not provide, joint or interventional tests.

Also relevant:
- [Auditing Algorithmic Collusion from Strategy Graphs](https://arxiv.org/abs/2608.07098) (Eschenbaum & Meylahn; arXiv 2026): white-box audits of finite, frozen policies.
- [Algorithmic Collusion Without Threats](https://arxiv.org/abs/2409.03956) (Arunachaleswaran et al.; arXiv 2024): supra-competitive outcomes with no punishment, so any test based on reactions to deviations misses them by design. A reviewer will raise this.
- [Dynamics of market making algorithms in dealer markets: learning and tacit collusion](https://doi.org/10.1111/mafi.12401) (Cont & Xiong; Mathematical Finance 2023).
- [Algorithms and Supracompetitive Prices in Electronic Markets: The Impact of Tick Size](https://doi.org/10.2139/ssrn.4105954) (Cartea, Chang, Penalva; SSRN 2022).

## Delta statement

No paper gives a **black-box, venue-side interventional test** for learning *dealers*: randomised probe orders or fill perturbations, with randomisation inference and a calibrated false-alarm rate. None evaluates such a test against ground-truth controls that separate punishment-based collusion from learning-failure supra-competitive spreads (Colliard et al.) and from no-threat collusion (Arunachaleswaran et al.). ACE-RL intervenes on shadow copies to *train* dealers, while existing audits are white-box or apply to pricing games.

## Verdict: INCREMENTAL

The "causal or counterfactual audit of learned market makers" niche was entered at ICAIF 2026 by ACE-RL and the companion SOFA paper (same group, same ABIDES ten-dealer setup). Causal controls for collusion detectors (Gopikrishnan), audits of the punishment mechanism (de Moraes & De-Losso), and impossibility results for observational price tests (Xu et al.) are all public as of Q3–Q4 2026. The candidate as worded is therefore an extension of an active line, and a reviewer will cite ACE-RL against it.

**Sharper version (assessed NOVEL, medium novelty):** *Randomised probe-order tests for dealer collusion.* A venue injects small randomised marketable orders or fill reallocations against one dealer. The test asks whether rival dealers' quotes respond in the reward-punishment pattern, using a randomisation-inference or anytime-valid e-value test with a guaranteed false-alarm rate. Its power is mapped in ABIDES or JaxMARL-HFT populations with known ground truth (colluding, learning-failure, no-threat and competitive dealers). The paper would include an honest result on which collusion classes are *undetectable* from quotes under any probe.

Extra queries 8 and 9 found no black-box probe-based detection paper for dealers. The risk is that the ACE-RL and SOFA group publishes this next.

## Feasibility

- **Simulators:**
  - ABIDES (JPMorgan public fork) and JaxMARL-HFT ([ICAIF'25](https://doi.org/10.1145/3768292.3770416)), both GPU-friendly.
  - ACE-RL code is said by its abstract to be at github.com/moderncavemann/ACE-RL-submission. Not reachable from this sandbox; not checked.
- **Data:** public data has no real collusion labels; LOBSTER is a paid licence. The work would be fully synthetic, which is acceptable at ICAIF and weaker at KDD.
- **Compute:** training 20–50 dealer populations with independent PPO or Q-learning fits one consumer GPU with JaxMARL-HFT; ABIDES runs on CPU and is slow.
- **Effort:** about 5–6 person-months.
- **Skills gap:** multi-agent RL engineering, game-theoretic collusion concepts (folk theorem, punishment strategies), randomisation inference and e-values. Doable but steep for a first paper.
- **Feasibility score: 3/5.**

## Venue fit

ICAIF is the most natural venue, since ACE-RL, de Moraes and SOFA all appeared at ICAIF 2026. IJCAI or AAMAS (multi-agent) fits if framed as auditing learning agents. ACM EC fits only with a strong theoretical identification result about which collusion classes are probe-detectable. KDD or CIKM is a weak fit without real data.
