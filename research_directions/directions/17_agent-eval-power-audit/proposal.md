# How Many Trading Days Does It Take to Rank an LLM Agent? A Variance-Component Power Audit of LLM Trading Benchmarks

**One-line pitch:** Fit a crossed random-effects model with a common-day market shock to the released per-run logs of public LLM-trading benchmarks. Use it to give every benchmark a minimum detectable Sharpe/alpha gap and to count how many published "agent A beats agent B" claims survive. Release a paired, factor-adjusted e-process (anytime-valid test) and a power calculator so live arenas know when they can stop.

**Area(s):** Statistics/methods (inference, sequential testing, evaluation) + LLM agents (trading benchmarks). `[LLM-agent]`, but the contribution is statistical.
**Contribution type:** (e) statistical methodology + (f) evaluation / negative-result audit + (d) a reusable artifact (power calculator and harmonised per-run log set).

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027** (main track): 2027 TBA, expect ~early August 2027 (the ICAIF 2026 deadline was 2 Aug, extended to 9 Aug 2026). Primary target (PROMOTE and The Grid Is the Alpha are ICAIF 2026).
- **KDD 2027** research track, cycle 2: abstract 18 Jan 2027, paper 25 Jan 2027 (verified on kdd2027.kdd.org by the sibling deep dive 01 on 2026-12-12). Too early. KDD 2028 cycle 1 (expect ~late July 2027) Datasets & Benchmarks or ADS is realistic.
- **NeurIPS 2027 D&B:** 2027 TBA, expect ~May 2027 (stretch).
- Fallback: **CIKM 2027** applied track: 2027 TBA, expect ~late May 2027.

## Problem & motivation
**Finance.** Between 2025 and 2026, at least six public benchmarks have ranked LLM trading agents: StockBench, LiveTradeBench, DeepFund, Agent Market Arena (AMA), AI-Trader and rta-bench-1. Their headline claims rest on short windows. StockBench uses about four months and LiveTradeBench 50 days. The 91-paper evidence audit (2611.18934) finds a median test window of 12 months. Most benchmarks run one seed per model. Lo (2002) already implies that a Sharpe ratio measured over 50 days has a standard error of about 2.2 in annualised units. rta-bench-1 (2611.19530) is the only benchmark with repeated seeds, and there two seeds of the same model end 5.2 points apart. The Alpha Illusion (2605.16895) argues in qualitative terms that reported alpha is not deployment evidence. Nobody has *measured* how big a gap each benchmark can detect, or how many of the published orderings are real. If leaderboards rank noise, backbone choices made from them are wrong.

**ML.** Agent evaluation increasingly runs as a *live arena*: each day is seen once, and new agents arrive over time. The generic LLM-evaluation statistics do not fit this setting. Noise decomposition (2512.21326), error bars (2411.00640) and anytime-valid leaderboards (2609.32248, 2609.32211) all assume bounded, roughly i.i.d. task scores. Trading returns are heavy-tailed and autocorrelated. Every agent is also hit by the same market shock each day. That shock is a nuisance, but it is also an opportunity: pairing agents on the same day and adjusting for factors cancels most of the variance. The same structure appears in forecasting tournaments and other live arenas.

## Gap in the literature
- **rta-bench-1 / "Earn Beta, Not Alpha"** (2611.19530): 67 public entries, seed noise and factor/alpha splits, all on one benchmark. It has no variance-component model, no minimum detectable effect (MDE), no paired sequential test and no re-test of other leaderboards.
- **The Alpha Illusion** (2605.16895): a position paper with protocols P1–P6. It argues from the Sharpe standard error but measures nothing across benchmarks.
- **Evidence audit of 91 papers** (2611.18934): codes reporting practices such as window length and costs. It does not re-test any reported gap.
- **PROMOTE** (2611.03384, ICAIF 2026): a cost-aware e-process that tests a single strategy against a null of non-positive mean. It does not pair agents against each other, does not use a common shock, and does not calibrate power to variance components. **Propose, Don't Judge** (2609.27051) applies the same idea to factor-mining agents.
- **Generic anytime-valid leaderboards / noise decomposition** (2609.32248; 2609.32211; 2512.21326): bounded, roughly i.i.d. scores with no factor structure.
- **Style Is Not Selection Skill** (NeurIPS 2026 EconML workshop) reports "no detectable selection at the available power" for 8 systems but runs no formal power analysis. **Ranking Inside the Noise Band on Finance-ML Leaderboards** (SSRN 7729500, 2026) matches on title only; its abstract could not be retrieved (SSRN returned 403), so it is a **possible threat** that must be read before any submission.

**Missing:** (i) one variance-component model for LLM-agent returns (backbone × scaffold × seed × window, plus a common-day shock); (ii) per-benchmark MDE and required-days tables; (iii) a count of how many published pairwise claims survive; (iv) a paired, factor-adjusted e-process whose expected stopping time follows from (i).

## Proposed approach
**Data model.** Let r_{a,s,w,t} be the daily excess return of agent a (backbone b(a), scaffold c(a)) under seed or run s in window/market w on day t. Write

  r_{a,s,w,t} = β_aᵀ f_{w,t} + μ + α_b + γ_c + (αγ)_{bc} + δ_{a,w} + η_{a,s,w} + u_{w,t} + ε_{a,s,w,t}

- f: factor returns (market, size, momentum, sector ETFs; the factor set rta-bench-1 uses, or Ken French factors).
- α, γ, (αγ): backbone, scaffold and interaction effects. These are the "skill" components.
- δ: agent × window interaction (regime dependence).
- η: seed effect (run-level persistence: one seed's portfolio drifts away from another's).
- u_{w,t}: common-day shock shared by every agent. Most of it is absorbed by f; the residual is idiosyncratic to the universe.
- ε: AR(1)/GARCH-type residual noise.

The variance components (σ²_α, σ²_γ, σ²_δ, σ²_η, σ²_u, σ²_ε) and ρ, the cross-agent correlation of residuals on the same day, are estimated by REML on log-level data, or by method of moments with HAC/block-bootstrap uncertainty (`statsmodels` MixedLM or `lme4` via rpy2). In generalizability-theory terms, the D-study asks how many days, seeds and windows a benchmark needs.

**MDE and required sample size.** For a paired comparison of agents A and B on the same T days, S seeds and W windows, the estimator Δ̂ = mean of (r_A − r_B) has variance

  Var(Δ̂) ≈ 2[σ²_δ/W + σ²_η/(SW) + σ²_ε(1−ρ)·κ/(SWT)]

where κ is a long-run-variance inflation factor (HAC) and the common shock u cancels. The MDE at size α and power 1−β is (z_{1−α/2}+z_{1−β})·√Var(Δ̂). Converted to annualised Sharpe and alpha units, this gives one table per benchmark: "the smallest gap this design can detect", "days needed to detect a 0.5 Sharpe gap", and "how much seeds vs days vs windows buy". The key point is that the δ and η terms do *not* shrink with T. More days in one window cannot overcome regime and seed variance; only more windows and seeds can.

**Claim-survival audit.**
- *Layer 1 (log level):* re-test every pairwise ordering the benchmark itself reports, using paired HAC t-tests, Ledoit–Wolf Sharpe-difference tests and a stationary block bootstrap. Within each benchmark, control the family-wise error with Romano–Wolf / Hansen SPA, and report the false discovery rate with Benjamini–Yekutieli.
- *Layer 2 (summary level, for papers without logs):* each paper reports a Sharpe, a window length T and the number of runs. Combine these with the estimated variance components and ρ, transported from the Layer-1 benchmarks with a sensitivity band over ρ ∈ [0.3, 0.9], to compute a *bounded* p-value for each reported "A beats B". Apply this across the evidence-audit population (2611.18934, whose `codes.jsonl` already records window lengths) and report the share of claims that survive under optimistic and pessimistic ρ.

**Paired factor-adjusted e-process (live arenas).** Let d_t = (r_{A,t} − r_{B,t}) − (β̂_A − β̂_B)ᵀ f_t, the paired difference with a factor control variate, where β̂ is estimated predictably (online, from data before t). We test H0: E[d_t | F_{t−1}] ≤ 0 by betting: K_t = ∏_{i≤t}(1 + λ_i d_i / c_i). Here λ_i is chosen predictably (aGRAPA/ONS, as in Waudby-Smith & Ramdas), and c_i is a predictable scale bound, a running robust volatility estimate with clipping, which handles heavy tails. Ville's inequality gives P(sup_t K_t ≥ 1/α) ≤ α under H0. All pairs are combined through e-value multiple testing (e-BH) to control FDR across the leaderboard. A two-sided version gives a confidence sequence for the Sharpe gap. The variance components then give the **expected stopping time**: approximately E[τ] ≈ 2 log(1/α)·Var(d)/Δ², using Var(d) from the fitted model. Arena designers can read off "expected days to separate two agents whose true gap is Δ".

**Artifact.** `agentpower`: a Python package containing harmonised per-run logs, estimated components per benchmark, an MDE / required-days calculator and the e-process.

## Why this should work
- **The variance is visibly large.** In the one public multi-seed benchmark, seed noise (5.2 pts) is more than half the best–worst model gap. The rta-bench-1 entry inspected for this deep dive (Gemini 3.5 Flash, 2022 blind, seed 1) reports a Sharpe 95% interval of [−2.65, 0.84] over 250 days. The interval is about 3.5 Sharpe units wide, so ordinary leaderboard gaps cannot be resolved.
- **Pairing removes the largest term.** The market factor's R² for a long-only agent is ≥0.5 (0.55 in that entry, CAPM β-t ≈ 9.8). Differencing agents on the same day and adjusting for factors cancels the common shock. This is the classic paired/control-variate gain, and it should cut required days by a factor of 1/(1−ρ).
- **The theory is off-the-shelf** (testing by betting, REML); the contribution is the assembly for this dependence structure and the measurement.

## Novelty delta
| Paper | Multi-benchmark | Variance components (seed/window/backbone) | MDE / required days | Re-tests published claims | Paired factor-adjusted sequential test | Trading returns (heavy-tailed, common shock) |
|---|---|---|---|---|---|---|
| Beta, Not Alpha (2611.19530) | ✗ (one) | partial (seed spread) | ✗ | ✗ | ✗ | ✓ |
| Alpha Illusion (2605.16895) | argued | ✗ | qualitative | ✗ | ✗ | ✓ |
| 91-paper audit (2611.18934) | ✓ (codes) | ✗ | ✗ | ✗ | ✗ | – |
| PROMOTE (2611.03384) | ✗ | ✗ | simple | ✗ | single-strategy e-process | ✓ |
| Anytime-valid leaderboards (2609.32248) | ✗ | ✗ | ✗ | ✗ | pairwise, bounded i.i.d. | ✗ |
| **This work** | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

## Data
**Go/no-go result (checked 2026-12-12/13): GO, at reduced breadth.** Two benchmarks publish usable per-run logs. Two more expose partial or live-only data, and two publish none.

| Source | What is public | Usable for | Link (checked 2026-12-12) |
|---|---|---|---|
| **rta-bench-1** (2611.19530) | 67 leaderboard entries (`leaderboard/entries/*.json`). Each holds every model reply (orders per decision), seed (0–2 for several models), settings, data hashes and metrics. Replies plus frozen prices replay deterministically to daily equity. Code MIT; prices on HF ("research and education" terms, Yahoo-derived) | **Full Layer 1**: seeds × 3 windows × blind/named × ~6 models | https://github.com/jackson-cmd/risk-aware-trading-agents — OK; https://huggingface.co/datasets/jacksonwangpro1/rta-bench-llm-trading-benchmark — OK |
| **AI-Trader** (2512.10971), branch `Official-AITrader-v1` | `data/agent_data/<model>/position/position.jsonl` per model (6 models, NASDAQ-100, from 2025-10-01; plus A-share with 7 models and crypto with 6) and per-symbol price JSON. One run per model, no seeds | Layer 1 (no seed component); three markets give the window component | https://github.com/HKUDS/AI-Trader/tree/Official-AITrader-v1/data/agent_data — OK (gpt-5 position.jsonl: 192 records) |
| **DeepFund** (2505.11065) | Code; one sample SQLite file `src/example/deepfund.db` (0.8 MB, contents unchecked); the live leaderboard deepfund.paradoox.ai did not respond | Partial; ask the authors for a dump | https://github.com/HKUSTDial/DeepFund — OK; leaderboard — **FAIL** |
| **Agent Market Arena** (2510.11695) | Daily decisions shown in an HF Space backed by a Supabase `trading_decisions` table; no file release | Partial (request from authors; no scraping) | https://huggingface.co/spaces/TheFinAI/Agent-Market-Arena — OK |
| **StockBench** (2510.02209) | Inputs only (prices, news, financials cache); no run logs or reports committed | Re-run, not re-analyse | https://github.com/ChenYXxxx/stockbench — OK |
| **LiveTradeBench** (2511.03628) | Code; logs live in backend JSON that is not committed; trade-bench.live unreachable today (Wayback snapshot from Apr 2026) | Layer 2 only | https://github.com/ulab-uiuc/live-trade-bench — OK; trade-bench.live — **FAIL** |
| 91-paper evidence audit (2611.18934) | `codes.jsonl` with window length, costs and quotes per paper | Layer 2 sampling frame | https://github.com/henryzhangpku/llm-trading-evidence-audit — OK |
| Ken French factors | Daily factors | Factor control variates | https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html — OK |

Own runs: rta-bench-1 with 2–3 local 7–8B models × 5–10 seeds (free; API models cost ~$1–15 per seed). **[WRDS]: not needed.**

**Can the audit be done from reported numbers alone?** Partly. Layer 2 gives *bounded* survival rates from (Sharpe, T, #runs) if ρ and the seed/window components are borrowed from Layer 1. Without logs the components would be assumptions and the paper a sensitivity analysis; the rta-bench-1 and AI-Trader logs make it a measurement.

## Experiments & evaluation
1. **Simulation (size/power):** synthetic agents with known components, heavy tails (t₄), GARCH and a common factor. Check the e-process's type-I error under H0 (sup-t), its power and stopping time against the predicted E[τ], and compare with fixed-T HAC tests, a naive i.i.d. test and the 2609.32248 bounded-score e-process applied to clipped returns.
2. **Variance decomposition** on rta-bench-1 (+ own seeds) and AI-Trader: report the share of variance from backbone, scaffold, seed, window and day, with bootstrap CIs.
3. **MDE tables** per benchmark design (StockBench's 4 months, LiveTradeBench's 50 days, AMA, DeepFund, AI-Trader, rta-bench-1), using its T, S and W.
4. **Claim survival:** Layer 1 on logged benchmarks (paired tests with Romano–Wolf/SPA); Layer 2 across coded papers. Headline: "x% of published pairwise orderings survive at 5% FWER".
5. **Retrospective arena replay:** run the e-process on AI-Trader's live period. When would each pair have been certified? How many never are?
6. **Robustness:** gross vs net of costs (rta "realistic" costs vs zero); blind vs named (memorisation inflates the backbone component); clean vs may-remember windows (use rta `after_cutoff` scores to avoid look-ahead).

Leakage safeguards: β̂ and scale bounds are predictable (estimated only on past data); no hyperparameter of the test is tuned on the audited claims; the analysis plan is pre-registered on OSF before Layer 2 coding.

## Expected results & what would count as failure
- *Expected:* seed and window components ≥ backbone component. MDEs of about 1–2 annual Sharpe units for 50-day to 4-month single-seed designs. Fewer than a third of published pairwise orderings survive. Pairing plus factor adjustment cuts required days by 2–5×.
- *Failure:* (a) backbone differences dominate and most claims survive (publishable, lower impact). (b) The e-process's empirical size is above α under realistic heavy tails/autocorrelation, so clipping must be fixed. (c) Too few logs: only rta-bench-1 is usable, which turns the paper into a single-benchmark study (weak).

## Risks & mitigations
- **Scoop** (fast-moving area; SSRN 7729500 is unread; rta-bench-1's author publishes quickly). *Mitigation:* read SSRN 7729500 in week 1 via a browser or an author request. Post a short arXiv note with the variance decomposition by ~Mar 2027.
- **"Known statistics applied to a new domain."** *Mitigation:* lead with the measurement (MDE tables, survival share) and the common-shock e-process with a stopping-time calibration; make the artifact generic.
- **Log heterogeneity** (hourly vs weekly decisions; differing universes). *Mitigation:* harmonise to daily mark-to-market excess returns; benchmark is a random effect.
- **Licensing:** release derived returns only, never Yahoo-derived prices.
- **Data access** (AMA/DeepFund): request from authors; not on the critical path.

## Compute & timeline
CPU for nearly everything; one consumer GPU for 7–8B seed runs (~20–50 GPU-hours).
- **M1 (Jan 2027):** read SSRN 7729500; replay rta-bench-1 entries to daily returns; parse AI-Trader positions; Lo/Ledoit–Wolf baselines.
- **M2:** mixed model + G-study on both; first variance-share figure (first result).
- **M3:** own seed runs with local models; MDE calculator; simulation study of size/power.
- **M4:** e-process + stopping-time calibration; arena replay.
- **M5:** Layer-2 coding from the 91-paper audit population; claim-survival tables; pre-register first.
- **M6:** package release; arXiv preprint.
- **M7–8 (Jul–Aug 2027):** write and submit to ICAIF 2027; KDD 2028 D&B as the follow-on.

## Skills to learn + reading list
Skills: linear mixed models/REML, generalizability theory, HAC and block bootstrap, testing by betting/e-values, multiple testing.
1. Lo, *The Statistics of Sharpe Ratios* (FAJ 2002).
2. Ledoit & Wolf, *Robust performance hypothesis testing with the Sharpe ratio* (JEF 2008).
3. Bouthillier et al., *Accounting for Variance in ML Benchmarks* (arXiv 2103.03098).
4. Wang, *Measuring all the noises of LLM Evals* (arXiv 2512.21326).
5. Ramdas, Grünwald, Vovk & Shafer, *Game-theoretic statistics and SAVI* (arXiv 2210.01948).
6. Waudby-Smith & Ramdas, *Estimating means of bounded random variables by betting* (arXiv 2010.09686).
7. Benhamou et al., *PROMOTE* (arXiv 2611.03384).
8. Wang, *Earn Beta, Not Alpha* (arXiv 2611.19530), and the rta `docs/leaderboard.md`.
9. Hansen, *A Test for Superior Predictive Ability* (JBES 2005); Romano–Wolf stepdown (textbook chapter or survey).

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 3 | No cross-benchmark variance/MDE/claim-survival measurement exists, but the tools are known and the critique genre is crowded; novelty: medium. |
| Significance | 3 | Useful to arenas and to readers of a fast-growing literature; impact is bounded to agent evaluation. |
| Feasibility (×1.5) | 4 | Logs confirmed for 2 benchmarks; CPU statistics; cheap own seeds. Breadth beyond 2 benchmarks depends on authors. |
| Venue fit | 4 | ICAIF has taken several evaluation-rigour papers in 2026; KDD D&B is plausible. |
| Risk (higher = lower) | 3 | Scoop risk (unread SSRN 7729500, active authors) and the "applied stats" critique. |
| Time to first result | 4 | Variance decomposition on rta-bench-1 is feasible in ~6 weeks. |
| **Weighted total** | **3×2 + 3 + 4×1.5 + 4 + 3 + 4 = 26.0 / 37.5** | |
