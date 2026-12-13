# Review — 18 ncl-llm-forecasters ("Training LLM Forecaster Crowds to Disagree Usefully")

Reviewer 2 (fresh subagent; did not write the proposal). Venue assumed: NeurIPS 2027 main track (secondary: ICAIF 2027, EC 2027/28). Date: 2026-12-13.

**Verdict: not killed. Score 4/10, Weak reject in its current form.** No paper found trains a population of LLM forecasters with an outcome-anchored decorrelation or MSR-profit reward. However, the central theory claims are wrong as written (see the Evaluation attack, items T1–T3). By its own equilibrium logic the proposed reward predicts the failure mode the authors list as their "main risk". The compute plan is also underestimated by roughly 3–5×.

## Summary
The proposal trains K LoRA forecasters on Qwen3-4B with GRPO. Each member's reward is r_i = −(p_i−y)² + λ(p_i − p̄_{−i})², where p̄_{−i} is the leave-one-out (LOO) mean, or alternatively its QSR/LMSR market-scoring profit against the other members. The claimed outcomes are:
- a higher effective number of forecasters N_eff;
- a better linear-pool Brier score;
- a lower simulated-LMSR price error on post-2026-04 Polymarket, Metaculus and ForecastBench questions.

The comparison is against prompt-diversity, input-partitioning, model-selection, MoDA-style and pass@k-style baselines. "Proposition 1" claims that MSR profit and NCL at λ=1 have the same stationary condition.

## Novelty attack

### Search log (independent; phrasings differ from novelty_check.md)
| # | Source | Query / action | Result |
|---|---|---|---|
| R1 | WebSearch | training diverse LLM forecaster ensemble decorrelated errors reinforcement learning 2026 arxiv | Aitchison 2606.29661, InfoDelphi 2607.01661, Spiro 2605.00844, Turtel 2608.28482. None trains members for decorrelation. |
| R2 | WebSearch | LLM agents trained with market scoring rule reward prediction market RL | Turtel 2505.17989 (Brier reward), Evidence Markets 2606.07434, Foresight Arena 2605.00420. No MSR-profit training. |
| R3 | WebSearch | "negative correlation learning" language models fine-tuning ensemble diversity | **Yunis 2608.28948** (dissertation: NCL on LMs; plain NCL "insufficient", joint training collapses, members trained sequentially). **Buschjäger et al. 2011.02952** (GNCL: enforcing diversity can hurt when members are strong). Both are negative evidence, missing from related_work. |
| R4 | WebSearch | multi-agent RL LLM wisdom of crowds aggregation diversity reward calibration | RLCCF 2508.12338 [snippet only], MARL-Focal 2502.04492 (selection), Douven 2607.18269. No trained decorrelation. |
| R5 | WebSearch | jointly train population of LoRA adapters ensemble diversity GRPO probabilistic forecasts | **POETS 2605.07775** (Menet, Krause, Rahimi 2026: GRPO policy ensemble of LoRA branches for epistemic uncertainty); Wang et al. 2609.24328 (jointly trained LoRA ensembles). Neither uses forecasting or a decorrelation reward. |
| R6 | WebSearch | decorrelate LLM agents fine-tuning reduce herding prediction market monoculture training 2026 | Begin 2606.26583; Nous 2606.13038 (prompt-level behaviour injection; proposes fine-tuning as future work); Chong et al. 2611.36764 (herding in the minority game); ICLR 2026 "Information Homogenization Induces Herding in Retrieval-Augmented LLM Agent Markets" [unverified]. No training fix. |
| R7 | WebSearch (openreview.net) | ensemble of language models trained for diversity forecasting Brier leave-one-out reward | Nothing new. Turtel 2505.17989 reports a 7-run independent ensemble (B1-like). |
| R8 | WebSearch | "team reward" / "ensemble reward" RL forecasters, linear/log pooling, extremizing | Peng 2609.33257; **Satopää, Pemantle & Ungar 1501.06943** (extremizing via information diversity; relevant to T2). No team-reward forecaster RL. |
| R9 | OpenAlex forward citations | 2611.23154 (0), 2607.04389 (1: 2607.04382, unrelated), 2606.26583 (5), 2606.29661 (6) | Nothing trains forecaster populations. |
| R10 | arXiv API, Semantic Scholar | boolean queries on ensemble × diversity × RL × forecasting (sorted by date) | 0 hits (probably rate-limited, so not evidence of absence); covered by R1–R8. |
| R11 | Full text of 2611.23154 (lit.py text) | regex "majority, general objective, utility, ensemble, calibration" | See finding N1. |

New ids were verified from the arxiv.org/abs meta tags on 2026-12-13: 2608.28948, 2011.02952, 2605.07775, 2609.24328, 1501.06943, 2611.36764, 2606.13038.

### Findings
- **No killer.** No 2026 paper trains K LLM forecasters jointly on an outcome-anchored decorrelation or market-profit reward.
- **N1 — Stratified Policies (2611.23154) is closer than the proposal admits.** Its objective is a *general* set utility, max E[F(x, y_1..y_k)]; pass@k is only its instantiation. Setting F = −(p̄ − y)² (ensemble Brier of the linear pool) is a one-line plug-in to their framework and code. The paper also cites Tang et al. (2025) for policy-gradient estimators of set objectives such as majority voting [unverified; cited via 2611.23154]. The "λ=1 / team objective" end of the proposal is therefore not new. The proposal's B6 is mislabelled "pass@k-style": the correct B6 is Stratified with F = pooled Brier/log score. That baseline is the real competitor, and the novelty has to come from the λ<1 regime and the market reading.
- **N2 — NCL on LMs has been tried and reported weak.** Yunis (2608.28948) reports joint NCL on language models collapsing and needing sequential training. Buschjäger et al. (2011.02952) show that explicit diversity can hurt strong members. Neither is cited, and a NeurIPS reviewer will raise both.
- **N3 — Cheap decorrelation already suggested.** Turtel et al. 2608.28482 suggest *reward diversity* (members trained under different proper scoring rules) as an ensemble source. That baseline costs nothing extra and is missing.
- Delta vs MoDA (2609.14896) and WALLA (2607.04389) is as stated in novelty_check.md. I agree that neither anticipates the idea.

## Evaluation attack

### Theory (most serious)
- **T1. "At λ=1 the member gradient equals the ensemble-loss gradient" is false for the stated reward.**
  - With the LOO mean m = p̄_{−i}, r_i^{λ=1} = −(p_i−y)² + (p_i−m)² = 2p_i(y−m) + m² − y². This is **linear in p_i**, so it has no interior optimum and pushes every member to 0 or 1.
  - Its derivative 2(y−m) does not depend on p_i, whereas ∂/∂p_i of −(p̄−y)² is −2(p̄−y)/K.
  - Liu–Yao's equivalence uses the *full* mean and a gradient-level stop-gradient trick. In policy-gradient RL that trick does not exist: the policy maximises the realised reward value, and "stop-gradient on p̄_{−i}" is vacuous.
- **T2. In equilibrium the NCL reward does not change the linear pool, so it predicts failure mode (ii).**
  - Take member beliefs q_i. For λ<1 the best response to E[r_i] is p_i* = (q_i − λ m_i)/(1−λ), an anti-herding report.
  - Summing over i gives (1−λ)S = Q − λS, so S = Q: the pooled forecast equals the average of honest beliefs (in the interior, before clipping).
  - So the reporting channel only spreads individual reports. N_eff rises and individual Brier gets worse, while the pool is unchanged (or worse after clipping).
  - Any ensemble gain must come from the members *learning different information*, for example attending to different evidence. The proposal gives no argument for this, and it is implausible when all K members see identical context c_q.
  - This is the core scientific gap. At minimum the paper must state this result, measure the pool of *pre-distortion* beliefs, and add an information channel (evidence partitioning × NCL as a factor, not B4 as a competitor).
- **T3. Proposition 1 is wrong for standard market makers.**
  - In a QSR/LMSR, trader i moves the price to its report, so its profit S(p_i,y) − S(price_before,y) is maximised myopically at p_i = q_i. That is λ=0 (proper), not λ=1.
  - The λ=1 equivalence only holds if the post-trade price is forced to be p̄ (each trader moves the price by 1/K of its disagreement). That is a non-standard, constrained market, and its best response p_i = Kq_i − (K−1)m overshoots wildly.
  - With sequential trading in random order, price_before ≠ p̄_{−i}.
  - The "market-native objective" story therefore needs restating. The likely honest version is: a standard MSR gives λ=0; a 1/K-impact market gives team utility.

### Metrics, leakage and statistics
- **N_eff on raw errors is confounded.** Errors (p_i − y) share the outcome noise y − P(y). Perfectly independent, calibrated forecasters therefore show positive error correlation, and the ρ̄ → N_eff map overstates monoculture. Correlation should be measured on deviations from a reference (market price or the pool), or reported together with Chen's co-failure β and a simulated null.
- **Extremizing baseline missing.** Pooled forecasts of correlated members are under-confident. Post-hoc extremizing of the B1 pool (Satopää et al. 1501.06943) is a one-parameter baseline that may capture most of the Brier gain. Learned pooling (B7) should include it.
- **Power.** The claimed effect is 0.005–0.015 Brier. Post-2026-04 resolved binary questions, after dropping crypto/sports price-threshold markets (unforecastable without prices), number at most ~1–2K, clustered into a few hundred events. With paired per-question SD around 0.03–0.05 and ~300 clusters, SE ≈ 0.002–0.003, so 0.005 is not significant after Holm over 7 baselines. A pre-registered power calculation is needed; drop to 2–3 primary comparisons.
- **Leakage.**
  - Post-2026-04 test questions with a Qwen3 base are fine.
  - The frontier-API reference and B3 members with 2026 cutoffs are not leak-free and must be flagged.
  - Retrieval for Polymarket/Metaculus questions has no stated leak-safe corpus (see F2).
  - OpenForesight's `article_maintext` is the *source* article that generated the question. It must never be retrieved for its own question.
- **Market simulation realism.** A one-shot, K-trader replay with no market price in the prompt is a toy relative to real Polymarket. Comparing against the real closing price is fine as a reference, but claims about "fixing the market" need agents that see prices.
- **Multiple seeds.** 3 seeds is fine. RL variance on noisy binary rewards is high, though, so report the seed spread alongside the CIs.

## Feasibility attack
- **F1. Data mismatch (checked).**
  - The OpenForesight HF card (curl, 2026-12-13; MIT, not gated, last modified 2026-11-15) describes **open-ended string-answer questions**: answer_type such as "string (name)", "string (location)" and "string (date)". They are not binary, so the binary NCL reward does not apply without a conversion pipeline.
  - Its train split covers Jan 2024–Apr 2025 and is synthetic and LLM-generated. The 2026 shards are small (252–635 questions each, mostly Al Jazeera).
  - So binary training data must come from Polymarket/Metaculus, and those come without any retrieval corpus.
- **F2. Polymarket-v1 ends at 2026-04.** The HF file list (curl) stops at OrderFilled/2026_04 and daily_aligned_multi/2026_04_28. It cannot supply prices for the post-2026-04 test window.
  - The Gamma API does return post-period resolved markets (GET checked). Price histories would need the CLOB endpoint, which was not checked.
  - A leak-safe dated news archive (e.g. GDELT or CC-News with date filters) is required and unbudgeted.
  - KalshiBench v1 (HF, 200, not gated) was last modified 2025-12 and has <1K questions.
- **F3. Compute is underestimated 3–5×.**
  - The plan assumes ~300-token rationales and ignores prompt length. With retrieved articles, prompts are ~2–4K tokens. Each question then needs 15 sequences × ~3.3K tokens ≈ 50K tokens of policy forward/backward, or ~500M tokens per 10K-question epoch.
  - Even with LoRA (≈4× forward FLOPs ≈ 8e18 FLOPs), an RTX 4090 at ~35% MFU needs **~1.5 days per epoch**, and a 3090 ~3–4 days. Generation and per-step multi-LoRA weight sync to vLLM come on top.
  - Memory is tight: a colocated vLLM copy plus the training copy of a 4B model is ~16 GB before KV cache and activations. QLoRA saves memory but is slower.
  - Qwen3 "thinking" traces are far longer than 300 tokens. Non-thinking mode may cost forecasting skill.
  - The run count is also undercounted: λ sweep 5×3 + MSR 2×3 + B1/B2/B5/B6 ×3 + mode-token ablation + 8B check ≈ 35–45 runs. That is ≈ **60–150 GPU-days**, which does not fit months 2–5 on one GPU.
  - TRL has no native per-member multi-adapter GRPO, so the custom loop is a month of engineering for a solo undergrad.
- **F4. Why RL at all?** The output that matters is a scalar probability. A K-head (or K-LoRA) probability head trained with the *differentiable* Liu–Yao NCL loss is orders of magnitude cheaper and isolates the objective. RL over rationales is only justified if rationale diversity drives information diversity. That is the T2 question, and it should be tested, not assumed.
- **F5. Small-model skill.** The proposal itself flags 4B Brier ≈ 0.24 without good retrieval. Decorrelating near-chance members gives "diversity as noise" by construction.
- **Theory load.** T1–T3 are within reach of the profile (calculus of quadratic scores). The current errors suggest the analysis has not yet been done.
- **Timeline.** A NeurIPS main submission by mid-May 2027 is unrealistic. A workshop or ICAIF 2027 is realistic only after the descoping below.

## Score & recommendation
| Criterion | Assessment |
|---|---|
| Novelty | Medium-low. Not killed, but the λ=1 end is a direct instance of Stratified Policies' general F, and NCL-on-LMs has negative precedents. |
| Soundness | Weak. T1–T3 are errors in the central claims, and T2 predicts null pooled gains for the reporting channel. |
| Evaluation | Reasonable skeleton. Missing the extremizing, reward-diversity, Stratified-F=Brier and differentiable-NCL baselines; underpowered; N_eff confounded. |
| Feasibility | Poor as scoped: binary data/retrieval gap, Polymarket-v1 coverage gap, 3–5× compute underestimate. |

**Score: 4/10 — Weak reject** (NeurIPS 2027 main). After the changes below, it could be a solid ICAIF 2027 / forecasting-workshop paper (~6/10).

## Required changes (ranked)
1. **Fix the theory and reframe around information, not reporting.**
   - Correct T1: use the full-mean reward, or state that the LOO λ=1 reward is linear and improper.
   - State the T2 equilibrium result (the linear pool is invariant to λ at the reporting level).
   - Restate Proposition 1 (a standard MSR gives λ=0; only a 1/K-impact market gives team utility).
   - Make the testable hypothesis "does NCL training induce members to use *different evidence*?". Cross evidence partitioning (InfoDelphi-style) with λ as a 2×λ factorial, and measure the pool of pre-distortion beliefs.
2. **Add the decisive cheap baselines and fix the metrics.** Add:
   - Stratified Policies with F = pooled Brier/log score (the true B6);
   - a differentiable NCL probability-head ensemble (no RL);
   - K members trained under different proper scoring rules (per 2608.28482);
   - post-hoc extremizing of the B1 pool.

   Measure correlation on deviations from the market price or the pool, and report β. Pre-register 2–3 primary comparisons with a power calculation.
3. **Descope compute and data to what one GPU can do.**
   - Use binary questions only: Metaculus/Polymarket/ForecastBench pre-2025-10 for training, with a named leak-safe dated news source or a short fixed context budget (≤1K tokens).
   - Use Qwen3-1.7B/4B in non-thinking mode, K=4, G=2, ≤3K training questions, a λ grid of 3 values, and 2 seeds.
   - Get price histories after 2026-04 from the Polymarket CLOB/Gamma APIs rather than Polymarket-v1.
   - Re-estimate GPU-days with prompt tokens included, and target ICAIF 2027 / a forecasting workshop rather than NeurIPS main.

## Author response

*Lead (2026-12-13):* No point-by-point revision was made. In Phase 6 this direction was re-scored at 20.0/37.5 after this review and was **not selected** for the final 10 (see `research_directions/03_selection/scores.md`). The reviewer's points are accepted as the main reasons; the folder was moved to `02_screening/dropped_deep_dives/` and kept as a record.
