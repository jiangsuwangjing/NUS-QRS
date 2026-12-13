# Where Do Market Simulators Break? A Ground-Truth Benchmark for Per-Summary Misspecification Diagnostics, with an Audit of Daily Financial Agent-Based Models

**One-line pitch:** Robust SBI claims to tell a modeller *which* summary a simulator cannot reproduce, but no benchmark checks this against ground truth (Kelly et al.'s 2025 review notes that misspecification benchmarks are missing). We build one on two daily market ABMs with pre-registered per-summary labels and compare three mechanisms: RNPE's spike-and-slab π_j, RSNL's Γ_j, and plain predictive p-values. We then audit which stylized facts each ABM misses on index and BTC/ETH data, with controls for non-stationarity.

**Area(s):** Generative models & market simulation (ABM calibration) + statistics/methods (Bayesian workflow, model criticism)
**Contribution type:** (c) evaluation/diagnostic methodology (a localisation benchmark with operational labels), with (f) an empirical audit. All estimators already exist. Per-summary criticism is RNPE's own selling point, so what is new is the *systematic, ground-truth-labelled comparison across mechanisms* and the market domain.

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027** (only primary target; Stillman et al. 2023 and Dyer et al.'s gradient-assisted calibration appeared there). 2027 TBA, expect ~early August 2027. ICAIF 2026's deadline was 2 Aug, extended to 9 Aug (CFP mailing-list post; icaif2026.org not opened).
- **Fallback:** KDD 2028 ADS cycle 1 (TBA, expect ~late July 2027) or a NeurIPS 2027 SBI/finance workshop. NeurIPS main track dropped (no method contribution).

## Problem & motivation
**Finance.** Market ABMs (Brock–Hommes, extended Chiarella) are used for policy studies and to train execution agents (e.g. *Right Place, Right Time*, ICAIF 2025). Calibration has moved to neural SBI (Dyer et al., JEDC 2024; Stillman et al., ICAIF 2023; ANTR 2601.06920; DF-NPE 2610.35442), but always validated in a **well-specified** world. Every ABM is wrong, so practitioners need to know whether real-data posteriors are trustworthy and *which* regularities a model cannot reach. Some answers are folklore (e.g. weak volatility clustering in simple Brock–Hommes). The open questions are narrower: do failures depend on the regime, are some facts reachable only at implausible θ (mass at the prior boundary), and do diagnostics agree once drift is controlled?

**ML.** Robust SBI is active (RNPE 2022; RSNL 2023; GB-NPE ICML 2026; PRNPE 2026). The review by Kelly, Warne, Frazier, Nott, Gutmann and Drovandi (2503.12315) says standardised misspecification benchmarks are missing. Per-summary localisation has been shown only on a few tasks with intended corruptions, and RNPE itself warns of "indeterminacy" between correlated summaries. Financial summaries (kurtosis, tail index, |r| ACFs, Hurst) are strongly correlated, noisy path functionals: a hard, realistic test.

## Gap in the literature
- **Stillman et al. (ICAIF 2023, 2311.11913)** and **Dyer et al. (JEDC 2024)** run NPE on market or economic ABMs but have no misspecification diagnostics.
- **DF-NPE (2610.35442):** its conclusion says market data "would also require checks for simulator misspecification", listing this as future work. SNPE adaptation (2601.07413), ANTR (2601.06920), PGPS calibration (2504.00538) and 2407.16566 optimise fit with no check of posterior validity.
- **GVI for differentiable ABMs (2305.15340, 2509.03303):** motivated by misspecification, but applied to non-market ABMs, and they do not localise failures.
- **Shao et al. (2609.24012):** the closest protocol, applying plain NPE plus per-statistic PPC localisation and reachability to an LLM social simulator. It has no robust arms and no ground-truth labels.
- **Robust-SBI methods (2210.06564, 2301.13368, 2602.18004, 2601.22367, 2305.15871, 2602.09161):** none applied to markets. RNPE and PRNPE (RNPE plus preconditioning) share the spike-and-slab mechanism; RSNL's Γ_j is a second, independent one.
- **Detection and checks:** Schmitt et al. (2406.03154) detect *whether* amortised inference is misspecified (MMD in summary space), not which summary is at fault; Wang, Evans and Nott (2504.09475) add prior–data conflict checks to robust amortised inference; Anau Montel et al. (2412.15100) test from local to global. None is benchmarked on per-summary labels or on markets.

**Missing:** a benchmark that (1) defines per-summary labels operationally in advance, (2) tests whether *different* localisation mechanisms, including plain p-values, recover them, and (3) applies them to market data with non-stationarity controls.

## Proposed approach
**ABMs (MVP, JAX):** *Brock–Hommes* and *extended Chiarella* (Majewski–Ciliberti–Bouchaud 2020), 3–7 parameters each with literature priors, at daily frequency; Chiarella also on 1-minute crypto returns (following Gao et al.). PGPS/ZI move to an appendix with trade/kline summaries only.

**Summaries (d≈11, named stylized facts, Cont 2001):** excess kurtosis; Hill index; return ACF lag 1; |r| ACF lags 1, 5, 20; leverage; aggregational Gaussianity; Hurst of |r|; skewness; realised-volatility level. The intraday U-shape is dropped (ill-defined for 24/7 crypto).

**Inference / localisation arms:**
- (A) NPE (sbi), no localisation.
- (B) noise-augmented NPE (Cannon et al. 2022), no localisation.
- (C) **RNPE** (Ward et al. 2022). The error model is ε_j | z_j ~ z_j·Cauchy(0, σ) + (1−z_j)·N(0, τ²). MCMC gives the localisation score **π_j = P(z_j = 1 | s_obs)**. PRNPE (Kelly et al. 2026) is run as a *variant of C*. It uses the same spike-and-slab mechanism, so it is not counted as an independent fingerprint.
- (D) **RSNL** (Kelly et al. 2023, 2301.13368). Additive adjustment parameters Γ_j with a sparsity prior give the score |E[Γ_j]|/sd(Γ_j). This is a second, independent mechanism.
- (E) **Per-summary predictive p-values** as a full arm: prior-predictive p_j = 2·min(F_j, 1−F_j)(s_j^obs), with F_j the simulated marginal CDF, and a posterior-predictive version under NPE; score 1 − p_j.
- (F) Global gate: Schmitt et al.'s MMD test (2406.03154), plus the Wang–Evans–Nott conflict check (2504.09475) if feasible.
- Optional: GB-NPE (2601.22367); no per-summary output, so calibration comparison only.

FMCPE/RoPE need labelled real (θ, x) pairs and are excluded.

**Operational culprit labels (pre-registered before E2).** For inference model m and s_obs, summary j is **incompatible** if, using 10^5 prior-predictive simulations of m, s_j^obs lies outside (a) the central 1−α interval of its simulated marginal, or (b) its 1−α conditional interval given the other summaries (quantile regression forests). α = 0.01 primary; {0.001, 0.05} as sensitivity. Labels depend only on m's simulations and s_obs, never on the injection, so they exist for cross-model data too. Label code and thresholds are committed with a timestamp before E2.

**Injections:** *single-summary by construction:* (i) sign permutation within volatility buckets (removes leverage, keeps |r| exactly); (ii) volatility rescaling (moves only the vol-level summary). *Multi-summary:* (iii) GARCH(1,1) contamination; (iv) Student-t jumps; (v) cross-model (Chiarella ↔ Brock–Hommes). If the rule flags extra summaries under (i)–(ii), they are reported.

**Metrics:**
- localisation AUROC and top-k recall of each score against the labels, given separately for marginal and conditional labels;
- calibration of θ against **each arm's own target**:
  - for C/D, θ* fitted on the compatible summaries only, using a large-sample NPE on the compatible subset;
  - for GB-NPE, the minimiser of its discrepancy;
  - NPE has no defined target, so it is scored predictively only;
- primary, arm-neutral metric: **predictive CRPS / energy score** of summaries from fresh replicates of the same contaminated generator.

## Why this should work
- **Theory:** under misspecification, posteriors concentrate on a pseudo-true θ with incorrect width, or behave erratically when s_obs lies outside the simulated support (Frazier, Robert, Rousseau, 1708.01974); neural posteriors extrapolate arbitrarily there (Cannon et al. 2022). The operational labels mark exactly this "outside support" condition, where robust arms are designed to act.
- **Evidence:** RNPE localises intended corruptions but flags indeterminacy; PRNPE says its error terms "diagnose which summaries are driving the incompatibility"; Shao et al. find one recurring culprit statistic. Whether this survives correlated financial summaries is open; either outcome is informative.
- **Cheap simulation:** 10^6 daily JAX paths take minutes to hours.

## Novelty delta
| | Market ABM | Real market data | Robust/localisation arms | Per-summary labels defined operationally | Compares localisation *mechanisms* | Drift controls on real data |
|---|---|---|---|---|---|---|
| Stillman et al. 2311.11913 | ✓ ZI, Chiarella | ✓ one case | ✗ | ✗ | ✗ | ✗ |
| DF-NPE 2610.35442 / ANTR 2601.06920 | ✓ BH, PGPS | ANTR: fit only | ✗ | ✗ | ✗ | ✗ |
| Shao et al. 2609.24012 | ✗ LLM social sim | ✓ | PPC only | ✗ | ✗ | held-out audit |
| RNPE 2210.06564 / PRNPE 2602.18004 / RSNL 2301.13368 | ✗ | ✗ | ✓ (one mechanism each) | intended corruptions only | ✗ | ✗ |
| Schmitt et al. 2406.03154 / Wang–Evans–Nott 2504.09475 | ✗ | ✗ | detection / conflict, not per-summary | ✗ | ✗ | ✗ |
| Kelly et al. review 2503.12315 | ✗ | ✗ | survey | names benchmark gap | ✗ | ✗ |
| **This work** | ✓ BH + Chiarella | ✓ S&P/indices + BTC/ETH | ✓ RNPE, RSNL, p-values, MMD gate | ✓ pre-registered | ✓ | ✓ within-window + GARCH-t/HAR reference |

## Data
All public and free; no [WRDS] needed. Licences: FRED SP500 is S&P Dow Jones Indices data (personal use, no redistribution); Binance data under Binance's terms; code is Apache-2.0 (sbi) or MIT (rnpe, robust-sbi).
- **S&P 500 daily:** FRED SP500 (https://fred.stlouisfed.org/series/SP500). The CSV **starts 2016-12-12** (checked by reviewer, 2026-12-13). Longer history (2000–2026) comes from the unofficial Yahoo chart API for ^GSPC (https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC, returned 200 on 2026-12-12). It can break without notice and its terms restrict redistribution, so it is **cached in month 1** and only code is released. Extra indices (^NDX, ^RUT, ^STOXX50E, ^N225) come from the same endpoint (all returned 200 on 2026-12-13).
- **Crypto BTCUSDT/ETHUSDT:** Binance public data (https://data.binance.vision), free.
  - Spot daily and 1-second/1-minute klines and spot trades: checked OK.
  - Futures **bookTicker exists only ~2023-06 → 2024-03-30** (reviewer: 2023-06-01 and 2024-01-15 OK; 2020–22, 2024-03-31 onward and all of 2025 return 404). It is used only in the PGPS/ZI appendix, and no regime claims are made for spread summaries.
- **Code:** sbi (https://github.com/sbi-dev/sbi), RNPE (https://github.com/danielward27/rnpe) and robust-sbi (https://github.com/huangdaolang/robust-sbi), all checked OK. RSNL and PRNPE are reimplemented in NumPyro if the official code is not found.

## Experiments & evaluation
**E1 Well-specified sanity:** SBC and expected coverage for all arms × 2 ABMs, plus each localisation score's false-positive rate.

**E2 Localisation benchmark:** 2 ABMs × 5 injections × 3 severities, with 100 observations per cell for amortised arms and 30 per cell for RSNL.
- *Metrics:* AUROC / top-k recall against marginal and conditional labels; predictive CRPS; coverage against each arm's own target.
- *Tests:* paired Wilcoxon signed-rank (arm vs NPE, and RNPE vs RSNL vs p-value), Holm-corrected per table. The key comparison is **(C)/(D) vs (E)**: if plain p-values localise as well, the paper says so.

**E3 Real data:**
- *Windows:*
  - daily: non-overlapping **125-day** windows, 2000–2026, on S&P 500 plus 3–4 indices, giving ~50 windows per index;
  - crypto: BTC/ETH daily windows from 2018, plus **weekly 1-minute windows 2020–2026 for Chiarella** (~300 per asset). The crypto weekly windows are the main statistical test bed.
- *Splits:* the dev slices (2015–16 and 2020) are used for tuning and **excluded from reported numbers**. **Sealed hold-out: 2025-01 → 2026-11**, evaluated once: ~4 daily windows per index and ~200 crypto weekly windows across the two assets.
- **Separating misspecification from drift:** (1) a *within-window* check (fit on odd 5-day blocks, predict even blocks; first/second half as secondary); (2) the *next-window* check; (3) a **non-ABM reference**: GARCH-t (daily) and HAR-RV (crypto) fitted per window, with their simulated predictive of the same summaries. An ABM failing within-window while the reference passes indicates misspecification; failure only next-window, with the reference also failing, indicates drift.
- **Sharpness with coverage:** width, CRPS and energy score on standardised summaries. A robust arm "wins" only if CRPS improves, not through width alone.
- **Fingerprint maps** (model × summary × regime; regimes from a realised-volatility rule fixed in advance): "unreachable" means the pre-registered threshold (π_j > 0.5; p_j < 0.01) is passed in ≥80% of windows, shown over a **threshold sweep** (0.3–0.9; 50–95%). "Reachable only at implausible θ" means posterior mass within 5% of a prior bound.
- **Baselines:** NPE, noise-NPE, and Wasserstein ABC-SMC (Bernton et al. 2019) for calibration.

**Leakage:** simulators never see real data; standardisation is per window; regime labels are not used inside inference; all choices are frozen after E1–E2 and the dev slice. No trading, so transaction costs do not apply.

## Expected results & what would count as failure
**Expected:**
- NPE predictive intervals undercover within-window by a clear margin. RNPE/RSNL improve CRPS, not just coverage.
- Localisation AUROC > 0.8 on single-summary injections, falling for correlated multi-summary ones. Conditional labels are recovered better by RSNL than by marginal p-values.
- On real data, the *known* gaps (Brock–Hommes clustering and tails) confirm the pipeline. The finance contribution is in the **regime-dependence** of the maps and in facts reached only at boundary θ.

**Failure:**
- (a) All localisation AUROCs ≈ 0.5 on multi-summary injections. Report this as a negative benchmark result, then try a whitened summary basis.
- (b) Per-summary p-values match RNPE/RSNL. Then the "robust-SBI fingerprint" adds nothing to localisation, and the paper becomes a benchmark showing that the cheap baseline suffices.
- (c) The GARCH-t reference fails as often as the ABMs within-window. Then the summaries cannot separate misspecification from noise at 125 days, and we fall back to the crypto weekly test bed.

## Risks & mitigations
| Risk | Mitigation |
|---|---|
| "Known methods × new domain"; finance findings already folklore | The paper is centred on the benchmark (labels, mechanism comparison) and on regime-dependence, not on confirming folklore. |
| Labels tuned to the desired answer | Operational rule pre-registered with a timestamp; marginal and conditional versions; α sweep. |
| Drift confound | Within-window check, GARCH-t/HAR reference, CRPS with width. |
| Low power on equity windows | 125-day windows, several indices, crypto weekly windows as main test bed. |
| Yahoo breaks; RSNL slow | Cache in M1 (FRED backup from 2016-12); 30 obs/cell for RSNL, parallel CPU. |
| Scoop (active ABM-SBI groups) | arXiv preprint of E1–E2 by ~M4; monthly arXiv watch. |

## Compute & timeline
- **E2 compute:** RNPE MCMC takes ~3 min per observation over 2×5×3×100 = 3,000 fits, ≈150 CPU-hours. PRNPE adds a similar amount. RSNL takes ~15 min per observation (several rounds of training) over 900 fits, ≈225 CPU-hours.
- **E3 compute:** ~1,000 windows × 2 models × (RNPE + subset RSNL) ≈ 400–600 CPU-hours.
- **Total:** ~1,000 CPU-hours, i.e. about 5–6 days wall-clock on an 8-core machine, run in batches. GPU is used only for flow training (hours).

| Month | Milestone |
|---|---|
| M1 (Jan 2027) | Reading; sbi/NumPyro tutorials; JAX Brock–Hommes + Chiarella; summary library; **cache Yahoo/Binance data** |
| M2 | E1 SBC; operational label code; **pre-register labels/thresholds**; RNPE + p-value arms |
| M3 | RSNL; E2 on Brock–Hommes → **first result: localisation AUROC table across mechanisms** |
| M4 | E2 on Chiarella and cross-model; arXiv preprint (scoop insurance) |
| M5 | E3 within-window/next-window checks, GARCH-t/HAR reference |
| M6 | Fingerprint maps, threshold sweeps, sealed hold-out run once |
| M7 (Jul 2027) | Writing; PGPS/ZI appendix if time; submit to ICAIF 2027 (~Aug) |

## Skills to learn + reading list
Skills: normalising flows and NPE; MCMC (NumPyro); SBC and coverage; posterior predictive checks; GARCH/HAR basics; JAX.
1. Cont (2001) — the summaries.
2. Dyer et al. (JEDC 2024) — SBI for ABMs.
3. Talts et al. (1804.06788) SBC; Hermans et al. (2110.06581).
4. Kelly et al. (2503.12315) — misspecification review.
5. Ward et al. (2210.06564) — RNPE.
6. Kelly et al. (2301.13368) RSNL; then PRNPE (2602.18004).
7. Frazier, Robert, Rousseau (1708.01974) — pseudo-true theory.
8. Schmitt et al. (2406.03154); Wang, Evans, Nott (2504.09475).
9. Majewski et al. (JEDC 2020) — extended Chiarella.
10. Shao et al. (2609.24012) — protocol to beat.

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 3 | No market-ABM robust-SBI study and no ground-truth per-summary localisation benchmark (2503.12315 names the gap). But per-summary criticism is RNPE's own pitch, so the novelty is benchmark + domain: medium, at the low end. |
| Significance | 3 | Useful to ABM practitioners and the robust-SBI community (benchmarks missing); niche audience. |
| Feasibility (×1.5) | 4 | MVP (2 daily ABMs, 4–5 arms) fits one solo person over 7 months; ~1,000 CPU-h is affordable; data cached early. |
| Venue fit | 4 | ICAIF is a natural home; NeurIPS dropped. |
| Risk (higher = lower) | 2 | The p-value baseline may make the robust-SBI fingerprint redundant; drift can only be bounded, not removed; scoop risk from active groups. |
| Time to first result | 4 | Localisation AUROC table on Brock–Hommes by ~M3. |
| **Weighted total** | **3×2 + 3 + 4×1.5 + 4 + 2 + 4 = 25.0 / 37.5** | |

Pre-review 26.0 → post-review 25.0: Risk 3→2 (plain p-values may suffice; drift confounds real-data coverage); Novelty 3 but narrower (benchmark + domain); Feasibility 4 only after the scope cut (original compute understated ~5–10×).
