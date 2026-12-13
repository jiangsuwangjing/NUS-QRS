# Review: sbi-misspecified-abm (Phase 5, Reviewer 2, 2026-12-13)

**Venue reviewed for:** ACM ICAIF 2027 (primary); NeurIPS 2027 main track (stretch).
**Verdict up front:** NOT KILLED. No paper found that applies misspecification-robust SBI to financial ABMs, or that validates per-summary misspecification diagnostics against injected ground truth on market models. The idea survives on novelty. It is weakened by three problems: the ground-truth labels are ill-defined, the "fingerprint across arms" really comes from only one mechanism, and the real-data design cannot separate misspecification from non-stationarity.

## Summary
The proposal calibrates four market ABMs (Brock–Hommes, extended Chiarella, PGPS, ZI) with NPE and four or five misspecification-robust SBI arms: RNPE, PRNPE, GB-NPE, MMD-robust statistics, and noise-augmented NPE.
- It reads per-summary misspecification outputs (RNPE π_j, plus a posterior-predictive tail probability as control) as a "stylized-fact fingerprint".
- It validates that fingerprint against injected misspecification: GARCH noise, Student-t jumps, cross-model data, and intraday seasonality.
- It then applies the fingerprint to rolling windows of S&P 500 daily data and BTC/ETH daily/intraday data, scoring held-out posterior-predictive coverage and regime stability.
- The contribution is evaluation and diagnostic methodology plus an empirical audit; no new estimator.

## Novelty attack

### Search log (independent of novelty_check.md; run 2026-12-13)
| # | Source | Query / action | Result |
|---|---|---|---|
| 1 | OpenAlex (≥2024) | robust neural posterior estimation agent-based model stock market stylized facts | 87 hits. Only reviews and LLM-agent papers. Also JASSS 2026 identifiability paper (doi 10.18564/jasss.6393, Renzini, verified): identifiability, not misspecification. |
| 2 | OpenAlex (≥2022) | model misspecification Bayesian estimation heterogeneous agent asset pricing posterior predictive stylized facts | 44 hits; 0 relevant. |
| 3 | OpenAlex (≥2025-06, last 6 months+) | simulation-based inference misspecification limit order book simulator calibration | 94 hits. Only 2609.24012 is relevant (already known). SSRN "LLM optimizers calibrate ABM LOB" is a different task. |
| 4 | OpenAlex (≥2024) | which stylized facts can ABM reproduce reachability summary statistics misspecification | 93 hits; 0 relevant. |
| 5 | WebSearch (extended) | robust NPE financial ABM misspecification stylized facts real data arXiv 2026 | Only methods papers (2602.18004, 2509.05724, 2602.09161); none on finance. |
| 6 | WebSearch | "misspecification" "agent-based" "simulation-based inference" order book / heterogeneous agent, real market data coverage | Found Kelly et al. review 2503.12315 and Schmitt et al. 2406.03154. Neither on markets. |
| 7 | WebSearch | model criticism market simulator, which stylized facts cannot reproduce, Bayesian calibration 2025 | Only Stillman 2311.11913, plus Platt-style validation critiques. |
| 8 | WebSearch | Brock–Hommes / Chiarella NPE on real S&P 500 with misspecified PPC | No paper. |
| 9 | WebSearch (SSRN) | ABM estimation misspecification SBI financial market 2026 | No SSRN hits. Found 2602.15572 (labour ABM) and a 2026 NHM review of financial ABMs (validation survey, no robust SBI). |
| 10 | WebSearch (extended) | robust SBI benchmark, misspecification localisation, which summary misspecified, ground truth | Kelly et al. review 2503.12315 says no standardised metrics or benchmarks exist for misspecification. This **supports** the benchmark angle. |
| 11 | WebSearch (extended, last 6 months) | Nov 2026 arXiv ABM market simulator calibration SBI misspecification/adequacy/PPC | Only 2609.24012, 2610.35442, 2601.07413 (all known). |
| 12 | Semantic Scholar forward cites | papers citing RNPE 2210.06564 (100 returned), filtered for agent/market/finance/econ | Only 2610.35442 (DF-NPE, future-work mention) and 2305.15340 (epidemiological ABM). |
| 13 | arXiv full text (`lit.py text`) | 2602.18004 (PRNPE) and 2210.06564 (RNPE), checked for finance content and for how localisation is evaluated | See findings below. |

Sources used: OpenAlex, WebSearch (general, extended, SSRN), Semantic Scholar, and arXiv full text. OpenAlex `cites` failed (empty response / timeout), so Semantic Scholar was used for forward citations.

### Findings
- **No killer.** The neighbours are all confirmed and verified:
  - DF-NPE 2610.35442 (Zhang, Li, Tang, 2026): only lists misspecification checks as future work.
  - 2609.24012 (Shao, Li, Wang, Goto, 2026): an LLM social simulator of a resale market, using plain NPE, PPC localisation and reachability. It has no robust arms and no ground truth.
- **Novelty is thinner than the table suggests:**
  1. *Per-summary model criticism is the explicit selling point of RNPE.* RNPE (2210.06564, NeurIPS 2022) shows per-summary misspecification probabilities on tasks where specific summaries were corrupted (e.g. the CS task, Fig. 5), and it discusses indeterminacy (Sec. 5.3, App. Fig. 8). PRNPE (2602.18004, Kelly et al., 2026) says its error terms let the modeller "diagnose which summaries are driving the incompatibility". So "fingerprint = π_j" is a re-use, not a new idea. What is new is (a) a *systematic* localisation benchmark (AUROC over many injections) and (b) the market domain.
  2. *The finance finding may be already known.* It is long established that Brock–Hommes-type models struggle with volatility clustering and that ZI models lack order-flow memory. The proposal's own "expected results" are these known facts. A map that confirms them is not a finance contribution unless it shows something unexpected, e.g. regime-dependence or a fact that is reachable but only at implausible θ.
- **Missing related work that a reviewer will expect** (all verified today):
  - Kelly, Warne, Frazier, Nott, Gutmann, Drovandi, *Simulation-based Bayesian inference under model misspecification* (arXiv 2503.12315, 2025): the standard review. Its "no standardised benchmarks" statement should be the motivation for the localisation benchmark.
  - Schmitt, Bürkner, Köthe, Radev, *Detecting Model Misspecification in Amortized Bayesian Inference with Neural Networks: An Extended Investigation* (arXiv 2406.03154, 2024): an MMD-based detection baseline for the "is it misspecified at all" step.
  - Wang, Evans, Nott, *Robust Bayesian methods using amortized simulation-based inference* (arXiv 2504.09475, 2025): prior-data conflict checks plus robust amortised inference. A further diagnostic baseline.
- **Technical mis-description.** Arm (D) is described with "adjustment parameters Γ_j". Per its text, PRNPE (2602.18004) is preconditioning **plus RNPE's spike-and-slab error model**. The Γ adjustment parameters belong to RSNL (2301.13368). So arms C and D give the *same* kind of fingerprint, and arms E (GB-NPE) and F (MMD-robust statistics) give **no per-summary output at all**. The "fingerprint across 4–6 robust arms" is really one mechanism (spike-and-slab), plus a PPC tail-probability control. Either say so honestly or add RSNL (true Γ_j) as a second, independent mechanism.

## Evaluation attack
1. **The ground-truth culprit labels are ill-defined (the core experiment).**
   - GARCH(1,1) contamination does not just "break volatility-clustering summaries". It also changes excess kurtosis, the Hill index, aggregational Gaussianity and the Hurst exponent of |r|. Student-t jumps change the |r| ACFs too.
   - Cross-model injection (Chiarella → Brock–Hommes) has no per-summary labels at all.
   - The AUROC "does F rank the corrupted summaries first" therefore depends on how the labels are chosen, and could be tuned to the desired answer.
   - Required: define culprit labels **operationally and before running the experiment**. For example, label summary j as incompatible if s_j^obs lies outside the model's simulated marginal (or conditional, given the other summaries) support at level α, estimated by large-sample simulation. Also add injections that change **one summary only** by construction, e.g. reshuffling signs to kill leverage only, or a deterministic intraday seasonality.
2. **Pseudo-true θ* differs across arms.**
   - RNPE/PRNPE target the θ* that generates the *compatible* summaries (as stated in 2602.18004 Sec. 4).
   - GB-NPE targets the minimiser of its chosen discrepancy D. NPE has no well-defined target.
   - One "expected summary discrepancy" θ* will favour whichever arm's loss matches it, so the coverage comparison is unfair. Report coverage against each arm's own target, or use predictive metrics only (the proposal already plans this for cross-model injection).
3. **The held-out PPC on window t+1 confounds misspecification with non-stationarity.**
   - Even a correctly specified ABM with time-varying θ fails next-window coverage.
   - "Robust arms restore coverage" may only mean "robust arms are wider".
   - Needed:
     - (a) a **within-window** predictive check (e.g. alternate-block or first-half/second-half split) alongside next-window;
     - (b) a **non-ABM reference** such as GARCH-t / HAR on the same summaries, which shows what coverage an adequate statistical model achieves;
     - (c) report sharpness (interval width, CRPS) together with coverage, so that wide robust posteriors do not win automatically.
4. **Power and the sealed hold-out.**
   - Non-overlapping 250-day S&P windows over 2015–2026 give about 44 windows in total.
   - The 2025–26 sealed hold-out is about **2 daily windows**. That is not a test, and window-level Wilcoxon tests on S&P will be weak.
   - Use shorter daily windows (e.g. 125 days, accepting noisier Hill/Hurst summaries), add more indices (FRED/Yahoo carry several), or lean on the crypto weekly windows for the statistical claims.
5. **Thresholds and aggregation.** "Fingerprint > 0.5 in ≥80% of windows" and the hierarchical Beta model are arbitrary. Pre-register them, and show the maps are stable over a threshold sweep.
6. **Missing baselines.**
   - Per-summary prior- and posterior-predictive p-values (the method-agnostic control) should be an *arm*, not just a control. If it localises as well as RNPE's π_j, the "robust-SBI fingerprint" adds nothing, and the paper must say so.
   - Add Schmitt et al. MMD detection (2406.03154) for the "is it misspecified" step.
   - ABC-SMC with Wasserstein distance and SMD are fine as calibration baselines.
7. **Leakage.** The safeguards are reasonable: simulators never see real data, and choices are frozen after E1–E2. But the 2015–2016 dev slice and the 2020 slice are also inside the rolling evaluation period. Exclude them from reported E3 numbers.
8. **Transaction costs** are not applicable (no trading). Correctly noted.

## Feasibility attack
1. **Data (checked today with curl):**
   - FRED SP500 works, but the CSV starts **2016-12-12**. The planned 2015–2016 dev slice and earlier history therefore need the unofficial Yahoo chart API. It currently returns 200 with data, but it can break without notice and its terms restrict redistribution. Mitigation: cache the data once, early.
   - Binance futures **bookTicker is available only about 2023-06 → 2024-03-30**. Checked: 2023-06-01 and 2024-01-15 return 200; 2023-05-15, 2024-03-31, 2024-06-30 and all of 2025 return 404; 2020–2022 also 404. Spread summaries therefore cover about 10 months of one calm-ish regime, so the "regime stability" claims cannot cover LOB summaries.
   - Spot 1s klines and spot trades for 2026-11-01 return 200.
   - The RNPE and robust-sbi GitHub repos return 200.
2. **The LOB models have no matching equity data.**
   - PGPS and ZI are intraday LOB models, but free intraday equity LOB data is unavailable (LOBSTER dropped, FI-2010 pre-normalised).
   - Crypto trades 24/7, so the "intraday volatility U-shape" summary is ill-defined there.
   - The LOB half of the study is therefore crypto-only, with spread data for about 10 months. Either drop the U-shape summary for crypto or restrict LOB models to trade/kline summaries and say so.
3. **Compute is underestimated.**
   - E2 alone is 4 ABMs × 4 injections × 3 severities × 200 observations = 9,600 posterior fits per arm.
   - RNPE/PRNPE need MCMC per observation, at the proposal's own estimate of 1–5 min each. At ~3 min that is ≈480 CPU-hours per spike-and-slab arm, ≈960 for both, before E3.
   - GB-NPE needs a trained amortised cost network per ABM.
   - Event-driven LOB simulators (PGPS, ZI) with variable-size books are hard to vectorise in JAX. "10^6 simulations in 1–2 GPU-days" is optimistic for a first JAX LOB implementation.
4. **Scope versus profile.** The plan is solo, seven months, with a first Bayesian-workflow ramp-up in month 1. It covers 4 ABMs (two of them LOB, written from scratch in JAX), 6 arms (two to be reimplemented), 3 markets, and SBC, coverage, AUROC, hierarchical aggregation and regime analysis. That is two papers' worth of engineering.
   - The MCMC/SBC/flows theory is learnable for this profile.
   - The breadth is not doable in the time.
   - A realistic MVP: Brock–Hommes + extended Chiarella (daily) on S&P 500 + BTC daily; arms NPE, noise-NPE, RNPE, RSNL (an independent Γ mechanism), and the PPC-p-value baseline; GB-NPE optional.
   - The LOB models become an appendix or a follow-up.
5. **Timeline / venue.**
   - ICAIF 2027 (~Aug) is reachable with the MVP; the scoop-insurance preprint at month 4 is sensible.
   - NeurIPS 2027 main track (~mid-May) is **not** realistic: no method contribution, and the timeline puts E2 on the LOB models in month 4. Drop it as a target, or keep only a workshop fallback.

## Score & recommendation
- **ICAIF 2027:** 5/10, **Weak reject** as written. It would become Weak accept with the changes below. It fills a real, explicitly stated gap and is cheap on data, but the core validation is not well defined and the real-data claims cannot separate misspecification from drift.
- **NeurIPS 2027 main track:** 3/10, Reject (application of existing estimators; no method contribution).

| Criterion | Reviewer view |
|---|---|
| Novelty | Medium-low: domain transfer plus a localisation benchmark. Per-summary criticism is RNPE's own pitch. |
| Soundness of evaluation | Weak as written (label definition, θ* mismatch, non-stationarity confound, ~2-window hold-out). |
| Feasibility | Data OK for daily; LOB data thin. Scope too large for solo, 7 months. |
| Significance | Niche but real (ABM practitioners, robust-SBI community, where benchmarks are missing per 2503.12315). |

## Required changes (ranked)
1. **Make the ground-truth validation well defined.**
   - Pre-register operational per-summary incompatibility labels: s_j^obs outside the simulated marginal/conditional support at level α.
   - Add single-summary injections.
   - Compare RNPE π_j against a plain per-summary PPC p-value baseline and against RSNL Γ_j, so the fingerprint is compared across *different* mechanisms. Fix the arm-D description: PRNPE uses RNPE's spike-and-slab, not Γ.
   - Evaluate coverage against each arm's own pseudo-true target, or predictively.
2. **Separate misspecification from non-stationarity on real data.**
   - Add a within-window predictive check and a GARCH-t/HAR adequacy reference.
   - Report sharpness (CRPS, width) alongside coverage.
   - Enlarge the sealed hold-out beyond ~2 daily S&P windows: shorter windows, more indices, or crypto as the main statistical test bed.
3. **Cut scope to a feasible MVP.**
   - Brock–Hommes + Chiarella (daily) on S&P 500 (cache Yahoo history now; FRED starts 2016-12) and BTC/ETH.
   - Arms: NPE, noise-NPE, RNPE, RSNL, PPC baseline; GB-NPE optional.
   - Move PGPS/ZI to an appendix restricted to trade/kline summaries, since bookTicker exists only about 2023-06 to 2024-03.
   - Drop the crypto U-shape summary.
   - Target ICAIF 2027 only, and cite 2503.12315, 2406.03154 and 2504.09475.

## Author response

**Novelty attack**
- *Per-summary criticism is RNPE's pitch; PRNPE also claims diagnosis.* **Accepted** — changed the title, pitch, Contribution type, Gap and Scores. The contribution is now framed as a systematic ground-truth localisation benchmark across mechanisms, plus the market domain, not as a new "fingerprint" idea. Novelty is justified as "medium, low end".
- *The finance finding may already be known (BH clustering, ZI memory).* **Accepted** — changed Problem & motivation and Expected results. The known gaps now serve as pipeline checks. The claimed finance contribution is regime-dependence, and facts reachable only at boundary θ.
- *Missing related work: 2503.12315, 2406.03154, 2504.09475.* **Accepted** — all three verified with `lit.py verify` (2026-12-13) and added to related_work.md (§3), references.bib, Gap, Novelty delta and the reading list. 2503.12315's statement that benchmarks are missing now motivates the paper. 2406.03154 and 2504.09475 form the global detection/conflict gate (arm F).
- *Arm D mis-described: PRNPE uses spike-and-slab, Γ belongs to RSNL; GB-NPE and MMD statistics give no per-summary output.* **Accepted** — confirmed with `lit.py text 2602.18004`, which says it "precondition[s] simulations… then fit[s]" RNPE with spike-and-slab. Changes:
  - PRNPE is now a variant of the RNPE arm.
  - RSNL (2301.13368) is the independent Γ_j arm (D).
  - GB-NPE is optional and used for calibration only.
  - Huang et al.'s MMD statistics are dropped from the arms.
  - The Gap and related_work.md text are fixed.

**Evaluation attack**
1. *Ill-defined culprit labels.* **Accepted** — changed Proposed approach. Labels are now operational and pre-registered: marginal and conditional (QRF) 1−α support of m's prior-predictive simulations, with an α sweep, committed before E2. They are independent of the injection, so cross-model data now has labels. Two single-summary injections were added: sign permutation within volatility buckets, and volatility rescaling. Extra flagged summaries are reported.
2. *θ\* differs across arms.* **Accepted** — the primary metric is now arm-neutral predictive CRPS / energy score. Coverage is reported against each arm's own target. NPE is scored predictively only.
3. *Next-window PPC confounds drift.* **Accepted** — added three things to E3: a within-window alternate-block check, a GARCH-t/HAR-RV adequacy reference on the same summaries, and sharpness (width, CRPS, energy score) reported with coverage. **Partially addressable only:** drift can be bounded by these contrasts, not removed. This is stated in the Scores (Risk 3→2).
4. *Power / ~2-window sealed hold-out.* **Accepted** — changed E3 and Data:
   - 125-day windows over 2000–2026 on S&P 500 plus 3–4 indices;
   - crypto weekly 1-minute windows (Chiarella) as the main statistical test bed, with ~200 sealed hold-out weekly windows.
   - Caveat: the daily equity hold-out is still small (~4 windows per index). Equity claims are therefore descriptive. The extra Yahoo index tickers are marked [unverified] until cached in M1.
5. *Arbitrary thresholds / Beta aggregation.* **Accepted** — the hierarchical Beta model is dropped. Thresholds are pre-registered, and maps are shown over a sweep (0.3–0.9; 50–95%).
6. *Missing baselines.* **Accepted** — per-summary prior- and posterior-predictive p-values are now a full arm (E). (C)/(D) vs (E) is the key test, and failure mode (b) says plainly that if p-values match, robust-SBI adds nothing to localisation. The Schmitt MMD detector was added as a gate. Wasserstein ABC-SMC is kept. The SMD baseline was dropped for length.
7. *Dev slices inside the evaluation period.* **Accepted** — the 2015–16 and 2020 dev slices are excluded from reported E3 numbers.
8. *Transaction costs.* No change needed (agreed: N/A).

**Feasibility attack**
1. *FRED starts 2016-12; bookTicker only ~2023-06→2024-03.* **Accepted** — the Data section was corrected:
   - The earlier claim ("last 10 years", bookTicker "exists for 2024… 404 Nov 2026") was incomplete. The reviewer's dates are now used.
   - Yahoo is cached in M1.
   - bookTicker is used only in the PGPS/ZI appendix, with no regime claims.
2. *LOB models have no matching equity data; U-shape ill-defined for crypto.* **Accepted** — PGPS/ZI moved to an appendix with trade/kline summaries. The U-shape summary was dropped. FI-2010 and LOBSTER were removed.
3. *Compute underestimated.* **Accepted** — recomputed in Compute & timeline:
   - E2 is reduced to 2 ABMs × 5 injections × 3 severities. That gives ≈150 CPU-h for RNPE (100 obs/cell), a similar amount for PRNPE, and ≈225 CPU-h for RSNL (30 obs/cell, ~15 min each).
   - E3 is ≈400–600 CPU-h.
   - The total is ~1,000 CPU-h (~5–6 days on 8 cores).
   - The RSNL per-observation time is my estimate [unverified until M3].
4. *Scope too large for solo, 7 months.* **Accepted** — adopted the reviewer's MVP: BH + Chiarella daily; NPE, noise-NPE, RNPE (+PRNPE variant), RSNL and the p-value arm; GB-NPE optional; LOB models in an appendix.
5. *NeurIPS 2027 main track unrealistic.* **Accepted** — dropped. ICAIF 2027 is the only primary target. The fallback is KDD 2028 ADS cycle 1 or a NeurIPS workshop.

**Score:** 26.0 → 25.0/37.5 (Novelty 3, Significance 3, Feasibility 4, Venue 4, Risk 2, Time 4).
