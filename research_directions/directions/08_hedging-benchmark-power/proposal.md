# Hedging Reality Check: A Rebuildable Multi-Regime Benchmark and Power Analysis for Deep vs Classical Option Hedging

**One-line pitch:** An open, rebuildable real-quote hedging benchmark (Deribit BTC/ETH 2021–2026 plus SPX 2010–2023, all from free sources) on which tuned Whalley–Wilmott/no-trade-band rules and about 8 published deep/RL hedgers are tested *jointly* (Hansen SPA, Romano–Wolf StepM, model confidence set). A block-bootstrap power analysis reports how many independent test months are needed to detect a 5/10/20% CVaR improvement, and this curve is used to audit the test-sample sizes in the published real-data hedging literature.

**Area(s):** Derivatives (deep hedging, RL hedging) + statistics/methods (multiple testing, bootstrap inference)
**Contribution type:** (d) dataset/benchmark + (f) evaluation / negative-result audit. No new hedger is proposed.

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027** (primary; the deep-hedging literature clusters there, e.g. FNUG and Conformal Trust Control at ICAIF 2026). 2027 TBA, expect ~early August 2027 (ICAIF 2026 deadline was 2 Aug, extended to 9 Aug 2026, per the 01 deep dive).
- **NeurIPS 2027 Datasets & Benchmarks track** (stretch, if the power result is striking and the rebuild pipeline is clean). 2027 TBA, expect ~May 2027 (neurips.cc/Conferences/2027 returned 404 on 2026-12-12).
- **KDD 2027 Datasets & Benchmarks track, cycle 2:** abstract **18 Jan 2027**, paper **25 Jan 2027** (AoE; verified 2026-12-12 on kdd2027.kdd.org, the D&B call lists the same two cycles as the research track). Too early. **KDD 2028 cycle 1** (expect ~late July 2027, by analogy with KDD 2027 cycle 1 = 26 Jul 2026) is the realistic KDD target.

## Problem & motivation
**Finance.** A desk that sells options must decide whether to replace its rule-based delta hedger (often a Whalley–Wilmott band) by a learned policy. The published evidence cannot support that decision. On real Deribit BTC options, no deep hedger beat Whalley–Wilmott (WW) after costs, and the WW edge vanished in a calmer period (Kumar, 2608.29025); that study's test window (Sep 2023–Dec 2024) had 11,546 episodes but only 16 independent sampled days, because free Deribit data gives one day per month, and the author attributes the non-significant P&L and CVaR differences to exactly this small effective sample. Most strikingly, a distributional TD3 agent trained on SPX history 1996–2017 cuts CVaR₉₅ by 3.1% vs delta over a six-year test (2018–23), yet the 63-day calendar-block bootstrap CI [−2.1, +8.1] includes zero and the authors note the evidence rests on a single test path (Chen, Cheng, Hull & Li, 2611.10956, Nov 2026). On SPX, PPO also halves P&L standard deviation but the mean difference is not significant (2611.32790); a practical RL framework "stops short of claiming formal dominance" (2512.12420); a TD3 "delta haircut" fails in 2022 (2605.21696). Each paper uses a different data window, cost model and baseline, and each tests its own method against one or two baselines. Nobody knows how much data is needed to tell a 10% CVaR gain from noise, so nobody knows which claims are under-powered.

**ML.** This is the hedging version of a general ML evaluation problem: many methods, few independent test periods, heavy-tailed and serially dependent losses, and tail-risk metrics (CVaR) that are not plain means. Benchmarks with data-snooping control and explicit power analysis are rare in sequential decision making. A clean protocol, with SPA over a model zoo and a minimum-detectable-effect (MDE) curve, transfers to RL for trading, execution and inventory control.

## Gap in the literature
- **Kumar (2608.29025)**: Deribit BTC, 3 deep-hedging configurations vs BS-delta, Leland and WW at 5 bps, day-blocked bootstrap, regime conditioning. One underlying, one test window (Sep 2023–Dec 2024, 16 sampled days), no ETH, no joint test, no power analysis, no released benchmark. The author asks for multiple independent regime windows.
- **FNUG (ICAIF 2026)** and **Conformal Trust Control (ICAIF 2026)**: SPX real quotes, paired moving-block bootstrap with Holm correction, but for *their own* method against delta-vega or a fallback policy. No WW/no-trade-band baselines, not a reusable benchmark.
- **Chen, Cheng, Hull & Li (2611.10956, Nov 2026)**: empirical-replay RL on SPX 1996–2017, tested 2018–23 against delta, tuned hedge-ratio rules (including a no-trade band) and the same agent trained in GBM/SABR/hybrid simulators; window-clustered and calendar-block bootstrap. The closest new paper: one agent, one test path, one asset; no joint test across published hedgers, no power analysis, no benchmark release. Its own conclusion (gain not distinguishable from zero after six years) is the strongest motivation for the MDE curve.
- **Neagu, Godin & Kosseim (2504.05521)** and **Huang & Lawryshyn (JRFM 2025)**: many-algorithm horse races, but on simulated paths.
- **François et al. (2407.14736)**: asks a pairwise question (deep hedging vs delta) about statistical arbitrage.
- **Ruf & Wang (JBES 2021)**: real S&P 500 / Euro Stoxx data, shows linear regressions match neural hedgers on one-step hedging error; frictionless, no dynamic cost-aware hedging, no crypto.
- **Meta-evaluation outside hedging** (Alpha Readiness Level, SSRN 2026; anytime-valid promotion tests, ICAIF 2026; spurious predictability audit 2604.15531): trading strategies or signals, never option hedging with CVaR.

**Missing:** (i) a rebuildable real-quote hedging benchmark with ≥6 independent regime windows and more than one asset class; (ii) a family-wise, data-snooping-robust test across all published hedgers against a *tuned* cost-aware classical rule; (iii) a power/MDE analysis for CVaR-type hedging claims, and a retrospective audit of published test-sample sizes against it; (iv) a "when" map over cost level, moneyness, tenor and regime.

## Proposed approach
**Episodes.** An episode is a short option position (calls and puts; moneyness buckets 0.9/0.95/1.0/1.05/1.1; tenors 7, 14 and 30 days) opened at a quoted price and hedged in the underlying (BTC/ETH perpetual or the SPX index proxy) at hedge frequency Δ (daily for EOD data; hourly or 30-min for the intraday tier) until expiry, settled at the exchange delivery price. Loss L_h,i = −(hedged P&L of hedger h on episode i), in USD. Coin-margined (inverse) Deribit options are converted to USD P&L at the index price; we document this convention because it changes the hedge ratio.

**Costs.** Proportional cost κ·|Δposition|·S on the hedge instrument on a grid κ ∈ {1, 5, 10, 25} bps, plus the observed option half-spread at entry. The grid lets the benchmark map *when* learned hedgers win.

**Hedgers (the zoo).**
- Classical, each with its free parameters tuned on the validation window only: BS delta (fixed rebalancing); fixed-bandwidth delta; **Whalley–Wilmott band** (risk-aversion λ tuned); **Leland** volatility-adjusted delta.
- Learned, from published papers with code where possible: deep hedging FFN (Buehler et al. 2019); LSTM CVaR hedger (Kumar's setup); No-Transaction Band Network (Imaki et al.; pfhedge); WW-anchored NTBN (2603.29994); Ruf–Wang linear regression hedge (JBES 2021); TD3 delta-residual (2605.21696, code released); PPO practical framework (2512.12420, code released); uncertainty-aware LSTM ensemble (2603.10137). About 8 learned, 4 classical, 12 in all.
- Training protocol, fixed for every learned hedger: pre-train on simulated paths from a GJR-GARCH model calibrated on data *before* the test window, then fine-tune on real episodes from earlier windows. Walk-forward: train ≤ t₀ − gap, validate on the next 3 months, test on the window.

**Score that makes CVaR testable.** CVaR is not a mean, so SPA cannot use it directly. We use the Rockafellar–Uryasev form: CVaR_α(L) = min_c { c + E[(L−c)⁺]/(1−α) }. Fix c* = VaR_α of the benchmark's validation losses, define the per-episode score s_h,i = c* + (L_h,i − c*)⁺/(1−α), and test means of s. Mean s is an upper bound on CVaR and is tight at c = VaR; we also report results with c re-estimated per hedger as a robustness check. Mean-variance and mean P&L scores are run in parallel.

**Joint tests.** Episodes overlap in calendar time, so we aggregate scores to calendar days (or weeks) d_k,t = s̄_0,t − s̄_k,t (benchmark 0 = tuned WW) and use the stationary bootstrap (Politis–Romano) with an automatically chosen block length.
- H₀ (SPA, Hansen 2005; White's Reality Check as the conservative variant): max_k E[d_k,t] ≤ 0, i.e. no hedger beats tuned WW.
- Romano–Wolf StepM to name which hedgers beat WW with family-wise error control.
- Model confidence set (Hansen, Lunde & Nason 2011) for the set of best hedgers per window.

**Power and MDE.** For a target relative CVaR improvement δ ∈ {5%, 10%, 20%} and a test length of M months:
1. Take the benchmark's daily score series from all windows.
2. Build an alternative hedger with a known effect: shrink the benchmark's tail excess, L′ = L − δ'·(L − c*)⁺, with δ' set so the CVaR gain is exactly δ. Add independent noise with the empirical variance of real hedger differentials, so the alternative is no easier to detect than real hedgers.
3. Resample M months by stationary bootstrap (keeping cross-hedger and serial dependence), run the paired test and SPA with the full zoo, and record rejection rates.
4. Report the power curve power(M; δ) and MDE(M) at 80% power, separately for BTC and SPX and per regime type.

This is *design-based* power, not "observed power", so it avoids the post-hoc power fallacy. The retrospective audit takes each published real-data hedging paper (Kumar; Chen et al. 2611.10956; 2611.32790; 2605.21696; FNUG; 2504.06208; Mikkilä & Kanniainen), records its number of independent test months and the effect size it claims, and places it on our MDE curve.

**"When" map.** Regress d_k,t on regime covariates (realised vol, DVOL/VIX level, observed spread, moneyness, tenor, κ) with HAC errors, and report heat maps of win rates over (κ, realised vol).

**Release.** A Python package with rebuild scripts (download → clean → surfaces → episodes → scores), fixed splits, all 12 hedger implementations, the testing library, and hashes of derived episode files. Raw vendor data is not redistributed (see Data).

## Why this should work
- WW is near-optimal for proportional costs in small-cost asymptotics (Whalley & Wilmott 1997), and Kumar already found it unbeaten on BTC. A tuned WW is a strong benchmark, so a credible null result is likely, and a credible null is exactly what reviewers of D&B tracks reward when it comes with power analysis.
- Rough arithmetic: if a hedger's daily score differential has a standard deviation about 3× its mean (typical when CVaR gains are around 10% and tails are heavy), a t-test needs n ≈ (2.8·3)² ≈ 70 *effectively independent* days; with overlapping 30-day episodes and autocorrelation, the effective sample is far smaller than the raw count, so a year or more of test data may be needed. Kumar's 16 days and most single-window SPX studies would then be under-powered. This is a hypothesis the benchmark will test, not a result.
- All components are standard and well understood (stationary bootstrap, SPA, StepM, MCS), so the risk is in engineering and data, not in theory.

## Novelty delta
| Dimension | Kumar 2608.29025 |Chen et al. 2611.10956| FNUG (ICAIF 2026) | Neagu et al. 2504.05521 | François et al. 2407.14736 | Ruf & Wang (JBES 2021) | **This work** |
|---|---|---|---|---|---|---|---|
| Real quotes | BTC, 16 sampled test days |SPX, test 2018–23 (one path)| SPX 2018–25 | no (GJR-GARCH sim) | sim + real | SPX/Euro Stoxx | BTC 2021–26 (daily), ETH 2024–26, SPX 2010–23 |
| Independent regime windows | 1 test (+1 val) |1 test path, regime splits| several regimes, one method | — | — | 1 split | ≥6 BTC + ≥6 SPX |
| Tuned cost-aware classical baselines | WW, Leland, BS-delta (5 bps only) |delta, tuned hedge-ratio rules incl. no-trade band| delta-vega, IV grid | BS delta | delta | BS delta | WW, Leland, band, BS delta, all tuned walk-forward |
| Number of learned hedgers | 3 |1 agent × 4 training envs| 1 (own) | 8 DRL | 1 | 2–3 | ~8 published |
| Data-snooping control across hedgers | no (pairwise bootstrap) |no (window-clustered + calendar-block CIs)| Holm, own method only | no | no | no | SPA / RC, StepM, MCS |
| Power / MDE analysis | no |no| no | no | no | no | yes, + audit of published claims |
| Rebuildable release | no |no| no | code + sim | no | no | yes (scripts + code) |

## Data
All links opened on 2026-12-12 from alex's Mac (curl or WebFetch).

| Dataset | Use | Coverage verified today | Licence / cost | Link check 2026-12-12 |
|---|---|---|---|---|
| **Deribit historical public API** (`history.deribit.com/api/v2/public/get_last_trades_by_currency_and_time`, `..._by_instrument_and_time`) | BTC and ETH option trades with `mark_price`, `iv` (mark IV), `index_price`, including **expired** instruments. Used to rebuild hourly mark-IV surfaces and to mark episodes, Nov 2024 → present | Queried BTC/ETH options: **empty for every date up to 2024-11-15; data from about 2024-11-25 onwards** (2024-12, 2025-01…2026-12 all returned trades; ~500 BTC option trades in one hour of 2025-06-02). The main `www.deribit.com` host returns empty for 2021. The window looks like a **rolling ~2-year retention**, so data must be downloaded **now** before Nov–Dec 2024 rolls off | Free, public, no key; Deribit API terms (not redistributable as a dataset; release scripts) | [docs](https://docs.deribit.com/api-reference/market-data/public-get_last_trades_by_currency_and_time.md): **OK**; endpoint: **OK** (JSON returned) |
| Deribit `get_delivery_prices`, `get_tradingview_chart_data`, `get_volatility_index_data` | Settlement prices for expiry payoffs; BTC-PERPETUAL OHLCV; DVOL regime label | Delivery prices: 2,697 daily records back to ~2019-07; perpetual chart data back to 2019; DVOL returns ≤1,000 points per call (paginate) | Free | endpoints: **OK** |
| **OptionsDX BTC Option Chains [Deribit]** | Daily (EOD) full BTC chains: bid/ask/size, mark IV, Greeks, underlying, OI. **The main BTC source for 2021-06 → 2024-09** | Product variants listed for every month **2021-06 to 2024-09** (40 months); frequencies EOD, 30/15/5-min, minutely. Store API prices (USD cents): **EOD = $0**; 30-min = $5/month; 15-min = $10; 5-min = $20–25; minutely = $50. Free sample file downloaded (94k rows, fields include BID_PRICE, ASK_PRICE, MARK_IV, DELTA) | EOD free after a no-billing checkout (account needed); intraday 30-min for all 40 months ≈ $200. Redistribution terms not stated on the terms page → treat as non-redistributable | [product](https://www.optionsdx.com/product/btc-option-chains/): **OK**; [sample](https://www.optionsdx.com/wp-content/uploads/2022/01/btc_sample.csv): **OK** |
| **OptionsDX SPX Option Chains** | Daily SPX chains with bid/ask/last, IV, Greeks, **2010–2023**; the second asset class. **Replaces OptionMetrics [WRDS]** | Variants 2010–2023; **EOD = $0**; 30-min = $3/year; 5-min = $20/year | Free EOD; ~$42 for 30-min 2010–23. Non-redistributable (assumed) | [product](https://www.optionsdx.com/product/spx-option-chain/): **OK**; [FAQ](https://www.optionsdx.com/faq/) says free data needs no billing info: **OK** |
| **Tardis.dev Deribit** (`options_chain`, `quotes`) | Tick-level bid/ask on the **first day of every month** (free, no key), from 2019; calibrates a bid/ask spread model (by moneyness, tenor, DVOL) for the Nov 2024+ API period, which has marks but no quotes; cross-checks OptionsDX | `options_chain/2020/09/01`, `2023/03/01`, `2026/11/01` and `quotes/2020/09/01`: **HTTP 206 (file served)**; non-first day `2020/09/02`: **401** (paid) | Free first-of-month; paid otherwise; no redistribution | [docs](https://docs.tardis.dev/historical-data-details/deribit): **OK**; [CSV overview](https://docs.tardis.dev/downloadable-csv-files/overview.md): **OK** |
| Cboe VIX daily history | SPX regime labels | CSV served | Free | [VIX_History.csv](https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv): **OK** |
| DoltHub `post-no-preference/options` | Free SQL option chains (bid/ask, IV, Greeks) for US tickers; SPY tested | **Sparse**: only 3–4 expiries and ~27 strikes per day; SPY rows found for 2020-03-16, 2024-06-03, 2025-06-02, 2026-12-10, but none for several other test dates (2019, 2021-06-01, 2023-06-01). **Not usable as a primary source**; optional SPY sanity check | Free | [repo](https://www.dolthub.com/repositories/post-no-preference/options): **OK** (API answered) |
| Lai Hoang "Deribit Options Data" (all BTC option trades 2016-11 → 2020-10) | Would have added a 2018–2020 BTC window (incl. the March 2020 crash) | Page lists the dataset, but **both Google Drive download links return 404** | — | [page](https://sites.google.com/view/lai-hoang/research/data): OK; downloads: **FAIL** |
| UWA "Deribit's options data" | Possible academic mirror | Page returned **HTTP 403** to curl and WebFetch | unknown | **FAIL** (not opened) |
| pfhedge; Buehler deephedging | Hedger implementations (NTBN, deep hedging) | repos load | MIT / per repo | [pfhedge](https://github.com/pfnet-research/pfhedge): **OK**; [deephedging](https://www.github.com/hansbuehler/deephedging): **OK** |
| OptionMetrics IvyDB [WRDS] | Optional SPX replication with the academic-standard dataset | not checked (no WRDS) | [WRDS] | not needed |

**Plan adjustment from the data check.** The screening plan assumed free Deribit history back to 2019 and worried about Tardis sparsity. In fact: (1) the free Deribit history API reaches back only ~2 years (from late Nov 2024); (2) the 2021-06 → 2024-09 gap is filled by OptionsDX's free daily Deribit chains, which have real bid/ask; (3) Oct–Nov 2024 has only the Tardis first-of-month day, so it becomes a buffer between windows; (4) pre-2021 BTC data (2018 bear, March 2020) is not freely available (Lai Hoang links dead), so BTC windows start mid-2021; (5) SPX 2010–2023 EOD is free from OptionsDX, so the benchmark becomes **two-asset-class without WRDS**, which strengthens the paper. The ETH leg covers only Nov 2024 → present.

**Regime windows (proposed, fixed before any test is run).** BTC: W1 2021-H2 (bull peak), W2 2022-H1 (LUNA crash), W3 2022-H2 (FTX), W4 2023 (low-vol recovery), W5 2024-Q1–Q3 (ETF rally), W6 2025, W7 2026 (decline). ETH: 2025, 2026. SPX: 2011 (debt ceiling), 2015–16, 2018 (Volmageddon), 2020 (COVID), 2022 (bear), 2023. Each window: ≥3 months test, preceded by a 3-month validation window and a gap equal to the longest tenor.

## Experiments & evaluation
- **Baselines:** the 4 tuned classical rules; untuned BS delta as a floor.
- **Metrics:** CVaR₉₅ and CVaR₉₉ of loss (RU score), mean P&L, P&L std, mean-variance utility, total cost, turnover, max drawdown of the hedged book.
- **Statistical tests:** paired stationary-bootstrap CIs per hedger vs WW; SPA (consistent and lower/upper p-values) and White RC across the zoo; Romano–Wolf StepM; MCS at 90%; Holm across windows. Block length by an automatic block-length selection rule (Politis–White-type; reference not yet verified), with sensitivity at ½× and 2×.
- **Power:** power(M; δ) and MDE(M) curves for BTC and SPX; audit table of published claims.
- **Direct replication check:** rerun Kumar's setting (Sep 2023–Dec 2024, 5 bps, BS-delta/Leland/WW/LSTM) on (a) only the 16 first-of-month days and (b) every trading day from OptionsDX + the Deribit API (Oct–Nov 2024 missing). This shows concretely how the conclusion and CI widths change when the effective sample grows.
- **Leakage safeguards:** surfaces built only from quotes at or before each decision time; no vendor-smoothed surfaces as features (Ruf & Wang's warning about cleaning leakage); simulator calibration and hyper-parameters fixed on pre-test data; gap of one maximum tenor between validation and test; all window boundaries and seeds pre-registered in the repo before the first test run.
- **Robustness:** 5 seeds per learned hedger (report seed variance as part of the test noise); cost grid κ; hedge frequency (daily vs 30-min tier); with and without option-leg spreads; the API-marks period vs the OptionsDX-quotes period compared on overlapping Tardis days.
- **Out-of-sample and regime splits:** as above; every hedger is retrained per window (walk-forward).

## Expected results & what would count as failure
- **Expected:** after SPA correction, no learned hedger beats tuned WW across BTC windows at κ ≥ 5 bps; some learned hedgers (band-based ones) win at very low κ or in specific SPX windows; MDE for a 10% CVaR gain is of the order of one or more years of test data at daily hedging, so most single-window published claims are under-powered.
- **Also publishable:** a hedger (e.g. WW-NTBN) that survives SPA in several windows would be a positive, rigorously supported finding.
- **Failure:** (a) the power curve shows that a few months suffice (then the "under-powered literature" headline disappears and the paper reduces to an ICAIF-level comparison); (b) the data pipeline cannot reproduce plausible P&L (e.g. inverse-option conventions or OptionsDX quality problems that cannot be fixed); (c) re-implementations cannot reproduce the original papers' own numbers on their own settings, which would make the zoo contestable.

## Risks & mitigations
| Risk | Mitigation |
|---|---|
| Deribit history API retention rolls off before download | Download all BTC/ETH option trades from Nov 2024 in the first week (≈ a few GB; 1,000 trades per call, paginate by trade sequence) |
| OptionsDX is a small vendor; data quality and licence unclear | Cross-check against Tardis first-of-month quotes and Deribit delivery prices; report discrepancies; release only scripts and derived-statistics hashes |
| API period has marks but no bid/ask | Spread model calibrated on Tardis first-of-month quotes; report results with and without option-leg spreads |
| "Benchmark of other people's methods" seen as low novelty | Lead with the power/MDE result and the audit; frame SPA-for-CVaR via the RU score as the reusable protocol |
| Re-implementation unfaithful | Use released code (pfhedge, 2605.21696, 2512.12420); for others, reproduce the original paper's own simulated result first and report it |
| Overlapping episodes inflate significance | Aggregate to calendar days; stationary bootstrap on calendar time; report effective sample size |
| Scoop (e.g. Kumar extends 2608.29025, or Chen–Cheng–Hull–Li add markets as they propose) | Two asset classes plus the power audit go well beyond a multi-window extension; post a preprint early (~month 5) |

## Compute & timeline
Compute: ~12 hedgers × ~15 windows × 5 seeds of small MLP/LSTM/TD3/PPO models on one consumer GPU: about 1–2 weeks wall-clock in total; bootstrap power simulations (≈ 10⁴ resamples × grid) on CPU overnight. Storage < 50 GB.

| Month (2027) | Milestone |
|---|---|
| Jan | Download Deribit API history (urgent), OptionsDX EOD BTC + SPX, Tardis first-of-month; schema + cleaning; inverse-option P&L unit tests |
| Feb | Episode generator, cost model, classical hedgers with walk-forward tuning; first WW vs BS-delta results on all windows |
| Mar | Testing library (stationary bootstrap, SPA, StepM, MCS, RU score); **first power/MDE curves from classical hedgers only → first submittable-shape result** |
| Apr | Port released learned hedgers (pfhedge NTBN, deep hedging, 2605.21696, 2512.12420); reproduce their own reported numbers |
| May | Re-implement WW-NTBN, LSTM-CVaR, Ruf–Wang regression, ensemble; full zoo runs; (NeurIPS D&B decision point) |
| Jun | Joint tests across all windows; "when" map; audit of published claims; arXiv preprint |
| Jul | Robustness (30-min tier, κ grid, block lengths); package and docs; write paper |
| Aug | Submit to ICAIF 2027; prepare KDD 2028 cycle-1 D&B version |

## Skills to learn + reading list
Skills: stationary/block bootstrap and SPA/StepM/MCS; power simulation under dependence; inverse (coin-margined) option P&L; leakage-safe walk-forward tuning; basic deep-hedging training.

Reading order:
1. Buehler, Gonon, Teichmann & Wood, "Deep hedging", Quantitative Finance 2019.
2. Whalley & Wilmott, Mathematical Finance 1997, and Leland, Journal of Finance 1985 (the classical baselines).
3. Kumar, 2608.29025 (the BTC study to extend), Chen, Cheng, Hull & Li, 2611.10956 (empirical-replay RL on SPX with calendar-block inference) and Ruf & Wang, JBES 2021 (real-data hedging pitfalls).
4. Politis & Romano, "The Stationary Bootstrap", JASA 1994.
5. White, "A Reality Check for Data Snooping", Econometrica 2000; Hansen, "A Test for Superior Predictive Ability", JBES 2005.
6. Romano & Wolf, "Stepwise Multiple Testing as Formalized Data Snooping", Econometrica 2005; Hansen, Lunde & Nason, "The Model Confidence Set", Econometrica 2011.
7. Imaki et al., No-Transaction Band Network (JFDS 2023) and the pfhedge library.
8. FNUG (ICAIF 2026) for a state-of-the-art real-quote evaluation protocol.

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 3 | No benchmark, no SPA across hedgers and no power analysis exist, but every component is standard ("novelty: medium"). |
| Significance | 3 | Would set the evaluation standard for a busy ICAIF sub-field; impact beyond hedging depends on the power result being striking. |
| Feasibility (×1.5) | 4 | Data now confirmed free for BTC 2021–26 (daily) and SPX 2010–23; small models; main cost is re-implementation and cleaning. |
| Venue fit | 4 | ICAIF is a natural home; NeurIPS/KDD D&B plausible if the release is clean. |
| Risk (higher = lower) | 3 | Vendor-data quality and the "just a comparison" critique; mitigated by two data sources and the power framing. |
| Time to first result | 4 | Classical-hedger power curves on real data within ~3 months. |
| **Weighted total** | **3×2 + 3 + 4×1.5 + 4 + 3 + 4 = 26.0 / 37.5** | |
