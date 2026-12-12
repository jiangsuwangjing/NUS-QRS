# decorrelated-llm-forecasters — Novelty screening

**Idea:** Train or prompt populations of LLM forecasters to minimise error correlation, as in negative-correlation learning, and measure information aggregation in prediction-market replays (gap GM-J3).
*Clarification:* the target is the "decorrelate without losing individual accuracy" question posed by Ross et al. (2609.04373). Success is measured by the effective number of independent forecasters (N_eff), ensemble or market Brier score, and LMSR market-price accuracy in a leak-free Polymarket or Metaculus replay.

## Search log

| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `("negative correlation learning" OR decorrelat* OR "error correlation" OR diversity) AND (LLM OR "language model") AND (forecast* OR "prediction market")` (relevance) | 251 | 6: Begin et al. 2606.26583; Aitchison et al. 2606.29661; Li et al. (InfoDelphi) 2607.01661; Douven 2607.18269; Okawa 2612.03445 (NeurIPS'26); Schoenegger et al. 2402.07862 |
| 2 | arXiv API (sort=submittedDate) | `(monoculture OR "correlated errors" OR homogeniz*) AND (LLM OR "language model") AND (forecast* OR "prediction market" OR "wisdom of crowds" OR aggregation)` | 12 | 3: Begin et al.; Spiro 2605.00844 (correlated AI forecasting errors); Kohli 2605.29800 ("Nine judges, two effective votes") |
| 3 | arXiv API | `("negative correlation" OR "ensemble diversity" OR "diversity regularization" OR "diverse ensemble") AND (LoRA OR "fine-tuning" OR finetuning) AND (LLM OR "language model")` | 26 | 0 forecasting-relevant (scaling laws of ensemble uncertainty 2611.32801 is tangential) |
| 4 | OpenAlex (from 2025-06-01) | `training diverse LLM forecasters ensemble decorrelated errors prediction market aggregation` | 26 | 1: InfoDelphi 2607.01661 |
| 5 | WebSearch-OpenReview | `site:openreview.net "negative correlation" OR "error correlation" training diverse LLM ensemble forecasters fine-tuning diversity objective` | 10 | 3: Aitchison et al.; Douven; Turkmen et al. 2602.08003 (information-theoretic LLM ensemble selection) |
| 6 | WebSearch-ACL | `site:aclanthology.org LLM forecasters diversity ensemble prediction polls correlated errors 2026` | 10 | 2: Gebele et al., REALM 2026 (*Diversity and Deliberation in Homogeneous LLM Prediction Polls*); AIA Forecaster report 2511.07678 |
| 7 | OpenAlex (from 2025-06-01) | `diversity-aware fine-tuning population of language models ensemble negative correlation quality-diversity` | 4110 | 2 adjacent: Chen et al. 2509.04784 (ICLR'26, within-model response diversity); Dhar/Das/Deb GECCO'26 (multi-objective SLM ensemble selection) |
| 8 | arXiv API, sharper version | `all:"negative correlation learning" AND (all:LLM OR all:"language model" OR all:transformer OR all:LoRA)` | 1 | 0 (only 1908.09066, deep NCL for regression, 2019) |
| 9 | arXiv API (sort=submittedDate), sharper version | `(forecasting OR "prediction market") AND (GRPO OR "reinforcement learning" OR "fine-tuning") AND (diversity OR ensemble OR population) AND (LLM OR "language model")` | 58 | 1: Begin et al. (the only paper that trains or tunes and measures correlation) |

The searches used 4 kinds of source: arXiv API, OpenAlex, WebSearch restricted to OpenReview, and WebSearch restricted to the ACL Anthology. Queries 2, 4, 7 and 9 were restricted to recent work.

## Citation traversal

- **Begin et al. 2606.26583.**
  - Backward references: Kleinberg & Raghavan (PNAS 2021), Schoenegger et al. (Sci. Adv. 2024), Kim et al. (ICML 2025). Nothing closer.
  - Forward citations (5): a review (SSRN 7549841) and unrelated work. Nothing closer.
  - Full-text check: its "mitigations" are only **temperature diversity, role-prompt diversity and cross-model mixing** (ρ falls from 0.68 to 0.40). They are tested on **TruthfulQA binary**, not on forecasting questions. The paper itself flags "Testing on decontaminated benchmarks is an important future direction."
- **Aitchison et al. 2606.29661.**
  - Backward references: Krogh & Vedelsby (1994), Brown et al. *Diversity creation methods* (2004), Wood et al. *Unified theory of diversity* (2023), ForecastBench, Schoenegger et al. Nothing closer.
  - Forward citations (6): Peng et al. 2609.33257 (aggregating weaker LLMs for forecasts, ForecastBench); Aluguvelly, FinNLP 2026 (*What Ensemble Brier Scores Hide: Evidence Routing…*); Gebele et al., REALM 2026; a forecasting-agents survey 2608.23058.
  - None of these *trains* forecasters for decorrelation. The Aitchison paper explicitly calls deliberate decorrelation "via task-specific fine-tuning" a speculative implication rather than something it tested.

## Closest prior work

1. [Preference Optimization Drives Monoculture in LLM Prediction Markets](https://arxiv.org/abs/2606.26583) (Begin et al.; arXiv preprint 2026).
   - What it does: DPO-tuned agents have ρ≈0.70 and N_eff≈1.4 out of 10. Ablations show preference optimisation is the causal driver. Prompt and temperature mitigations are tested in an LMSR market.
   - How it differs: it diagnoses the problem with prompt-level mitigations only, on a non-forecasting benchmark. It does not train for decorrelation.
2. [Diversity is the Strength of the AI Crowd](https://arxiv.org/abs/2606.29661) (Aitchison, Jeen, Shevlane, Day; ICML 2026 Workshop on Forecasting).
   - What it does: on Metaculus questions, frontier LLMs are tightly correlated. Optimal fixed-budget ensembles *select* low-correlation members, and an RL-fine-tuned model is the least replaceable.
   - How it differs: selection and allocation over fixed models, without a decorrelation objective. The test set is only 113 questions.
3. [Diverse Evidence, Better Forecasts: Multi-Agent Deliberation Under Information Asymmetry](https://arxiv.org/abs/2607.01661) (Li et al.; accepted at AAAI 2027).
   - What it does: identical evidence causes herding. Partitioning evidence across agents lowers error correlation and improves forecasts.
   - How it differs: decorrelation through *inputs* (routing and prompting), not through training. It already covers the "prompt" half of this candidate.
4. [Don't Always Pick the Highest-Performing Model: An Information Theoretic View of LLM Ensemble Selection](https://arxiv.org/abs/2602.08003) (Turkmen, Buyukates, Bastopcu; arXiv preprint 2026).
   - What it does: a Gaussian-copula model of correlated LLM errors and mutual-information-based budgeted selection, with an error floor.
   - How it differs: selection only, and not tested on forecasting or markets.
5. [Correlated Errors in Large Language Models](https://arxiv.org/abs/2506.07962) (Kim, Garg, Peng, Garg; ICML 2025).
   - What it does: large-scale evidence of correlated errors across LLMs.
   - How it differs: measurement only, with no mitigation.

Adjacent: [Post-training LLMs for Diverse High-Quality Responses](https://arxiv.org/abs/2509.04784) (ICLR 2026) optimises *within-model* output diversity, not cross-model error correlation. [Hindcast](https://arxiv.org/abs/2607.14051) (arXiv 2026) is the leak-free Polymarket replay protocol to reuse. [Wisdom of the silicon crowd](https://doi.org/10.1126/sciadv.adp1528) (Science Advances 2024) shows LLM ensembles can match human crowds.

## Delta statement

No paper trains a *population* of LLM forecasters with an explicit **negative-correlation or ambiguity-decomposition objective**: for example, a GRPO or LoRA reward of Brier score minus λ times the covariance of each member's error with the population-mean error. None then measures the trade-off between individual accuracy and N_eff, and the resulting market accuracy, on leak-free post-cutoff prediction-market questions. Existing work measures monoculture, selects diverse models, or diversifies inputs and prompts.

## Verdict: INCREMENTAL

As stated ("train **or prompt**"), the prompt and selection half is taken by InfoDelphi (2607.01661), Aitchison et al. (2606.29661), Begin et al.'s role and temperature mitigations, and Gebele et al. (REALM 2026). The monoculture diagnosis is also taken (Begin; Kim et al. ICML'25; Spiro 2605.00844).

**Sharper version (assessed NOVEL, medium novelty):** *Negative-correlation RL for LLM forecaster populations.* Jointly fine-tune K LoRA adapters on one open base model with GRPO. The reward is each member's proper score plus an NCL penalty on error covariance with the population mean, following the Krogh–Vedelsby / Brown ambiguity decomposition. Show that this beats prompt or temperature diversity and cross-family mixing at equal compute. Evaluate on post-cutoff Polymarket or Metaculus questions via Hindcast-style replay, reporting N_eff, ensemble Brier score and LMSR price error.

Extra queries 8 and 9 found no NCL-for-LLM or diversity-regularised forecaster RL. A reviewer will still call it "NCL applied to LLMs" unless the paper adds something more, such as a theory result linking λ to market-level N_eff, or showing that the gain survives aggregation by an LMSR rather than a simple average.

## Feasibility

- **Data:**
  - ForecastBench questions (ICLR 2025, [2409.19839](https://arxiv.org/abs/2409.19839)); its public GitHub was not reachable from this sandbox.
  - Metaculus resolved questions through its public API (not checked here).
  - Polymarket-v1 (HF `TimeSeventeen/Polymarket-v1`, per verified [2606.04217](https://arxiv.org/abs/2606.04217)).
  - KalshiBench (2512.16030).
  - Use only questions resolved after the base model's cutoff to avoid leakage.
- **Compute:**
  - K = 4–8 LoRA adapters on a 1.5–4B model with GRPO fits a 24 GB consumer GPU.
  - 8B models with GRPO and several samples per prompt are tight; use 4-bit quantisation and small group sizes.
  - Retrieval-free prompting keeps costs low but limits accuracy.
- **Effort:** about 5–7 person-months.
- **Skills gap:** RL fine-tuning of LLMs (GRPO/TRL), proper scoring rules, ensemble theory, LMSR simulation. These are learnable from the student's RL and LLM-course background.
- **Main risk:** small models are close to chance on real forecasting questions, so decorrelating them may only add noise. Mitigate with retrieval context or by also reporting a stronger base model.
- **Feasibility score: 4/5.**

## Venue fit

NeurIPS or ICML (main track or a forecasting workshop as a first step) as an ML-methods paper on ensemble diversity for LLMs. EMNLP or ACL if framed around LLM populations and forecasting. ICAIF if the market-aggregation (LMSR) result is central. The NeurIPS 2026 acceptance of Okawa 2612.03445 (diversity in LLM ecosystems) shows reviewer interest in the topic.
