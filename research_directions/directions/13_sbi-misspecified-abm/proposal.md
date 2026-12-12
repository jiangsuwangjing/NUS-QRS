# Where Do Market Simulators Break? Misspecification-Robust Simulation-Based Inference and Stylized-Fact Fingerprints for Financial Agent-Based Models

**One-line pitch:** Standard neural posterior estimation (NPE) assumes the market agent-based model (ABM) is correct, so its posteriors on real data are likely overconfident. We calibrate four classic market ABMs with misspecification-robust SBI and read each robust method's per-summary error/adjustment parameters as a *misspecification fingerprint*: a map of which stylized facts each ABM family structurally cannot reproduce, on equity-index and crypto data across regimes. We validate the fingerprint against controlled injected misspecification and against held-out posterior predictive coverage.

**Area(s):** Generative models & market simulation (ABM calibration) + statistics/methods (Bayesian workflow, model criticism)
**Contribution type:** (c) new evaluation/diagnostic methodology applied to a new domain, with (f) an empirical audit ("which ABM fails where"). The robust-SBI estimators are existing; the fingerprint protocol, its validation and the market audit are new.

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027** (primary; Stillman et al. and Dyer et al.'s gradient-assisted calibration both appeared at ICAIF). 2027 TBA, expect ~early August 2027. The ICAIF 2026 deadline was 2 Aug, extended to 9 Aug 2026 (per the organisers' CFP mailing-list post found via search; icaif2026.org not opened).
- **KDD 2028 ADS track, cycle 1**: TBA, expect ~late July 2027. The KDD 2027 cycle-2 deadline (abstract 18 Jan, paper 25 Jan 2027, checked on kdd2027.kdd.org by the 01 deep dive) is too early.
- **Stretch: NeurIPS 2027 main track** (2027 TBA, expect ~mid-May 2027), only if Phase B yields a method contribution, e.g. a robust-NPE variant with a sequential-dependence-aware error model for path summaries. Otherwise an SBI or ML-for-finance workshop at NeurIPS/ICML 2027 is a fallback.

## Problem & motivation
**Finance.** Market ABMs (Brock–Hommes, Chiarella-type trend/value, the Preis-Golke-Paul-Schneider (PGPS) order-book model, zero-intelligence (ZI) order flow) are used to study market design, tick-size and circuit-breaker policies, and to train execution and market-making agents (e.g. *Right Place, Right Time*, ICAIF 2025, trains RL execution agents in an ABM point-calibrated to historical data). Every such use relies on calibrated parameters. Calibration has moved from simulated method of moments to neural SBI (Dyer et al., JEDC 2024; Stillman et al., ICAIF 2023; ANTR 2601.06920; DF-NPE 2610.35442), but every one of these papers validates in a **well-specified** world: the target data come from the model itself, or real data are fitted without asking whether the model *can* produce them. Every ABM is wrong, so the practical questions are: (i) are real-data posteriors trustworthy, or overconfident and regime-unstable? (ii) *which* empirical regularities can a given ABM never reach, whatever its parameters? A practitioner choosing a simulator for policy analysis or agent training needs (ii) as much as point estimates.

**ML.** Robust SBI is an active area: robust NPE (RNPE, NeurIPS 2022), learned robust statistics (NeurIPS 2023), generalised-Bayes NPE (ICML 2026), preconditioned robust NPE and minimum-distance summaries (both Feb 2026), MA-SBI, FMCPE. These are validated on toy tasks, biology, physics and astronomy. Financial ABMs are a hard, realistic testbed: heavy tails, long memory, non-stationarity, and summaries that are themselves noisy path functionals. Whether per-summary error parameters actually *localise* misspecification correctly has rarely been tested against ground truth. RNPE's paper shows this on a few tasks only. A market study supplies that test.

## Gap in the literature
- **Stillman et al. (ICAIF 2023, 2311.11913):** NPE with embedding networks for ZI and extended-Chiarella LOB ABMs, including one historical-data case. It treats the "simulation-reality gap" as motivation but runs no misspecification diagnostics, robust posteriors or coverage study.
- **Dyer, Cannon, Farmer, Schmon (JEDC 2024):** tutorial benchmark of NPE/NRE for economic ABMs, all well-specified.
- **DF-NPE (Zhang, Li, Tang, 2610.35442) and SNPE adaptation (2601.07413):** Brock–Hommes parameter recovery. DF-NPE's conclusion states that "applications to market data would also require checks for simulator misspecification", citing RNPE and Schmitt et al. **This is explicit future work.**
- **ANTR (2601.06920), PGPS high-frequency calibration (2504.00538), non-identifiability objective (2407.16566):** optimise fit (K-S distance) on real data with no posterior validity check.
- **Generalised variational inference for differentiable ABMs (2305.15340, 2509.03303):** motivated by misspecification but demonstrated on SIR, Sugarscape and Axtell firms, not markets. They do not diagnose *where* the model fails.
- **"Testing, not presuming, adequacy" (2609.24012):** the closest *protocol*. It combines amortised posterior estimation with per-statistic posterior-predictive localisation and reachability checks, but for an LLM-persona **social** simulator of a luxury resale network. It has no robust-SBI estimators, no coverage-under-misspecification study and no market ABM.
- **Robust-SBI methods (2210.06564, 2305.15871, 2601.22367, 2602.18004, 2602.09161, 2606.16923, 2509.23385):** none has a financial or market application (screening full-text greps; confirmed again today).

**Missing:** a systematic study that (1) measures how badly standard NPE posteriors over-concentrate and drift when market ABMs meet real data; (2) compares robust-SBI families on that problem; (3) turns per-summary robust-inference outputs into a validated, interpretable "which stylized fact fails" fingerprint per ABM family, market and regime.

## Proposed approach
**ABM zoo (JAX implementations, vectorised over θ).**
1. *Brock–Hommes* (fundamentalists/chartists, discrete choice; daily returns).
2. *Extended Chiarella* (value + trend + noise traders, Majewski–Ciliberti–Bouchaud 2020; daily and 1-minute).
3. *PGPS* liquidity provider/taker LOB model (intraday mid-price and spread).
4. *ZI* (Santa Fe-style Poisson limit/market/cancel flow; intraday).

Each has 3–7 free parameters with literature-based priors.

**Summary vector s(x) ∈ ℝ^d (d≈12–16), each a named stylized fact (Cont 2001):** excess kurtosis; Hill tail index; return ACF lag 1; |r| ACF at lags 1, 5, 20 (volatility clustering); leverage correlation; aggregational Gaussianity (kurtosis ratio across horizons); Hurst exponent of |r|. For LOB models also mean spread, spread ACF, trade-sign ACF (order-flow memory) and intraday volatility U-shape amplitude. Named summaries are what make a fingerprint interpretable. A learned embedding (Stillman-style) is a secondary arm, used only to compare posterior quality.

**Inference arms.**
- (A) NPE (sbi toolkit; normalising flow q_φ(θ | s));
- (B) NPE with noise-augmented training (Cannon et al. 2022 mitigation);
- (C) **RNPE** (Ward et al. 2022): s_obs = s + ε, with ε_j | z_j ~ z_j·Cauchy(0, σ) + (1−z_j)·N(0, τ²), z_j ~ Bernoulli(ρ). The flow approximates p(s | θ) marginal density; MCMC over (θ, s, z) gives the robust posterior and **π_j = P(z_j = 1 | s_obs)**;
- (D) preconditioned robust NPE (Kelly et al. 2026; adjustment parameters Γ_j);
- (E) generalised-Bayes NPE (Sun et al., ICML 2026), p_β(θ | x) ∝ π(θ)·exp(−β·E_{x'∼P_θ} D(x', x_obs)), β chosen by the paper's rule;
- (F) robust statistics learned with an MMD penalty (Huang et al. 2023).

FMCPE/RoPE need labelled real (θ, x) calibration pairs, which do not exist for markets. We exclude them and say so.

**Misspecification fingerprint.** For model m, market k, window w: F_{m,k,w}(j) = π_j (RNPE) or |E[Γ_j]|/sd (Kelly), plus a method-agnostic control: the per-summary posterior-predictive tail probability p_j = P(s_j^rep ≥ s_j^obs | data) computed under each arm's posterior. Report heatmaps of model × summary × regime. Aggregate across windows with a hierarchical Beta model so a fact is called "unreachable" only if its fingerprint exceeds 0.5 in ≥80% of windows.

**Ground-truth validation (the core experiment).** Controlled misspecification with known culprit summaries:
- (i) contaminate model output with GARCH(1,1) noise, which breaks the volatility-clustering summaries;
- (ii) add a Student-t jump component, which breaks tail summaries;
- (iii) cross-model: generate from Chiarella, infer with Brock–Hommes;
- (iv) add an intraday seasonality the model lacks, which breaks U-shape.

Metrics:
- fingerprint localisation AUROC (does F rank the corrupted summaries first?);
- expected-coverage curves of 50/80/95% credible intervals for the *pseudo-true* θ*. θ* is defined as the minimiser of the expected summary discrepancy, estimated by large-sample simulation (the pseudo-true target of Frazier, Robert, Rousseau, arXiv 1708.01974).

## Why this should work
- **Theory:** under misspecification, standard Bayesian and ABC posteriors concentrate on a pseudo-true value with incorrect width, or behave erratically when s_obs lies outside the support of simulated summaries (Frazier, Robert, Rousseau, arXiv 1708.01974). Neural posteriors extrapolate arbitrarily there (Cannon et al. 2022; Hermans et al. 2022's "trust crisis"). Simple ABMs are well documented to miss specific facts (we expect, e.g., weak volatility clustering in plain Brock–Hommes; [unverified] until E1), so real data should sit outside their summary support, exactly where NPE fails and robust arms help.
- **Preliminary evidence:** RNPE was designed for exactly this: it argues summaries let practitioners "easily interpret any discrepancies" and showed improved robustness on artificially misspecified tasks. Its own "Indeterminacy" section warns that blame can shift between correlated summaries, which is the main thing our ground-truth AUROC test measures. The social-simulator adequacy paper (2609.24012) found that real data fall outside reachability in every cell, with one pervasive culprit statistic. That pattern is the one we expect for market ABMs.
- **Cheap compute:** the four ABMs are small. Brock–Hommes and Chiarella daily paths cost microseconds each in JAX, so 10^5–10^6 simulations per model take minutes to hours on one GPU.

## Novelty delta
| | Market ABM | Real market data | Robust SBI arms | Coverage under controlled misspec. | Per-fact fingerprint validated vs ground truth | Regime stability |
|---|---|---|---|---|---|---|
| Stillman et al. ICAIF 2023 (2311.11913) | ✓ ZI, Chiarella | ✓ (one case) | ✗ | ✗ | ✗ | ✗ |
| Dyer et al. JEDC 2024 | ✓ (econ ABMs) | ✗ | ✗ | ✗ | ✗ | ✗ |
| DF-NPE 2610.35442 / ANTR 2601.06920 | ✓ Brock–Hommes, PGPS | ANTR: ✓ fit only | ✗ | ✗ | ✗ | ✗ |
| Shao et al. 2609.24012 | ✗ (LLM social sim) | ✓ | ✗ (plain NPE) | ✗ | partial (PPC localisation, no ground truth) | ✗ |
| RNPE 2210.06564 / Kelly 2602.18004 / GB-NPE 2601.22367 | ✗ | ✗ (toy/bio) | ✓ | ✓ | RNPE: toy only | ✗ |
| **This work** | ✓ 4 families | ✓ equity index + crypto, daily + intraday | ✓ 4–6 arms | ✓ 4 injected types | ✓ AUROC vs injected culprit | ✓ rolling windows |

## Data
All public; no [WRDS] needed.
- **S&P 500 daily index:** FRED series SP500 (https://fred.stlouisfed.org/series/SP500; CSV endpoint `fredgraph.csv?id=SP500`, last 10 years only, free) — link checked 2026-12-12: OK. For longer history, the Yahoo Finance chart API for ^GSPC (https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC) — link checked 2026-12-12: OK (unofficial; terms of use restrict redistribution, so release code, not data).
- **Crypto (BTCUSDT, ETHUSDT):** Binance public data (https://data.binance.vision), free, no account.
  - Spot daily and 1-second klines (`/data/spot/daily/klines/BTCUSDT/1s/`) — checked 2026-12-12: OK.
  - Spot trades — OK.
  - USD-M futures aggTrades — OK.
  - Futures bookDepth (±1–5% depth snapshots) — OK.
  - Futures **bookTicker** (best bid/ask) exists for 2024 (checked: 2024-03-30 OK) but **returns 404 for Nov 2026**. Spread summaries therefore use the 2023–2024 bookTicker period, and later regimes use trade/kline summaries only.
- **FI-2010 LOB benchmark** (Etsin: https://etsin.fairdata.fi/dataset/73eb48d7-4dbc-4a10-a52a-da745b47a649) — link checked 2026-12-12: OK. Features are pre-normalised, so it is used only as a secondary check of order-flow summaries.
- **LOBSTER free samples** (lobsterdata.com/info/DataSamples.php): page returns 200 but is a JS app, and no sample-file URL could be confirmed — **FAIL (not confirmed)**. Not needed; dropped.
- **Code:** sbi toolkit (https://github.com/sbi-dev/sbi) — OK. RNPE reference code (https://github.com/danielward27/rnpe) — OK. Huang et al. robust statistics (https://github.com/huangdaolang/robust-sbi) — OK. Kelly et al. code: repo URL not confirmed (guessed URL 404), so reimplement from the paper if needed.

## Experiments & evaluation
**E1 Synthetic, well-specified:** simulation-based calibration (SBC) rank histograms and expected coverage for all arms × 4 ABMs. This is the sanity check; robust arms must not lose much here.

**E2 Controlled misspecification (4 injected types × 3 severities):**
- coverage error |nominal − empirical| for θ*;
- posterior log-density at θ*;
- posterior contraction;
- fingerprint localisation AUROC and top-1 accuracy;
- 200 synthetic observations per cell.

Tests: paired Wilcoxon signed-rank across observations, arm vs NPE; Holm-corrected within each table.

**E3 Real data:**
- *Windows:* rolling windows, 250 trading days (daily) and 1 week (intraday crypto), 2015–2026 for S&P 500 and 2020–2026 for BTC/ETH.
- *Regimes:* pre-labelled (2020 COVID crash, 2022 bear/crypto winter, 2024–25 bull, the high-volatility episodes of 2026) using a VIX- or realised-volatility rule fixed in advance.
- **Held-out posterior predictive coverage:** calibrate on window t and check whether the summaries of window t+1 fall in the 50/90% posterior predictive intervals. Score with an energy score / CRPS on standardised summaries. The windows do not overlap, and all choices (priors, summaries, β, flow sizes) are frozen after E1–E2 on synthetic data and a 2015–2016 / 2020 development slice. 2025–2026 is a sealed hold-out evaluated once.
- **Regime stability:** Wasserstein distance between consecutive-window posteriors relative to a within-window block-bootstrap reference. Overconfident NPE should show "significant" parameter jumps that robust arms do not.
- **Fingerprint maps** with hierarchical aggregation; their agreement with the method-agnostic PPC tail probabilities (Spearman); stability across BTC vs ETH and S&P 500 vs crypto.

**Baselines:** NPE, noise-augmented NPE, ABC-SMC with a Wasserstein distance (Bernton et al., JRSSB 2019), and simulated minimum distance (Grazzini–Richiardi, JEDC 2015). **Leakage safeguards:** simulators never see real data; per-window standardisation uses only that window; there are no forward-looking regime labels inside inference. No trading, so transaction costs do not apply. A downstream check (optional, ~1 month) reuses the posteriors for a toy execution-cost forecast. That check is the bridge to the follow-on idea `sim2real-posterior-randomization`.

## Expected results & what would count as failure
**Expected:**
- NPE posteriors on real data are 2–5× too narrow, measured by held-out PPC coverage well below nominal.
- Robust arms restore coverage to within ~10 points of nominal at a modest loss of sharpness.
- The fingerprint localises injected culprits (AUROC > 0.8 for RNPE).
- Real-data maps show family-specific failures, e.g. Brock–Hommes misses volatility clustering and tails, ZI misses order-flow memory, and Chiarella reaches clustering but misses aggregational Gaussianity.

**Failure:**
- (a) Fingerprint AUROC ≈ 0.5, i.e. error parameters do not localise in correlated summaries. Correlated summaries make "blame" ambiguous; a decorrelated (whitened, PCA-named) summary basis is the mitigation. Report the negative result: still useful as an ML finding.
- (b) Standard NPE already achieves nominal held-out coverage, i.e. misspecification is benign. That would also be publishable as a reassurance audit, but weaker.
- (c) All robust arms give near-prior posteriors (uninformative). That says the ABMs are unusable for these data, which is a strong, if negative, finance finding.

## Risks & mitigations
| Risk | Mitigation |
|---|---|
| "Known method × new domain" critique | Centre the paper on the *validated fingerprint* and coverage audit, not on new estimators. Ground-truth AUROC experiments make it an ML evaluation contribution. |
| Scoop (Zhang/Li/Tang and Peng Yang's group post ABM-SBI papers every ~3 months; DF-NPE lists misspecification as future work) | Post an arXiv preprint of E1–E2 by ~month 4; monitor arXiv monthly. |
| Robust methods' code immature or slow (RNPE needs MCMC per observation) | Few hundred real windows only; JAX/NumPyro MCMC; reimplement GB-NPE/Kelly if code missing. |
| Pseudo-true θ* ill-defined for cross-model misspecification | Use estimated θ* only for injected-noise cases; for cross-model use predictive metrics only. |
| Non-stationarity makes held-out PPC fail for all arms | Report relative improvement; use shorter windows; add regime-conditional evaluation. |
| Skills gap (Bayesian workflow, flows, MCMC) | 1-month ramp-up with the reading list; sbi and NumPyro tutorials. |

## Compute & timeline
One consumer GPU plus a laptop CPU. The largest cost is ~10^6 PGPS/ZI intraday simulations, ~1–2 GPU-days in JAX. RNPE MCMC is ~1–5 min per observation, a few hundred observations.

| Month | Milestone |
|---|---|
| M1 (Jan 2027) | Reading; sbi + NumPyro tutorials; JAX Brock–Hommes and Chiarella; summary library; unit tests vs published moments |
| M2 | PGPS and ZI in JAX; E1 SBC for NPE; data pipelines (FRED/Yahoo, Binance) |
| M3 | Robust arms C–F running; E2 injected misspecification on Brock–Hommes/Chiarella → **first result: coverage + AUROC table** |
| M4 | E2 on LOB models; arXiv preprint of synthetic study (scoop insurance) |
| M5 | E3 real-data rolling calibration, held-out PPC, regime stability |
| M6 | Fingerprint maps, hierarchical aggregation, sealed 2025–26 hold-out |
| M7 (Jul 2027) | Writing; ablations (learned embeddings, summary whitening); submit to ICAIF 2027 (~Aug) or KDD 2028 ADS cycle 1 (~late Jul) |
| M8–9 | Optional downstream execution-cost check; workshop/NeurIPS-track extension |

## Skills to learn + reading list
Skills: normalising flows and NPE; MCMC (NumPyro); SBC and coverage diagnostics; posterior predictive checks; basic ABM economics; JAX vectorisation.
1. Cont (2001), *Empirical properties of asset returns: stylized facts* (Quant. Finance), to define the summaries.
2. Dyer, Cannon, Farmer, Schmon (JEDC 2024), *Black-box Bayesian inference for agent-based models*, the SBI-for-ABM tutorial.
3. Talts et al. (2018, 1804.06788), *Simulation-Based Calibration*; Hermans et al. (2110.06581), *A Trust Crisis in SBI?*
4. Cannon, Ward, Schmon (2209.01845), *Impact of model misspecification in neural SBI*.
5. Ward et al. (NeurIPS 2022, 2210.06564), *Robust NPE and statistical model criticism*: the core method.
6. Frazier, Robert, Rousseau (1708.01974), *Model misspecification in ABC*: the pseudo-true theory.
7. Stillman et al. (ICAIF 2023, 2311.11913) and Majewski et al. (JEDC 2020) for the market ABMs.
8. Kelly et al. (2602.18004) and Sun et al. (ICML 2026, 2601.22367), the newest robust arms.
9. Shao et al. (2609.24012), the adequacy-protocol template to beat.
10. Boelts et al. (2411.17337), *sbi reloaded*, the toolkit.

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 3 | No market-ABM robust-SBI study exists (deep search today found no killer), but the estimators are existing and a social-simulator adequacy protocol (2609.24012) already exists: novelty: medium. |
| Significance | 3 | Useful for ABM practitioners and a realistic robust-SBI testbed; the audience is niche (ICAIF/SBI community). |
| Feasibility (×1.5) | 4 | Free data (links checked), small JAX simulators, existing code for NPE/RNPE; the main cost is the Bayesian-workflow ramp-up. |
| Venue fit | 4 | ICAIF is a natural home (prior ABM-calibration papers there); NeurIPS only with a method extension. |
| Risk (higher = lower) | 3 | Scoop risk from active ABM-SBI groups; fingerprint may fail to localise with correlated summaries (still publishable). |
| Time to first result | 4 | Synthetic coverage/AUROC table on Brock–Hommes/Chiarella by ~month 3. |
| **Weighted total** | **3×2 + 3 + 4×1.5 + 4 + 3 + 4 = 26.0 / 37.5** | |
