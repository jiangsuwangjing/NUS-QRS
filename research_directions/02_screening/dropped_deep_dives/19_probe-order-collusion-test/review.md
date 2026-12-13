# Phase 5 review — 19 probe-order-collusion-test

Reviewer 2 (fresh subagent, not the author). Venue reviewed for: **ACM EC 2027**, with **ICAIF 2027** as the realistic alternative. Date: 2026-12-13.

**Verdict: NOT KILLED.** No paper found runs a venue-side, black-box, randomised order-flow probe on live learning dealers and tests sign-selective punishment with exact size. But the two closest papers are closer than the proposal admits. One of them (Tran & Yu) already contains evidence that the proposed probe channel may have almost no power against learned punishers.

## Summary

The proposal has a trading venue randomise the sign of small flow reallocations aimed at one dealer: share-up (rivals' flow moved to the target) or share-down. It then tests whether rivals' quoted spreads react in a sign-selective, punish-then-return way. Inference uses a Fisher randomisation p-value (exact under the sharp null "response distribution is the same whatever the sign") or a paired betting e-process, with e-BH across dealer pairs. Power and false alarms are mapped on six simulated dealer populations: scripted punishers, learned punishers, learning failure, no-regret, competitive, and inventory-driven. Ground truth comes from white-box forced-deviation audits. Everything is synthetic.

## Novelty attack

### Search log (independent of novelty_check.md)

| # | Source | Query / action | Result |
|---|---|---|---|
| 1 | `lit.py verify` | 2609.35402, 2610.28787, 2601.05427, 2610.21867 | all four confirmed (titles, authors, dates below) |
| 2 | `lit.py text` 2610.28787 | abstract, method, limitations, positive controls, power | read; details below |
| 3 | `lit.py text` 2609.35402 | abstract, endpoints, probe, correction, inference | read; details below |
| 4 | OpenAlex (≥2025-06) | `randomized intervention test retaliation algorithmic market makers spreads` | **failed** (empty JSON / rate limit) |
| 5 | OpenAlex (≥2025-06) | `active testing black-box multi-agent learning agents punishment strategy detection` | **failed** |
| 6 | OpenAlex (≥2025-06) | `experimental design detect algorithmic collusion platform randomization` | **failed** |
| 7 | arXiv API (sort=submittedDate) | `collusion AND (market makers OR dealers) AND test` | 0 returned (API throttled) |
| 8 | WebSearch | `randomized probe test retaliation learning market makers spreads collusion detection exchange intervention 2026` | new: 2610.00619, 2610.30891, 2609.18346 |
| 9 | WebSearch | `arXiv 2026 "algorithmic collusion" detection randomization/permutation test/e-process black-box intervention` | 2607.26385, 2608.07098, 2608.02698 (agent steganography), Chen poster; nothing closer |
| 10 | WebSearch | `platform experiment demand shock detect tacit collusion pricing algorithms regulator test orders` | lab experiments, rideshare; nothing on venue probes |
| 11 | WebSearch | `"market makers" collusion test "order flow" randomized reallocation venue audit learning agents` | SOFA (2610.18158), Wang et al., Foscari et al.; no test |
| 12 | WebSearch (OpenReview / anytime-valid) | `auditing RL agents interventions punishment anytime-valid sequential test market` | 2601.05427 v3; **Blindfold 2610.37055** (secrecy of the audit coin); nothing closer |
| 13 | `lit.py verify` + `text` | 2610.00619, 2610.30891, 2610.37055, 2610.18158, 2607.26385 | verified; abstract or section structure read |

Sources used: arXiv full text via `lit.py`, WebSearch (general and OpenReview-directed), and Crossref/arXiv verification. OpenAlex and the arXiv API search failed today, so forward citations of the two closest papers could not be refreshed. novelty_check.md reports 0 forward citations for both as of 2026-12-13; with papers from Sep–Oct 2026 that is plausible.

### Closest papers, checked in detail

- **Tran & Yu, "Is Anyone Enforcing the Cartel? What Reinforcement Learning Teaches LLM Agents in Markets", arXiv 2610.28787 (Oct 2026).** I read the abstract, the audit section (§3: paired deviation tests, placebos, scale sweeps, positive controls), the power section and the limitations.
  - **Not a kill.** It is white-box: it forces a cheat in cloned market copies. Its trading market is a Kyle market with informed traders, not competing dealers quoting spreads. It has no venue channel.
  - **But novelty_check.md under-sells it as "descriptive".** It has paired tests, placebos, positive controls (instructed trigger strategies and a scripted rival) and an explicit 80%-power analysis. That is the same validation template the proposal claims as its own.
  - **Most damaging finding for this proposal.** When only the order flow is visible, even *instructed* punishers respond by ~0.06, below the median detectable effect. The authors note that "a trigger on the order flow that catches deviations fires often on noise". A venue reallocation probe is, by construction, a flow-only signal, because the target's quotes do not change. This is direct prior evidence for the proposal's failure mode (i).
- **Arslan, Kim & Xiao, "Persistent Partners Raise Prices Among Learning Agents", arXiv 2609.35402 (Sep 2026).** I read the abstract, §4 (forced-deviation probe, the E_net correction, inference) and the contributions.
  - **Not a kill.** It is white-box: frozen policies with a forced price cut, in a Bertrand duopoly. There are no dealers or inventory, and nothing is done through the venue's own order flow.
  - **It pre-empts more than the proposal admits.** It already uses (a) **randomisation inference** with a registered statistic and error budget, (b) a **platform-side randomised lever** (who meets whom), and (c) a **proof** that a static best responder with inertia, delay or smoothing scores zero on E_net, the "net of competitive response" endpoint.
  - The proposal's Novelty-delta table credits Arslan only with "pre-registered CIs". It should say Arslan already does randomisation inference and has a formal competitive-response correction; the proposal has no formal correction at all (see the evaluation attack).
- **Gauthier, Bach & Jordan, "Anytime Detection of Strategic Deviations in Multi-Agent Systems", arXiv 2601.05427 (Jan 2026; v3 exists).** Observational e-value monitoring against an equilibrium benchmark. It provides the sequential machinery, and the proposal's e-process adds little beyond it.

### Other new or under-cited neighbours (all verified)

- **Koulouris & Campajola, "Beyond Supra-Competitive Outcomes: Collusive Behaviour in Deep RL for Optimal Execution Games", arXiv 2610.00619 (Sep 2026).** Identifies learned punishment in an Almgren–Chriss liquidation game by imposing a profitable deviation, with incentive checks. A white-box finance-market precedent that the related work omits.
- **Onger & Foscari, "Equilibria and Learning in Competitive Market Making", arXiv 2610.30891 (Oct 2026).** Competitive-market-making equilibria and learning dynamics, including the effect of asset variance on equilibrium spreads. Its point that competitive spreads co-move with volatility is relevant to the P5 null. Omitted.
- **Zhu, Zuo & Sun, "Blindfold: Keeping the Audit Coin Secret from LLM Agents", arXiv 2610.37055 (Oct 2026).** Section structure read: the certificate's bias is bounded by how much the agent can learn about the audit randomisation. Directly relevant to experiment 7 (probe-aware evasion). Omitted.
- **Lee & Park, "Faithful yet Collusive", arXiv 2609.18346 (Findings of EMNLP 2026).** Proposes counterfactual probing of LLM pricing agents and notes that agents may adapt once they detect a probe (from the search snippet; not read in full). Omitted.
- **Wu, Cai, Li & Wang (SOFA), arXiv 2610.18158 / ICAIF 2026.** Already cited.

### Novelty finding

The residual delta has three parts: (i) intervention through the venue's own routing on live agents; (ii) a sign contrast in a dealer market with inventory; (iii) exact Fisher or e-process size, plus the population blind-spot map. Part (iii) is standard machinery (Arslan already uses randomisation inference; Gauthier et al. supply the e-process), so the novelty rests on (i) and (ii). Novelty is **medium-low**. For EC it is a combination of known pieces without a theorem.

## Evaluation attack

1. **The probe may be invisible to the strategies it targets (identification flaw).**
   - A reallocation probe moves fills at the target's *unchanged* quote. Rivals see no quote cut by j, only their own fill rate falling (σ=+1) or rising (σ=−1).
   - Calvano-type learners, and most learned dealers in Cont–Xiong, Colliard and ACE-RL-style setups, condition on rivals' *quotes*. Their state does not change under the probe, so they cannot respond: power is zero by construction, not by "over-determination".
   - Only strategies that monitor *own demand or fills* (Green–Porter-type) can respond. Tran & Yu report that such flow-based triggers are weak and noise-prone even when instructed.
   - Required: state each population's observation space explicitly, and prove or show which strategy classes are probe-detectable. That is exactly the "identification result" the proposal defers to EC 2028, but without it the headline power claim for P2 has no support.
   - The test-order variant has the same problem: a marketable order against j does not change j's quote either.
2. **The exact null is not the competitive null.**
   - Under σ=+1 rivals lose flow. A competitive learning dealer that tracks its fill rate *tightens* to win flow back, then relaxes once the probe ends. That is exactly the punish-then-return shape, sign-selective, with no threat behind it.
   - Arslan et al. measure this confound at one third to one half of the raw probe response in Bertrand.
   - Under σ=−1 rivals gain flow, inventory and adverse-selection exposure (the market has an informed fraction), so they widen. That asymmetry is again generic, not a special "asymmetric cost" case.
   - So H0_sel is likely false for P5, and "exact size" is size for a null nobody holds. The proposal partly concedes this ("measured empirically"), but then the selling point "validity by design" is mostly gone.
   - Needed: a competitive-response correction with a stated guarantee, e.g. (a) an E_net-style contrast against a fitted static best response, with a sensitivity bound, or (b) a composite null over a declared class of competitive responders, with a worst-case calibration. Without one, P5 false alarms decide the paper, and they are expected to exceed 2α (failure mode ii).
3. **The shape weight w(h) is a researcher degree of freedom.** Choosing w(h), H, φ and the response variable (total spread vs. skew vs. depth) after seeing the populations inflates the AUROC comparisons. Fix them on a held-out set of populations or pre-register them, and report all variants with a multiplicity correction.
4. **Ground truth is circular in part.** P2 labels come from "selective forced-deviation response". That is a white-box version of the same signature, so agreement (experiment 5) is close to tautological. An independent label, such as a profitable-deviation check (de Moraes's DP optimal deviation) or Arslan's E_net, should be the primary oracle.
5. **Baselines are weak or under-specified.**
   - "Observational impulse response on natural flow shocks" and the "Colliard asymmetry screen" are not defined.
   - Hartline-style calibrated regret is listed "where implementable".
   - The strongest baselines are missing: Tran & Yu's clone audit and Arslan's E_net, both run white-box as *upper bounds*.
6. **Non-stationarity and probe interaction.** Dealers keep learning during probing, so probes become part of their training signal. Fisher validity survives, but the estimand drifts and power can fall. Report the test separately on frozen and on learning dealers.
7. **Realism and costs.** Reallocating flow away from the best quote breaks best execution and price–time priority. Experiment 6 measures customer cost, but the venue-legality issue makes the "supervisory design" framing fragile for an EC/finance audience.
8. **Statistics.** 50 seeds per class is fine. Report false-alarm rates with exact binomial CIs; at α = 0.01, 50 seeds cannot show size ≤ α. Use ≥ 500 seeds for size cells, which is cheap in Tier 1.

## Feasibility attack

- **Data.** Fully synthetic and public; fine.
- **Compute.** Tier 1 in JAX on one GPU is fine. Tier 2 (ABIDES with ACE-RL code) on CPU is plausible.
- **Scope is too broad for a solo undergraduate in 7 months.** The plan covers six populations, three learners (tabular Q, DQN, IPPO), DP optimal-deviation labelling, three environment tiers, an e-process, e-BH, a cost analysis and an evasion experiment. MARL engineering plus white-box labelling is the real cost. Cut to Tier 1, with P1, P2, P3 and P5 and tabular Q plus one deep learner. Treat ABIDES as stretch.
- **Theory.** An EC paper needs an identification theorem (which strategy classes are probe-detectable, and the power under a competitive-response correction). That is beyond the profile as stated (basic probability) without a co-author.
- **Venue.** EC 2027 (~Feb 2027) is infeasible, as the proposal itself says. **For EC this would be a reject as is.** ICAIF 2027 is the right target, and there the paper is borderline.

## Score & recommendation

**4 / 10 — Weak reject** (for EC 2027: Reject; for ICAIF 2027 as revised: borderline, ~5).

The idea is clean and the honesty about claims is commendable. But the central identification issues (the probe may be invisible to quote-monitoring punishers, and competitive tightening to regain flow is sign-selective) are not resolved. The closest prior work already supplies the randomisation inference, the static-response correction and a flow-only power warning.

## Required changes

1. **Fix identification before running anything.** Specify dealer observation spaces. Show, analytically or with a quick Tier-1 pilot in month 1, which classes can respond to a reallocation probe. Reframe the claim as detecting "*demand-monitoring* reward–punishment responsiveness", or redesign the probe so that rivals actually perceive a deviation by j. Engage Tran & Yu's flow-only power result directly.
2. **Replace the sharp null with a competitive-response-adjusted test.** Use an E_net-style contrast (Arslan et al.) or a composite null over a declared class of competitive responders that includes fill-rate-tracking and adverse-selection dealers, and state its guarantee. Make P5 (asymmetric, learning-competitive) false alarms the primary validation, with ≥ 500 seeds per size cell. Pre-register w(h), H, φ and the response variable.
3. **Correct the positioning and narrow the scope.** Credit Arslan's randomisation inference and proof, and Tran & Yu's tests, placebos and power analysis. Add 2610.00619, 2610.30891 and 2610.37055. Use profitable-deviation or E_net labels as the oracle rather than the signature itself. Cut to Tier 1 with four populations, target ICAIF 2027, and keep EC only if an identification theorem emerges.

## Author response

*Lead (2026-12-13):* No point-by-point revision was made. In Phase 6 this direction was re-scored at 20.5/37.5 after this review and was **not selected** for the final 10 (see `research_directions/03_selection/scores.md`). The reviewer's points are accepted as the main reasons; the folder was moved to `02_screening/dropped_deep_dives/` and kept as a record.
