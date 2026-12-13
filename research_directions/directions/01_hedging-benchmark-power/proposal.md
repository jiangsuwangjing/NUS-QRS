# Hedging Reality Check: A Rebuildable Multi-Regime Benchmark and Power Design for Deep vs Classical Option Hedging

**One-line pitch:** A rebuildable real-quote hedging benchmark (Deribit BTC 2021–26, ETH 2024–26, SPX 2010–23, all from free sources) on which tuned Whalley–Wilmott/no-trade-band rules and the published deep/RL hedgers with released code are tested *jointly* on one pre-registered expected-shortfall hypothesis, plus an empirical power *design table* ("how many independent weeks at tenor T and frequency Δ are needed to detect a δ% ES gain").

**Area(s):** Derivatives (deep/RL hedging) + statistics (multiple testing, bootstrap inference, power)
**Contribution type:** (d) benchmark + (f) evaluation protocol / power design. No new hedger.

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027** (primary). 2027 TBA, expect ~early Aug 2027 (2026: 2 Aug, extended to 9 Aug).
- **KDD 2028 D&B cycle 1** (expect ~late Jul 2027) or **NeurIPS 2027 D&B** (TBA, expect ~May 2027) *only if* OptionsDX confirms a redistribution-compatible licence in writing.

## Problem & motivation
**Finance.** Evidence on whether a learned policy should replace a Whalley–Wilmott (WW) band hedger is inconclusive. On Deribit BTC no deep hedger beat WW after costs (Kumar, 2608.29025), with 16 independent sampled test days. A distributional TD3 market-maker agent on SPX (Chen, Cheng, Hull, Li, Poulos, Shi, Veneris & Wang, 2611.10956) cuts CVaR₉₅ by 3.1% over six test years, but the calendar-block CI includes zero and the authors say the evidence rests on one test path. Here the cause is a *small effect*, not a short window. Other studies use ~17-year windows with Sharpe/IR metrics (2510.09247) or report P&L std (2611.32790). The literature thus mixes window lengths, products and metrics; each paper tests one method against one or two baselines, and none says how much data a given ES gain needs.

**ML.** Many methods, few independent test periods, heavy-tailed dependent losses and a tail functional (ES) that is not a mean. Kazak & Pohlmeier (2019) showed OOS portfolio horse races are often under-powered; we study the question for hedging (ES targets, overlapping episodes, a zoo of learned policies).

## Gap in the literature
- **Kumar (2608.29025):** BTC, 3 deep configurations vs BS-delta/Leland/WW at 5 bps, one window, pairwise bootstrap; no joint test, power design or release.
- **Chen et al. (2611.10956):** a *market-maker inventory* problem (stochastic client arrivals, an option book, an empirical replay environment on SPX 1996–2017). It is not single-option episodic hedging, so its agent is **not** a zoo member. It is the clearest small-effect, long-path case.
- **Bracha, Sakowski & Michańków (2510.09247):** ~17 years walk-forward on ATM SPX calls vs BS delta with costs; Sharpe/IR, not ES; no joint test. Long windows already exist.
- **FNUG, Conformal Trust Control (ICAIF 2026):** SPX quotes, block-bootstrap/Holm inference for their own method only; no WW/band baselines or benchmark.
- **Neagu et al. (2504.05521):** an eight-algorithm horse race, simulated paths only.
- **Kazak & Pohlmeier (IJF 2019):** power of OOS portfolio-performance tests. This is the precedent for our power question, but for Sharpe/variance comparisons of portfolios, not ES of hedged P&L under overlapping episodes.
- **Hashimoto et al. (2608.20842):** generator choice can reorder deep hedgers on real data, so a common pre-training simulator must be reported as a design choice.

**Missing:** (i) a rebuildable real-quote hedging benchmark spanning several regimes and two asset classes; (ii) a joint, data-snooping-controlled ES test of published hedgers against a *tuned* cost-aware classical rule; (iii) an empirical power design table for ES hedging claims; (iv) a like-for-like audit of the published claims that report ES/CVaR.

## Proposed approach
**Episodes.** A short option (call/put; moneyness 0.9–1.1; tenors 7/30 days) entered at **mid** plus half-spread, hedged at frequency Δ (daily in the primary analysis) to expiry, settled at the delivery price. Hedge instruments: BTC/ETH perpetual; for SPX, **SPY** with dividends and an SPX/SPY tracking-error term (ES futures intraday is not free). Loss L_h,i = −(hedged USD P&L). Inverse Deribit options are converted to USD, unit-tested against the Alexander–Chen–Imeraj formulas (2107.12041).

**Costs.** Hedge-leg κ ∈ {1, 5, 10, 25} bps for crypto. SPY κ is calibrated to observed half-spreads. Option-leg spreads come from **one spread model in all BTC periods** (calibrated on Tardis first-of-month quotes), so costs do not change at the OptionsDX→Deribit-API boundary; observed bid/ask is a robustness check, and a boundary dummy a covariate.

**Zoo (scoped down).** Classical, tuned on validation only: BS delta, fixed band, **WW** (λ tuned), Leland. Learned, **only methods with released code**: deep-hedging FFN and NTBN (pfhedge), TD3 delta-residual (2605.21696), PPO framework (2512.12420), and the Ruf–Wang linear regression (trivial to implement). WW-anchored NTBN (2603.29994) and the LSTM ensemble (2603.10137) are stretch goals. Each learned hedger runs under **(a) its own published training protocol** and **(b) a common protocol** (GJR-GARCH pre-train on pre-test data, then fine-tune on earlier real windows). Both are reported (2608.20842). Walk-forward: train ≤ t₀ − gap, validate 3 months, test.

**Pre-registered primary hypothesis (one).** BTC; 7-day ATM short straddle entered each Friday (non-overlapping weekly episodes); daily hedging; κ = 5 bps; target ES₉₀ of episode loss. H₀: no zoo hedger (common protocol) has lower ES₉₀ than tuned WW over the pooled BTC test weeks. Everything else is **labelled exploratory** (Holm-adjusted). Hypothesis, windows and seeds are committed before any test run.

**ES test (replaces the fixed-threshold RU score).** The estimand is θ_k = ES_α(L_0) − ES_α(L_k). We estimate it by the plug-in (RU-minimised, i.e. empirical) ES of each hedger, **re-estimating each hedger's own VaR inside every bootstrap resample**. A paired stationary bootstrap over calendar weeks keeps the cross-hedger dependence. Joint inference uses Romano–Wolf StepM on studentised θ̂_k, which, unlike SPA, does not need a mean structure. SPA/RC and the MCS are kept only for mean-type scores (mean P&L, mean-variance). Fissler–Ziegel (VaR, ES) scores such as FZ0 (Fissler & Ziegel 2016; Patton, Ziegel & Chen 2019) rank *forecasts of one target variable*, whereas each hedger here creates a different loss variable; FZ0 is used only in a secondary check of each hedger's own validation-period (VaR, ES) forecast. **Size check:** before any real test, simulate hedgers with equal ES but different variance and tail co-movement and report StepM's empirical size at the primary sample size.

**Effective sample, reported up front.** For each window: raw episodes, independent calendar blocks (weeks for 7-day, months for 30-day tenors), and expected ES-tail observations (blocks × (1−α)). Pooled BTC 2021-06→2026-12 gives roughly 230–260 non-overlapping weeks after gaps, i.e. ~25 tail weeks at ES₉₀. 30-day tenors give ~60 blocks and are reported descriptively only.

**Power design table (empirical alternatives).** No injected noise: alternatives are real hedger pairs with a known full-sample ES gap (WW vs BS delta; tuned WW vs WW with λ mis-set by factors of 2 and 4; NTBN vs FFN), so co-movement in crashes is preserved:
1. Compute the full-sample gap δ_pair.
2. Subsample M weeks (M = 26…260) by stationary block bootstrap and rerun the primary test with the full zoo present.
3. Record rejection rates, and fit power(M; δ, T, Δ). Sensitivity: weaken pair correlation via mis-aligned weeks; block length ½×/2×.

Output: a **design table** of required independent weeks for δ ∈ {5, 10, 20}%, T ∈ {7, 30} days, Δ ∈ {daily, 30-min (paid tier, BTC 2021–24)}: a planning tool, not a "surprise".

**Audit (restricted, one by one).** Only studies that report CVaR/ES of hedged P&L are audited: Kumar (2608.29025) and Chen et al. (2611.10956), plus any of FNUG, 2504.06208 and Mikkilä & Kanniainen (QF 2022) that report ES with dispersion (to be checked when read). Each MDE uses **that paper's own reported dispersion and block count**, tabulated with product, metric, test length and effect. Studies reporting other metrics (2510.09247: Sharpe/IR; 2611.32790: P&L std) are listed as "not mappable".

**"When" map (exploratory, descriptive).** Regress weekly θ̂ on realised vol, DVOL/VIX, spread, moneyness, κ and the data-source dummy, with HAC errors. Window names are hindsight labels, not tested categories.

**Release.** Rebuild scripts, fixed splits, hedger wrappers, testing library, hashes of derived files; no raw vendor data.

## Why this should work
- WW is near-optimal under proportional costs in small-cost asymptotics (Whalley & Wilmott 1997) and was unbeaten on BTC (Kumar): a strong, honest benchmark.
- Re-estimating VaR inside each resample and using StepM targets the ES difference itself; the size simulation checks this first.
- Real hedger pairs, not an assumed noise model, set the power. ~250 independent weekly blocks (vs ~60 for 30-day tenors) make the design table informative rather than foregone.
- All inference components are standard (e.g. the `arch` package, to be checked); the risk is data and engineering.

## Novelty delta
| Dimension | Kumar 2608.29025 | Chen et al. 2611.10956 | Bracha et al. 2510.09247 | FNUG (ICAIF 2026) | Kazak & Pohlmeier (IJF 2019) | **This work** |
|---|---|---|---|---|---|---|
| Task | BTC single-option hedging | SPX market-maker book | SPX ATM-call hedging | SPX delta-vega | portfolio horse races | BTC/ETH/SPX single-option hedging |
| Test length | 16 sampled days | 6 years, one path | ~17 years | 2018–25 | n/a | ~250 BTC weeks + SPX 2010–23 |
| Tuned cost-aware classical baselines | WW, Leland (5 bps) | hedge-ratio rules, no-trade band | BS delta | delta-vega | n/a | WW, Leland, band, delta, tuned walk-forward |
| Joint test across published hedgers | no | no | no | Holm, own method | n/a | StepM on ES differences |
| Power analysis | no | no | no | no | yes (Sharpe/variance, portfolios) | yes (ES, hedging, empirical alternatives) |
| Release | no | no | no | no | n/a | scripts + hashes |

## Data
Checked 2026-12-12; re-checked 2026-12-13 where noted.

| Dataset | Use | Status | Licence / cost |
|---|---|---|---|
| **Deribit history API** (`history.deribit.com/api/v2/public/get_last_trades_by_currency_and_time`) | BTC/ETH option trades (mark, mark IV, index); daily marks Nov 2024→ | Trades only from ~2024-11-21; **rolling ~2-year retention → download in Dec 2026** | Free; API terms; scripts only |
| Deribit delivery prices, chart data, DVOL | Settlement, perpetual, regime label | Back to ~2019; DVOL from ~mid-2021 | Free |
| **OptionsDX BTC Option Chains [Deribit]** ([product](https://www.optionsdx.com/product/btc-option-chains/)) | Daily BTC chains with bid/ask, mark IV and Greeks, **2021-06→2024-09** | Re-checked 2026-12-13 via the shop's public Store API (plain curl gets 406): 40 periods; **End-of-Day priced 0**, 30-min 500 cents/month. **Licence not stated**; written request in week 1 | Free EOD (account); ~$65 for 30-min Sep 2023–Sep 2024 if Kumar's intraday setting is replicated |
| **OptionsDX SPX Option Chains** ([product](https://www.optionsdx.com/product/spx-option-chain/)) | SPX chains 2010–2023 | 2010–2023; EOD free per 2026-12-12 check; licence unstated | Free EOD (assumed non-redistributable) |
| SPY daily prices + dividends (Yahoo chart endpoint, unofficial) | Tradable SPX hedge instrument | Endpoint returned SPY JSON 2026-12-13 | Free; unofficial |
| **Tardis.dev Deribit** first-of-month `options_chain`/`quotes` | Option-leg spread model for all BTC periods; OptionsDX cross-check | First-of-month free (206); other days 401; 429 throttling → scripted retries | Free first-of-month |
| Cboe VIX history | SPX covariate | OK | Free |
| OptionMetrics [WRDS] | Optional SPX cross-check | Not needed | [WRDS] |

**Fallback if OptionsDX is unusable:** BTC = Tardis first-of-month days (2021–24) plus Deribit history (Nov 2024→, ~110 weeks); the primary hypothesis is restricted to Nov 2024→; SPX needs WRDS or is dropped.

**Regime windows (descriptive labels, fixed before testing).** BTC: 2021-H2, 2022-H1, 2022-H2, 2023, 2024-Q1–Q3, 2025, 2026. ETH: 2025, 2026. SPX: 2011, 2015–16, 2018, 2020, 2022, 2023. Each window has a 3-month validation period and a gap equal to the longest tenor. Oct–Nov 2024 is a buffer.

## Experiments & evaluation
- **Primary:** the pre-registered BTC 7-day ES₉₀ StepM test vs tuned WW (common protocol), with the size simulation reported first.
- **Exploratory (Holm-adjusted):** everything else listed above (ES₉₅, mean-type scores, 30-day tenors, κ grid, ETH, SPX, protocols, spreads, boundary).
- **Baselines:** 4 tuned classical rules; untuned BS delta floor.
- **Kumar check (honest scope):** rerun Kumar's setting (Sep 2023–Dec 2024, 5 bps) on the 16 first-of-month days vs all available days at *daily* frequency. This is not an exact replication of his hourly setting unless the 30-min tier (~$65) is bought; the paper will say which was done.
- **Leakage safeguards:** surfaces only from quotes at or before decision time; no vendor-smoothed surfaces as features; calibration and hyper-parameters fixed pre-test; one-tenor gap; 5 seeds, seed variance counted as noise.

## Expected results & what would count as failure
- **Expected:** at κ ≥ 5 bps, no learned hedger beats tuned WW on BTC ES₉₀. Own-protocol and common-protocol rankings differ for at least one hedger. The design table shows that detecting a 10% ES gain needs on the order of 100+ independent weeks of 7-day episodes, which is achievable only with the multi-year daily BTC data assembled here, and of the two audited ES studies at least one is below its MDE.
- **Also publishable:** a learned hedger surviving StepM.
- **Failure:** (a) the size simulation shows the ES-StepM test cannot hold size at the available sample (then only mean-type scores are tested, and the paper is weaker); (b) the pipeline cannot reproduce plausible P&L (inverse conventions, OptionsDX quality); (c) released-code hedgers cannot reproduce their own papers' numbers; (d) OptionsDX becomes unusable and the fallback leaves too few weeks.

## Risks & mitigations
| Risk | Mitigation |
|---|---|
| Deribit Nov–Dec 2024 rolls off | Download in Dec 2026; checksum |
| OptionsDX licence/withdrawal | Written licence request in week 1; download all EOD months now; fallback above; D&B tracks only if a licence is confirmed |
| "So what": large MDE is arithmetic | Lead with the design table and the joint ES test, not a "surprise"; 7-day weekly blocks give a non-trivial range |
| Benchmark itself data-snoops | One pre-registered primary hypothesis |
| Zoo called a strawman | Released code, own + common protocol, fidelity reproduction first |
| Scoop (Kumar/Chen et al. extend) | Power design + joint test exceed a multi-window extension; preprint ~month 6 |

## Compute & timeline
Compute: ~9 hedgers × ~15 windows × 5 seeds × 2 protocols of small models: ~2 GPU-weeks; bootstrap on CPU; <50 GB.

| Month | Milestone |
|---|---|
| Dec 2026 | **Deribit history download**, OptionsDX EOD BTC+SPX download, licence email |
| Jan 2027 | Tardis first-of-month pull; schemas; inverse P&L unit tests; spread model |
| Feb | Episode generator; classical hedgers with walk-forward tuning; effective-sample table |
| Mar | Testing library; ES-StepM size simulation; **classical-pair power design table → first submittable-shape result** |
| Apr | Port pfhedge FFN/NTBN, 2605.21696, 2512.12420; fidelity reproductions |
| May | Ruf–Wang; common-protocol runs; stretch hedgers if time allows |
| Jun | Primary test; exploratory tests; audit table; preprint |
| Jul | Robustness; package; write paper |
| Aug | Submit to ICAIF 2027 |

## Skills to learn + reading list
Skills: stationary bootstrap, StepM/SPA/MCS, power under dependence, ES estimation, inverse option P&L.

1. Buehler, Gonon, Teichmann & Wood, "Deep hedging", Quantitative Finance 2019.
2. Whalley & Wilmott, Mathematical Finance 1997; Leland, Journal of Finance 1985.
3. Kumar 2608.29025; Chen et al. 2611.10956; Bracha et al. 2510.09247; Ruf & Wang, JBES 2021.
4. Politis & Romano, "The Stationary Bootstrap", JASA 1994.
5. Romano & Wolf, Econometrica 2005; Hansen, JBES 2005; Hansen, Lunde & Nason, Econometrica 2011.
6. Kazak & Pohlmeier, "Testing out-of-sample portfolio performance", IJF 2019.
7. Fissler & Ziegel, Annals of Statistics 2016; Patton, Ziegel & Chen, J. Econometrics 2019.
8. Hashimoto et al. 2608.20842; Imaki et al., NTBN (JFDS 2023) and pfhedge.

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 3 | No hedging benchmark, joint ES test or ES power design exists; but power-of-OOS-tests has precedent (Kazak & Pohlmeier) and every component is standard ("novelty: medium"). |
| Significance | 3 | Could set the evaluation standard for an active ICAIF sub-field; headline is now a design table, not a surprise. |
| Feasibility (×1.5) | 4 | Zoo cut to released-code hedgers; OptionsDX EOD pricing re-confirmed; licence and Deribit retention remain open but have a fallback. |
| Venue fit | 3 | ICAIF fits well; D&B tracks are unrealistic unless the licence is confirmed. |
| Risk (higher = lower) | 3 | ES-test size and the vendor licence are real risks; the pre-registration and size simulation mitigate them. |
| Time to first result | 4 | Classical-pair power table on real data by ~Mar 2027. |
| **Weighted total** | **3×2 + 3 + 4×1.5 + 3 + 3 + 4 = 25.0 / 37.5** | |

Pre-review score: 26.0 → post-review: 25.0. Venue fit drops 4→3 because the D&B tracks depend on an unconfirmed licence. Novelty stays at 3 but is now explicitly credited to Kazak & Pohlmeier. The fixes lower execution risk but remove the "striking under-powered literature" headline.
