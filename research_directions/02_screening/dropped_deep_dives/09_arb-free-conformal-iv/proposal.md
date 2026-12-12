# Conformal Prediction for Noisy Option Quotes: Coverage of Bid–Ask-Consistent, Arbitrage-Free Surfaces Under Partial Observation

> **Phase 4 status warning (read first).** The core of the screening idea has been **published**. Tue Herlau and Henrik Herlau, *Arbitrage-Free Conformal Prediction Sets and Scenarios for Option Surfaces* ("ArbCal"), ACM ICAIF 2026, [doi:10.1145/3858063.3858754](https://doi.org/10.1145/3858063.3858754) (published 13 Nov 2026). It projects a surface forecast onto the convex no-arbitrage set, restricts the conformal ball to that set, proves coverage is kept, and uses ACI on daily SPX 2018–2022 with a 2023 hold-out. Phase 3 screening missed it: it went online about four weeks before screening and was not yet indexed. What follows is the **residual direction** that ArbCal's abstract does *not* cover. Its full text returned HTTP 403, so some of the delta below is **[unverified against ArbCal's body text]**. The recommendation to the lead is **demote or drop unless a read of the ArbCal PDF confirms the delta**. See `novelty_check.md`.

**One-line pitch:** Next-day option quotes are *intervals* (bid–ask), observed at a *changing, sparse* set of strikes, and are often *mutually arbitrage-inconsistent*. We build split and adaptive conformal prediction sets whose guarantee is stated for this observable object: "with probability ≥ 1−α the set contains an arbitrage-free surface that is consistent with tomorrow's bid–ask quotes, up to the minimal repair". Per-strike bands for illiquid quotes come from exact LP envelopes. The method is tested on Deribit BTC/ETH options.

**Area(s):** Derivatives (IV / option-price surfaces) + statistics/methods (conformal prediction with interval-valued, partially observed targets)
**Contribution type:** (e) statistical methodology + (a) new method. A conformal score and theorem for interval-valued, partially observed, possibly inconsistent targets under convex shape constraints, with an empirical study.

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027** (primary). 2027 TBA, expect ~early August 2027 (ICAIF 2026 deadline was 2 Aug, extended to 9 Aug 2026, per directions/01). ArbCal itself appeared at ICAIF 2026, so a "next step" paper must be clearly framed as a follow-up.
- **ECML-PKDD 2027** (journal track / research track), framed as "conformal prediction with interval-valued, partially observed targets under convex constraints", with IV as the flagship application. 2027 TBA, expect ~March 2027 for the conference track. That is too early, so the realistic slot is the journal track (rolling).
- **KDD 2027** research track, cycle 2: abstract 18 Jan, paper 25 Jan 2027 (verified 2026-12-12 on kdd2027.kdd.org by directions/01). That is too early, and **KDD 2028 cycle 1** (expect ~late July 2027) would be needed.
- NeurIPS/ICML are a stretch. They would need a general theory of conformal sets for interval/set-valued, partially observed targets under polyhedral constraints. Liu, de Paula & Tamer (arXiv 2501.10117) already cover interval outcomes in the scalar case.

## Problem & motivation
**Finance.**
- A desk or market maker marking an option book each evening needs to know which surfaces are plausible tomorrow, for two jobs:
  - to quote illiquid strikes;
  - to bound mark-to-market moves of Greeks and hedges.
- Real option data are *not* a clean surface, for three reasons:
  1. **Quotes are intervals.** Each option has a bid and an ask. On Deribit, wing spreads are often 10–30% of mid [unverified magnitude; to be measured in month 1].
  2. **The observation set changes daily.** Strikes are listed and expire, and many are quoted one-sided or not at all.
  3. **Observed quotes can admit static arbitrage.** Cohen, Reisinger & Wang (AMF 2020) document this and repair it with a minimal LP perturbation. Chen & Agarwal (arXiv 2511.07571) note that SPX surfaces "often contain arbitrage opportunities".
- Conformal methods for surfaces, including ArbCal as far as its abstract shows, define the target as a *surface on a fixed grid*. That surface is a model-fitted or interpolated object, not the observed data. Coverage of a smoothed target therefore says nothing direct about coverage of tomorrow's *tradable quotes*. The pre-processing (smoothing, repair) can also leak future information into the "truth".

**ML.**
- Conformal prediction with **interval-valued outcomes** is a new topic. Liu, de Paula & Tamer (arXiv 2501.10117) handle a scalar outcome known only to lie in [Y_L, Y_U].
- Conformal sets under **structural constraints** cover a few cases:
  - monotone or nested sets (arXiv 2605.12668);
  - hierarchical coherence (arXiv 2411.13479);
  - non-crossing quantiles (arXiv 2210.10161);
  - convex projection, in ArbCal.
- No method combines (i) a **function-valued** target, (ii) **interval-valued, partially observed** measurements of it, and (iii) a **convex polyhedral** constraint the true function must satisfy but the measurements may violate. Option quotes are the canonical example. Others include sensor readings with tolerance of monotone dose–response curves and yield curves from bid/ask bond quotes.

## Gap in the literature
- **ArbCal** (ICAIF 2026, doi:10.1145/3858063.3858754):
  - What it does: conformal ball around a surface forecast, intersected with the convex no-arbitrage set, plus ACI; SPX daily 2018–2022.
  - What is missing as far as the abstract shows:
    - interval-valued (bid–ask) targets;
    - targets that are themselves inadmissible;
    - partial observation (strike sets that change daily);
    - per-quote coverage evaluation;
    - crypto markets.
  - **[unverified]:** the PDF returned 403, so these may be partly addressed in the body.
- **Quantifying Repair Risk in Crypto Option Surfaces** (Zhong, ICAIF 2026, arXiv 2611.00958):
  - What it does: the set of admissible arbitrage-free repairs inside bid–ask on Deribit, and the dispersion of Greeks across it.
  - What is missing: it is same-day and deterministic, with no forecast and no coverage.
- **Generative IV forecasters** (Hao & Ji, arXiv 2607.29220; Buchegger & Gonon, arXiv 2608.22478; Chen & Agarwal, arXiv 2511.07571):
  - What they do: model-based intervals with arbitrage penalties.
  - What is missing: no finite-sample coverage.
- **Conformal prediction of option prices** (Bastos, ESWA 2024):
  - What it does: per-option conformal intervals for prices.
  - What is missing: no surface-level joint set and no arbitrage constraints.
- **Interval-outcome conformal** (Liu, de Paula & Tamer, arXiv 2501.10117):
  - What it does: scalar outcomes only.
  - What is missing: no function-valued target and no shape constraints.

**Missing:**
- (i) a conformal guarantee stated in terms of *observed bid–ask quotes*, not a fitted surface;
- (ii) a score that stays well-defined when tomorrow's quotes are arbitrage-inconsistent;
- (iii) validity when the set of observed strikes varies from day to day;
- (iv) per-strike prediction intervals for illiquid quotes, obtained as exact envelopes of the joint set.

## Proposed approach
**Objects.**
- Day t, maturities τ_j, strikes K_i. Work in call prices normalised by the forward, c(k, τ), with k = log(K/F).
- 𝒜 is the static no-arbitrage polytope on a fixed working grid G:
  - c decreasing and convex in strike, with slopes in [−1, 0];
  - c increasing in τ at fixed k (calendar condition in forward-moneyness; Carr & Madan 2005; Gatheral & Jacquier 2014);
  - bounds max(1 − e^k, 0) ≤ c ≤ 1.
- For any grid point outside the quote set, the value is linked to the grid by linear interpolation constraints (piecewise-linear call prices keep convexity; Davis & Hobson 2007).
- Tomorrow's observation is O_{t+1} = {(k_m, τ_m, b_m, a_m)}_{m∈M_{t+1}}: a *random* index set M_{t+1} of quoted options with bid b_m ≤ ask a_m.

**Quote-consistent admissible set.** Define

  𝒬(O) = {c ∈ 𝒜 : b_m − ε ≤ (Π_m c) ≤ a_m + ε for all m ∈ M},

where Π_m interpolates c to quote m and ε ≥ 0 is the smallest slack making 𝒬 non-empty. ε(O) is a single LP, the Cohen–Reisinger–Wang repair, and it measures how inconsistent the quotes are.

**Score (one LP/QP per calibration day).** Given the base forecast ĉ_t (SSVI or a small neural operator), the score is

  S_t = min_{c ∈ 𝒬(O_{t+1})} ‖ W_t (c − ĉ_t) ‖_∞

with a weighted sup-norm. W_t is a per-node scale learned on the training split, for example the forecaster's predicted dispersion, the way studentised functional CP uses it. With ‖·‖_∞ this is an LP. With ‖·‖_2 it is a QP.

**Prediction set.** With q̂ the conformal quantile of {S_t}, or the ACI-updated level for time series, the set is

  Ĉ_t = {c ∈ 𝒜 : ‖W_t(c − ĉ_t)‖_∞ ≤ q̂}.

**Guarantee (Proposition 1; easy, but stated for the right object).** Under exchangeability of (forecast, observation) pairs,

  P( Ĉ_t ∩ 𝒬(O_{t+1}) ≠ ∅ ) ≥ 1 − α.

In words: "the set contains some arbitrage-free surface consistent with tomorrow's quotes up to minimal repair". This is the *identified-set* analogue of Liu–de Paula–Tamer for function-valued outcomes. Under ACI the guarantee becomes long-run average coverage, with no exchangeability needed (Gibbs & Candès 2021).

**Partial observation (Proposition 2; the real technical work).** M_{t+1} varies, so the score is computed only on observed quotes. The coverage event is then about different "tests" on different days.
- Approach A: condition on the observation pattern by stratifying calibration days into moneyness/maturity-coverage buckets. This gives Mondrian-conformal validity per bucket.
- Approach B: a fixed "evaluation footprint" F (e.g. ±0.3 log-moneyness, the 3 nearest expiries), keeping only days on which F is covered by quotes. This gives clean exchangeability but selection bias, which needs to be quantified.
- Deliverable: Mondrian validity for A, plus a bound on the coverage gap from missingness that depends on observables, as in the weighted-CP covariate-shift argument.

**Envelopes for illiquid strikes.** For any linear functional ℓ (one option's price, a butterfly, a vertical spread, a finite-difference delta), the band is

  [min_{c∈Ĉ_t} ℓ(c), max_{c∈Ĉ_t} ℓ(c)].

Each end is one LP. Coverage of tomorrow's *quote* at an unquoted strike follows from Proposition 1 once ε-slack is added. **Width reduction**: the envelope over Ĉ_t is never wider than the unconstrained box envelope. We quantify the gain analytically for convexity at the wings, where most width is removed, and empirically.

**Efficiency (optional theory).** Choose W_t to minimise the expected envelope width subject to coverage, using a held-out split (the conformal-training idea). Report the expected-width gain from the constraint as a function of the forecast's arbitrage-violation rate.

## Why this should work
- Coverage in Proposition 1 is a direct consequence of split-conformal exchangeability: the score is a measurable function of (ĉ_t, O_{t+1}). The novelty is in choosing the event to be the *observable* one.
- Because 𝒬(O) is non-empty by construction (minimal slack ε), S_t is always finite. Inconsistent quotes are absorbed, not discarded.
- The no-arbitrage polytope removes most mass in the wings, where unconstrained per-node bands are widest. The width gain should be largest exactly where quotes are illiquid, which is where a desk needs bands.
- Preliminary evidence:
  - Deribit's live public API returns bid, ask and mark_iv for every BTC option (checked 2026-12-12).
  - The free trade-history endpoint returns per-trade `iv` and `mark_price` from about Dec 2024 onwards (checked 2026-12-12; see Data).
  - So a daily panel of about 24 months is buildable at zero cost.

## Novelty delta
| | ArbCal (ICAIF 2026) | Repair Risk (ICAIF 2026, 2611.00958) | Hao & Ji (2607.29220) | Bastos (ESWA 2024) | Liu–de Paula–Tamer (2501.10117) | **This work** |
|---|---|---|---|---|---|---|
| Finite-sample / ACI coverage | yes | no | no | yes (per option) | yes | yes |
| Every set member arbitrage-free | yes (projection) | yes (same-day) | median only | no | n/a | yes |
| Target = observed bid–ask intervals | not in abstract [unverified] | yes (same-day) | no (mid IV) | no | yes (scalar) | **yes (surface)** |
| Handles arbitrage-inconsistent targets | not in abstract [unverified] | via repair set | no | no | n/a | **yes (ε-slack score)** |
| Varying / partial quote set | not in abstract [unverified] | n/a | grid | n/a | n/a | **yes (Mondrian / footprint)** |
| Per-strike LP envelopes for illiquid quotes | unknown | no | no | no | no | **yes** |
| Market | SPX 2018–2023 | Deribit BTC/ETH | CSI 300 | (index options) [unverified] | wages (econ.) | Deribit BTC/ETH (+ SPX [WRDS] optional) |

## Data
- **Deribit public trade history** (`history.deribit.com/api/v2/public/get_last_trades_by_currency_and_time`, kind=option).
  - Fields: per-trade price, `iv`, `mark_price`, `index_price`, instrument name.
  - Access: free and needs no key.
  - Depth tested: empty for 2020-01-01, 2021-01-01, 2022-01-01, 2023-01-01, 2024-01-01, 2024-07-01 and 2024-10-01; data present for 2025-01-01, 2025-07-01, 2026-01-01 and Nov 2026. By instrument, BTC-27DEC24 trades from Dec 2024 are returned, while BTC-30DEC22 is empty.
  - **Usable span ≈ Dec 2024 → present (~24 months, apparently a rolling window).**
  - Limitation: trades only, no bid/ask, so it gives the mark-based target path.
  - Link checked 2026-12-12: OK.
- **Deribit live book summaries** (`www.deribit.com/api/v2/public/get_book_summary_by_currency?currency=BTC&kind=option`).
  - Fields: bid, ask, mark_iv, open interest and underlying for every listed option.
  - Access: free; terms of use to be read before bulk collection.
  - Plan: start an hourly/daily cron **now**, giving ~5 months of genuine bid–ask panels by May 2027 for the interval-valued target.
  - Link checked 2026-12-12: OK.
- **Tardis.dev Deribit `options_chain`, first day of each month** (`datasets.tardis.dev/v1/deribit/options_chain/YYYY/MM/01/OPTIONS.csv.gz`; [docs](https://docs.tardis.dev/historical-data-details/deribit)).
  - Content: tick-level bid/ask/IV for all options, free without a key for the first day of each month only. The docs and CSV overview were checked 2026-12-12: OK.
  - The 2024-03-01 file downloaded (HTTP 200, ~217 MB). A request for 2024-03-02 was refused as documented.
  - **Afterwards a further request returned "This account has reached its data transfer limit" (retryAfterSeconds ≈ 30 days).** Unauthenticated downloads therefore have an undocumented per-IP transfer cap, which several parallel subagents on this machine may have used up.
  - Expect ~1 file per month to be feasible, or pay for a Tardis academic plan [cost unverified].
  - Use: about 70 monthly days 2020–2026 for a *cross-sectional* validation of bid–ask coverage (not time series).
- **UWA "Deribit's options data"** ([research-repository.uwa.edu.au](https://research-repository.uwa.edu.au/en/datasets/deribits-options-data/)).
  - Link checked 2026-12-12: **FAIL (HTTP 403 to curl and WebFetch)**.
  - Contents and licence unknown. Ask the depositor by email if needed.
- **SPX:**
  - OptionMetrics IvyDB via WRDS **[WRDS]** (vendor page link checked 2026-12-12: OK). Needed only for a direct ArbCal comparison on its own market.
  - [Cboe DataShop EOD option quotes](https://datashop.cboe.com/option-quotes-end-of-day-with-calcs) (paid; SPX bid/ask needs a CGI index licence per the DataShop page; link checked 2026-12-12: OK).
  - [historicaloptiondata.com](https://historicaloptiondata.com/historical-options-prices/) (paid, cheap per-month CSVs [price unverified]; link checked 2026-12-12: OK).
  - No free SPX bid/ask history was found.
- **Not used / failed:** a Kaggle SPX EOD dataset guessed from memory (404); Hugging Face search for Deribit/SPX option datasets (0 hits; only an NVDA 2020–22 chain, `CodyJiang/nvda-option-chains`, unknown provenance).

**Adjusted plan:**
- Main empirical study on Deribit BTC and ETH:
  - (1) the daily trade/mark panel Dec 2024–May 2027 for ACI time-series coverage;
  - (2) the forward-collected bid–ask snapshots Dec 2026–May 2027 for the interval-valued target;
  - (3) Tardis monthly snapshots as a long-span cross-sectional check.
- SPX only if WRDS is confirmed.

## Experiments & evaluation
- **Base forecasters:**
  - persistence (yesterday's repaired surface);
  - SSVI with AR(1) parameter dynamics;
  - a small MLP / neural-operator smoother (Operator Deep Smoothing style) fed by yesterday's quotes.
- **Set constructions (baselines):**
  - (B1) unconstrained split / ACI ball on a fixed-grid fitted target (the ArbCal-without-projection baseline);
  - (B2) **ArbCal-Set re-implemented** from its paper: projection plus ball on the fitted target;
  - (B3) per-option conformal intervals (Bastos-style);
  - (B4) diffusion-model quantile bands (2607.29220-style) if code is available;
  - (Ours) the quote-consistent score with Mondrian and footprint variants.
- **Metrics:**
  - coverage of the *observable event* (Proposition 1);
  - per-quote coverage: fraction of next-day bid–ask intervals intersecting the per-strike envelope, split by moneyness and liquidity bucket;
  - envelope width in vol points and price;
  - % of set members admitting arbitrage (B1);
  - width reduction vs B1;
  - coverage in stress days (top-decile |ΔBTC|, FTX-like events if in span);
  - Kupiec / Christoffersen tests on the violation sequence;
  - an illiquid-strike hold-out: hide the 20% least-traded strikes and predict their next-day quotes.
- **Leakage safeguards:**
  - All repairs, smoothing and scale fitting use only data up to t.
  - Calibration windows are strictly before test windows.
  - The target is raw quotes, never vendor-smoothed surfaces.
  - Expiry-day effects are handled by excluding options with τ < 1 day.
- **Splits:**
  - rolling-origin calibration;
  - hold-out last 3 months;
  - a regime split (high vs low realised vol).

## Expected results & what would count as failure
- **Expected:**
  - B1/B2 reach nominal coverage on fitted targets but **under-cover the observable quote event** by several points in the wings.
  - Ours keeps nominal coverage, and its envelopes are 20–40% narrower than B1 in the wings [conjecture].
  - The ε-slack (inconsistency) is concentrated in short-dated wings and spikes on stress days.
- **Failure:**
  - ArbCal's body already defines bid–ask/observable targets → the direction is dead.
  - Coverage under partial observation cannot be guaranteed beyond the trivial footprint restriction, *and* the empirical difference from B2 is under 1–2 coverage points → the paper reduces to "ArbCal on crypto", which is not publishable.

## Risks & mitigations
| Risk | Severity | Mitigation |
|---|---|---|
| **ArbCal already covers the delta** (full text not read) | **high, likely kill** | Before any work, obtain the PDF (ACM OA, cc-by; try a browser or ask the authors) and map its targets and theorems line by line. Drop if bid–ask/partial observation is covered. |
| "Obvious" theory | high | Make the identified-set and partial-observation results the centre, and link to the Liu–de Paula–Tamer interval-outcome theory. |
| Data depth (Deribit history ~2 years; bid–ask only forward-collected) | medium | ACI on 2 years of daily marks; bid–ask results on ~5 months of collected snapshots plus Tardis monthly. Be explicit about the sample size. |
| Tardis free-tier transfer cap | medium | Download one file per month, or buy a small academic plan [cost unverified]. |
| Zhong (repair-risk) group extends to forecasting | medium | Speed. An ICAIF 2027 submission by August. |
| Non-exchangeability (volatility clustering) | medium | ACI / conformal PID; report regime-conditional coverage. |

## Compute & timeline
CPU-only. Thousands of small LPs per day with cvxpy/HiGHS take minutes. The neural smoother fits on one consumer GPU.
- **Month 0 (Dec 2026):**
  - Read the ArbCal PDF: **go/no-go**.
  - Start the Deribit book-summary collector.
  - Pull the Deribit trade history.
- **Month 1:** data pipeline, forward/IV normalisation, Cohen–Reisinger–Wang ε-repair LP, a statistics table of inconsistency and spreads.
- **Month 2:** base forecasters; B1/B2 (ArbCal re-implementation); first coverage numbers on fitted vs observable targets.
- **Month 3:** quote-consistent score, envelopes, illiquid-strike hold-out.
- **Month 4:** Proposition 2 (Mondrian / footprint) proofs; ACI version; stress-period analysis.
- **Month 5:** ETH replication; Tardis cross-sectional check; ablations (norm, W_t, slack).
- **Months 6–7:** writing; ICAIF 2027 submission (~Aug 2027). Optional SPX if WRDS is available.

## Skills to learn + reading list
1. Angelopoulos & Bates, *Conformal Prediction: A Gentle Introduction* (FnT ML 2023), chapters 1–4.
2. Gibbs & Candès, *Adaptive Conformal Inference Under Distribution Shift* (arXiv 2106.00170).
3. Carr & Madan, *A note on sufficient conditions for no arbitrage* (FRL 2005); Gatheral & Jacquier, *Arbitrage-free SVI volatility surfaces* (QF 2014).
4. Cohen, Reisinger & Wang, *Detecting and Repairing Arbitrage in Traded Option Prices* (AMF 2020).
5. Herlau & Herlau, *Arbitrage-Free Conformal Prediction Sets and Scenarios for Option Surfaces* (ICAIF 2026). **Read first for the go/no-go.**
6. Liu, de Paula & Tamer, *Prediction Sets and Conformal Inference with Interval Outcomes* (arXiv 2501.10117).
7. Zhong, *Quantifying Repair Risk in Crypto Option Surfaces* (ICAIF 2026, arXiv 2611.00958).
8. Wiedemann, Jacquier & Gonon, *Operator Deep Smoothing for Implied Volatility* (ICLR 2025, arXiv 2406.11520).
9. Boyd & Vandenberghe, *Convex Optimization*, ch. 4–5 (LP duality), for envelopes.

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 2 | Core idea published (ArbCal, ICAIF 2026); residual delta (bid–ask/inconsistent/partial targets) is real but narrow and partly unverified. |
| Significance | 3 | Fixes a genuine mismatch between conformal surface sets and tradable quotes; niche outside derivatives. |
| Feasibility (×1.5) | 4 | Free Deribit data (~2y marks, forward-collected bid–ask), CPU LPs, easy base models. |
| Venue fit | 4 | ICAIF is the natural home (and published ArbCal); ECML-PKDD journal track possible. |
| Risk (higher = lower) | 1 | High kill risk if ArbCal's body covers bid–ask targets; reviewers will see it as incremental on ArbCal. |
| Time to first result | 4 | Coverage of fitted vs observable targets with B1/B2 in ~2 months. |
| **Weighted total** | **2×2 + 3 + 4×1.5 + 4 + 1 + 4 = 22.0 / 37.5** | |
