# Probe Orders: A Venue-Side Randomised Test for Reward–Punishment Responsiveness among Learning Dealers

**One-line pitch:** A trading venue randomises the *sign* of small order-flow probes aimed at one dealer. It tests, with an exact randomisation p-value or an anytime-valid e-process, whether rival learning dealers' spreads react selectively in a punish-then-return pattern. The test is benchmarked on simulated dealer populations with white-box ground truth, including an honest map of the classes it cannot see.

**Area(s):** Market integrity (algorithmic collusion, surveillance) + statistics (randomisation inference, e-values) + multi-agent RL
**Contribution type:** (b) new method / test for an existing problem, with (f)-style evaluation of where it fails.

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027** (primary). 2027 TBA, expect ~early Aug 2027 (ICAIF 2026: 2 Aug, extended to 9 Aug 2026, per earlier deep dives). ACE-RL, SOFA and de Moraes & De-Losso all appeared at ICAIF 2026.
- **AAMAS 2028** (auditing learning agents). AAMAS 2027 closed 8 Oct 2026 (paper; checked 2026-12-12 on warwick.ac.uk/fac/sci/dcs/aamas2027/calls/call-for-main-track/). AAMAS 2028: TBA, expect ~early Oct 2027.
- **ACM EC 2028**, only with a formal identification result. EC 2026 paper deadline was 9 Feb 2026 (ec26.sigecom.org). EC 2027 (~Feb 2027) is too early; EC 2028 TBA, expect ~Feb 2028.
- Not KDD/CIKM: no real labelled data.

## Problem & motivation
**Finance and policy.** Market making is increasingly done by learning algorithms. Theory and simulations show that independent learning dealers can sustain spreads above the competitive level (Cont & Xiong 2023; Colliard, Foucault & Lovo, RFS 2026; Cartea et al. 2022). Supra-competitive spreads alone do not tell a supervisor *why*: they can come from (i) a learned reward–punishment scheme, the "self-enforcing" pattern that economics links to tacit collusion (Calvano et al., AER 2020), (ii) learning failure or limited experimentation (Colliard et al.; Abada & Lambin 2023), (iii) no-regret dynamics with no threat at all (Arunachaleswaran et al. 2024), or (iv) inventory effects (Foscari et al. 2025). Remedies differ: re-matching or randomised flow allocation breaks (i) but not (ii). A venue or regulator sees only quotes and trades, not policies, so it cannot run the white-box audits used in the literature.

A *venue* can, however, randomise its own order routing, which gives the identification observational screens lack (Xu et al. 2026 prove single-agent price-level audits have power equal to size against copula-coupled collusion).

**ML.** This is black-box *active testing* of a multi-agent system: choose interventions, observe responses, test a behavioural hypothesis with guaranteed error. Existing collusion audits are white-box or observational.

**What we claim, and what we do not.** The test detects *reward–punishment responsiveness*: a rival's spread reacts selectively to an apparent share gain by the target and then returns. It does **not** detect collusion, agreement or intent. De Moraes & De-Losso (ICAIF 2026), Epivent & Lambin (2024) and Arslan et al. (2026) show the signature is neither necessary nor sufficient for a collusive mechanism. In most legal systems tacit coordination without agreement is not, by itself, unlawful [general background, no source verified]. The output is a calibrated *screen* that tells a supervisor where to look, not evidence of an infringement.

## Gap in the literature
- **Calvano et al. (AER 2020):** forced-deviation impulse response; white-box override in Bertrand pricing; no test.
- **De Moraes & De-Losso (ICAIF 2026, 2610.21867):** on frozen Q-learners the response is over-determined (a forced price *increase* triggers the same "retaliation"), so a readout needs a **selectivity** contrast.
- **Tran & Yu (2610.28787, Oct 2026):** audit enforcement by forcing a cartel member to cheat in *cloned copies* of pricing/trading markets. Needs agent and state cloning; descriptive; no venue channel.
- **Arslan, Kim & Xiao (2609.35402, Sep 2026), closest new threat:** pre-registered Bertrand experiment; a static best responder explains one third to one half of what a forced-deviation probe reads as punishment. So the null must be the **competitive response**, not "no response". Still white-box Bertrand.
- **ACE-RL and SOFA (ICAIF 2026):** same ten-dealer ABIDES setup; shadow-state edits to *train* dealers, and order-flow shifts to *mitigate* wide quotes. No hypothesis test.
- **Hartline et al. (2024, 2025); Gauthier, Bach & Jordan (2601.05427):** tests with guarantees, but observational. **Chen (NeurIPS'26 FAST workshop):** randomised *message-channel* intervention with a confidence sequence; communication, not quoting.

**Missing:** a test that (1) intervenes only through the venue's own routing, on live, unmodified dealers; (2) targets the punish-then-return signature in a dealer market, where probes move inventory and competitive re-quoting confounds; (3) has exact or anytime-valid size; (4) is mapped against ground-truth populations, including its blind spots.

## Proposed approach
**Market.** N dealers (N = 2–10) post half-spreads a_{d,t}, b_{d,t} on a tick grid each period. Customer orders arrive by a Poisson/Hawkes process with an informed fraction, and are routed to the best quote (ties split). Dealers hold inventory with a holding cost, and learn by tabular Q, DQN or IPPO.

**Probes (the intervention).** At random probe times t_k (k = 1..K, spaced at least H periods apart), the venue picks a target dealer j and a sign σ_k ∈ {+1, −1}, independent of everything with P(σ=+1) = ½:
- **σ = +1, share-up:** a fraction φ (e.g. 5–20%) of the next customer flow that would have gone to rivals is reallocated to j at j's quote. From rivals' viewpoint this looks like j undercutting.
- **σ = −1, share-down:** the same fraction of j's flow is reallocated to rivals.

Both arms move the same volume; only the direction of the apparent deviation differs. A variant uses venue-originated marketable "test orders". Reallocation is the kind of venue policy SOFA already studies.

**Response and statistic.** For each rival i, let y_{i}(t) be its quoted spread (a_i + b_i) and define the window response
r_{ik}(h) = y_i(t_k + h) − y_i(t_k − 1), for h = 1..H.
The **signature statistic** contrasts the arms with a punish-then-return shape weight w(h), positive early (tightening = punishment) and penalising persistence late:
T_i = Σ_k σ_k · Σ_h w(h) · (−r_{ik}(h)) / K.
Under the sharp null **H0_sel: rival i's response path is the same in distribution whatever the probe sign**, the labels σ_k are exchangeable. The randomisation p-value
p_i = (1 + #{b : T_i(σ^(b)) ≥ T_i(σ)}) / (B + 1), with σ^(b) re-drawn from the known design,
is therefore exact in finite samples. No model of the dealers or the market is needed: validity comes from the venue's randomisation alone.

**Why a sign contrast.** Competitive dealers *do* react to probes (inventory, adverse selection), but with symmetric costs their *spread-width* reaction is roughly symmetric in σ. A punishment scheme tightens after an apparent undercut (σ=+1), not after a retreat. A non-selective, over-determined response (de Moraes & De-Losso) cancels in T_i. An "any-response" Fisher test is reported only as a diagnostic.

**What the guarantee does and does not cover.** Size ≤ α holds exactly for H0_sel. Rejecting H0_sel means "sign-selective spread response with the punish-and-return shape", nothing more. Competitive dealers with *asymmetric* costs, or learning-failure dealers with asymmetric responses (Colliard et al. describe asymmetric responses to symmetric shocks), can violate H0_sel without punishment. Their rejection rates are therefore measured empirically and reported as **false-alarm rates by class**. The exact guarantee is not overclaimed.

**Sequential version.** Probes come in pairs (one of each sign, in random order). The paired difference D_k = Σ_h w(h)(r^−_{ik}(h) − r^+_{ik}(h)) is symmetric about 0 under H0_sel. A betting e-process E_n = Π_k (1 + λ_k · sign-symmetric payoff(D_k)), with predictable λ_k (Ramdas et al. 2022; Vovk & Wang 2021), gives an anytime-valid alarm when E_n ≥ 1/α. The venue can stop probing as soon as the evidence is in, which minimises the probe budget.

**Many dealers.** e-BH or BH across (target, rival) pairs controls the FDR of flagged pairs. A population-level alarm combines e-values by averaging.

**Ground-truth populations.** Labels come from **white-box audits**, never from the test itself:
(a) forced deviation in both directions (Calvano; de Moraes selectivity check);
(b) optimal deviation by dynamic programming against frozen rivals (de Moraes);
(c) re-matching frozen agents from independent runs.

| Class | How generated | White-box label |
|---|---|---|
| P1 punishment (scripted) | trigger-strategy dealers (finite punishment, Green–Porter style) | positive control, label known by construction |
| P2 punishment (learned) | Q/IPPO dealers converging to wide spreads; BATTLE collusive basin | punishment iff selective forced-deviation response |
| P3 learning failure | Colliard-style limited-experimentation Q-learners | wide spreads, no selective punishment |
| P4 no-threat | no-regret (Hedge/calibrated) dealers à la Arunachaleswaran et al. | wide spreads, no punishment by design |
| P5 competitive | myopic inventory/adverse-selection dealers; MARL competitive (Wang et al. 2025); BATTLE competitive basin | none |
| P6 inventory-driven | maker–taker overpricing à la Foscari et al. | stress case |

**Environments (tiers).** *Tier 1:* our own JAX stylised multi-dealer market (Cont–Xiong / Colliard-type), the main workhorse, where thousands of seeds fit on one GPU. *Tier 2:* the ABIDES ten-dealer setup from the public ACE-RL/SOFA code, as a realism check on CPU. *Tier 3 (optional):* JaxMARL-HFT with LOBSTER sample-day background flow.

## Why this should work
- **Validity is by design.** The venue controls the randomisation, so a Fisher test of a sharp null is exact under any dependence in prices, inventory and learning, as in randomised market field experiments (Rasooly & Rozzi 2025).
- **The signature has power where it exists.** Scripted trigger strategies punish deterministically after an apparent undercut, so even K ≈ 50 probes should give high power (to be checked in month 2). Arslan et al. still find a non-zero punishment component net of static response in visible-rival Bertrand runs.
- **The blind spots are informative.** P3/P4 have no punishment and *should* be missed while price-level screens flag them; if P3 instead triggers false alarms, that is itself a finding on the limits of punishment screens.

## Novelty delta

| Dimension | Calvano 2020 | de Moraes & De-Losso 2026 | Tran & Yu 2026 | Arslan et al. 2026 | ACE-RL 2026 | **This work** |
|---|---|---|---|---|---|---|
| Market | Bertrand | Bertrand | pricing + trading | Bertrand duopoly | 10-dealer LOB | multi-dealer quote markets |
| Intervention | override price | override frozen price | force cheat in cloned copies | forced deviation | shadow-state edit | **venue order-flow probe, live** |
| Access | white-box | white-box | clone agents | white-box | policy + state | **black-box** |
| Null | none | selectivity check | counterfactual copy | static best responder | n/a | **sign-exchangeability + competitive controls** |
| Error control | none | descriptive | descriptive | pre-registered CIs | n/a | **exact randomisation p / e-process, e-BH** |
| Blind-spot map | no | partial | partial | yes (Bertrand) | no | **6 classes, dealer markets** |

## Data
No real data has collusion labels, so the study is **fully synthetic**; this is stated up front. No [WRDS].
- **ABIDES (JPMorgan public fork):** https://github.com/jpmorganchase/abides-jpmc-public — link checked 2026-12-12: OK (HTTP 200). BSD-style licence [licence unverified]; free.
- **ACE-RL code (ten-dealer ABIDES market):** https://github.com/moderncavemann/ACE-RL-submission — link checked 2026-12-13: OK (200; README says CPU-deterministic reproduction).
- **SOFA code:** https://github.com/moderncavemann/state-aligned-order-flow-contracts — link checked 2026-12-13: OK (200).
- **JaxMARL-HFT:** https://github.com/vmohl/JaxMARL-HFT — link checked 2026-12-13: OK (200). It **requires LOBSTER message/orderbook files**; the URL in an earlier screening (github.com/flairox/jaxmarl-hft) returned 404.
- **LOBSTER free sample days:** https://lobsterdata.com/info/DataSamples.php — link checked 2026-12-13: OK (200). Full history is a paid licence and is not needed. Samples are used only to calibrate background order-flow intensities in Tier 3.

## Experiments & evaluation
1. **Size.** On P5 with symmetric costs, and on a synthetic H0_sel-true population (sign-blind dealers), the rejection rate at α ∈ {0.01, 0.05} must be ≤ α within Monte Carlo error. Size is also checked for the e-process under optional stopping.
2. **Power curves.** Detection rate on P1/P2 against probe budget (K, φ), probe type (reallocation vs test order), N dealers, tick size (Cartea et al.), and noise in customer flow.
3. **False alarms by class.** Rejection rates on P3, P4, P5 (with asymmetric costs) and P6. This is the honest blind-spot and false-alarm table.
4. **Baselines:**
price-level screen; observational impulse-response regression on natural flow shocks; Colliard-style asymmetry screen; Hartline-style calibrated regret (where implementable); Gauthier–Bach–Jordan e-process; "any-response" Fisher test. Metrics are AUROC across populations and TPR at fixed empirical FPR.
5. **Agreement with white-box labels:** the correlation between T_i and the selective forced-deviation response measured with full access (the oracle).
6. **Cost of probing:** the venue's implied subsidy (adverse fills on test orders), the change in customers' execution cost, and the extra spread variance caused by probes. All are reported per detection.
7. **Robustness:** dealers that *learn about probes*. Adaptive dealers are trained with probes present (probe rate as a known environment feature), then tested for whether they learn to ignore them, which would be evasion. This is reported as a limitation experiment.
8. **Statistics:** ≥ 50 independent seeds per class (Tier 1), ≥ 10 (Tier 2). Seed-level bootstrap CIs; Aggregate reporting with interquartile means across seeds. Leakage safeguard: white-box labels are computed on frozen copies *before* the black-box test is run, by separate code, and thresholds are tuned on a held-out set of populations.

## Expected results & what would count as failure
- *Expected:* exact size; power > 0.8 on scripted punishers with K ≤ 100 and φ ≈ 10%; moderate power on learned punishers; near-zero detection on P4 (no-threat), as theory predicts; better AUROC than price-level screens at separating P1/P2 from P3/P4.
- *Failure:* (i) learned dealers (P2) show no sign-selective response (de Moraes's over-determination carries over), leaving a weaker negative-result paper; (ii) P3/P5 false-alarm rates exceed ~2α, so the exact null is one nobody cares about; (iii) the probe budget materially harms customers.

## Risks & mitigations
| Risk | Mitigation |
|---|---|
| Scoop (ACE-RL/SOFA group; Tran & Yu) | Start Tier 1 now; arXiv preprint by M5; lead with error control and the blind-spot map |
| Signature contested | Claim only "reward–punishment responsiveness"; selectivity built in; report disagreement with white-box labels |
| Learned dealers never punish | Scripted P1 positive controls; BATTLE collusive basins |
| Probes infeasible or unlawful in real venues | A supervisory design study only; no real-market experiment. Deployment would need a regulatory mandate and disclosure; venue test orders raise conflict-of-interest and best-execution issues, so reallocation probes are the main design |
| MARL engineering cost; probe-aware evasion | Simple JAX Tier 1, reuse ACE-RL/SOFA code; evasion reported as a limitation (item 7) |

## Compute & timeline
One consumer GPU suffices for Tier 1 (tabular/DQN/IPPO, small networks, vectorised seeds); Tier 2 runs on CPU overnight.
- **M1 (Jan 2027):** read the core papers; implement the Tier-1 dealer game; scripted P1/P5; the randomisation test.
- **M2:** size and power on scripted populations → *first result* (size table + power curve).
- **M3:** learned populations P2/P3 (Q, IPPO); white-box labelling (forced deviation, DP optimal deviation).
- **M4:** P4 no-regret and P6; baselines; e-process + e-BH.
- **M5:** Tier 2 ABIDES port with ACE-RL code; arXiv preprint (scoop insurance).
- **M6:** probe-cost analysis; evasion experiment; ablations (tick size, N).
- **M7 (Jul–Aug 2027):** write-up for ICAIF 2027 (~early Aug).
- **M8–9:** if an identification result emerges (which classes are probe-detectable), extend for AAMAS 2028 / EC 2028.

## Skills to learn + reading list
Skills: repeated games and trigger strategies; MARL in JAX; randomisation inference; e-values (testing by betting).
1. Calvano et al., AER 2020. 2. Green & Porter, Econometrica 1984. 3. Colliard, Foucault & Lovo, RFS 2026; Cont & Xiong 2023.
4. de Moraes & De-Losso, ICAIF 2026; Epivent & Lambin 2024. 5. Arslan et al. 2609.35402; Tran & Yu 2610.28787.
6. Arunachaleswaran et al. 2409.03956. 7. Ramdas et al. 2210.01948; Vovk & Wang 2021. 8. Gauthier, Bach & Jordan 2601.05427.
9. ACE-RL and SOFA (ICAIF 2026) with their code.

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 3 | Venue-side black-box probes with exact size in dealer markets are unclaimed, but Tran & Yu and Arslan et al. (Sep–Oct 2026) took "test enforcement by intervention, net of static response". Novelty: medium, trending lower. |
| Significance | 3 | Useful supervisory design idea and a calibrated screen, but synthetic-only and limited to one behavioural signature. |
| Feasibility (×1.5) | 3 | Statistics are simple; MARL population engineering and white-box labelling are the steep part for a solo undergraduate. |
| Venue fit | 4 | ICAIF 2026 published three neighbouring papers; AAMAS is a good fallback. |
| Risk (higher = lower) | 2 | Active 2026 scoop pressure, a contested signature, and a possible negative result on learned dealers. |
| Time to first result | 4 | Size and power on scripted dealers in ~2 months. |
| **Weighted total** | **3×2 + 3 + 3×1.5 + 4 + 2 + 4 = 23.5 / 37.5** | |
