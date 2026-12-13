# Phase 5 review — 17 agent-eval-power-audit

**Reviewer 2 for ACM ICAIF 2027 (secondary: NeurIPS 2027 Evaluations & Datasets).** Fresh reviewer; I did not write the proposal. Date: 2026-12-13.

**Verdict at a glance:** NOT KILLED, but the novelty is **materially narrowed** by SSRN 7729500, which I read (abstract) this time. **Score 4/10, Weak reject** as currently framed.

## Summary
The proposal fits a crossed random-effects model (backbone × scaffold × seed × window, plus a common-day shock) to the released per-run logs of LLM-trading benchmarks. From the fitted components it derives per-benchmark minimum detectable Sharpe/alpha gaps (MDEs) and required days, seeds and windows. It then counts how many published "A beats B" claims survive:
- Layer 1: log-level tests on rta-bench-1 and AI-Trader.
- Layer 2: bounded p-values from reported Sharpe, window length T and run count, over a band ρ ∈ [0.3, 0.9], across the 91-paper audit population.

It also proposes a paired, factor-adjusted betting e-process for live arenas, with an expected stopping time calibrated to the fitted components, and releases a package (`agentpower`).

## Novelty attack

### The flagged threat: SSRN 7729500 (read)
"Ranking Inside the Noise Band on Finance-ML Leaderboards", R. S. Chowdhury and M. Sadat, SSRN preprint, created 2026-11-30, doi:10.2139/ssrn.7729500.
- **How it was read.** Title, authors and date were verified via `lit.py verify` and the Crossref API. The SSRN page itself still returns HTTP 403 (WebFetch). **The full abstract is in Crossref's metadata** (`api.crossref.org/works/10.2139/ssrn.7729500`), and I read it there. The full text was not obtainable: SSRN gives 403, and web search finds no mirror. Crossref lists no other works under either author's ORCID, so no companion paper exists.
- **What it does (from the abstract).** It is a *black-box audit of three finance-ML leaderboards* (FinRL-Meta, FinRL-Contest and Qlib). It uses only the published numbers plus the standard interval for a Sharpe *difference*, calibrated before use, over a simulated "feasibility envelope" of agent–index correlation and serial correlation.
  - FinRL-Meta (T = 441 days): no agent beats the DJIA, and the closest pair (0.16 Sharpe gap) cannot be separated at any plausible cross-agent correlation.
  - FinRL-Contest: a construct-validity failure (a mis-reported Sharpe).
  - Qlib: it reports seed-reproducibility variance where a ranking needs *sampling* variance, and its top gaps resolve only if cross-model correlation exceeds 0.9976–0.9998.
  - It also derives a **design-effect bound** K/(1+(K−1)ρ) on per-decision scoring: at ρ = 0.2864, 30 assets give about 3 effective draws.
  - It recommends that leaderboards publish a sampling error: analytic when return series are unpublished, bootstrap when they are published.
- **Overlap with this proposal.**
  - **(a) Layer 2 is essentially its method.** Both compute bounded p-values for Sharpe differences from reported numbers across a sweep of cross-agent correlation. Its finding that survival hinges on ρ near 0.998 shows Layer 2's ρ band of [0.3, 0.9] would be the deciding (and arbitrary) input.
  - **(b) The headline message is pre-empted.** "Finance leaderboards rank inside the noise; seed variance ≠ sampling variance; publish an SE" is already said for finance-ML leaderboards.
  - **(c) The design-effect argument is pre-empted.** It matches the proposal's ρ / 1/(1−ρ) pairing logic.
- **What it does NOT do.**
  - No LLM-agent benchmarks: it covers FinRL/Qlib, i.e. RL and factor models.
  - No variance-component (G-study) estimation from per-run logs.
  - No seed × window × backbone decomposition.
  - No sequential or anytime-valid test.
  - No claim-survival count across a literature.
- **Judgment.** **Not a kill, but a must-cite closest prior work.** It takes the "summary-level audit" and "noise band" framing away. Only these remain new:
  - (i) a log-level variance-component D-study for LLM agents;
  - (ii) the paired, factor-adjusted e-process with calibrated stopping;
  - (iii) the extension to LLM benchmarks.

  A reviewer who knows SSRN 7729500 will call this proposal "the same audit applied to LLM agents". Note that I judged it from the abstract only. The lead should still try an author request for the PDF: Chowdhury's ORCID is 0009-0005-8513-8256.

### Independent search log (today; different phrasings from novelty_check.md)
| # | Source | Query | Result |
|---|---|---|---|
| 1 | Crossref API | DOI 10.2139/ssrn.7729500 (metadata incl. abstract) | **Abstract read** (above) |
| 2 | Crossref API | works by both authors' ORCIDs | Only 7729500; no companion paper |
| 3 | WebFetch SSRN | abstract page 7729500 | 403 |
| 4 | WebSearch | Chowdhury Sadat "noise band" leaderboard Sharpe FinRL Qlib | No mirror; PRUDEX-Compass, FinRL contests (known, off-target) |
| 5 | WebSearch | SSRN 2026 leaderboard Sharpe "design effect"/"sampling error" finance ML ranking audit | Sharpe Ratio Inference after ML (2611.29747, verified; portfolio-level, not leaderboard); nothing closer |
| 6 | WebSearch | LLM trading agents benchmark significance seeds variance leaderboard ranking noise 2026 | AlphaForgeBench (2602.18481, verified): same LLM gives Sharpe −1 to +2 across runs (useful evidence); MemTrial; F²Agent; nothing that kills |
| 7 | WebSearch | "trading agent" arena anytime-valid paired e-process Sharpe difference stopping | **SharpeArena** (GitHub general-liquidity/sharpearena, created 2026-06): a synthetic-tape arena ranked on deflated Sharpe, with a *seed-paired bootstrap* between neighbours. No paper and not anytime-valid; it is an artifact competitor, not a kill. **PACE** (2606.08106, verified): a paired betting e-process for agent acceptance (binary outcomes) |
| 8 | WebSearch | reanalysis StockBench LiveTradeBench rankings not statistically significant | None found |
| 9 | WebSearch | variance decomposition backbone scaffold seed LLM agents generalizability theory | **Hardy et al., "Agent Evaluation Reliability: More Tasks Won't (Always) Fix An Agent Leaderboard"** (2610.00651, verified): a variance decomposition over benchmark × LLM × scaffold × task for agent leaderboards. It is the generic G-study analogue of contribution (i), and is missing from related_work. Also 2611.41619 (already known), 2609.31013 (G-theory for LLM measures) |
| 10 | GitHub API / raw | rta-bench-1 entries, AI-Trader agent_data | Data check (see Feasibility) |
| 11–12 | OpenAlex (lit.py) | "noise band leaderboard Sharpe sampling error trading agents" (≥2026-06); "seed variance LLM trading agent ranking reproducibility power" (≥2026-06) | **Failed** (OpenAlex returned non-JSON or hung). The OpenAlex last-6-months sweep is therefore not repeated beyond the author's #23–24. |

Sources used: Crossref, arXiv (verify), WebSearch, GitHub API, SSRN (failed), OpenAlex (failed). Forward citations of SSRN 7729500: none in Crossref (it is 2 weeks old).

### Other novelty concerns
- **AV-AIVAT (2608.06362) + PACE (2606.08106) + PROMOTE (2611.03384).** "Paired / control-variate betting e-process" is already assembled in three neighbouring settings. The new part is factor control variates with heavy-tailed, autocorrelated returns, which is incremental for NeurIPS E&D and moderate for ICAIF.
- **Hardy et al. (2610.00651)** does the variance-decomposition-of-agent-leaderboards idea generically, so contribution (i) is "G-study, finance instance".
- **Net.** The genuinely new elements are the finance-specific variance-component *numbers* for LLM agents and the stopping-time calibration. That is a measurement paper, and its value depends entirely on data breadth, which is weak (see below).

## Evaluation attack
1. **The variance-component model is not identified on the available data.** I checked the rta-bench-1 `leaderboard/entries` via the GitHub API (67 files):
   - Only **3 models have seeds s0–s2** (gemini-3.5-flash, gpt-5.6-luna, llama3.2). claude-haiku-4.5/5.5 and claude-sonnet-4.6 have s0 only.
   - There are 3 windows (2020/2022/2026) × blind/named.
   - There is **one scaffold**.

   AI-Trader has 6 models, one run each and one scaffold (checked the `Official-AITrader-v1/data/agent_data` listing; gpt-5 `position.jsonl` has 192 lines). So:
   - **γ (scaffold) and (αγ) are unidentifiable** within each benchmark. Across benchmarks, scaffold is perfectly confounded with universe, period, frequency and cost model.
   - **σ²_δ (agent × window) rests on W = 3**, i.e. about 2 df per agent. REML will often hit the zero boundary or have CIs spanning an order of magnitude. Yet the paper's central claim ("δ and η don't shrink with T; only more windows and seeds help") depends on exactly these two components.
   - **σ²_η (seed)** rests on 3 backbones × 3 seeds, plus own runs on 7–8B local models. Those are different backbones, and their seed noise need not transport to frontier APIs. AlphaForgeBench's −1 to +2 Sharpe spread shows seed variance is backbone- and design-dependent.
2. **Layer 2 is now both pre-empted and fragile.** SSRN 7729500 shows conclusions flip on ρ in the 0.99+ range for closely-related models. The proposal's band of [0.3, 0.9] would mechanically make almost nothing survive. Transporting components from rta-bench-1 (weekly decisions on 50 anonymised stocks, 50 steps per entry) to papers with different universes, horizons and frequencies is an untestable assumption. Whatever "x% of claims survive" comes out will be driven by the chosen band, not measured.
3. **The e-process contradicts the paper's own thesis.** In a live arena there is one window. The test certifies "A beat B on this realised path". By the proposal's own model, δ (agent × regime) is then confounded with skill, and the proposal argues δ is a dominant term. The E[τ] formula uses Var(d) without the δ term, so "expected days to separate" overstates what a live arena can learn. The paper must state its estimand: path-conditional versus regime-averaged skill.
4. **E-process validity details.**
   - Clipping d_i by a predictable robust scale changes the tested functional: it tests the mean of clipped d, not E[d]. Under skew, sign(E[clip d]) ≠ sign(E[d]) is possible. State the null precisely, or use a Catoni-style or heavy-tail-robust betting CS (Wang & Ramdas 2023) [unverified; verify before citing].
   - The e-process tests a *mean-return* gap, while the leaderboards and MDE tables are in *Sharpe* units. A Sharpe-difference CS needs a variance-estimation layer.
   - The E[τ] ≈ 2log(1/α)Var/Δ² formula ignores autocorrelation (κ) and β̂ estimation error. Validate it in the simulation (item 1 of the experiments).
5. **Look-ahead and memorisation.** The rta entry I opened (gemini-3.5-flash-2022-blind-s1) has `after_cutoff: null` and `contamination: may_remember`. The proposed clean-vs-may-remember robustness split may be empty for 2020/2022 windows, so check how many entries carry `after_cutoff` scores. Named-mode entries will inflate α_b via memorisation; analyse blind and named separately rather than pooling.
6. **Baselines missing.** The baselines should include:
   - SSRN 7729500's analytic Sharpe-difference interval;
   - Ledoit–Wolf (already planned);
   - rta-bench-1's own per-entry `sharpe_ci95` and `p_sharpe_above_spy` fields. The benchmark already reports per-entry Sharpe CIs, which weakens "nobody measured it".
   - the Hardy et al. G-study estimator;
   - AV-AIVAT-style control variates.
7. **Multiple testing and pre-registration.** These are fine (Romano–Wolf/SPA, e-BH, an OSF pre-registration). But the pre-registration must fix the ρ band and the transport rule before Layer 2 coding, and it must be filed *after* reading SSRN 7729500's methods to avoid a forking-paths critique.
8. **Costs and execution.** Execution rules flip rankings (2610.05077), so execution is a variance source, not just a robustness axis. AI-Trader and rta use different cost models, which adds another confound across benchmarks.

## Feasibility attack
- **Data (actually checked today).**

  | Source | Check | Result |
  |---|---|---|
  | rta-bench repo (`leaderboard/entries`) | HTTP | 200; 67 entries confirmed |
  | rta-bench HF dataset | HTTP | 200 |
  | AI-Trader `agent_data` | HTTP | 200; 6 US models |
  | DeepFund sample db | HTTP | 200 |
  | 91-paper audit repo | HTTP | 200 |
  | trade-bench.live | HTTP | fails (000) |
  | deepfund.paradoox.ai | HTTP | fails (000) |

  The "six benchmarks" framing is therefore really **2 log-level benchmarks, one of them single-run**. The MDE tables for StockBench, LiveTradeBench, AMA and DeepFund would be *computed from transported components*, not measured. Depending on author goodwill for DeepFund/AMA dumps is a real schedule risk.
- **Replay.** rta entries store 50 decision replies plus data hashes. Replaying to daily equity needs the HF frozen prices (Yahoo-derived, "research and education" terms). This is fine for derived returns, but re-host nothing.
- **Compute.** CPU plus about 20–50 GPU-hours of local seeds is fine. API seed runs for frontier models (about $1–15 per seed) are needed to make the seed component representative; budget about $200–500.
- **Skills.** Crossed REML and HAC are learnable. Writing a *valid* heavy-tailed paired e-process with a stopping-time theory is beyond the stated profile (basic probability). Expect it to be the slowest component, and the one reviewers attack hardest.
- **Timeline.** ICAIF 2027 (~Aug) is feasible for a measurement paper. NeurIPS 2027 E&D (~May) is not realistic with the e-process theory included.

## Score & recommendation
**4/10 — Weak reject (ICAIF 2027); Reject at NeurIPS E&D as currently framed.**

Reasons:
- SSRN 7729500 pre-empts the summary-level audit and the "noise band" message.
- Hardy et al. (2610.00651) and AV-AIVAT/PACE cover the generic G-study and paired e-process ideas.
- The remaining contribution, an LLM-agent variance-component D-study, is under-identified on 2 log sources: one scaffold, 3 windows, and 3 seeded backbones.

The idea is salvageable as a focused, honest ICAIF measurement paper.

## Required changes (ranked)
1. **Reposition against SSRN 7729500 and Hardy et al. (2610.00651).**
   - Drop Layer 2 as a headline, or reduce it to a one-paragraph extension of 7729500's analytic interval to LLM papers.
   - Make the core contribution the *log-level* seed × window × backbone D-study for LLM agents, which 7729500 explicitly cannot do because it lacks return series.
   - Cite both papers in the abstract-level positioning, and obtain the 7729500 PDF from the authors.
2. **Fix identification by generating the data the model needs.**
   - Run a *designed* crossed experiment on rta-bench-1: ≥4 backbones (including 2 API models) × ≥2 scaffolds (e.g. the rta default plus one memory/reflection scaffold) × ≥5 seeds × all 3 windows, blind only.
   - Report REML CIs per component and state explicitly that the cross-benchmark MDEs are model-based extrapolations.
   - Drop γ/(αγ) claims if scaffolds cannot be crossed.
3. **Make the e-process coherent with the variance model.**
   - Define the estimand: path-conditional versus regime-averaged gap.
   - Show that a single-window live arena cannot certify regime-averaged skill, and give the δ-inclusive bound.
   - Replace the ad-hoc clipping with a heavy-tail-robust betting CS whose null is E[d] ≤ 0 (or state the clipped-mean null).
   - Validate E[τ] in simulation with autocorrelation and β̂ error.
   - Compare against SharpeArena's seed-paired bootstrap and AV-AIVAT control variates as baselines.

Smaller items:
- Add rta's own per-entry Sharpe CIs as a baseline.
- Analyse blind and named separately.
- Count `after_cutoff` entries before promising the clean/may-remember split.
- Budget the API seeds.

## Author response

*Lead (2026-12-13):* No point-by-point revision was made. In Phase 6 this direction was re-scored at 22.5/37.5 after this review and was **not selected** for the final 10 (see `research_directions/03_selection/scores.md`). The reviewer's points are accepted as the main reasons; the folder was moved to `02_screening/dropped_deep_dives/` and kept as a record.
