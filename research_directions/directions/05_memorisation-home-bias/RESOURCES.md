# Resources — Memorisation Home Bias: Do LLMs Leak More Look-Ahead in Their Home Market and Language? Evidence from Bilingual Hong Kong Disclosures

*Direction 05 of 10. A self-contained resource pack for whoever carries out this direction. Generated 2026-12-13 from
every file written for this idea in Phases 1–7 (landscape, screening, deep dive, review, verification).*

**Pitch.** Hong Kong issuers publish the *official* English and Traditional-Chinese versions of the same announcement at the same timestamp, and HK-listed firms split into mainland-linked (A+H, H-share, red-chip) and HK-local issuers. Combining these two facts with the staggered, language-specific knowledge cutoffs of open-weight base models gives a within-event triple difference: model origin × issuer type × text language. It is the first identified test of whether outcome memorisation of financial events is larger in a model's "home" market and language, and whether the effect comes from the *market* or the *language*.

**Start here:** [proposal.md](proposal.md) (plan, method, evaluation, timeline) → [review.md](review.md) (what a hostile
reviewer attacked and how the plan changed) → [related_work.md](related_work.md) (annotated closest work) →
[novelty_check.md](novelty_check.md) (search logs you can re-run, Phase 7 citation audit) → [references.bib](references.bib).

Contents: 1. Reading list · 2. Closest prior work · 3. Datasets · 4. Code repositories · 5. Venues and deadlines ·
6. All papers cited in this direction (57) · 7. More papers found while screening this idea (20) · 8. Wider
context · 9. Tools for keeping the literature current · 10. Open checks before starting

## 1. Reading list and skills (in reading order)

**Skills:** event studies; staggered DiD; randomisation and permutation inference with few treated units; base-model log-prob scoring with vLLM; CJK PDF extraction; Traditional/Simplified conversion.

**Reading list, in order:**
1. Li et al., *FinCutBench* (2611.11588): §5, App. D.3/E.
2. Yao et al., *Data Contamination Can Cross Language Barriers* (EMNLP 2024).
3. Gao, Jiang & Yan, *Detecting Lookahead Bias in LLM Forecasts* (2512.23847).
4. Lopez-Lira, Tang & Zhu, *The Memorization Problem* (2504.14765).
5. Roy & Roy, *MemGuard-Alpha* (2603.26797).
6. Cao, Wang & Xiang, *When LLMs Go Abroad* (SSRN 5440116).
7. Srivastava et al., *OWL* (2505.22945).
8. Callaway & Sant'Anna (2021); Goodman-Bacon (2021).
9. Cameron, Gelbach & Miller (2008), on few-cluster inference.
10. Lang, Stice-Lawrence, Wong & Wong, *TAR* 2026 (translation differences).

## 2. Closest prior work (novelty delta)

These are the papers a reviewer will compare you against. Re-check them for new versions before submitting.

| Dimension | FinCutBench 2611.11588 | Yao et al. EMNLP 2024 | MemGuard-Alpha 2603.26797 | Cao–Wang–Xiang SSRN 5440116 | LAP 2512.23847 | **This work** |
|---|---|---|---|---|---|---|
| Outcome | knowledge boundary (MCQ) | benchmark score under injected contamination | MIA contamination score / filtered alpha | forecast optimism | look-ahead premium | timed outcome recall (+ return premium, ICAIF) |
| Language varied with market fixed | No | translation, no market | No | No | No | **Yes (official EN/ZH-T, + ZH-S)** |
| Natural timing (cutoffs) | Yes, per model | No (injected) | cross-model cutoff disagreement | No | proxy | **Yes, per model × language** |
| Origin contrast | descriptive | No | No | 2 closed models | No | **8–10 open bases, model-level RI** |
| Market axis | CN vs US (= language) | — | US | CN | US | **mainland-linked vs HK-local, A+H separate** |

## 3. Datasets

Copied from the proposal. "Link checked" notes come from alex's machine (2026-12-12/13); the cloud sandbox could not
open data hosts.

- **HKEXnews** (https://www1.hkexnews.hk/search/titlesearch.xhtml?lang=en and ?lang=zh; 200, checked 2026-12-12). Free; scrape politely. **Price-sensitive subset:** inside information, results announcements and profit warnings, identified by HKEX headline category. Counted in M1 before any power claim.
- **Universe:** HSI and HSCEI constituents for the gate (point-in-time lists from Hang Seng Indexes); the full Main Board for the extension. A+H, H-share and red-chip flags come from HKEX issuer lists [these lists not yet opened; point-in-time availability to verify in M1].
- **Prices (outcome sign):** HKEX daily quotations as primary [not yet opened], yfinance as a cross-check. Delisted and suspended stocks are flagged, not dropped. Suspension days are excluded, and AR is measured from resumption.
- **OpenCC** (https://github.com/BYVoid/OpenCC; 200): Traditional→Simplified conversion. **MT:** an open MT model (or <$50 of a commercial API) for VD_e.
- **Models** (Hugging Face; 200 per the reviewer's check). CN: Qwen2.5-7B, Qwen3-8B-Base, deepseek-llm-7b-base, glm-4-9b (zai-org). US: Llama-3.1-8B (gated), gemma-2-9b (gated), OLMo-2-1124-7B. Further vintages are added after the cutoff step to fill the support matrix. Fallback: 4-bit ~30B bases.
- **External cutoff probes:** FinCutBench bank (https://github.com/FinCutBench/FinCutBench; 200).
- **Not used:** TDnet's public viewer is a 31-day rolling window, and EDINET (free API key) holds statutory filings rather than timely-disclosure pairs. The JP cell is therefore dropped. KR (OpenDART, MT only) and US are deferred to the ICAIF extension.
- **[WRDS]:** not needed. **Cost:** ~$0–50.
- **Licences** [unverified; hosts unreachable in Phase 7, confirm in M1]: Apache-2.0 (Qwen2.5/3, OLMo-2, OpenCC); custom (Llama-3.1, Gemma-2, DeepSeek, GLM-4); HKEXnews and FinCutBench terms unread.

## 4. Code repositories

- https://github.com/BYVoid/OpenCC — mentioned in novelty_check.md, proposal.md
- https://github.com/FinCutBench/FinCutBench — mentioned in novelty_check.md, proposal.md
- https://github.com/akfamily/akshare — mentioned in 02_screening/memorisation-home-bias.md, 02_screening/multilingual-lookahead-audit.md

## 5. Venues and deadlines

**Target venues + 2027 deadlines:**
- **EMNLP 2027 via ACL Rolling Review (primary).** aclrollingreview.org/dates (checked 2026-12-12): the 4 Jan 2027 cycle is for ACL 2027; the EMNLP 2026 cycle was 25 May 2026. **EMNLP 2027: TBA, expect ~late May 2027.**
- **ACM ICAIF 2027 (finance extension: return premium, KR/US cells).** 2027 TBA, expect ~early August 2027. ICAIF 2026 was due 2 Aug (extended to 9 Aug) per earlier deep dives; the official site was not opened.

## 6. All papers cited in this direction

Every arXiv id and DOI that appears in this folder. Titles come from the arXiv API and OpenAlex (2026-12-13); all
were checked with `lit.py verify` in Phase 7. "Cited in" names the file(s) to open for the annotation.

| Title | First author | Year | Link | Cited in |
|---|---|---|---|---|
| Look-Ahead Bias and Point-in-Time Modeling in LLM-Based Financial Forecasting: A Survey | Wu et al. | 2026 | [arXiv:2612.13003](https://arxiv.org/abs/2612.13003) | novelty_check, references, related_work |
| Lookahead Bias in Large Language Models: Measurement and Mitigation | Engelberg et al. | 2026 | [arXiv:2612.05165](https://arxiv.org/abs/2612.05165) | novelty_check |
| The Information Content of News Embeddings | He | 2026 | [arXiv:2611.33458](https://arxiv.org/abs/2611.33458) | novelty_check, review |
| The Only Edge Was Memorized in Training: LLM Trading Agents Around Earnings and Bad News | Wang | 2026 | [arXiv:2611.22177](https://arxiv.org/abs/2611.22177) | novelty_check |
| Reading or Remembering? Measuring Temporal Contamination in Language Models | V et al. | 2026 | [arXiv:2611.21554](https://arxiv.org/abs/2611.21554) | novelty_check, proposal, references, related_work, review |
| LLM Trading Agents Earn Beta, Not Alpha: A Look-Ahead-Free Benchmark | Wang | 2026 | [arXiv:2611.19530](https://arxiv.org/abs/2611.19530) | novelty_check |
| Short Windows, Unmodelled Costs, Unknown Cutoffs: A Pre-Registered Evidence Audit of 91 LLM Trading Papers | Zhang | 2026 | [arXiv:2611.18934](https://arxiv.org/abs/2611.18934) | novelty_check |
| JFinBench: A Continuously Refreshable Japanese Financial Benchmark from the Latest Certification Exams | Sugiura et al. | 2026 | [arXiv:2611.18130](https://arxiv.org/abs/2611.18130) | novelty_check, references, related_work |
| FinCutBench: A Continually Updated Benchmark for Measuring the Temporal Boundaries of LLM Financial Knowledge | Li et al. | 2026 | [arXiv:2611.11588](https://arxiv.org/abs/2611.11588) | novelty_check, proposal, references, related_work, review |
| LLMs Don't Know What They Know: Benchmarking Temporal Self-Knowledge for Financial Backtesting | Qian et al. | 2026 | [arXiv:2611.06808](https://arxiv.org/abs/2611.06808) | novelty_check |
| Evaluating LLM Research Agents as Tests of Return Predictability | Liu | 2026 | [arXiv:2611.04070](https://arxiv.org/abs/2611.04070) | novelty_check |
| FinForesight: A Diagnostic Backtesting Benchmark for Deep Research Systems in Financial Forecasting | Liu et al. | 2026 | [arXiv:2611.01621](https://arxiv.org/abs/2611.01621) | novelty_check, proposal, references, related_work |
| Lüshi-1840: Building and Probing a Knowledge Cutoff for a Classical Chinese Language Model | Liu | 2026 | [arXiv:2610.16201](https://arxiv.org/abs/2610.16201) | novelty_check |
| PALM: Point-in-Time Adaptation for Financial Language Models | Lee et al. | 2026 | [arXiv:2609.30316](https://arxiv.org/abs/2609.30316) | novelty_check |
| Your AI, On a Dial: Controlling Investment Bias in LLMs with a Single Neuron | Park et al. | 2026 | [arXiv:2608.22852](https://arxiv.org/abs/2608.22852) | novelty_check |
| Cultivar: A Contrastive and Locale-Oriented Translation Benchmark for Investigating Contamination and Localisation Robustness | Chen et al. | 2026 | [arXiv:2608.09766](https://arxiv.org/abs/2608.09766) | novelty_check |
| Temporal Leakage in LLM Backtesting: Measurement, Validation, and Adjusted Scores | Zhang et al. | 2026 | [arXiv:2608.02985](https://arxiv.org/abs/2608.02985) | novelty_check, references, related_work |
| HindsightBench: A Black-Box Behavioral Audit Protocol for Parametric Hindsight in Time-Indexed LLM Decision Tasks | Jia | 2026 | [arXiv:2607.18867](https://arxiv.org/abs/2607.18867) | novelty_check, references, related_work |
| Global Merger-Arbitrage Forecasting with Language Models | Jajal et al. | 2026 | [arXiv:2607.09921](https://arxiv.org/abs/2607.09921) | novelty_check |
| From Knowing to Doing: A Memory-Controlled Benchmark for LLM Trading Agents on Stock Markets | Zhu et al. | 2026 | [arXiv:2605.28359](https://arxiv.org/abs/2605.28359) | novelty_check, proposal, references, related_work, review |
| Summoning the Oracle to Slay It: Mitigating Look-Ahead Bias in Financial Backtesting with Large Language Models | Li et al. | 2026 | [arXiv:2605.24564](https://arxiv.org/abs/2605.24564) | novelty_check, references, related_work |
| When Alpha Disappears: A One-Switch Benchmark for Decision-Time Leakage in Financial Backtests | Zhang et al. | 2026 | [arXiv:2605.23959](https://arxiv.org/abs/2605.23959) | novelty_check |
| Toward Reliable Evaluation of LLM-Based Financial Multi-Agent Systems: Taxonomy, Coordination Primacy, and Cost Awareness | Nguyen et al. | 2026 | [arXiv:2603.27539](https://arxiv.org/abs/2603.27539) | novelty_check |
| MemGuard-Alpha: Limits of Membership Inference for Detecting and Filtering Memorization-Contaminated Signals in LLM-Based Financial Forecasting | Roy et al. | 2026 | [arXiv:2603.26797](https://arxiv.org/abs/2603.26797) | novelty_check, proposal, references, related_work, review |
| DatedGPT: Preventing Lookahead Bias in Large Language Models with Time-Aware Pretraining | Yan et al. | 2026 | [arXiv:2603.11838](https://arxiv.org/abs/2603.11838) | novelty_check, references, related_work |
| Evaluating LLMs in Finance Requires Explicit Bias Consideration | Kong et al. | 2026 | [arXiv:2602.14233](https://arxiv.org/abs/2602.14233) | novelty_check, references |
| Look-Ahead-Bench: a Standardized Benchmark of Look-ahead Bias in Point-in-Time LLMs for Finance | Benhenda | 2026 | [arXiv:2601.13770](https://arxiv.org/abs/2601.13770) | novelty_check, references, related_work |
| Differential Communication and Local Information Advantage: Revelations from Translation Differences | Lang et al. | 2026 | [doi:10.2308/tar-2023-0274](https://doi.org/10.2308/tar-2023-0274) — The Accounting Review | novelty_check, references, related_work |
| Do AI Models Remember Indian Company Financials? Evidence on Look-Ahead Bias by Firm Size | Chandavarapu | 2026 | [doi:10.2139/ssrn.7666459](https://doi.org/10.2139/ssrn.7666459) — SSRN Electronic Journal | novelty_check, references, related_work |
| Detecting Lookahead Bias in LLM Forecasts | Gao et al. | 2026 | [doi:10.2139/ssrn.5985277](https://doi.org/10.2139/ssrn.5985277) — SSRN Electronic Journal | novelty_check |
| Cross-Market Sentiment Propagation via Firm-Level Knowledge Graphs: A Two-Tier Hierarchical Scoring System for Taiwan–U.S. Equities | Chen et al. | 2026 | [doi:10.1145/3858063.3858704](https://doi.org/10.1145/3858063.3858704) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, references |
| Impartial Intelligence? Evidence of Country-Label Sensitivity in AI Financial Analysis | Motoki et al. | 2026 | [doi:10.1007/s10551-026-06385-7](https://doi.org/10.1007/s10551-026-06385-7) — Journal of Business Ethics | novelty_check, references, related_work |
| Detecting Lookahead Bias in LLM Forecasts | Gao et al. | 2025 | [arXiv:2512.23847](https://arxiv.org/abs/2512.23847) | novelty_check, proposal, references, related_work, review |
| LLMLagBench: Identifying Temporal Training Boundaries in Large Language Models | Pęzik et al. | 2025 | [arXiv:2511.12116](https://arxiv.org/abs/2511.12116) | novelty_check, references, related_work |
| Aligning Multilingual News for Stock Return Prediction | Wu et al. | 2025 | [arXiv:2510.19203](https://arxiv.org/abs/2510.19203) | novelty_check, references, related_work |
| OWL: Probing Cross-Lingual Recall of Memorized Texts via World Literature | Srivastava et al. | 2025 | [arXiv:2505.22945](https://arxiv.org/abs/2505.22945) | novelty_check, proposal, references, related_work |
| Shared Path: Unraveling Memorization in Multilingual LLMs through Language Similarities | Luo et al. | 2025 | [arXiv:2505.15722](https://arxiv.org/abs/2505.15722) | novelty_check, references, related_work |
| The Memorization Problem: Can We Trust LLMs' Economic Forecasts? | Lopez-Lira et al. | 2025 | [arXiv:2504.14765](https://arxiv.org/abs/2504.14765) | novelty_check, proposal, references, related_work |
| Beyond the Reported Cutoff: Where Large Language Models Fall Short on Financial Knowledge | Shah et al. | 2025 | [arXiv:2504.00042](https://arxiv.org/abs/2504.00042) | novelty_check, proposal, references, related_work |
| Chronologically Consistent Large Language Models | He et al. | 2025 | [arXiv:2502.21206](https://arxiv.org/abs/2502.21206) | novelty_check, references, related_work |
| Language Models' Factuality Depends on the Language of Inquiry | Aggarwal et al. | 2025 | [arXiv:2502.17955](https://arxiv.org/abs/2502.17955) | novelty_check, proposal, references, related_work, review |
| When LLMs Go Abroad: Foreign Bias in AI Financial Predictions | Cao et al. | 2025 | [doi:10.2139/ssrn.5440116](https://doi.org/10.2139/ssrn.5440116) — SSRN Electronic Journal | novelty_check, references, related_work |
| 2 OLMo 2 Furious | OLMo et al. | 2024 | [arXiv:2501.00656](https://arxiv.org/abs/2501.00656) | novelty_check, references, related_work |
| Qwen2.5 Technical Report | Qwen et al. | 2024 | [arXiv:2412.15115](https://arxiv.org/abs/2412.15115) | novelty_check, references, related_work |
| EXAONE 3.5: Series of Large Language Models for Real-world Use Cases | An et al. | 2024 | [arXiv:2412.04862](https://arxiv.org/abs/2412.04862) | novelty_check, references, related_work |
| The Llama 3 Herd of Models | Grattafiori et al. | 2024 | [arXiv:2407.21783](https://arxiv.org/abs/2407.21783) | novelty_check, references, related_work |
| Data Contamination Can Cross Language Barriers | Yao et al. | 2024 | [arXiv:2406.13236](https://arxiv.org/abs/2406.13236) | novelty_check, related_work |
| Continual Pre-Training for Cross-Lingual LLM Adaptation: Enhancing Japanese Language Capabilities | Fujii et al. | 2024 | [arXiv:2404.17790](https://arxiv.org/abs/2404.17790) | novelty_check, references, related_work |
| Building a Large Japanese Web Corpus for Large Language Models | Okazaki et al. | 2024 | [arXiv:2404.17733](https://arxiv.org/abs/2404.17733) | novelty_check, references, related_work |
| Dated Data: Tracing Knowledge Cutoffs in Large Language Models | Cheng et al. | 2024 | [arXiv:2403.12958](https://arxiv.org/abs/2403.12958) | novelty_check, references, related_work |
| Let LLMs Take on the Latest Challenges! A Chinese Dynamic Question Answering Benchmark | Xu et al. | 2024 | [arXiv:2402.19248](https://arxiv.org/abs/2402.19248) | novelty_check |
| Infini-gram: Scaling Unbounded n-gram Language Models to a Trillion Tokens | Liu et al. | 2024 | [arXiv:2401.17377](https://arxiv.org/abs/2401.17377) | novelty_check, references, related_work |
| Data Contamination Can Cross Language Barriers | Yao et al. | 2024 | [doi:10.18653/v1/2024.emnlp-main.990](https://doi.org/10.18653/v1/2024.emnlp-main.990) — Conference on Empirical Methods in Natural Language Processing (EMNLP) | novelty_check, references, related_work, review |
| Assessing Look-Ahead Bias in Stock Return Predictions Generated by GPT Sentiment Analysis | Glasserman et al. | 2023 | [doi:10.3905/jfds.2023.1.143](https://doi.org/10.3905/jfds.2023.1.143) — The Journal of Financial Data Science | novelty_check, references, related_work |
| Difference-in-differences with variation in treatment timing | Goodman-Bacon | 2021 | [doi:10.1016/j.jeconom.2021.03.014](https://doi.org/10.1016/j.jeconom.2021.03.014) — Journal of Econometrics | novelty_check, references, related_work |
| Difference-in-Differences with multiple time periods | Callaway et al. | 2020 | [doi:10.1016/j.jeconom.2020.12.001](https://doi.org/10.1016/j.jeconom.2020.12.001) — Journal of Econometrics | novelty_check, references, related_work |
| Bootstrap-Based Improvements for Inference with Clustered Errors | Cameron et al. | 2008 | [doi:10.1162/rest.90.3.414](https://doi.org/10.1162/rest.90.3.414) — The Review of Economics and Statistics | novelty_check, references, related_work |

## 7. More papers found while screening this idea

Papers that appear in the screening notes for this idea ([multilingual-lookahead-audit](../../02_screening/multilingual-lookahead-audit.md), [memorisation-home-bias](../../02_screening/memorisation-home-bias.md), [staggered-cutoff-did](../../02_screening/staggered-cutoff-did.md)) but not in the final folder. They include the
papers that killed earlier versions of the idea, and adjacent work. Use them for related-work sections and for
avoiding ideas that are already taken.

| Title | First author | Year | Link | Screening note |
|---|---|---|---|---|
| Scaling Past Memorization | Levy et al. | 2026 | [arXiv:2612.03106](https://arxiv.org/abs/2612.03106) | staggered-cutoff-did |
| Auditing Future-Memory Use in Point-in-Time Language Agents | Ye | 2026 | [arXiv:2610.18602](https://arxiv.org/abs/2610.18602) | multilingual-lookahead-audit, staggered-cutoff-did |
| Does Training on Future Data Pay? Look-Ahead Bias in Forecasting with Pretrained Models | Chen et al. | 2026 | [arXiv:2609.20554](https://arxiv.org/abs/2609.20554) | staggered-cutoff-did |
| The Analyst in the Prompt: Role, Retrieval, and Memory Biases in LLM Financial Analysis | Asaad et al. | 2026 | [arXiv:2609.03218](https://arxiv.org/abs/2609.03218) | memorisation-home-bias |
| Can Open-Weight Models Compete on Financial Text Comprehension? | Spörer | 2026 | [arXiv:2608.08634](https://arxiv.org/abs/2608.08634) | memorisation-home-bias |
| Can LLMs Be Constrained to the Past? Improving Knowledge Cutoff through Recall-Based Prompting | Asai et al. | 2026 | [arXiv:2606.05804](https://arxiv.org/abs/2606.05804) | memorisation-home-bias |
| Published Return Predictors from Machine Learning to Large Language Models | Meng et al. | 2026 | [arXiv:2605.23905](https://arxiv.org/abs/2605.23905) | staggered-cutoff-did |
| All Leaks Count, Some Count More: Interpretable Temporal Contamination Detection and Mitigation in LLM Backtesting | Zhang et al. | 2026 | [arXiv:2602.17234](https://arxiv.org/abs/2602.17234) | staggered-cutoff-did |
| Simulated Ignorance Fails: A Systematic Study of LLM Behaviors on Forecasting Problems Before Model Knowledge Cutoff | Li et al. | 2026 | [arXiv:2601.13717](https://arxiv.org/abs/2601.13717) | staggered-cutoff-did |
| Scaling Point-in-Time Language Models | Kelly et al. | 2026 | [doi:10.3386/w35247](https://doi.org/10.3386/w35247) — National Bureau of Economic Research | staggered-cutoff-did |
| The Knowing-Using Gap and the Size of Look-Ahead Bias in LLM Financial Forecasts | Li et al. | 2026 | [doi:10.2139/ssrn.7751438](https://doi.org/10.2139/ssrn.7751438) — SSRN Electronic Journal | staggered-cutoff-did |
| Chronologically consistent large language models | He et al. | 2026 | [doi:10.1016/j.jfineco.2026.104374](https://doi.org/10.1016/j.jfineco.2026.104374) — Journal of Financial Economics | staggered-cutoff-did |
| A Fast and Effective Solution to the Problem of Look-ahead Bias in LLMs | Merchant et al. | 2025 | [arXiv:2512.06607](https://arxiv.org/abs/2512.06607) | multilingual-lookahead-audit, staggered-cutoff-did |
| CSMD: Curated Multimodal Dataset for Chinese Stock Analysis | Liu et al. | 2025 | [arXiv:2511.01318](https://arxiv.org/abs/2511.01318) | multilingual-lookahead-audit |
| Instruction Tuning Chronologically Consistent Language Models | He et al. | 2025 | [arXiv:2510.11677](https://arxiv.org/abs/2510.11677) | staggered-cutoff-did |
| Can Prompts Rewind Time for LLMs? Evaluating the Effectiveness of Prompted Knowledge Cutoffs | Gao et al. | 2025 | [arXiv:2510.02340](https://arxiv.org/abs/2510.02340) | staggered-cutoff-did |
| EDINET-Bench: Evaluating LLMs on Complex Financial Tasks using Japanese Financial Statements | Sugiura et al. | 2025 | [arXiv:2506.08762](https://arxiv.org/abs/2506.08762) | multilingual-lookahead-audit |
| Evaluation data contamination in LLMs: how do we measure it and (when) does it matter? | Singh et al. | 2024 | [arXiv:2411.03923](https://arxiv.org/abs/2411.03923) | staggered-cutoff-did |
| FNSPID: A Comprehensive Financial News Dataset in Time Series | Dong et al. | 2024 | [arXiv:2402.06698](https://arxiv.org/abs/2402.06698) | staggered-cutoff-did |
| Data Contamination Through the Lens of Time | Roberts et al. | 2023 | [arXiv:2310.10628](https://arxiv.org/abs/2310.10628) | staggered-cutoff-did |

## 8. Wider context

- Area landscapes (state of the art 2023–26, open problems quoted from papers, weaknesses, public data, gaps): [nlp_llm_altdata](../../00_landscape/nlp_llm_altdata.md), [llm_agents](../../00_landscape/llm_agents.md).
- Ideas near this one that were killed, with the killing papers: [02_screening/rejected.md](../../02_screening/rejected.md).
- How the whole search was run: [METHOD.md](../../METHOD.md); ranking: [03_selection/scores.md](../../03_selection/scores.md).

## 9. Tools for keeping the literature current

From the repo root: `python3 -I research_directions/tools/lit.py <cmd>` (no arguments prints help). It needs network
access to export.arxiv.org, api.openalex.org and api.crossref.org.
- `arxiv '<query>' sort=submittedDate max=20` for new arXiv papers on the core terms.
- `cites <arXiv id or DOI> n=25` for new papers citing the closest prior work (section 2); run monthly.
- `verify <id> ...` before adding any citation.
- The exact queries used so far are in the search-log tables of [novelty_check.md](novelty_check.md); re-run them in
  the month before submission.

## 10. Open checks before starting

HSI/HSCEI point-in-time constituent lists and the HKEX issuer-type list were not opened (HKEXnews itself was); model licences for the open-weight base models.
