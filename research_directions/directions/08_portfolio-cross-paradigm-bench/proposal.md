# Which Paradigm Wins Net of Costs, and Under Which Mandate? A Frozen-Protocol, Power-Planned Benchmark of Decision-Focused, End-to-End, Deep-RL and Classical Portfolios

**One-line pitch:** One frozen protocol puts optimization-layer DFL, direct end-to-end (E2E) policies, deep RL and strong classical rules on the same data, costs and mandates, with date-unit inference and an ex-ante power plan, to answer "does any learned family beat nonlinear-shrinkage GMV net of costs, and does it depend on the mandate?"

**Area(s):** Portfolio construction and decision-focused learning (DFL); statistics/methods (backtest inference)
**Contribution type:** (d) benchmark / resource + (f) evaluation / negative-result audit

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027 (primary).** 2027 TBA, expect ~early Aug 2027 (ICAIF 2026: 2 Aug, extended to 9 Aug). Its finance-literate reviewers value cost and mandate realism; a protocol-plus-package resource on existing public data fits ICAIF better than a D&B track.
- **NeurIPS 2027 Evaluations & Datasets:** 2027 TBA, expect ~early May 2027 (2026: 6 May). US-only, 2-mandate cut only.
- **KDD 2028 D&B cycle 1** (2028 TBA, expect ~late Jul 2027), after graduation, if a live leaderboard and datasheet are maintained. KDD 2027 D&B cycle 2 (paper 25 Jan 2027, verified 2026-12-12) is infeasible.

## Problem & motivation
**Finance.** Allocators choose between four families: (i) optimization-layer DFL, which trains a predictor *through* a mean-variance problem; (ii) direct E2E policies, which map features to weights under a utility loss; (iii) model-free deep RL; (iv) classical rules. Out of sample, 1/N is hard to beat ([DeMiguel, Garlappi & Uppal, RFS 2009](https://doi.org/10.1093/rfs/hhm075)). Recent evidence repeats this piecemeal:
- DRL does not beat 1/N ([Kruthof & Müller, FRL 2025](https://doi.org/10.1016/j.frl.2025.106866)), and seed variance swamps leaderboard gaps ([Grądzki, JFDS 2026](https://doi.org/10.1016/j.jfds.2026.100205)).
- E2E policies beat simple rules only unevenly, and their ranking flips net of costs ([Pollok & Robik, 2607.00475](https://arxiv.org/abs/2607.00475)).
- Forecasters behind a constrained QP lose money at 20 bps ([2606.09420](https://arxiv.org/abs/2606.09420)); calibrated MVO edges DL hybrids on Sharpe (1.09 vs ≤ 1.07, untested; [2604.24486](https://arxiv.org/abs/2604.24486)).

So "classical wins" is not new. Unknown: whether *DFL layers* change it, and whether family rankings depend on the mandate.

**ML.** DFL portfolio papers compare mainly against predict-then-optimize (PtO) and max-Sharpe MVO ([2601.04062](https://arxiv.org/abs/2601.04062)); DRL papers against other RL agents ([TradeMaster, NeurIPS 2023 D&B](https://proceedings.neurips.cc/paper_files/paper/2023/hash/b8f6f7f2ba4137124ac976286eacb611-Abstract-Datasets_and_Benchmarks.html)). The ML question: where should structure be injected (loss, layer or reward) when the objective is known exactly?

## Gap in the literature
- **DFL benchmarks use stylised portfolios.** [Geng et al. (2311.07633, NeurIPS 2024 D&B)](https://arxiv.org/abs/2311.07633) benchmark 11 PtO/PnO methods on 8 problems, one of them a Markowitz QP on 50 Quandl stocks scored by regret. It finds PnO beats PtO on 7 of 8. It has no costs, mandates, RL/E2E/classical arms, or Sharpe/utility inference. [Mandi et al. (JAIR 2024)](https://doi.org/10.1613/jair.1.15320) is similar.
- **Finance benchmarks are single-paradigm.** TradeMaster and FinWorld ([2508.02292](https://arxiv.org/abs/2508.02292)) are RL-centred. QuantBench ([2504.18600](https://arxiv.org/abs/2504.18600)) has E2E allocation and MVO but no differentiable-layer DFL. 2606.09420 is the most rigorous: CRSP, a constrained QP with turnover/beta/industry controls, cost sweeps, SMAA and MCS among its forecasters. It is still PtO-only, with no DFL, E2E or RL arm.
- **Cross-family comparisons lack inference and fairness.** 2604.24486 compares DL/DRL families to EW, 60/40 and MVO, but has no costs in training, no significance tests and one mandate. Other studies are two-paradigm (DRL vs MVO, [2602.17098](https://arxiv.org/abs/2602.17098); SPO vs PtO, 2601.04062).
- **DFL arms are rarely tuned for turnover.** [Wang & Hasuike (2605.01176)](https://arxiv.org/abs/2605.01176) show that SPO-trained portfolios inflate predictions and over-trade unless clipped or partially adjusted. A benchmark that omits this builds a straw-man DFL arm.
- **Mandates are ignored.** [Abou Hamad et al. (2612.02021)](https://arxiv.org/abs/2612.02021) show long-only training starves covariance gradients and mandate mismatch raises realised variance by ~30%. Every benchmark uses one mandate.

Missing: DFL, E2E, DRL and classical arms under one cost model and tuning budget, across mandates, with inference whose unit is time.

## Proposed approach
**Markets (core = 2 independent markets).**
- **US equity:** Ken French 49 industries. The 100 size×BM set is a robustness check from the same CRSP stocks, not a second market.
- **Multi-asset ETFs:** 12 asset-class slots, each filled by the earliest-launched ETF with inception ≤ 2006-12-31. The rule is fixed now, which stops us picking today's survivors (residual bias: ETFs closed before 2026).
- **Secondary:** CSI300 stocks (Qlib), M1/M4.

**Arms (12).**
1. *Classical (8):* 1/N; buy-and-hold (no-trade); inverse-volatility ([Kirby & Ostdiek, JFQA 2012](https://doi.org/10.1017/S0022109012000117)); GMV with linear ([Ledoit–Wolf 2004](https://doi.org/10.1016/S0047-259X(03)00096-4)) and nonlinear shrinkage ([Ledoit–Wolf, AoS 2020](https://doi.org/10.1214/19-AOS1921)); norm-constrained MVO ([DeMiguel et al., MS 2009](https://doi.org/10.1287/mnsc.1080.0986)); PtO-MVO (MSE predictor → MVO); OLMAR online selection ([Li & Hoi, ICML 2012](https://arxiv.org/abs/1206.4626)), long-only mandates only.
2. *DFL (2):*
   - An MVO layer (cvxpylayers, [Agrawal et al. 2019](https://arxiv.org/abs/1910.12430)) trained on realised net-of-cost CRRA utility, with 2605.01176's clipping and partial adjustment as tuned options.
   - An E2E-GMV layer that learns the covariance.
   - PyEPO's SPO+ is **dropped as an arm**: its guarantees target linear objectives. The 2601.04062 SPO setup is kept only as a reproduction check.
3. *Direct E2E policy (1):* MLP → mandate projection, trained on net CRRA utility.
4. *DRL (1):* PPO with an EIIE-style policy ([Jiang et al. 2017](https://arxiv.org/abs/1706.10059)), reward = log net wealth. It runs on M1 and M4 only: EIIE is long-only by design, so an M2 variant would be a new method.

**Excluded:** LLM-agent and time-series foundation-model arms. They change the information set, their pretraining overlaps the test period (look-ahead), and 2606.09420 already covers forecasters behind a QP; one can later fill the PtO-MVO slot.

**Mandates.**
- *Core:* M1 long-only; M2 dollar-neutral with gross ≤ 2 and a 25 bps/yr borrow fee on short notional; M4 long-only with an L1 turnover cap τ per rebalance.
- *Secondary, US only:* M3 cardinality ≤ 10. Because M3 is non-convex, each family needs its own stated relaxation:
  - DFL/classical: convex solve → keep the top-10 weights → re-solve on that support (gradient through the second solve only), or the smooth top-k DFL layer of [Jeon et al. (ICML 2026)](https://arxiv.org/abs/2607.00581).
  - E2E: sparsemax-then-top-k with a straight-through gradient.
  - DRL: action masking.
- M3 is never in the primary test.

**Costs (same in training and evaluation).** $c_t=\sum_i\kappa_i|w_{i,t}-w^-_{i,t}|$, rebalanced weekly.
- US industries/ETFs: κ = 5 bps. For the 100 size×BM robustness set, κ rises from 5 to 30 bps across size quintiles. Ken French portfolios are not tradable instruments, and we state this as a limitation.
- CSI300: 10 bps commission plus sell-side stamp duty on its historical schedule (currently 0.05%). Stocks at a ±10% limit or suspended cannot trade; there is no M2.
- No impact term (stated). A cost sweep {0, 5, 10, 25, 50 bps} gives rank-flip curves.

**Splits and refits.** Expanding window, **refit every 5 years**, tuning once per decade (B = 20 random draws on a 1-year validation block), and S = 5 seeds for the selected config. Evaluation spans: US 1990–2026, ETFs 2012–2026, CSI300 2015–2026.

**Inference (unit = date).**
- *Seeds:* the deployed series for each arm is the **seed-ensemble** (mean weights over S seeds). Seed dispersion is a nuisance effect nested in the arm. It is reported separately and carried into secondary tests by a two-level bootstrap (date blocks, then seeds).
- *Primary test (one per core mandate, pre-specified):* Hansen SPA ([2005](https://doi.org/10.1198/073500105000000063)) on the US market. The loss is per-date negative net CRRA (γ = 5) utility, the benchmark is NL-shrinkage GMV, and the alternatives are the learned arms (4 under M1/M4, 3 under M2). It uses a stationary block bootstrap over dates, with Holm correction over the 3 mandates. The ETF market repeats the same test as a pre-specified replication.
- *Secondary (descriptive or exploratory, labelled as such):*
  - The MCS ([Hansen, Lunde & Nason 2011](https://doi.org/10.3982/ECTA5771)).
  - Ledoit–Wolf Sharpe-difference tests ([2008](https://doi.org/10.1016/j.jempfin.2008.03.002)).
  - The family × mandate interaction: OLS on per-date utility differentials vs NL-GMV, with errors from a block bootstrap that resamples dates jointly across arms and mandates.
  - Deflated Sharpe ([Bailey & López de Prado 2014](https://doi.org/10.3905/jpm.2014.40.5.094)), using the **effective** number of trials (clusters of logged trial return series at ρ > 0.9), not configs × seeds.

**Ex-ante power analysis (Month 1, classical arms only).** For two strategies with return correlation ρ, SE(ΔSR_ann) ≈ √(2(1−ρ)/T_years). At ρ = 0.9 this gives an MDE (α = 5%, power 80%) of ≈ 0.21 over the 37-year US span, ≈ 0.32 over 15 years of ETFs, and ≈ 0.63 over a 4-year window. We estimate ρ and higher moments from classical arms on pre-1990 data and run a simulation-based MDE. Design rule: a market/mandate is tested confirmatorily only if its MDE ≤ 0.3. At ρ = 0.9 the ETF replication would fail this rule and would be reported as descriptive. The rule and its outcome are frozen in the release tag before any learned arm is trained.

**Frozen protocol, not "sealed hold-out".** All 1990–2026 data have been seen. We freeze arms, grids, the primary test and data vintages in a tagged release. We pin Ken French and Qlib vintages by download date and SHA-256, and ship download scripts rather than data, because of redistribution limits. A **genuine forward window** (paper-traded weekly from the April 2027 tag to end-July, ~3 months; extended in the camera-ready) is a descriptive drift check with no power.

**Deliverable:** `pf-bench` (loaders, differentiable and gym envs, mandate projections, arms, stats suite), per-date returns of every run, a datasheet.

## Why this should work
- The objective is known exactly and all arms have open code (cvxpylayers, SB3, `arch`).
- DFL beats PtO in stylised settings (2311.07633) but is untested against NL-GMV net of costs; mandates change what DFL learns (2612.02021). A null with known power is publishable at ICAIF; a mandate-dependent win anywhere.

## Novelty delta
| Work | Paradigms | Strong classical | Mandates | Costs in training | Inference unit / multiplicity | Real market data |
|---|---|---|---|---|---|---|
| Geng et al. 2311.07633 (NeurIPS'24 D&B) | 11 PtO/PnO (DFL) | none | 1 (budget) | no | regret only | 50 Quandl stocks, stylised |
| Zhang et al. 2606.09420 | 15 forecasters → QP (PtO) | decile/QP | constraints, 1 mandate | QP penalty | SMAA; MCS among forecasters only | CRSP 2018–24 |
| Ozechi et al. 2604.24486 | GNN, DRL, Transformer, AE | EW, 60/40, MVO | 1 | no | none | equities/ETFs/bonds |
| QuantBench 2504.18600 | pipeline, E2E, MVO; no DFL | some | 1 | no | none | CN/US stocks |
| Unstable Gains (JFDS 2026) | DRL only | unclear (abstract) | 1 | reward | seeds; perm., FWER, DSR | equities, crypto |
| **This work** | **DFL + E2E + DRL + classical** | **8 incl. NL-GMV, OLMAR** | **3 core + 1** | **all arms, same model** | **dates; 1 primary SPA/mandate; power-planned** | **US + ETFs (+CSI300)** |

## Data
| Dataset | Use | Access / licence | Link check |
|---|---|---|---|
| [Ken French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html): 49 industries daily, 100 size×BM daily, FF factors | US market (+ robustness set) | Free; vintage pinned by hash; script, no redistribution | checked 2026-12-13: zips HTTP 200 (4.18 / 15.8 MB) |
| 12 rule-selected ETFs via Yahoo chart API (`yfinance`) | ETF market, 2007–2026 | Free; unofficial API; Yahoo ToS bars redistribution | checked 2026-12-13: HTTP 200 |
| CSI300 bars + membership, Qlib format, [chenditc/investment_data](https://github.com/chenditc/investment_data/releases) | secondary market | Free; [Qlib](https://github.com/microsoft/qlib) code MIT; data-repo licence to confirm in M1 | release tag 2026-12-12 (575 MB). **Dated membership in `instruments/csi300.txt` not yet verified**; if absent, CSI300 is dropped |
| [FRED](https://fred.stlouisfed.org/) DTB3, VIXCLS, USREC | risk-free; regime labels (reporting only) | Free; FRED terms (VIXCLS is Cboe data); scripts, no redistribution | checked 2026-12-12: OK |
| Code: [cvxpylayers](https://github.com/cvxgrp/cvxpylayers), [PyEPO](https://github.com/khalil-research/PyEPO) (reproduction only), SB3 | arms | open source | checked 2026-12-12: OK |

**[WRDS]:** not needed.

## Experiments & evaluation
- **Core grid:** 12 arms × 2 markets × 3 mandates (OLMAR, PPO: M1/M4 only). Secondary: CSI300 (M1/M4; classical, DFL-MVO, E2E policy); M3 on US.
- **Metrics (net; gross also, for rank flips):** CRRA CE (γ = 1, 5), Sharpe, max drawdown, CVaR 5%, turnover, effective N, mandate violations (must be 0), GPU-hours.
- **Tests:** as above. One primary SPA per core mandate (Holm over 3); all else secondary.
- **Leakage safeguards:**
  - Features use data ≤ t−1 close; trades at t close (t+1 open as a robustness check); covariance windows are backward-looking.
  - CSI300 uses point-in-time membership; regime labels are never inputs; tuning on validation only; shift-by-one loader tests.
  - **Ablations (secondary):** costs in loss vs evaluation only; train M1/deploy M2; B ∈ {5, 20} vs effective-trial DSR.

## Expected results & what would count as failure
**Expected:**
- On the US market, the SPA does not reject NL-GMV under M1.
- The DFL layer beats PtO-MVO but not NL-GMV.
- The E2E policy with costs in the loss is the strongest learned arm under M4.
- DRL has the widest seed spread.
- The family ranking differs between M1 and M2 (an exploratory interaction).

**Failure:**
- (i) The Month-1 power analysis shows MDE > 0.3 everywhere. The paper then becomes a power/negative note: "these benchmarks cannot rank families" (ICAIF).
- (ii) Our DFL/DRL arms miss published reproduction numbers by a wide margin. The leaderboard is then not credible, and we report only the reproduction gap.
- (iii) No point-in-time CSI300 membership: 2 markets only.

## Risks & mitigations
| Risk | Mitigation |
|---|---|
| Straw-man DFL/DRL | Reproduce 2601.04062 and EIIE; 2605.01176 turnover fixes in DFL tuning; publish configs |
| Scoop (QuantBench/FinWorld add DFL; 2606.09420 adds arms) | Mandate axis + date-unit inference + power plan are the delta; preprint the protocol early |
| Compute overrun | 5-year refits, decade tuning; B may drop to 10 after M2 timing (stated) |
| Unrealistic frictions | Stated limitations: no impact term, non-tradable KF portfolios; borrow fee on M2; China frictions modelled |

## Compute & timeline
**Count (trainings).** Per (learned arm, mandate): US = 4 tuning rounds × 20 + 8 refits × 5 seeds = 120; ETF = 2 × 20 + 3 × 5 = 55.
- Core: 3 non-RL learned arms × 3 mandates × 175 = 1,575, plus PPO 2 × 175 = 350.
- Secondary: CSI300 220; M3 360.
- Total ≈ 2,500 trainings, versus ~140k for the original yearly-refit design.

At ~5–10 min per DFL/E2E training (49 assets, weekly data; CPU-parallel) and ~45 min per PPO run, the total is ≈ 3–4 GPU-weeks on one consumer GPU plus CPU, before reproduction runs.
- **M1 (Jan 2027):** loaders with pinned hashes, ETF rule, CSI300 membership check, cost model, mandate projections, classical arms; **power analysis → freeze the design**.
- **M2 (Feb):** DFL arms; reproduce 2601.04062; per-run timing.
- **M3 (Mar):** E2E policy and PPO-EIIE; EIIE reproduction; stats suite unit-tested on synthetic returns.
- **M4 (Apr):** tag the frozen release; US core grid → first result. **NeurIPS E&D (~May)** only as a US-only, M1/M4 version.
- **M5 (May):** ETF core grid; forward paper-trade running since the tag.
- **M6 (Jun):** secondary (CSI300, M3), ablations.
- **M7 (Jul):** forward window closes; write → **ICAIF 2027 (~Aug)**.
- **M8–9:** leaderboard, datasheet; KDD 2028 D&B.

## Skills to learn + reading list
Skills: cvxpylayers; SB3; block bootstrap, SPA/MCS (`arch`); Sharpe-difference power analysis.
1. DeMiguel, Garlappi & Uppal (RFS 2009).
2. Ledoit & Wolf, nonlinear shrinkage (AoS 2020) and Sharpe test (JEF 2008).
3. Mandi et al., DFL survey (JAIR 2024) §§2–4; Geng et al., PtO/PnO benchmark (2311.07633).
4. Agrawal et al., cvxpylayers (NeurIPS 2019).
5. Wang & Hasuike, 2601.04062 and 2605.01176; Abou Hamad et al. (2612.02021).
6. Zhang, Cheng & Leung (2606.09420), for constrained-QP benchmarking.
7. Jiang et al., EIIE (1706.10059); Grądzki, *Unstable Gains* (JFDS 2026).
8. Hansen, SPA (JBES 2005); Hansen, Lunde & Nason, MCS (Econometrica 2011); Bailey & López de Prado, DSR (JPM 2014).

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 2.5 | No cross-paradigm DFL+E2E+DRL+classical benchmark, but 2311.07633, 2606.09420 and 2604.24486 narrow the delta to DFL-on-the-leaderboard, the mandate axis and power-planned cross-family inference |
| Significance | 3 | The "classical wins" headline is already established; the value is the DFL comparison, the mandate dependence and a reusable, power-planned protocol |
| Feasibility (×1.5) | 3.5 | Data free and checked; ~2,500 trainings ≈ 3–4 GPU-weeks after the cut; heavy solo engineering (differentiable env, M3 relaxations, two reproductions) |
| Venue fit | 4 | ICAIF 2027 fits a finance-realistic benchmark; KDD D&B is weaker (no new data) |
| Risk (higher = lower) | 3 | Possible null (made informative by the power plan); straw-man and scoop risk remain |
| Time to first result | 3 | Power analysis and reproductions come first; first US result ~Month 4 |
| **Weighted total** | **2.5×2 + 3 + 3.5×1.5 + 4 + 3 + 3 = 23.25 / 37.5** | |

Pre-review score: 27.0 → post-review: 23.25. Novelty 3→2.5: four uncited neighbours (2311.07633, 2606.09420, 2604.24486, 2605.01176). Significance 4→3: the classical-wins headline is already published. Feasibility 4→3.5: the original 1,900-run count omitted tuning × refits (~140k); even the cut design needs 3–4 GPU-weeks. Time 4→3: the power analysis and reproductions now gate the first result.
