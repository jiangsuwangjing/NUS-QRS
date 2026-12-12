# Novelty check — 18 ncl-llm-forecasters (2026-12-12/13)

## 1. Search log
Queries S1–S18 come from the two screening files (`02_screening/decorrelated-llm-forecasters.md` #1–9 and `ncl-llm-forecasters.md` #1–9); they are summarised, not repeated. N1–N9 are new queries run today. Sources used today: arXiv API, OpenAlex, Semantic Scholar, WebSearch (general and OpenReview-restricted), and arXiv/OpenAlex citation traversal.

| # | Source | Query | Hits | Relevant |
|---|---|---|---|---|
| S1–S9 | arXiv, OpenAlex, WebSearch-OpenReview, WebSearch-ACL | screening 1 (NCL/decorrelation × LLM × forecasting/prediction market, monoculture, diversity fine-tuning) | — | Begin 2606.26583, Aitchison 2606.29661, InfoDelphi 2607.01661, Turkmen 2602.08003, Kim 2506.07962, Spiro 2605.00844 |
| S10–S18 | arXiv, OpenAlex, Semantic Scholar | screening 2 (diversity reward × GRPO/population; LoRA ensembles; Brier RL forecasting; wisdom of crowds × training) | — | MoDA 2609.14896, Zhai 2401.00243, AlphaBet 2610.22684, Future-as-Label 2601.06336 |
| N1 | arXiv API (sort=submittedDate) | `(abs:"negative correlation" OR abs:"ambiguity decomposition" OR abs:"error correlation" OR abs:decorrelat*) AND (abs:LLM OR abs:"language model") AND (abs:forecast* OR abs:ensemble)` | 10 | Chen 2606.27288 (co-failure ceiling); Spiro; Begin; InfoDelphi. **None train for decorrelation.** |
| N2 | arXiv API (sort=submittedDate) | `(prediction market OR Polymarket OR Metaculus OR ForecastBench OR "forecasting questions") AND (GRPO OR RL OR RLVR OR fine-tun*) AND LLM` | 8 | Single-model forecaster RL only: Turtel 2505.17989, OpenForesight 2512.25070, 2611.27286, 2610.01955, 2601.06336 |
| N3 | arXiv API (sort=submittedDate) | `(population OR "multiple adapters" OR LoRA OR multi-agent) AND (diversity) AND (wisdom of crowds OR crowd OR aggregation) AND LLM AND (train* OR reinforcement)` | 46 | 0 relevant (federated LoRA, societies-of-thought) |
| N4 | OpenAlex (from 2026-06-01) | `negative correlation learning reinforcement learning ensemble of language models diversity` | 11,216 (top 15 read) | 0 |
| N5 | OpenAlex (from 2026-06-01) | `training LLM forecasters jointly diverse ensemble Brier prediction market` | 124 (top 15 read) | Douven (ACM TSC 2026); **WALLA 2607.04389** (new, mechanism-side); LEAP (EMNLP 2026, elicitation/aggregation) [not verified, not cited]; Peng 2609.33257 |
| N6 | WebSearch (OpenReview-restricted) | `site:openreview.net negative correlation learning LLM forecasters ensemble diversity reinforcement learning Brier` | 10 | **Turtel et al. 2608.28482** (scoring rules shape forecasters; new); Douven; Aitchison. No population training. |
| N7 | WebSearch | `"negative correlation" reward GRPO ensemble language models diversity forecasting 2026` | 10 | SCATTER 2604.15788 (GRPO diversity of hypothesis *sets*); DRA-GRPO. No NCL reward. |
| N8 | WebSearch | `train LLM agents with market scoring rule profit reward prediction market information aggregation reinforcement learning 2026` | 10 | Evidence Markets 2606.07434 (LMSR for evidence crowdsourcing, not agent training) [snippet only]; Foresight Arena 2605.00420 [snippet only]. **No MSR-profit training of LLMs.** |
| N9 | OpenAlex (from 2026-06-01) + Semantic Scholar | `population of LoRA adapters jointly trained ensemble aggregation probabilistic forecasts calibration`; `training diverse LLM ensemble forecasters negative correlation` | 12 / 429 | 0 (S2 rate-limited) |

- **Restricted to the last 6 months:** N1 and N2 (sorted by date, hits through Nov 2026), N4, N5 and N9 (from 2026-06-01).
- **Not run:** arXiv title queries for Letzelter/UpSkill/VPO hit 429. Those papers were found instead through WebSearch and the Stratified-Policies reference list, then verified on arxiv.org/abs.

## 2. Citation traversal
- **Begin et al. 2606.26583.**
  - Forward (OpenAlex, 5): 2611.37177 (obfuscated financial data), a Zenodo/PhilPapers essay, two SSRN reviews. Nothing trains for decorrelation.
  - Backward: done in screening (Kleinberg & Raghavan; Schoenegger; Kim et al.).
- **Aitchison et al. 2606.29661.**
  - Forward (6): 2611.00597 (multi-estimate elicitation), SSRN 7653679, Peng 2609.33257, survey 2608.23058, FinNLP 2026 "What Ensemble Brier Scores Hide", REALM 2026 "Diversity and Deliberation…". None trains members.
  - Backward: classic ensemble-diversity theory (Krogh & Vedelsby 1994 and Brown et al., listed in its reference list and not cited here [unverified]), Wood et al., ForecastBench.
- **MoDA 2609.14896** (flagged).
  - Backward (OpenAlex, 63 refs): DARLING, DivPO, Verbalized Sampling, Artificial Hivemind, NoveltyBench, DIAYN, "Celebrating diversity in shared MARL". **No forecasting, ensemble-aggregation or NCL references.**
  - Forward (2): **Learning Stratified Policies 2611.23154 (new threat)** and Sharpening Tax 2610.01509 (pass@k vs pass@1, agentic; not relevant).
- **Stratified Policies 2611.23154.**
  - Full text checked: K=5 rank-32 LoRAs, GRPO with group-mean or LOO advantage, pass@k on Arithmetic, Knights-&-Knaves, Sudoku and GSM-Symbolic (Qwen2.5-1.5B, Llama-3.1-8B).
  - No forecasting, calibration, Brier score or market terms.
  - "Majority voting" appears as future work.

## 3. MoDA (2609.14896), compared precisely
| Dimension | MoDA | This work |
|---|---|---|
| Population | One shared policy; 6 abstract role tokens ("You are role k") | K separate LoRA adapters, plus a mode-token ablation that copies MoDA's parameterisation |
| Reward | Quality from a reward model (Skywork-Reward-V2) with a prompt-adaptive gate (threshold from 5 frozen-policy samples) **×** nearest-neighbour cosine distance of MiniLM embeddings, **+** length, language and role-leak penalties | −Brier(p_i, y) + λ·(p_i − p̄_{−i})², or the member's QSR/LMSR profit against the others |
| Ground truth | None (open-ended) | Resolved binary outcomes |
| What is diversified | Surface/semantic text | **Errors** of probabilistic forecasts relative to the outcome |
| Aggregation | Optional ranking or downstream merging; none evaluated | Linear/log pool and LMSR/QSR market price; N_eff, ensemble Brier |
| Theory | MARL motivation; no decomposition | Ambiguity decomposition; Proposition 1 links MSR profit to NCL λ=1 |
| Evaluation | SBERT, E-Vendi, discriminator diversity; 7 capability benchmarks; HypoBench, PreScience, NoveltyBench, Infinite-Chat | Post-cutoff Polymarket, Metaculus, ForecastBench; leak-free (Hindcast) |
| Compute | Qwen3-8B; about 24 h on 4×H200 per run | Qwen3-4B on one 24 GB GPU (8B 4-bit check) |

**Verdict on MoDA:** MoDA does not anticipate the idea. Its diversity has no outcome anchor and would reward forecasters that phrase rationales differently while reporting the same probability. Its mode-token trick is useful here as a cheap parameterisation, and its reward (with Brier as the quality gate) becomes baseline B5.

## 4. Closest 3–5 papers
| Paper | Trains population? | Objective | Aggregation/market | Forecasting | Gap left |
|---|---|---|---|---|---|
| Stratified Policies 2611.23154 | yes (K LoRAs) | pass@k team utility | best-of-k | no | continuous proper-score team utility, λ-propriety trade-off, markets, forecasting |
| MoDA 2609.14896 | yes (mode tokens) | semantic distance × quality gate | none | no | outcome-anchored error decorrelation |
| Begin et al. 2606.26583 | no (DPO causes the problem) | — | LMSR | partly (TruthfulQA) | training-time fix |
| Aitchison et al. 2606.29661 | no (selection) | — | averaging | yes | training-time decorrelation |
| WALLA 2607.04389 | no (wagers only) | LOO wagering payout | wagering mechanism | yes | training members on that payout |

## 5. Verdict: NOVEL — novelty: medium (lowered slightly since screening)
No paper trains a population of LLM forecasters with an outcome-anchored negative-correlation or market-scoring reward and evaluates N_eff and market accuracy on leak-free questions. Novelty is lower than at screening for two reasons:
- **Stratified Policies (Nov 2026)** already establishes joint K-LoRA GRPO training for a *set* utility, beating independent ensembles. Our λ=1 objective is formally an instance of their general "k-sample inference-time objective" framework, although they only instantiate pass@k.
- NCL itself is classic.

The defensible contribution is in three parts:
1. The λ-indexed frontier between individual propriety and ensemble accuracy for probabilistic forecasters.
2. The MSR-profit ≡ NCL link, which gives a market-native training objective.
3. The market-level evidence (mixed monoculture markets, post-cutoff questions).

Scoop risk is high; a quick workshop version is advised.
