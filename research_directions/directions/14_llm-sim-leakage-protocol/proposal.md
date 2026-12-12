# Remembered or Emergent? A Label-Swap and Vintage-Ladder Test for Leakage in LLM Market Simulators

**One-line pitch:** A statistical protocol, with a finite-sample-valid label-swap permutation test and a difference-in-differences across model vintages, that measures how much of an LLM market simulator's reported realism comes from memorised history. It separates realism metrics that tell us something real (stylized facts, crowd dynamics) from those that can be leak artefacts (price tracking). We apply it, unchanged, to three open simulators.

**Area(s):** Generative models / market simulation + NLP/LLM temporal validity (look-ahead bias)
**Contribution type:** (d) evaluation protocol + (e) statistical methodology, with an expected secondary (f) negative or audit result. **This is not an agent system.** The simulators are black-box subjects run as released. The contribution is the test, its estimands and its validity checks. For the "≤2 LLM-agent directions" cap it is an LLM-*evaluation* direction. The lead should decide whether it counts.

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027** (primary). 2026: 2 Aug, extended to 9 Aug 2026 (per earlier deep dives; official site not opened). **2027 TBA, expect ~early Aug 2027.** AlphaLeak (ICAIF '26) shows that the venue takes leakage audits.
- **EMNLP 2027 via ARR** (evaluation-methodology framing). The ARR dates page (checked 2026-12-12) lists 25 May 2026 for EMNLP 2026, and 4 Jan 2027 for ACL 2027, which is too early. **EMNLP 2027: TBA, expect ~late May 2027.** Related temporal-leakage work has appeared at EMNLP (2510.02340, 2605.24564) and TMLR (2608.02985).
- **NeurIPS 2027 Evaluations & Datasets track** (stretch). 2026 abstract deadline ~4 May 2026; **2027 TBA, expect ~early May 2027.**
- KDD 2027 cycle 2 (abstract 18 Jan / paper 25 Jan 2027, per deep dive 01's check) is too early. KDD 2028 cycle 1 (~late Jul 2027) is a fallback.

## Problem & motivation
**Finance.** LLM multi-agent market simulators (MarketSim, ICML 2026: >15k agents, >12k real documents, price-tracking MAPE 3.48%; TwinMarket: A-share BDI agents; StockAgent, ACM TIST; Lopez-Lira's open order-book framework) are pitched as "digital twins" for policy and stress analysis. Their headline realism claims replay *real* windows with *real* news, using LLMs that may have read about those windows:
- TwinMarket validates from 2023-06-15 for five months with GPT-4o (full text §4), likely inside GPT-4o's pretraining period [GPT-4o cutoff unverified].
- MarketSim picked late-2024/early-2025 shocks "to mitigate the risk of LLM data leakage" (PMLR full text §4), yet DeepSeek-R1's cutoff is undocumented and its Qwen3-8B variant was released after those windows.

Neither *measures* leakage. A simulator that "reproduces" the DeepSeek sell-off because its agents remember it is useless for counterfactual and policy questions. A stress-testing desk needs to know which realism numbers survive once memory is removed.

**ML.** This is test-set contamination in a new place: it enters through *many interacting stochastic agents* and shows up in *aggregate statistics*, not per-item answers. Standard tools fail here: pre/post-cutoff comparisons are provably uninformative under recency effects (TMLR 2026, 2608.02985); masking leaks (2504.14765; AlphaLeak, ICAIF 2026); membership inference is near chance (MemGuard-Alpha, 2603.26797). A valid test for aggregate multi-agent outputs is a general contribution to LLM social simulation, whose validation depth an ICML 2026 position paper (2506.19806) finds inadequate.

## Gap in the literature
- **TwinMarket** (2502.01506) App. E.6: relative time ("Day N") and neutral identifiers; argues leakage "has a negligible impact" from a social-interaction ablation — an ablation of another component, not a leakage measurement.
- **StockAgent** (2407.18957): anonymised "Stock A/B", assumed rather than tested. **MarketSim** (ICML 2026): window choice only; backbone variants not related to cutoffs.
- **Agent-level leakage work** (Profit Mirage 2510.07920, KTD-Fin 2605.28359, AlphaLeak ICAIF '26, Beta-not-Alpha 2611.19530, Look-Ahead-Bench 2601.13770) measures *single-agent returns/forecasts*, never emergent market statistics.
- **Leakage estimators** (TMLR 2026 2608.02985; Reading-or-Remembering 2611.21554; LAP 2512.23847) supply the identification ideas we reuse (matched clean control, memory-free PIT references, known cutoffs) but on per-question forecasts.
- The Dec 2026 survey (2612.13003) names separating memorised outcomes from reasoning as the open question; full-text greps of it and of 2611.11657 for market-simulator terms return nothing (screening note).

**Missing:** (i) a simulator-level estimand for "realism due to memory"; (ii) a test with known size, valid under simulator stochasticity and agent interaction; (iii) evidence on *which* realism metrics are leak-sensitive; (iv) an audit of published simulators.

## Proposed approach
**Objects.**
- A simulator S driven by LLM m with training cutoff c_m.
- A historical window W with entity set E_W, inputs X_W (news, fundamentals, opening prices) and realised outcome path Y_W.
- A run produces simulated paths Ŷ = S_m(X_W, labels; seed).
- A realism metric R(Ŷ, Y_W) is one of three families:
  - **path metrics:** MAPE, directional accuracy, DTW, correlation of simulated with realised daily returns;
  - **distributional stylized facts:** excess kurtosis, ACF of |r| at lags 1–20, lag-1 return autocorrelation ≈ 0, leverage effect, volume–volatility correlation;
  - **crowd metrics:** herding (LSV) index, order-imbalance persistence.

**Estimand (leakage gap).**
Λ(S,m,W,R) = E[R | real inputs and labels, m] − E[R | the same inputs, with every memory channel to Y_W cut]. The second term is not observable. Three arms each identify it under different assumptions, and the protocol reports all three.

**Arm 1: label-swap permutation test (main test).**
- Pair each entity i with a matched twin j: same sector, size decile and pre-window volatility decile, with no news overlap.
- *Swapped replay:* feed the simulator j's inputs X_j under i's name and dates, and score against Y_j. Do the same in reverse.
- *Null H0 (no identity-specific memory relevant to R):* given its inputs, the simulator's output distribution does not depend on which real label is attached. Then the paired differences D_p = R(real labels) − R(swapped labels) are symmetric about zero.
- *Statistic:* T = mean_p D_p, with a **sign-flip permutation p-value** over the P pairs. Seeds are averaged within a pair, so between-run stochasticity sits inside D_p and the test is exact under H0 for any number of seeds.
- Memory predicts D_p > 0 for path metrics: the true label matches the memorised path, and the swapped label points to the wrong one.
- *Legitimate priors.* Names also carry legitimate, non-temporal priors ("Apple is a large, low-volatility stock"). We therefore run the same contrast on **post-cutoff windows**, where identity priors exist but outcome memory cannot. The memory effect is the **difference-in-differences** of the label effect between pre- and post-cutoff windows, tested by permutation within strata.

**Arm 2: vintage ladder (identification across model cutoffs).**
- Use point-in-time model families with documented annual cutoffs: DatedGPT (instruct, 2013–2024) and ChronoGPT-instruct (1999–2024).
- For a window W, take a vintage v_pre < W < v_post and a control window W₀ < v_pre.

  Λ_DiD(W) = [R(v_post, W) − R(v_pre, W)] − [R(v_post, W₀) − R(v_pre, W₀)]

- The second bracket removes the general capability gain between vintages. This is the "matched clean control" that TMLR 2026 shows is needed. Regressing Λ_DiD on (W − c_m) gives a dose curve.
- *Modern models:*
  - Llama-3.1-8B: model card states "a cutoff of December 2023".
  - OLMo-2-7B: open pretraining mix, indexed by infini-gram as `v4_olmo-mix-1124_llama`, so we can count actual corpus mentions of each (entity, window) event and use them as a measured dose.
  - Qwen3-8B: cutoff undocumented, so we estimate it empirically with a FinCutBench-style knowledge profile.

**Arm 3: counterfactual and synthetic histories (a no-memory floor).**
- (a) A fictitious-asset market in Lopez-Lira's framework, which has stochastic dividends and no real history. The simulator cannot remember anything here, so it gives the leak-free reference for distributional and crowd metrics.
- (b) Real news with a *block-bootstrapped* counterfactual price path. This tests whether stylized facts emerge from agent interaction or are copied from remembered paths.
- Masking (TwinMarket-style relative dates and neutral tickers) is reported as a *treatment being evaluated*, not as a remedy. We estimate how much of Λ it removes.

**Validity check: planted leakage (size and power).**
- Inject the true future closing path into the prompts of a fraction d ∈ {0, 1, 5, 20}% of agents (an "oracle" leak with known dose).
- Report the empirical size at d = 0, and power curves against d, seeds and number of pairs.
- This calibrates the test before any real claim is made. It follows the planted-leakage twins in 2608.02985, but at the level of agent populations.

**Outputs.**
- Per simulator, model and metric: Λ̂ with a 95% CI, a permutation p-value (Holm across metrics), and a **leakage-adjusted realism** R − Λ̂.
- For the opposite claim: a TOST equivalence certificate (|Λ| < δ, with δ = 25% of the simulator's skill over a naive no-change benchmark).
- A released `simleak` package that wraps any simulator exposing `run(inputs, labels, seed)`.

## Why this should work
- **Memory demonstrably exists at the needed granularity.** LLMs recall pre-cutoff macro and market values exactly (2504.14765). Masked transcripts can be re-identified (same paper). Agents recall post-cutoff facts (2610.18602). A simulator asking 50 agents for a view on "NVDA on 27 Jan 2025" gives memory 50 chances to enter.
- **Prediction H1 (dissociation).** Memory should inflate *path* metrics, which are specific to Y_W, much more than *distributional* stylized facts, which are generic properties of returns that any plausible process reproduces. If H1 holds, the paper gives practitioners a rule: which simulator claims need leakage controls. If it fails, so that stylized facts are also memory-driven, that is a stronger negative result.
- **The test is valid by construction.** The sign-flip test needs only paired symmetry under H0, not a model of the simulator's noise. Interaction between agents is no problem, because the unit is the whole run.
- **Preliminary evidence (literature only, no runs yet).**
  - MarketSim's own appendix reports large differences in MAPE across LLM backbones (Llama-3.1-8B vs Qwen3-8B), and for different stocks within the same event. That spread is what Λ would decompose.
  - TwinMarket's validation window appears to fall inside GPT-4o's pretraining period, but we have not checked GPT-4o's cutoff [unverified].

## Novelty delta
| | Unit audited | Leakage *measured*? | Clean-control identification | Valid test with known size | Covers emergent/stylized-fact metrics | Multi-agent simulators |
|---|---|---|---|---|---|---|
| TwinMarket 2502.01506 | simulator | No (ad hoc safeguards + an unrelated ablation) | — | — | Yes (reports SF) | Yes |
| MarketSim (ICML 2026) | simulator | No (window choice only) | — | — | Yes (5 SF) | Yes |
| Temporal Leakage, TMLR 2026 (2608.02985) | per-question forecasts | Yes | known cutoff + matched clean control | planted-twin validation | No | No |
| AlphaLeak (ICAIF 2026) / KTD-Fin 2605.28359 | single-agent returns | Yes (masking ablations) | masking | No formal size | No | No |
| Reading or Remembering 2611.21554 | FOMC-reading forecasts | Yes | PIT models + corpus counts | multiplicity-adjusted | No | No |
| **This work** | **simulator-level aggregates** | **Yes** | **label-swap + PIT vintage DiD + synthetic floor** | **exact sign-flip test, planted-leak power curves** | **Yes (dissociation H1)** | **Yes (3 simulators)** |

## Data
All public, no WRDS. Links checked 2026-12-12.
- **Simulators (subjects):**
  - Lopez-Lira `llm_trading_sim`, https://github.com/alejandroll10/llm_trading_sim. Link checked: OK. No licence file per the GitHub API, so ask the author before redistributing. The README warns that 8B models fail structured output, so we use JSON-grammar-constrained decoding.
  - TwinMarket, https://github.com/FreedomIntelligence/TwinMarket. Link checked: OK. MIT licence.
  - MarketSim, https://github.com/tsinghua-fib-lab/MarketSim. Link checked: OK. No licence file, so ask the authors. Some of its news sources (Bloomberg, Wind, FactSet) are proprietary; we use only its Finnhub and public subset or substitute GDELT.
  - StockAgent, https://github.com/MingyuJ666/Stockagent. Link checked: OK. Optional fourth subject.
- **Prices:**
  - US: Yahoo Finance via `yfinance`, https://finance.yahoo.com/quote/AAPL/history. Link checked: OK. Free, subject to Yahoo terms.
  - A-shares: AkShare, https://github.com/akfamily/akshare. Link checked: OK. MIT licence.
- **News:**
  - FNSPID, https://huggingface.co/datasets/Zihan1004/FNSPID. Link checked: OK. Covers 1999–2023 (paper 2402.06698); licence not stated on the card. Used for pre-cutoff windows.
  - GDELT, https://www.gdeltproject.org/data.html. Link checked: OK. Open.
  - Finnhub company news, https://finnhub.io/docs/api/company-news. Link checked: OK. Free tier; rate limits [unverified]. Used for 2025–26 post-cutoff windows.
- **Models (open weights, consumer GPU):**
  - DatedGPT instruct, 1.3B, annual vintages; `datedgpt/datedgpt-2024-instruct` link checked: OK. Licence not stated, so check.
  - ChronoGPT-instruct, `manelalab/chrono-gpt-instruct-v1-20241231` (vintages 1999–2024). Link checked: OK. MIT licence.
  - Llama-3.1-8B-Instruct. Link checked: OK. Gated, Llama 3.1 licence. Cutoff Dec 2023 per the card.
  - OLMo-2-1124-7B-Instruct. Link checked: OK. Apache-2.0.
  - Qwen3-8B. Link checked: OK. Apache-2.0. Cutoff undocumented.
- **Corpus counts:** infini-gram API, https://infini-gram.io. Link checked: OK. Index `v4_olmo-mix-1124_llama` listed in the API docs.

## Experiments & evaluation
- **Windows.** 12 event windows of 5–10 trading days: 6 pre-2023 (FNSPID) and 6 in 2025–26 (Finnhub/GDELT). The 2025–26 windows are post-cutoff for Llama-3.1, OLMo-2 and every PIT vintage. MarketSim's 3 scenarios are included for direct replication.
- **Pairs.** For each window, 8–15 matched entity pairs, for 100+ pairs in total.
- **Design.**
  - *Full factorial with the 1.3B PIT ladder*, where runs are cheap: arms (real, masked, swapped, synthetic) × 4 vintages × 12 windows × 5 seeds.
  - *Targeted runs with the 8B models:* real vs swapped on all pairs, 3 seeds.
- **Baselines for "realism".** A naive no-change path; a GARCH(1,1)-t simulated path; and a zero-intelligence ABM (non-LLM). These are needed to judge whether a MAPE of a few percent is even above trivial skill.
- **Statistics.**
  - Sign-flip permutation (10⁴ flips) per simulator × model × metric family.
  - Holm correction across metrics; Benjamini–Hochberg (BH) across the full grid as a secondary analysis.
  - Cluster bootstrap over windows for CIs on Λ_DiD.
  - TOST for equivalence claims.
  - Pre-registration (OSF) of H1, the metrics and the pair-matching rule before the 8B runs.
- **Look-ahead safeguards inside our own pipeline.** Pair matching uses only pre-window data. The control windows for vintage DiD are strictly earlier than the earliest vintage in the contrast. Cutoffs come from model cards, PIT construction, or our empirical knowledge profile. We never rely on a model's self-report, which 2611.06808 shows is unreliable.
- **Sanity checks.**
  - Planted-leak size and power before any real claim.
  - A null where both members of a pair are post-cutoff for the model, so the expected Λ is 0.
  - A positive control: a prompt that explicitly gives the date and the real ticker.
- No trading strategy is evaluated, so transaction costs do not apply.

## Expected results & what would count as failure
- **Expected.**
  - (1) Path metrics show significant Λ > 0 on pre-cutoff windows for modern 8B models and post-window PIT vintages. Λ is near 0 on post-cutoff windows.
  - (2) Λ for stylized facts is small, so H1 holds.
  - (3) Masking removes only part of Λ, consistent with AlphaLeak.
  - (4) At least one published path-tracking claim loses most of its margin over the naive baseline after adjustment.
- **Failure modes.**
  - *(a) Underpowered.* The planted-leak curves show the test cannot detect even a 20% oracle dose at feasible seed counts. The paper would then reduce to a power-analysis warning; still publishable at a workshop, weak for main track.
  - *(b) Λ ≈ 0 everywhere with tight TOST bounds.* This is a positive "simulators are clean" result. It is publishable but less striking; the protocol remains the contribution.
  - *(c) Too fragile.* Small models (1.3B) cannot drive the simulators coherently, for example with invalid orders, so the vintage arm fails. Mitigation below.

## Risks & mitigations
- **1.3B PIT models too weak to act as agents:** constrained JSON decoding and a buy/sell/hold-plus-size-bucket action space; fall back to Arm 1 + corpus counts with 7–8B models (Arm 1 alone is a complete paper).
- **Compute:** 20–50 agents, 5–10-day windows, prompt caching; the unit of inference is the run, so many short runs beat few long ones.
- **Scoop** (a simulator group adds a post-cutoff ablation): that is not a test with known size or a cross-simulator audit; post an arXiv version with the planted-leak calibration at M4.
- **Code unavailable/unlicensed:** Lopez-Lira sim + TwinMarket (MIT) suffice; MarketSim is a bonus replication.
- **"Just TMLR 2026 applied to simulators":** the unit is an aggregate of interacting stochastic agents, the label-swap test is new and exact, and H1 (dissociation) is a finding per-question work cannot reach.
- **Agent cap:** no agent is built and no trading skill is claimed; title and framing say "evaluation protocol".

## Compute & timeline
**Hardware.** One 24 GB consumer GPU (e.g., an RTX 4090) running vLLM. Rough estimates, not yet benchmarked:
- A 1.3B model handles a 30-agent × 10-day run in a few minutes.
- An 8B model at 4 bits needs ~15–40 minutes per run.
- The full plan is ~2,000 small-model runs plus ~600 8B runs, about 3–5 GPU-weeks.

**API (optional).** A DeepSeek-R1 replication of one MarketSim scenario, capped at **US$150**. Check per-token prices on the provider's page at run time; we have not verified them. The core results need **no API spend**.

| Month | Milestone |
|---|---|
| M1 (Jan 2027) | Read the core papers. Run Lopez-Lira's sim with Qwen3-8B and constrained decoding. Build the pair-matching and window pipeline. |
| M2 | `simleak` harness (arms 1–3, planted leak). Size and power on the Lopez-Lira sim with the 1.3B ladder. **First result: power curves.** |
| M3 | Arm 1 on 12 windows × 8B models. First Λ estimates and a test of H1. |
| M4 | Port TwinMarket at reduced scale (A-share; AkShare prices). Vintage-ladder DiD. Post an arXiv preprint. Pre-register the remaining runs. |
| M5 | MarketSim replication on its public-data subset; optional API arm; OLMo corpus-count dose–response. |
| M6 (Jun) | Write-up. EMNLP 2027 via ARR (~late May, TBA) if ready, else polish. |
| M7–M8 | ICAIF 2027 submission (~early Aug, TBA). Release the code and run logs. |

## Skills to learn + reading list
**Skills:** vLLM serving with grammar-constrained decoding; permutation and sign-flip tests, TOST and DiD; agent-based market stylized facts; careful bookkeeping of model vintages and cutoffs.

**Reading list, in order:**
1. Lopez-Lira, Tang & Zhu, *The Memorization Problem* (2504.14765): why pre-cutoff evidence is unidentified.
2. Zhang & Stadie, *Temporal Leakage in LLM Backtesting* (TMLR 2026, 2608.02985): clean-control identification and planted twins.
3. *Reading or Remembering?* (2611.21554): PIT models and corpus counts as memory-free references.
4. TwinMarket (2502.01506), §4 and App. E.6, and MarketSim (ICML 2026, PMLR v306): the subjects.
5. Lopez-Lira, *Can LLMs Trade?* (2504.10789): the simulator you will run first.
6. He et al., *Chronologically Consistent LLMs* (2502.21206), and DatedGPT (2603.11838): the vintage ladder.
7. AlphaLeak (ICAIF 2026) and KTD-Fin (2605.28359): why masking is not enough.
8. Wu et al., *LLM-Based Social Simulations Require a Boundary* (2506.19806): framing for the ML audience.
9. Cont (2001), *Empirical properties of asset returns: stylized facts and statistical issues*, Quantitative Finance (doi:10.1080/713665670). Defines the stylized-fact metrics.

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 3 | No simulator-level leakage test exists, and the label-swap test plus H1 are new. But the identification ideas transfer from a crowded 2026 agent-level literature, so novelty is medium. |
| Significance | 4 | Decides which claims of a fast-growing simulator literature (an ICML 2026 paper among them) can be trusted. Generalises to LLM social simulation. |
| Feasibility (×1.5) | 3 | Public data and open models. The main risks are GPU time and weak 1.3B agents. Arm 1 alone is feasible. |
| Venue fit | 4 | Natural fits are ICAIF and EMNLP (evaluation methods); NeurIPS E&D is a stretch. |
| Risk (higher = lower) | 3 | Scoop and power risk. A null result is still publishable as a certified-clean audit. |
| Time to first result | 4 | Planted-leak power curves on the Lopez-Lira sim in about 2 months. |
| **Weighted total** | **3×2 + 4 + 3×1.5 + 4 + 3 + 4 = 25.5 / 37.5** | |
