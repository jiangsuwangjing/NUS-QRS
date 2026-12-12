# ncl-llm-forecasters — Re-screening (sharpened from decorrelated-llm-forecasters)

**Sharpened idea:** Train K LoRA LLM forecasters jointly with GRPO. Each member's reward is its Brier score minus a penalty on its error correlation with the other members: negative-correlation learning (NCL) transferred from ensemble learning. Report the effective number of independent forecasters (N_eff) and the accuracy of the LMSR market aggregate on post-cutoff Polymarket/Metaculus questions in a replay.

## Search log
The first screening's 9 queries are not repeated.

| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API (sort=submittedDate) | `("diversity reward" OR "diversity penalty" OR "diversity regularization" OR "anti-correlation" OR decorrelation OR "negatively correlated") AND (GRPO OR "multi-agent reinforcement" OR population) AND (LLM OR "language model")` (abstract fields) | 22 | 1: **MoDA 2609.14896** (quality-diversity RL with mode-conditioned agents, framed as multi-agent RL) |
| 2 | arXiv API | `("LoRA ensemble" OR "ensemble of LoRA" OR "LoRA ensembles" OR "multiple LoRA adapters") AND (diversity OR correlation OR disagreement) AND (calibration OR uncertainty OR forecast)` | 6 | 2: **Zhai et al. 2401.00243** (diverse reward-LoRA ensembles for RLHF); 2611.32801 (scaling laws of ensemble uncertainty) |
| 3 | arXiv API (sort=submittedDate) | `(Brier OR "proper scoring" OR "log score") AND ("reinforcement learning" OR GRPO OR RLVR) AND (forecasting OR "prediction market" OR Polymarket OR Metaculus) AND (LLM OR "language model")` | 4 | 4 single-model RL forecasters (baselines, not competitors): DeepForecaster 2611.27286, AlphaBet 2610.22684, "Do Your Own Research" 2610.01955, Future-as-Label 2601.06336 |
| 4 | OpenAlex (from 2025-06-01) | `jointly training ensemble of language model forecasters negative correlation penalty reinforcement learning diversity Brier` | 67 | 0 (2507.19477 is a position paper on large-scale forecasting training) |
| 5 | OpenAlex (from 2025-06-01) | `population of LLM agents trained for diversity wisdom of crowds prediction market aggregation reinforcement learning` | 49 | 1 adjacent: "Social Agents: Collective Intelligence Improves LLM Predictions" (ICLR 2026, per OpenAlex; [unverified], no DOI or arXiv ID found) |
| 6 | arXiv API (sort=submittedDate) | `("wisdom of crowds" OR "wisdom of the crowd" OR "crowd of" OR "ensemble diversity") AND (fine-tun* OR "reinforcement learning" OR train*) AND (LLM OR "language model") AND (forecast* OR predict*)` | 23 | 1, already known: Douven 2607.18269 |
| 7 | Semantic Scholar | `negative correlation learning large language models` | 144,391 (top 10 checked) | 0 |
| 8 | Semantic Scholar | `diverse ensemble LLM forecasters correlated errors training` | 124 | 1: Morante & Romero García-Rubio, "Correlation limits the reliability of ensemble decision making with large language models" (Discover Informatics 2026); measurement only |
| 9 | arXiv API (sort=submittedDate) | `("multi-agent" OR population OR ensemble) AND (GRPO OR "group relative") AND (diversity OR diverse OR heterogeneity OR correlation) AND (forecast* OR calibrat* OR "prediction market")` | 4 | 0 (weather and time-series ensembles) |
| 10 | WebSearch (×2: general and OpenReview-restricted) | `"negative correlation learning" LLM fine-tuning ensemble RL 2026`; `site:openreview.net training multiple LLM forecasters jointly diversity reward …` | — | **Not run:** the session's shared WebSearch budget was used up. |

- **Sources:** arXiv API, OpenAlex and Semantic Scholar. WebSearch could not be run because its budget was exhausted.
- **Recent-only queries:** #1, #3, #4, #5, #6 and #9.

## Citation traversal
- **Begin et al. 2606.26583.**
  - Forward: now 5 citers (2611.37177 on obfuscated financial data, an SSRN review, two governance essays). Nothing trains for decorrelation.
  - Backward: done in the first screening.
- **Aitchison et al. 2606.29661.**
  - Forward: 6 citers. They are Peng et al. 2609.33257 (*learned linear pooling* of weaker LLMs; selection and weighting only), FinNLP 2026 "What Ensemble Brier Scores Hide", REALM 2026 "Diversity and Deliberation…", an SSRN sealed-forecast standard, the 2608.23058 survey and 2611.00597. None trains members.
- **Zhai et al. 2401.00243** (closest *training-for-diversity* precedent).
  - Forward: only an ensemble-LLM survey (IEEE TAI 2026) among diversity-related citers.
- **AlphaBet 2610.22684** (RL forecaster baseline).
  - Backward: no ensemble, diversity or crowd references.

## Closest prior work
1. [Preference Optimization Drives Monoculture in LLM Prediction Markets](https://arxiv.org/abs/2606.26583) (Begin et al., arXiv preprint, Jun 2026)
   - *What it does:* DPO causes error correlation (ρ≈0.70, N_eff≈1.4 out of 10) in LMSR markets. It tests only prompt, temperature and model-mixing mitigations.
   - *How it differs:* the sharpened idea trains against the same correlation with an explicit objective.
2. [Diversity is the Strength of the AI Crowd](https://arxiv.org/abs/2606.29661) (Aitchison, Jeen, Shevlane & Day, ICML 2026 Workshop on Forecasting)
   - *What it does:* chooses ensemble members by their correlation on Metaculus questions. It calls decorrelation through fine-tuning a speculative implication.
   - *How it differs:* the sharpened idea trains decorrelation rather than selecting for it.
3. [Forty Shades of Blue: Quality-Diversity Alignment via Mode-Conditioned Reinforcement Learning (MoDA)](https://arxiv.org/abs/2609.14896) (Yuan et al., arXiv preprint, Sep 2026)
   - *What it does:* a shared policy with mode tokens, each mode an "agent", trained with RL to produce *outputs* distinct from the others under a quality gate.
   - *How it differs:*
     - MoDA rewards output dissimilarity on open-ended generation and needs no ground truth.
     - NCL penalises *error* covariance against resolved outcomes. It targets ensemble Brier score via the Krogh–Vedelsby decomposition, not textual diversity.
     - MoDA has no forecasting or market aggregation.
   - This is the most likely "isn't this just X?" reviewer comparison, so the paper must run MoDA-style output diversity as a baseline.
4. [Diverse Evidence, Better Forecasts (InfoDelphi)](https://arxiv.org/abs/2607.01661) (Li et al., AAAI 2027)
   - *What it does:* decorrelates forecasters by partitioning their *inputs*.
   - *How it differs:* that is a strong baseline at equal compute, but no members are trained.
5. [Uncertainty-Penalized RLHF with Diverse Reward LoRA Ensembles](https://arxiv.org/abs/2401.00243) (Zhai et al., arXiv preprint, Dec 2023)
   - *What it does:* diversity-regularised LoRA ensembles of *reward models*, using a nuclear-norm penalty, to quantify uncertainty.
   - *How it differs:* it decorrelates parameters for uncertainty, not forecaster errors for aggregation.
- *Also relevant:*
  - [Correlated Errors in LLMs](https://arxiv.org/abs/2506.07962) (ICML 2025) and Morante & Romero García-Rubio (Discover Informatics 2026) measure correlation without mitigating it.
  - Single-model RL forecasters ([AlphaBet](https://arxiv.org/abs/2610.22684), [Future-as-Label](https://arxiv.org/abs/2601.06336)) supply the GRPO/Brier training recipe to extend.
  - [Two Heads Are Better Than One](https://arxiv.org/abs/2609.33257) (learned pooling of weaker LLMs) is an aggregation baseline.

## Delta statement
No paper trains a population of LLM forecasters with an NCL or ambiguity-decomposition reward. Such a reward has three properties:
- It is computable *per question* as member Brier score minus λ·(p_i − p̄)².
- With λ=1 it is exactly each member's contribution to ensemble Brier.
- It needs no cross-question correlation estimate inside GRPO.

No paper then measures the individual-accuracy vs N_eff frontier and its effect on LMSR-aggregated prices on post-cutoff questions. Prior work diagnoses monoculture, selects or pools fixed models, diversifies inputs or prompts, or trains for *output* diversity (MoDA) rather than *error* decorrelation.

## Verdict: NOVEL (novelty: medium)
The extra searches confirm the first screening: nothing trains forecasters for error decorrelation. The closest new find (MoDA) is a multi-agent-RL diversity objective on generic outputs, not outcome-anchored errors. Novelty stays medium for three reasons:
1. The method is a known ensemble-learning principle applied to LLMs: NCL, and the Krogh & Vedelsby (1994) ambiguity decomposition, which appears in Aitchison et al.'s verified reference list.
2. MoDA and diverse-LoRA-ensemble work make "diversity-regularised RL for LLM populations" a crowded neighbourhood.
3. With small models near chance on forecasting questions, decorrelation may mostly add noise.

To be a NeurIPS/ICML paper it needs one of two things:
- a result linking λ to market-level N_eff under LMSR (not just averaging), or
- a clear win over prompt, input and MoDA-style diversity at equal compute.

Caveat: WebSearch was unavailable for this idea, so OpenReview and workshop papers were not checked directly. Recheck before committing.

## Feasibility
- **Data.** These hosts were not opened from this sandbox.
  - **Questions:**
    - [ForecastBench](https://arxiv.org/abs/2409.19839) question sets (https://www.forecastbench.org).
    - The Metaculus public API (https://www.metaculus.com/api/).
    - The Polymarket Gamma API (https://gamma-api.polymarket.com) and HF `TimeSeventeen/Polymarket-v1` (https://huggingface.co/datasets/TimeSeventeen/Polymarket-v1).
    - [KalshiBench](https://arxiv.org/abs/2512.16030).
  - **Replay protocol:** [Hindcast](https://arxiv.org/abs/2607.14051) (leak-free).
  - **Splits:** train on questions resolved before the base model's cutoff plus a buffer; test only on questions resolved after it.
- **Compute.**
  - K=4–8 LoRA adapters on one 1.5–4B base with GRPO fits a 24 GB GPU. The group size is shared across members, and the reward needs all K members' forecasts on the same question in the same step, so batch by question.
  - 7–8B needs 4-bit weights and small groups.
  - A retrieval-free variant is cheapest, but accuracy will be low. A cached-news retrieval context, e.g. from ForecastBench or Hindcast snapshots, is recommended.
- **Effort.** About 5–6 person-months.
- **Skills gap:**
  - GRPO with TRL or verl and multi-adapter training: moderate, learnable from the student's RL background.
  - Proper scoring rules and ensemble theory: short reading.
  - LMSR simulation: simple.
- **[WRDS]:** not needed.
- **Score: 4/5.**

## Venue fit
- **NeurIPS/ICML main track:** as an ensemble-diversity method for LLM post-training. The ICML 2026 forecasting workshop (where Aitchison et al. appeared) is a lower-risk first stop.
- **EMNLP/ACL:** if framed as LLM populations and forecasting.
- **ICAIF or ACM EC:** if the LMSR market-aggregation result (price accuracy, information aggregation) is central.
