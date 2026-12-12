# sim2real-posterior-randomization — Novelty screening

**Idea:** Train trading agents with domain randomisation over the simulation-based inference (SBI) posterior of the simulator's parameters, and measure the sim-to-real gap. (Gap GM-G4, which is G-GS-6 in `00_landscape/generative_simulation.md`.)
*Clarification:* this is BayesSim-style posterior domain randomisation, as in robotics, applied to market simulators. The agents are execution, market-making or allocation agents trained in a calibrated agent-based model (ABM) or generator. The study compares three training settings:
- point-calibrated;
- posterior-randomised;
- adversarial or generator-ensemble.

All are evaluated on held-out real data, and simulator disagreement serves as a predictor of the sim-to-real gap.

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `("domain randomization" OR "domain randomisation" OR "sim-to-real" OR sim2real OR "reality gap") AND (trading OR "market making" OR execution OR portfolio OR financial)` | 400 | 0 finance (robotics dominates) |
| 2 | arXiv API (sort=submittedDate) | `"reinforcement learning" AND ("market simulator" OR "agent-based" OR "generative model" OR "synthetic data") AND (robust OR randomization OR ensemble) AND ("market making" OR execution OR trading)` | 52 | JaxMARL-HFT 2511.02136; Persona-trained MC 2606.29556. No posterior domain randomisation |
| 3 | OpenAlex (from 2023) | `domain randomization reinforcement learning trading market making simulator parameters robust transfer historical data` | 1860 | Elliptic-uncertainty robust RL for impact (NeurIPS 2025); JAX-LOB |
| 4 | OpenAlex (from 2025-06-01) | `sim-to-real gap trading agent market simulator calibrated posterior robust reinforcement learning` | 46 | Robust market making (MM) under regime switching 2609.11614 |
| 5 | WebSearch (general) | `"domain randomization" reinforcement learning market making OR execution OR trading agent-based simulator robust policy transfer real data arXiv` | 10 | **2510.22206** (ICAIF '25); a TU Delft MSc thesis on self-play plus domain randomisation for MM (thesis, not peer-reviewed); SAiFE-gym 2609.17788 |
| 6 | WebSearch (title lookup) | `"Right Place, Right Time" Market Simulation-based RL for Execution Optimisation` | 10 | 2510.22206 (calibrated Chiarella/ZI ABM + RL execution) |
| 7 | arXiv API (sort=submittedDate) | `("deep hedging" OR "reinforcement learning") AND ("model uncertainty" OR "parameter uncertainty" OR Bayesian OR "ensemble of generators" OR robust) AND (hedging OR "market making" OR execution) AND ("real data" OR historical OR "out-of-sample")` | 21 | **Robust deep hedging 2106.10024**, **adversarial deep hedging 2610.07162**, **distributional adversarial training 2508.14757** (NeurIPS 2025) |
| 8 | WebSearch-SSRN | `site:papers.ssrn.com robust deep hedging model uncertainty randomized parameters simulator real data out-of-sample` | 10 | 2106.10024, 2508.14757, 2504.16436 |
| 9 | arXiv API | `("likelihood-free" OR "simulation-based inference" OR "neural posterior" OR BayesSim) AND ("domain randomization" OR "sim-to-real")` | 4 | BayesSim 1906.01728, BayesSimIG 2107.04527 (robotics prior art for the method) |
| 10 | arXiv API (sort=submittedDate) | `("order book" OR "market simulator" OR "agent-based") AND "reinforcement learning" AND (posterior OR "parameter uncertainty" OR "calibration uncertainty") AND (execution OR "market making")` | 0 | 0 |

## Citation traversal
- **Right Place, Right Time 2510.22206** (closest market-simulation RL paper)
  - *Backward refs (20):* ABIDES, the "World Agent" LOB simulator (ICAIF 2022), Stillman et al.'s NPE calibration (ICAIF 2023), RL-in-ABM stylized facts (IJCNN 2024). These are the ingredients of the idea, but none randomises over a posterior.
  - *Forward cites (1):* an agentic-trading survey. Nothing closer.
  - *Full text:* the Chiarella parameters are point-calibrated by distance minimisation, with no posterior and no randomisation.
- **Can AI Make Money in Crypto? 2609.34510** (the sim-to-real gap evidence)
  - *Forward cites (1):* the same survey. Nothing closer.
- **Robust deep hedging 2106.10024 / adversarial deep hedging 2610.07162**
  - Both train under parameter uncertainty or a Wasserstein ambiguity set and evaluate on market data. In the hedging task this is the closest analogue of "randomise and evaluate on real data".

## Closest prior work
- [Right Place, Right Time: Market Simulation-based RL for Execution Optimisation](https://arxiv.org/abs/2510.22206) (ICAIF 2025; Olby, Bacalum, Baggott, Stillman)
  - *What it does:* RL execution agents trained in an ABM point-calibrated to historical LOB data.
  - *Difference:* there is no posterior randomisation, no comparison of randomisation schemes, and no measurement of the gap on held-out real data.
- [Robust deep hedging](https://arxiv.org/abs/2106.10024) (arXiv preprint, 2021; Lütkebohmert, Schmidt, Sester)
  - *What it does:* deep hedging under parameter uncertainty (Knightian uncertainty sets for affine models), evaluated on simulated and real data. It outperforms in volatile periods.
  - *Difference:* it uses an uncertainty *set* in a parametric model, not an SBI posterior over an ABM. The task is hedging, not microstructure.
- [Adversarial Training for Deep Hedging in Nonstationary Markets](https://arxiv.org/abs/2610.07162) (arXiv preprint, 2026; Schneider, Looser, Garin, Liu, Kuhn). See also [Distributional Adversarial Attacks and Training in Deep Hedging](https://arxiv.org/abs/2508.14757) (NeurIPS 2025).
  - *What they do:* Wasserstein- and optimal-transport-based adversarial training of hedgers, with market-data experiments.
  - *Difference:* the robustness is adversarial or ambiguity-set based, not posterior-randomised. Neither uses market simulators.
- [Deep Learning of Robust Market Making under Regime-Switching Order Flow](https://arxiv.org/abs/2609.11614) (arXiv preprint, 2026; Moret, Lillo)
  - *What it does:* a distributional deep Q-network (DQN) market maker trained under regime-switching flow in a zero-intelligence LOB.
  - *Difference:* robustness comes from the regime design; the simulator is not calibrated by SBI, and there is no real-data evaluation of the gap.
- [BayesSim: adaptive domain randomization via probabilistic inference for robotics simulators](https://arxiv.org/abs/1906.01728) (arXiv preprint, 2019; Ramos, Possas, Fox)
  - *What it does:* the method itself (posterior domain randomisation, posterior via likelihood-free inference).
  - *Difference:* it is robotics, so the finance version is a transfer of a known method.

## Delta statement
No paper trains *market-microstructure* agents (execution or market making) with randomisation over an *SBI posterior* of an ABM calibrated to real data. None compares this against point calibration and adversarial or ensemble training on held-out real data, and none uses posterior or simulator disagreement to predict the sim-to-real gap.

## Verdict: INCREMENTAL
- **Already done:** the method is established in robotics (BayesSim, 2019). Training under parameter uncertainty or adversarial ambiguity with real-data evaluation is already done for deep hedging (2106.10024, 2508.14757 at NeurIPS 2025, 2610.07162). Bayesian and resampled portfolio choice is a classic version of the same idea for allocation.
- **What is new** is only the combination "SBI-posterior × market ABM × microstructure agents × measured sim-to-real gap". That combination is unclaimed (query 10 returned 0), but its novelty is **medium-low**.
- **Hidden obstacle:** for execution or market-making agents, "real" evaluation requires replaying historical LOB data, and that ignores the agent's own impact. This is the same counterfactual problem that motivates simulators (and G-MS-4 off-policy evaluation). A reviewer will call this out.
- **Sharper version (could become NOVEL, best done as paper 2 after `sbi-misspecified-abm`):** *"Show that the misspecification diagnostics from robust SBI (posterior width, posterior-predictive-check failure rate) predict how much an execution agent's simulator-estimated cost underestimates its realised cost on held-out real fills. Compare point, posterior and robust-posterior randomisation, and evaluate with an impact-adjusted replay so the real-data test is credible."*
  - Queries 9–10 found no finance work linking SBI diagnostics to policy transfer.

## Feasibility
- **Data:**
  - LOB: free LOBSTER samples are too small, and full LOBSTER is paid (check NUS access). Crypto L2 comes from Tardis.dev (paid, with free monthly samples) or Binance public trade data (https://data.binance.vision). Links were not checked from this sandbox (proxy block).
  - Daily-frequency allocation agents avoid data problems, but they collapse into the well-trodden Bayesian or robust portfolio literature.
  - No WRDS needed.
- **Compute:** a JAX ABM plus PPO on one GPU is feasible at small scale.
- **Effort:** 6–8 person-months, and it needs the SBI pipeline from `sbi-misspecified-abm` first. Too much for a first solo paper on its own.
- **Skills gap:** high. It needs RL for execution, SBI, and an impact-aware evaluation design.
- **Feasibility score: 2.5/5** standalone, or **3.5/5** as a follow-on to `sbi-misspecified-abm`.

## Venue fit
- **ICAIF:** most realistic. It is where 2510.22206 and the ABM-RL line appear.
- **KDD Applied Data Science or ECML-PKDD:** if the gap-predictor result is strong and general.
- **NeurIPS/ICML:** unlikely unless the "diagnostic predicts the transfer gap" finding has theory, for example a bound in the style of the compatibility gap.
