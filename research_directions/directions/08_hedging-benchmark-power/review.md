# Phase 5 review: 08 hedging-benchmark-power ("Hedging Reality Check")

Reviewer 2 (fresh subagent, not the author), 2026-12-13. Venue: ACM ICAIF 2027 (primary). Also considered for KDD 2027/2028 Datasets & Benchmarks.

**Verdict: NOT KILLED.** I found no paper that releases a real-quote hedging benchmark, runs a joint data-snooping test across published hedgers, or reports a power/MDE curve for hedging claims. The weak points are the evaluation design and how surprising the headline is, not novelty.

## Summary
The proposal builds a free, rebuildable real-quote hedging benchmark: Deribit BTC 2021–26 (OptionsDX EOD for 2021-06 to 2024-09, the Deribit history API from Nov 2024), ETH 2024–26, and SPX 2010–23 (OptionsDX EOD). On it, about 12 hedgers (4 tuned classical rules, about 8 published deep/RL hedgers) are run walk-forward over more than 12 regime windows. The hedgers are compared jointly against a tuned Whalley–Wilmott band using SPA/RC, StepM and MCS. CVaR enters these tests through a fixed-threshold Rockafellar–Uryasev (RU) score. A block-bootstrap power/MDE analysis then supports an audit of sample sizes in the published real-data hedging literature. No new hedger is proposed. The contribution is the resource, the protocol and the "under-powered literature" audit.

## Novelty attack (search log + findings)
I searched independently with different phrasings from novelty_check.md, on 2026-12-13.

| # | Source | Query | Relevant hits |
|---|---|---|---|
| 1 | WebSearch | empirical evaluation deep hedging versus Whalley-Wilmott real option data multiple testing 2026 | 2608.29025, 2605.21696, 2510.09247, 2407.14736; none does multiple testing across hedgers |
| 2 | WebSearch | "hedging" benchmark dataset reinforcement learning options real market data open-source suite | FinRL-Meta (general trading environments, not option hedging); no hedging benchmark |
| 3 | WebSearch | statistical power out-of-sample evaluation hedging strategies expected shortfall bootstrap sample size | **Kazak & Pohlmeier (2019)**, power of out-of-sample portfolio horse races; nothing for hedging |
| 4 | WebSearch | comparative study neural hedging S&P 500 options transaction costs out-of-sample 2025 2026 SSRN | **2510.09247** (17 years out-of-sample on SPX), 2407.21138, 2111.03477, 2004.08891 |
| 5 | WebSearch | SSRN 2026 deep/RL hedging real data sample size / underpowered / data snooping | 2611.32790, 2512.12420, 2605.21696 (each concedes small samples); no meta-study |
| 6 | arxiv.org search, by date | hedging reality check / superior predictive ability hedging / hedging model confidence set | 0 relevant (off-topic hits only) |
| 7 | arxiv.org search, by date | deep hedging empirical real data | 2611.10956, 2608.29025, **2608.20842**, 2609.34474; no benchmark |
| 8 | arxiv.org search, by date | option hedging benchmark | 2611.32790, 2609.13402, 2608.18120, 2609.02014; methods only |
| 9 | arxiv.org search, by date | hedging bitcoin options / deribit options dataset | 2608.29025 only; no dataset paper |
| 10 | arxiv.org search, by date | hedging statistical significance bootstrap | 2603.10137, 2506.07299; no joint test |
| 11 | OpenAlex, forward citations | 2611.10956 and 2608.29025 | 0 citers each (2026-12-13) |
| 12 | WebSearch | OptionsDX free BTC option chains Deribit EOD | no independent source mentions OptionsDX BTC (see Feasibility) |

Sources used: arXiv web search, OpenAlex, Crossref, and Google-style WebSearch (SSRN/OpenReview coverage). The arXiv API and Semantic Scholar were not used because of 429 rate limits.

**Findings**
- **2611.10956** (Chen, Cheng, Hull, Li, Poulos, Shi, Veneris & Wang, arXiv Nov 2026, "Risk-Sensitive Reinforcement Learning for an Options Market Maker: An Empirical Study with Real S&P 500 Options"). I read the abstract and arXiv page. It does not kill the proposal: it has one agent, one test path (2018–23), no joint test, no power analysis and no release. Two corrections for the proposal:
  - (a) It has **eight authors**, not four. Fix the citation.
  - (b) It is a **market-maker inventory problem**: stochastic client arrivals, a book of options, and an empirical replay environment on SPX 1996–2017 (very likely OptionMetrics). It is not single-option episodic hedging. Its agent cannot be dropped into the episode zoo without changing the task. Listing it as a "zoo entry" overstates what is portable. Its non-significance also comes from a *small effect* (3.1%) over a *long* window (six years). It does not show that a short test window was the problem.
- **2510.09247** (Bracha, Sakowski & Michańków, arXiv 2025). It runs a walk-forward with **nearly 17 years out-of-sample** on SPX ATM calls against BS delta, with costs. It is not in the proposal's audit list. Together with 2611.10956's six years, it weakens the narrative that published studies use too few test months. Several published SPX studies have long windows. Where they fail, it is because effects are small, metrics differ, or there is no joint correction. The audit must include these papers and say this honestly.
- **Kazak & Pohlmeier (2019)**, "Testing out-of-sample portfolio performance", *International Journal of Forecasting* (verified via OpenAlex, DOI 10.1016/j.ijforecast.2018.09.010). It shows that popular out-of-sample portfolio-comparison tests have low power and that non-rejection in horse races often reflects this. The general claim "OOS finance comparisons are under-powered; here is a power analysis" therefore has precedent. It is not cited. The hedging/CVaR instance is new, but the framing must credit this prior work.
- **2608.20842** (Hashimoto, Hirano, Ozaki & Imajo, arXiv Aug 2026, "Rethinking Synthetic Scenario Realism: Compatibility, Not Fidelity, Drives Hedging Performance"). It evaluates deep-hedging generator rankings on real market data. This is relevant to the proposal's "GJR-GARCH pre-train then fine-tune" protocol, which is a generator choice that will affect every learned hedger. Not cited.
- No new killer appeared in the last six months. Forward citations of the two closest papers are 0.

## Evaluation attack
1. **The RU score does not test CVaR.**
   - With c* fixed at the *benchmark's validation* VaR, mean s_h is an upper bound on CVaR_h. That bound is tight only for a hedger whose test-period VaR equals c*. In practice this means approximately WW, and only if the regime does not shift between validation and test.
   - Every other hedger is scored on a looser bound. The test is therefore tilted toward the benchmark, and the tilt changes size across regimes. A rejection or non-rejection of "E[s_0 − s_k] ≤ 0" is not a statement about CVaR.
   - The "re-estimate c per hedger" robustness check breaks the mean structure that SPA needs.
   - Fix: use a consistent joint (VaR, ES) scoring function in the Fissler–Ziegel class (Fissler & Ziegel, *Annals of Statistics* 2016, verified via Crossref 10.1214/16-aos1439; e.g. the FZ0 loss of Patton, Ziegel & Chen, SSRN 2017, 10.2139/ssrn.3000465). Each hedger would issue its own VaR/ES pair, or would be scored by a plug-in. At minimum, show by simulation that the RU-score test has correct size for CVaR differences.
2. **The effective sample size makes the headline nearly certain in advance.**
   - With 30-day tenors, daily-aggregated scores overlap for up to about 30 days. A 3–6-month test window gives roughly 3–6 independent tenor blocks, so 6 BTC windows give about 20–35 blocks in total.
   - CVaR₉₅ on that gives about one effective tail observation per window. CVaR₉₉ is meaningless.
   - The stationary bootstrap with automatic block length on series this short is poorly sized, and SPA with 12 models on it will be conservative.
   - The power curve will almost certainly show a large MDE. That is arithmetic, not a finding. Reviewers will ask what is surprising. The proposal's own failure mode (a) is unlikely; the real risk is the opposite, a "so what".
   - Fix: report effective sample size per window up front. Make the 7-day tenor and intraday tiers the main power result, since they have the most independent blocks. Frame the MDE as a design table ("you need X months at tenor T and frequency Δ") rather than as a surprise.
3. **The power simulation assumes its answer.**
   - The alternative hedger is "shrink the benchmark tail plus independent noise with the empirical variance of real hedger differentials". Power is therefore set by an assumed noise model. Independent noise also breaks the shared tail co-movement that real hedgers have with WW: real differentials are highly correlated in crashes.
   - Fix: use empirical alternatives. Take real hedger pairs with known in-sample gaps and subsample test months. Show sensitivity to the noise correlation.
4. **The retrospective audit compares unlike studies.**
   - The audited papers use different products: market-maker books (2611.10956), ATM calls (2510.09247), delta-vega with a second option (2611.32790), BTC hourly (2608.29025). They also use different metrics: CVaR, Sharpe/IR, P&L std, MSE.
   - Placing them all on one MDE curve built from this benchmark's BTC/SPX score variance is not valid unless each paper's metric and product are mapped onto the curve.
   - Fix: restrict the audit to papers that report CVaR/ES of hedged P&L. For each, compute MDE from that paper's own reported dispersion where possible. Report a table, not a single curve.
5. **Different data sources are confounded with regime.**
   - BTC 2021-06 to 2024-09 is OptionsDX EOD with bid/ask, so hedging is daily. Nov 2024 onwards is Deribit *trades* (marks only, sparse for ETH: 32 ETH option trades in the hour from 2026-12-01 00:00 UTC), with a spread model built from Tardis first-of-month quotes.
   - Hedge frequency, the option-leg cost model and mark construction therefore all change exactly at the W5/W6 boundary. Pooled SPA across windows mixes data-source effects with regime effects.
   - Kumar's setting used hourly rebalancing. The proposed "every trading day" replication on OptionsDX EOD does not replicate it unless the paid 30-min tier is bought. Say so, or budget about $5/month for those months.
6. **The SPX hedge instrument is unrealistic.** Hedging "in the SPX index proxy" uses a non-tradable index. Use ES futures (not free intraday) or SPY. SPY needs dividends and a tracking-error adjustment, and introduces a basis that changes the classical-vs-learned comparison. Cost levels κ of 1–25 bps on an index proxy are not calibrated to anything.
7. **The benchmark has its own multiple-testing problem.** The design crosses 4 cost levels κ, 2 CVaR levels, mean-variance, mean P&L, about 15 windows, 2 frequencies, 5 seeds and spread on/off. Holm across windows covers one axis only. Pre-register *one* primary hypothesis (asset × κ × metric × tenor) and label everything else exploratory. Otherwise the paper commits the data snooping it criticises.
8. **The zoo will not be faithful to the published hedgers.** Forcing every learned hedger through a common "GJR-GARCH pretrain + fine-tune" protocol means the published methods are not what gets tested, and authors will say the zoo is a strawman. 2608.20842 suggests the choice of generator alone can reorder hedgers. Report each method both under its own published training protocol (where code exists) and under the common protocol.
9. **Minor issues.**
   - Regime windows are named after events (LUNA, FTX, Volmageddon) that were chosen with hindsight. That is fine for description, but "when" maps must be labelled descriptive.
   - Short options with entry at the quoted price: specify bid, mid or mark, because it affects whether learned hedgers' entry P&L is comparable.
   - Inverse-option USD conversion: add a unit test against the 2107.12041 formulas.

## Feasibility attack
Data checks were run on 2026-12-13 from this machine.

- **Deribit history API: confirmed, and urgent.**
  - `history.deribit.com get_last_trades_by_currency_and_time` (kind=option) returned **0 trades** for one-hour windows on 2021-06-01, 2023-06-01, 2024-10-01, 2024-11-10 and 2024-11-20, for both BTC and ETH.
  - It returned 582 BTC / 335 ETH trades on 2024-12-02, 527/235 on 2025-06-02 and 141/32 on 2026-12-01.
  - By instrument, expired BTC-25JUN21-40000-C and BTC-29DEC23-40000-C returned nothing. BTC-27DEC24-100000-C returned trades starting **2024-11-21**.
  - This is consistent with a rolling window of roughly two years. Nov–Dec 2024 may disappear within weeks, so the download has to start now, not in "Jan 2027".
  - This source has trades only, no quotes, so hourly full-surface marks must be interpolated from sparse trades.
- **DVOL:** empty for Jan 2021 and available from June 2021 (probably launched around March 2021). This is fine for the BTC windows.
- **OptionsDX BTC (the main BTC source for 2021–24): NOT independently verified.** The site returns HTTP 406 to plain `curl -sIL`, for the product page, the sample CSV and the FAQ alike. My fetch of the BTC product page was refused by this session's permission policy, and a web search found no independent page describing the product.
  - So the "40 months, EOD = $0" claim rests only on the author's check on 2026-12-12.
  - The **SPX product page** did load through WebFetch. It confirms **2010–2023**, frequencies EOD/30/15/5/1-min, bid/ask/last, IV, Greeks, and a price range of "$0.00–$50.00". The page does **not** explicitly say EOD is free (only an image filename hints "freeeod"), and the licence is unstated.
  - For a D&B-track "rebuildable" benchmark, depending on a small vendor's free checkout with no stated licence is a serious reproducibility risk. If OptionsDX withdraws the free tier, the 2021–24 BTC leg and the whole SPX leg cannot be rebuilt. SPX also stops in 2023.
- **Tardis first-of-month:** I got HTTP 429 (rate-limited) on 2022-06-01 today and 401 on 2022-06-02. Free access works, but slowly. Plan for throttling.
- **Compute:** small models. About 12 hedgers × 15 windows × 5 seeds × κ grid × 2 frequencies is several thousand short training runs. One consumer GPU can handle this in weeks, so compute is not the binding constraint.
- **Skills and timeline:**
  - The statistics are standard, and SPA, StepM and MCS have open implementations (e.g. the Python `arch` package; check before relying on it).
  - The binding constraint is engineering. A solo undergrad would have about 8 re-implementations in Apr–May, plus inverse-option P&L, plus mark reconstruction from trades, plus two vendor schemas.
  - The "first submittable result in March" (classical-only power curves) is realistic. The full zoo by June is optimistic. Plan to cut the zoo to the 4–5 hedgers that have released code.
- **Venue:** ICAIF fits. For KDD/NeurIPS D&B, the raw data is not redistributable and the release is "scripts + hashes" against a vendor that cannot be checked independently. D&B reviewers penalise this heavily.

## Score & recommendation
**Score: 5/10. Weak reject at ICAIF 2027 in its current form** (it would be a Weak accept if changes 1–3 below are made). For KDD D&B it is a Weak reject, because the data cannot be redistributed and the vendor dependency cannot be verified.

Strengths:
- It addresses a real, documented problem: every recent real-data hedging paper concedes it lacks significance.
- It uses tuned cost-aware baselines.
- It covers two asset classes without WRDS.
- The protocol could be reused.

Weaknesses:
- The central CVaR test statistic is not a valid CVaR comparison.
- The large-MDE headline is close to certain by construction.
- The audit compares studies that are not comparable, and leaves out the long-window counterexample (2510.09247).
- Prior power-of-OOS-tests work (Kazak & Pohlmeier 2019) is not cited.
- The main BTC 2021–24 source could not be independently verified.

Killing paper: **none**.

## Required changes
1. **Replace the fixed-c* RU score with a consistent (VaR, ES) scoring function** (Fissler–Ziegel class, e.g. FZ0), or prove by simulation that the RU-score SPA has correct size and power for CVaR differences. Pre-register one primary hypothesis (asset × κ × metric × tenor) and label the rest exploratory.
2. **Rebuild the power/audit contribution so it is not foregone.**
   - Report effective independent blocks per window.
   - Make 7-day tenors and intraday hedging the main power setting.
   - Use empirical rather than noise-injected alternatives.
   - Restrict the audit to CVaR/ES-reporting studies, mapped one by one.
   - Include 2510.09247 and the correct framing of 2611.10956: a small effect over a long path, in a market-maker task that cannot be ported to the zoo.
   - Credit Kazak & Pohlmeier (2019) as precedent for power analysis of OOS horse races.
3. **Remove the data-reproducibility risk.**
   - Download the Deribit history API now, since Nov 2024 is at the retention edge.
   - Independently confirm the OptionsDX BTC 2021–24 free EOD tier and licence in writing, or keep a fallback (Tardis first-of-month plus Deribit history only).
   - Use a tradable SPX hedge instrument (SPY with dividends, or ES).
   - Keep the hedge frequency and cost model the same across the OptionsDX/Deribit boundary (or test the boundary explicitly).
   - Run each zoo hedger under its own published protocol as well as the common GJR-GARCH protocol.

## Author response
Author revision, 2026-12-13. The proposal is now 2,800 words with the template headings unchanged. Re-score: 26.0 → 25.0.

**Novelty findings**
- **2611.10956 has eight authors.** Accepted. The arXiv abstract page lists Chen, Cheng, Hull, Li, Poulos, Shi, Veneris and Wang. Corrected in proposal.md (Problem), related_work.md (13b), novelty_check.md and references.bib.
- **2611.10956 is a market-maker task, and its effect is small over a long window.** Accepted. It is removed from the zoo and re-framed in Problem, Gap and the Novelty table. It is now an ES audit entry only.
- **2510.09247 (~17-year OOS) is a long-window counterexample.** Accepted. It is added to Problem, Gap and the Novelty table, and related_work.md entry 13 is revised. Its metrics are Sharpe/IR (per its abstract), so the audit lists it as "not mappable".
- **Kazak & Pohlmeier (2019) not cited.** Accepted. Verified with `lit.py verify` and credited in ML motivation, Gap, the Novelty table, reading list item 6, related_work.md #39 and the bib. The novelty score justification now names it.
- **2608.20842 not cited.** Partly rebutted, partly accepted. It was already in related_work.md (14a) and the bib, but the proposal did not use it. It now motivates the own-protocol vs common-protocol zoo (Gap, Zoo).

**Evaluation attack**
1. **RU score does not test CVaR.** Accepted on the critique. The fixed-c* RU score is removed. The test now bootstraps the plug-in ES difference, with each hedger's own VaR re-estimated inside every resample, and uses Romano–Wolf StepM on studentised differences (no mean structure needed). A size simulation is run before any real test. SPA and MCS are kept for mean-type scores only.
   - Partly rebutted on the proposed fix. FZ0 (Fissler–Ziegel class) ranks *forecasts of one target variable*. Here each hedger creates its own loss variable, so FZ0 cannot directly compare ES_h across hedgers. It is used only as a secondary forecast check. Both papers are verified and cited.
   - Accepted: one pre-registered primary hypothesis (BTC, weekly 7-day ATM straddle, daily hedging, κ = 5 bps, ES₉₀ vs tuned WW). Everything else is labelled exploratory.
2. **Effective sample makes the headline foregone.** Accepted. The proposal now reports an effective-sample table (blocks and tail observations per window) up front. 7-day non-overlapping weeks are the primary power setting, and 30-day tenors are descriptive only. The MDE is framed as a design table. CVaR₉₉ is dropped and the primary level is ES₉₀. Intraday is a design-table axis only for BTC 2021–24 (paid tier), not the main setting, because the Deribit-API period has trades only.
3. **Power simulation assumes its answer.** Accepted. Noise injection is replaced by real hedger pairs with known full-sample gaps (WW vs delta, λ mis-set ×2/×4, NTBN vs FFN), subsampled over M weeks, with correlation and block-length sensitivity.
4. **Audit compares unlike studies.** Accepted. The audit is restricted to CVaR/ES studies (Kumar, Chen et al., plus FNUG/2504.06208/Mikkilä–Kanniainen if they report ES with dispersion). Each MDE uses the paper's own dispersion, and results go in a table. Non-ES studies are marked "not mappable". This may leave only 2–3 audited papers. That is stated honestly, and the audit is no longer the headline.
5. **Data source confounded with regime.** Accepted. One Tardis-calibrated option-spread model is used for all BTC periods, the primary analysis uses daily hedging throughout, and a data-source dummy is added. The Kumar check now says it is daily, not hourly, unless the ~$65 30-min tier is bought.
   - Not addressable: the two sources cannot be compared on overlapping days. OptionsDX ends 2024-09 and the API starts 2024-11-21, so the boundary is tested only through the dummy and the shared cost model.
6. **SPX hedge instrument unrealistic.** Accepted. SPY is the hedge, with dividends and an SPX/SPY tracking term. κ is calibrated to SPY spreads. A free SPY source (Yahoo chart endpoint, unofficial) returned data on 2026-12-13.
7. **Benchmark's own multiple testing.** Accepted. There is one primary hypothesis, the other tests are Holm-adjusted and labelled exploratory, and the pre-registration is committed before testing.
8. **Zoo not faithful.** Accepted. The zoo is cut to hedgers with released code (pfhedge FFN/NTBN, 2605.21696, 2512.12420) plus Ruf–Wang. Each runs under its own published protocol and the common protocol, and each must first reproduce its own paper's number.
9. **Minor issues.** Accepted. Windows are labelled as hindsight descriptions. Entry is at mid plus half-spread. Inverse-option P&L is unit-tested against 2107.12041.

**Feasibility attack**
- **Deribit retention.** Accepted in the plan. The download is moved to Dec 2026 (timeline and risks).
  - Not addressable by this author agent: the actual download is a researcher action item that is not run here.
- **OptionsDX BTC not independently verified.** Partly addressed. On 2026-12-13 the shop's public WooCommerce Store API (browser user-agent; plain curl gets 406) listed 40 periods (2021-06…2024-09). The End-of-Day variants are priced 0, and 30-min is 500 cents/month.
  - Not addressable now: the licence is still unstated, and only a written reply from OptionsDX can settle it. A licence request and a fallback (Tardis first-of-month + Deribit history; primary hypothesis restricted to Nov 2024→; SPX via WRDS or dropped) are added.
- **D&B venue.** Accepted. D&B tracks are targeted only if a licence is confirmed in writing, and venue fit drops 4→3.
- **Tardis throttling.** Accepted. Scripted backoff is added (Data table).
- **Engineering load.** Accepted. The zoo is cut to released code, with stretch hedgers optional.
