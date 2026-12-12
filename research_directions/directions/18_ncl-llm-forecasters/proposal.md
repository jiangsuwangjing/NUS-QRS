# Training LLM Forecaster Crowds to Disagree Usefully: Negative-Correlation and Market-Scoring Rewards for Prediction-Market Aggregation

**One-line pitch:** Jointly RL-train K LoRA forecasters on one small open model. Each forecaster's reward is its own Brier score plus a tunable negative-correlation (ambiguity) term, or equivalently its market-scoring-rule profit against the other agents. Then measure whether this restores the effective number of independent forecasters (N_eff) and improves LMSR price accuracy on leak-free, post-cutoff prediction-market questions, compared with prompt, input, selection and output-diversity (MoDA-style) baselines at equal compute.

**Area(s):** Market integrity/design (prediction markets, AI monoculture) + LLMs (RL post-training of forecasters)
**Contribution type:** (c) new method (population RL objective), plus (g) cross-domain transfer of negative-correlation learning and market-scoring rules into LLM post-training.

**Target venues + 2027 deadlines:**
- **ICML 2027**: abstract 14 Jan, paper 22 Jan 2027 AoE, per the icml.cc CFP (seen through search on 2026-12-13). Too early for this project.
- **NeurIPS 2027 main track**: 2027 TBA, expect ~mid-May 2027. This is the primary ML target if Proposition 1 plus the equal-compute win hold.
- **ICML/NeurIPS 2027 forecasting or agents workshop**: the ICML 2026 "Forecasting as a New Frontier of Intelligence" workshop hosted Aitchison et al. 2027 TBA, expect ~May 2027. Low-risk first stop.
- **ACM ICAIF 2027**: 2027 TBA, expect ~early August 2027 (ICAIF 2026: 2 Aug, extended to 9 Aug). This is the market-centred version.
- **ACM EC 2028**: EC 2026 deadlines were 2/9 Feb 2026 (ec26.sigecom.org), and EC 2027 is TBA, expect ~early Feb 2027, which is too early. EC 2028 suits the theory-plus-market version.

## Problem & motivation
**Finance / market design.** Prediction markets aggregate information only when traders' errors are not too correlated, and LLM agents now trade on Kalshi and Polymarket. Three 2026 findings agree:
- DPO-tuned agents have ρ≈0.70, so ten agents give N_eff≈1.4, and their LMSR market loses to one agent (Begin et al. 2606.26583).
- More capable LLM traders behave more alike (Ross et al. 2609.04373).
- Frontier forecasters are tightly correlated on Metaculus (Aitchison et al. 2606.29661).

Ross et al. state the open problem: *"how to decorrelate model populations without sacrificing individual capability"*. A monoculture crowd destroys the market's main function, information aggregation.

**ML.** The ambiguity decomposition and negative-correlation learning (NCL; Liu & Yao 1999; Wood et al. 2301.03962) are standard for neural ensembles, but no paper uses them as an RL reward for LLM populations. LLM population training optimises pass@k (2611.23154) or textual diversity (MoDA 2609.14896; DARLING 2509.02534); neither targets aggregation of calibrated probabilities. Forecasting gives verifiable outcomes: a clean testbed for "train a crowd, not a model".

## Gap in the literature
1. **Diagnosis without a training fix:** Begin et al. (prompt/temperature/mixing only, on TruthfulQA); Kim et al. (ICML 2025) and Spiro (2605.00844) only measure.
2. **Selection and pooling of fixed models:** Aitchison et al. (call fine-tuning for decorrelation "speculative"); Douven (ACM TSC 2026); Peng et al. 2609.33257; Turkmen et al. 2602.08003; WALLA (Luo, Pennock & Wang 2607.04389), a wagering mechanism with leave-one-out payouts over *fixed* LLMs.
3. **Input-side decorrelation:** InfoDelphi (2607.01661, AAAI 2027) partitions evidence.
4. **Single-model forecaster RL:** Turtel et al. 2505.17989 and 2608.28482 (scoring rules compared), OpenForesight 2512.25070, AlphaBet 2610.22684.
5. **Population/diversity RL outside forecasting:**
   - MoDA: one shared policy with mode tokens; reward = quality-gated nearest-neighbour *semantic* distance (MiniLM) scored by a reward model, no ground truth; creative writing and ideation (Qwen3-8B, 4×H200).
   - Stratified Policies (Mahajan, Zhang & Pacchiano 2611.23154): K LoRAs trained jointly for pass@k on reasoning puzzles; "majority voting" listed as future work.
   - UpSkill 2602.22296 and Vector Policy Optimization 2605.22817.

**What is missing:** no study trains a population of forecasters with an *outcome-anchored error-decorrelation* reward for *probability averaging or market aggregation*. None maps out the individual-accuracy vs N_eff frontier as the reward weight λ varies, connects that reward to market-scoring-rule profit, or tests on leak-free post-cutoff markets against prompt, input, selection, MoDA-style and pass@k-style population baselines.

## Proposed approach
**Setup.** A binary question q has retrieved context c_q (offline news dated before a cutoff) and outcome y∈{0,1}. Member i∈{1..K} (K=4–6) is a LoRA adapter π_i on a shared frozen base, Qwen3-4B (bf16 or 4-bit), with Qwen3-8B / Llama-3.1-8B in 4-bit as a scale check. Each member writes a short rationale and a probability p_i. The linear pool is p̄=(1/K)Σp_i.

**Reward family (NCL-GRPO).** For each question we sample G completions per member (G=2–4), giving K·G forecasts. The reward is

  r_i^λ = −(p_i − y)² + λ (p_i − p̄_{−i}^{sg})²,  λ∈[0,1],

where p̄_{−i}^{sg} is the leave-one-out mean of the other members' sampled forecasts, with stop-gradient. Advantages are group-normalised per member (GRPO; DeepSeekMath 2402.03300), with a KL penalty to the base.
- **Ambiguity identity:** (p̄−y)² = (1/K)Σ(p_i−y)² − (1/K)Σ(p_i−p̄)². Here λ=0 gives independent Brier training, and λ→1 gives the team objective. In NCL the member gradient at λ=1 equals the gradient of the ensemble loss.
- Intermediate λ trade individual propriety against ensemble accuracy. That trade-off is the empirical object of study.

**Market-scoring variant (MSR-GRPO).** The K members trade once each, in random order, against a quadratic market maker (QSR) or an LMSR market maker (Hanson). Member i's reward is its scoring-rule profit S(price_after, y) − S(price_before, y).
- **Proposition 1 (to prove, month 1).** Under a QSR market maker, with linear pooling of weight 1/K and the price before i's trade equal to p̄_{−i}, i's profit has the same first-order stationary condition as r_i^{λ=1} (gradient ∝ −(p̄−y)/K).
- Under LMSR with logarithmic pooling, the analogue is NCL on log-odds.
- **Corollary:** "train each agent to profit against the others' market" is a market-native decorrelation objective, and λ<1 corresponds to a trader that also cares about its standalone score. Expected-profit results for MSRs are classical, so the contribution is the LLM-training reading and its empirical test, not new mechanism theory.

**Cheap architecture ablation.** The per-member LoRA adapters are compared with MoDA-style mode tokens in a single LoRA ("You are forecaster i"), trained with the same NCL reward. This separates the *objective* (error decorrelation vs output diversity) from the *parameterisation*.

**Implementation.** A custom loop on TRL/PEFT multi-adapter (`set_adapter`), with vLLM multi-LoRA serving for rollouts. Rewards are batched by question, so all K members answer the same q in the same step. Answer extraction and calibration-format penalties follow Turtel et al.

## Why this should work
- **Theory:** with average member error fixed, more spread around the pool lowers ensemble squared error. At ρ≈0.7 the room for gain is largest, and Begin et al. show N_eff stays flat as agents are added.
- **Precedents:** Stratified Policies beat both a single policy and an independent ensemble at matched compute (pass@k), with emergent specialisation. Aitchison et al.'s least replaceable member was RL-fine-tuned. Turtel et al. 2608.28482 show reward choice changes forecasters' bias/information/noise profiles.
- **Prompting is not enough:** Begin et al.'s prompt and temperature diversity cut ρ only from 0.68 to 0.40, at an accuracy cost. A trained objective can place disagreement where it is informative.

## Novelty delta
| | Trains members? | Objective anchored on outcomes? | Population-level (cross-member) term | Probability aggregation / market | Forecasting, leak-free post-cutoff | Equal-compute diversity baselines |
|---|---|---|---|---|---|---|
| Begin et al. 2606.26583 | DPO (causes problem) | n/a | no (diagnosis; prompt mitigations) | LMSR | TruthfulQA (not decontaminated) | partial |
| Aitchison et al. 2606.29661 | no (selection) | – | correlation-aware selection | averaging | Metaculus, 113 Qs | no |
| MoDA 2609.14896 | yes (1 policy, mode tokens) | **no** (reward model + semantic distance) | nearest-neighbour text distance | no | no (creative / ideation) | vs DARLING, DivPO, SSoT |
| Stratified Policies 2611.23154 | yes (K LoRAs) | yes (binary correctness) | pass@k team utility | no (best-of-k) | no (reasoning puzzles) | vs single, independent |
| WALLA 2607.04389 | no (wagers learned, models fixed) | yes | leave-one-out payout | wagering mechanism | yes | no |
| **This work** | **yes (K LoRAs + mode-token ablation)** | **yes (Brier / log)** | **λ-NCL and MSR profit; λ sweep** | **linear / log pool + LMSR and QSR markets** | **yes (post-cutoff Polymarket, Metaculus, ForecastBench)** | **prompt, input, selection, MoDA-style, pass@k-style** |

## Data
| Dataset | Use | Licence / cost | Link check 2026-12-12/13 |
|---|---|---|---|
| OpenForesight (Chandak et al.): about 52K news-derived questions plus an offline news corpus, quarterly 2025–2026 shards | training questions and leak-safe retrieval context | MIT, free | [huggingface.co/datasets/nikhilchandak/OpenForesight](https://huggingface.co/datasets/nikhilchandak/OpenForesight): **OK** (HTTP 200; shards to aljazeera2026Q3) |
| Polymarket-v1 database (Qin & Yang 2606.04217) | resolved binary markets, price histories as market baseline | CC-BY-4.0, free | [huggingface.co/datasets/TimeSeventeen/Polymarket-v1](https://huggingface.co/datasets/TimeSeventeen/Polymarket-v1): **OK** (200, not gated) |
| Polymarket Gamma API | fresh resolved markets for the post-cutoff test set (2026-H2) | public, free | [gamma-api.polymarket.com/markets?closed=true](https://gamma-api.polymarket.com/markets?closed=true&limit=1): **OK** (GET returns JSON; HEAD gives 405) |
| Metaculus API | resolved binary questions with community forecast | free; API terms (non-commercial research) | [metaculus.com/api/](https://www.metaculus.com/api/): **OK** (200; `/api/posts/?statuses=resolved` returned 200) |
| ForecastBench question and resolution sets | standard benchmark with human-superforecaster reference | free (repo licence to confirm) | [github.com/forecastingresearch/forecastbench-datasets](https://github.com/forecastingresearch/forecastbench-datasets): **OK**; [forecastbench.org](https://www.forecastbench.org): **OK** |
| KalshiBench v1 (<1K Qs) | secondary calibration test | free (HF) | [huggingface.co/datasets/2084Collective/kalshibench-v1](https://huggingface.co/datasets/2084Collective/kalshibench-v1): **OK** (200) |
| MoDA code (for the baseline) | output-diversity baseline | public repo | [github.com/yuanjiayiy/mode-conditioned-diversity-alignment](https://github.com/yuanjiayiy/mode-conditioned-diversity-alignment): **OK** |

Kalshi's public trade API path that was tried returned 404, so KalshiBench is used instead. No [WRDS] data is needed.

**Splits.**
- *Train:* OpenForesight plus Polymarket/Metaculus questions resolved before 2025-10.
- *Validation:* questions resolved 2025-11 to 2026-03.
- *Test:* questions **opened and resolved after 2026-04**, later than the Qwen3 / Llama-3.1 release cutoffs and the training window, with retrieval limited to news before each question's forecast date (Hindcast protocol, 2607.14051).

## Experiments & evaluation
- **Baselines, at equal rollout and gradient-step budget:**
  - B1: K independently trained Brier-GRPO adapters (seeds, λ=0).
  - B2: one Brier-GRPO model with temperature and role-prompt diversity (Begin mitigations).
  - B3: an off-the-shelf cross-family crowd (Qwen, Llama, Gemma, Mistral ≤8B), plus a correlation-aware selection of members (Aitchison).
  - B4: InfoDelphi-style evidence partitioning.
  - B5: a MoDA-style quality-gated semantic-diversity reward on rationales, with Brier as the quality gate.
  - B6: a stratified-policy team objective (λ=1 / pass@k-style group utility).
  - B7: learned linear pooling (Douven / Peng) on top of B1–B5.
  - Reference: one frontier API forecaster and the market price itself.
- **Metrics:**
  - ensemble Brier and log score, plus individual Brier, so the frontier is visible;
  - mean pairwise error correlation ρ̄ and N_eff = K/(1+(K−1)ρ̄), following Begin;
  - the all-wrong / co-failure rate (Chen 2606.27288);
  - ECE;
  - **LMSR and QSR simulated-market price error** at the close of a K-agent replay, including mixed markets with frozen DPO-monoculture agents (does one decorrelated cohort fix the market?);
  - Brier vs the real Polymarket closing price.
- **Statistics:**
  - question-clustered bootstrap CIs (questions cluster by event);
  - paired Diebold–Mariano-style tests on per-question score differences;
  - 3 seeds per configuration;
  - the λ sweep {0, .25, .5, .75, 1} reported as a Pareto curve;
  - Holm correction across the 7 baselines.
- **Leakage safeguards:**
  - test questions created after the base model's release;
  - retrieval cut before the forecast date;
  - a "no-context" probe to detect memorised outcomes (Hindcast);
  - no market price in the prompt.
- **Regime splits:** by category (politics, crypto, sports, economics), by horizon, and by market liquidity.
- **No trading P&L claims.** A betting backtest against Polymarket prices is reported only as a robustness check with a fee and spread haircut.

## Expected results & what would count as failure
**Expected:**
- NCL-GRPO with λ≈0.5 raises N_eff from ~1.5–2 (B1/B2) to ~3 of 5, at <0.005 loss in individual Brier.
- It improves ensemble Brier by 0.005–0.015 and LMSR closing-price error by a similar margin over B1–B5.
- MSR-GRPO behaves like λ≈1, with better ensembles but worse individual calibration (extremising).

**Failure** would be either of these:
- (i) no significant ensemble gain over B3/B4 at equal compute. Decorrelation would then be cheaper via inputs or model mixing, which is a publishable negative result for a workshop or ICAIF.
- (ii) N_eff rises but ensemble Brier does not. That would be "diversity as noise", which is the main risk.

## Risks & mitigations
| Risk | Severity | Mitigation |
|---|---|---|
| Small models near chance (Brier ≈0.24): disagreement = noise | High | Retrieval context (OpenForesight: 4B/8B gain with RL + retrieval); 8B check; liquid questions |
| Scoop by the Stratified-Policies or MoDA groups | High | Workshop version by ~May 2027; differentiate on λ-propriety, MSR link, leak-free markets |
| "Just NCL on LLMs" critique | Medium | Proposition 1, mixed-market experiments, λ frontier as the object |
| Noisy binary rewards | Medium | Per-member group normalisation, large question batches, Turtel recipe |
| Multi-adapter GRPO engineering | Medium | Start with mode tokens in one adapter (TRL), then per-member LoRAs |
| LLM-agent cap (≤2 of 10) | Medium | Framed as ensemble/market-design method, not an agent framework |

## Compute & timeline
**Compute.**
- One 24 GB GPU (RTX 4090 / 3090).
- Qwen3-4B with K=5 LoRA adapters, G=3, ~300-token rationales. About 15 rollouts per question, so 10K questions ≈ 45M generated tokens per epoch. At ~2–3K tok/s with vLLM that is roughly 5–7 h per epoch plus training, so ~1 day per run.
- About 25 runs (λ sweep × seeds × variants) ≈ 25–35 GPU-days.
- Optional cloud A100 for the 8B check: ~150 h × ~$1.5 ≈ **$225**.

**API costs.** The frontier reference and B3 API members on ~1,500 test questions × 3 models × ~4K tokens ≈ 18M input tokens ≈ **$30–90**. Data is free.

| Month | Milestone |
|---|---|
| 1 (Jan 2027) | Read the core papers; prove Proposition 1; build the leak-safe split; LMSR/QSR simulator. **First result:** an off-the-shelf crowd's ρ̄, N_eff and LMSR error on the test set (replicates the monoculture finding on real markets). |
| 2 | Single-adapter Brier-GRPO on Qwen3-4B (B1) working; mode-token NCL variant. |
| 3 | Per-member LoRA NCL-GRPO; λ sweep, 1 seed. **First real result:** the λ frontier. |
| 4 | MSR-GRPO; baselines B2–B6; seeds. |
| 5 (May 2027) | Mixed-market experiments; 8B check. **Submit an ICML/NeurIPS 2027 workshop paper** (or NeurIPS main if the results are strong, ~mid-May). |
| 6–7 | Category and horizon splits; fresh 2026-H2/2027 questions; write-up. **Submit ICAIF 2027** (~Aug). |

## Skills to learn + reading list
Skills to learn: GRPO with TRL/PEFT multi-adapter; vLLM LoRA serving; proper scoring rules; LMSR mechanics; clustered bootstrap.
1. Liu & Yao 1999, *Ensemble learning via negative correlation*, then Wood et al. 2023, *A Unified Theory of Diversity in Ensemble Learning* (2301.03962): ambiguity decomposition.
2. Hanson, *Logarithmic Market Scoring Rules* (J. Prediction Markets): MSR profit.
3. Begin et al. 2606.26583, then Aitchison et al. 2606.29661: the problem.
4. Shao et al. 2402.03300 (GRPO §4), then Turtel et al. 2505.17989 and 2608.28482: the forecaster RL recipe.
5. Chandak et al. 2512.25070 (OpenForesight): data and retrieval.
6. Mahajan et al. 2611.23154 (Stratified Policies), then Yuan et al. 2609.14896 (MoDA): population training.
7. Ye et al. 2607.14051 (Hindcast): leakage.
8. Luo, Pennock & Wang 2607.04389 (WALLA): mechanism-design view of LLM aggregation.

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 3 | No outcome-anchored decorrelation reward for forecaster populations exists. However, NCL is classic, and Stratified Policies (K-LoRA team RL) and MoDA (mode-conditioned diversity RL) sit close by, so novelty is medium. |
| Significance | 4 | Answers an explicitly stated open question (Ross et al.; Aitchison et al.) on AI-market monoculture, and is relevant to both ML ensembles and market design. |
| Feasibility (×1.5) | 3 | A 4B model fits one GPU, and data is free and confirmed. Custom multi-adapter GRPO and weak small-model skill are real hurdles for a solo undergrad. |
| Venue fit | 4 | Forecasting/agent workshops, NeurIPS, ICAIF and EC all fit. |
| Risk (higher = lower) | 2 | Two active groups are one step away, a "diversity = noise" null is possible, and the direction counts toward the LLM-agent cap. |
| Time to first result | 3 | The monoculture replication arrives in month 1; the λ frontier needs about 3 months. |
| **Weighted total** | **3×2 + 4 + 3×1.5 + 4 + 2 + 3 = 23.5 / 37.5** | |
