# memorisation-home-bias — Re-screening (sharpened from multilingual-lookahead-audit)

**Sharpened idea:** "Memorisation home bias." A triple-difference design crosses three factors:
- LLM origin: Chinese-origin vs US-origin open LLMs.
- Firm market: CN/HK, JP and KR firms vs US firms.
- Text language: local-language vs English versions of the same event text.

The outcome is the look-ahead (memorisation) premium in return prediction, measured as pre-cutoff minus post-cutoff signal performance. It is estimated with a staggered-cutoff difference-in-differences (DiD) across models whose documented cutoffs differ. The test asks whether the premium is larger in a model's "home" market and language.

## Search log
The first screening's 13 queries are not repeated. All queries below target the new parts: model origin × market × language, the DiD/triple-difference estimator, and parallel-text designs.

| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `("home bias" OR "country of origin" OR "model origin" OR geopolitical) AND (LLM OR "language model") AND (stock OR financial OR market OR investment)` | 14 | 0. These are geopolitics/AI-policy papers, plus 2608.08634 on open-weight financial comprehension (no memorisation). |
| 2 | arXiv API (sort=submittedDate) | `(Qwen OR DeepSeek OR "Chinese LLMs") AND (Llama OR GPT OR Western) AND (memorization OR "look-ahead" OR "knowledge cutoff" OR contamination) AND (stock OR financial OR firms)` (abstract fields) | 2 | 1 tangential: 2601.13770 Look-Ahead-Bench (US). |
| 3 | arXiv API | `("look-ahead" OR lookahead OR memorization OR "knowledge cutoff") AND ("difference-in-differences" OR staggered OR "triple difference" OR "multiple cutoffs") AND (LLM OR "language model")` | 3 | 0. 2606.05804 (recall-based prompting to enforce a cutoff) is tangential. |
| 4 | arXiv API (sort=submittedDate) | `(memorization OR "look-ahead" OR lookahead OR "knowledge cutoff" OR "temporal leakage") AND ("cross-market" OR "cross-country" OR international OR "non-US" OR "multiple markets" OR Japanese OR Chinese) AND (returns OR stock OR "return prediction")` | 9 | 3: 2611.01621 FinForesight, 2605.28359 KTD-Fin (known), 2512.23847 LAP (known). |
| 5 | OpenAlex (from 2025-06-01) | `Chinese LLM versus US LLM memorization look-ahead bias stock returns home market language` | 21 | 2: **2611.11588 FinCutBench** (CN and US markets, Chinese-origin and US-origin models, pre/post knowledge boundary) and **Motoki & Pinto, J. Business Ethics 2026** (country-label sensitivity). |
| 6 | OpenAlex (from 2025-06-01) | `large language model look-ahead bias international stock markets China Japan Korea pre-cutoff post-cutoff return predictability` | 16 | 1 adjacent: CrossAlpha (Findings of EMNLP 2026, cross-market annual-report factor benchmark; no look-ahead test). |
| 7 | arXiv API (sort=submittedDate) | `("cross-lingual" OR multilingual OR "language of" OR "non-English") AND (memorization OR memorisation OR contamination OR "knowledge cutoff") AND (LLM OR "language models") AND (Chinese OR Japanese OR Korean)` | 43 | 2, both already known: JFinBench 2611.18130 and KTD-Fin. |
| 8 | WebSearch-SSRN | `site:papers.ssrn.com LLM look-ahead bias "Chinese" OR "DeepSeek" OR "Qwen" memorization home market stock returns knowledge cutoff` | 10 | 0 new; US look-ahead papers only (2512.23847, 2504.14765, 2601.13770). |
| 9 | WebSearch | `LLM memorization stock returns "home bias" model origin Chinese vs American language models domestic firms look-ahead 2026` | 10 | 1: **"When LLMs Go Abroad: Foreign Bias in AI Financial Predictions"** (Cao, Wang & Xiang, SSRN/HBS WP 26-013). Also 2603.26797 MemGuard-Alpha (US). |
| 10 | WebSearch + 2 WebFetch | `"When LLMs Go Abroad" U.S. AI models optimistic Chinese stocks paper` | 10 | 2: the HBS Working Knowledge summary (fetched), and Da, Peng, Xu & Zheng, "AI and the Law of One Price: Evidence from the Chinese A-H Premium" (draft, Aug 2026; fetched). The second covers Chinese chatbots' effect on prices, not memorisation. It is a working paper confirmed from the fetched PDF, with no DOI or arXiv ID. |
| 11 | WebSearch | `Charles C.Y. Wang 2026 LLM paper SKBI conference large language models look-ahead` | 10 | 0 new |
| 12 | Semantic Scholar | `look-ahead bias LLM Chinese stocks home market language memorization` | 0 | 0 |
| 13 | arXiv API | `("knowledge cutoff" OR "training cutoff" OR "release date") AND ("natural experiment" OR staggered OR "event study" OR "difference-in-differences") AND (stock OR returns OR forecast)` | 0 | 0 |
| 14 | arXiv API | `(translated OR translation OR parallel) AND ("look-ahead" OR lookahead OR memorization OR leakage) AND (financial OR stock OR earnings)` | 6 | 0 |
| 15 | WebSearch | `"The Analyst in the Prompt" Role, Retrieval, and Memory Biases in LLM Financial Analysis` | 10 | 0. 2609.03218 (EMNLP 2026) covers persona and memory-context spillover on SEC filings, not cross-market memorisation. |

- **Sources:** arXiv API, OpenAlex, WebSearch (SSRN-restricted and general), Semantic Scholar, and 2 WebFetch calls.
- **Recent-only queries:** #2, #4, #5, #6 and #7.

## Citation traversal
- **When LLMs Go Abroad** (SSRN 5440116; OpenAlex W4414067802)
  - *Forward (18 citers):*
    - Motoki & Pinto (J. Business Ethics 2026, country-label sensitivity).
    - "Your AI, Not Your View" (ICAIF'25).
    - "Your AI, On a Dial" (2608.22852).
    - "Evaluating LLMs in Finance Requires Explicit Bias Consideration" (ICML 2026, 2602.14233).
    - The ICAIF'26 bias-detection framework, "Uncovering Currency Bias…" (Findings of ACL 2026), and 2609.03218.
    - None studies memorisation or look-ahead by model origin or language.
  - *Backward (35 refs):* home-bias finance classics ("Home Bias at Home" (JF 1999); "Investor Diversification and International Equity Markets" (NBER 1991); "Information Immobility and the Home Bias Puzzle" (JF 2009)), plus "Lookahead Bias in Pretrained Language Models" (SSRN 2024), "Caution Ahead: Numerical Reasoning and Look-Ahead Bias in AI Models" (JAR 2026) and "Chronologically consistent large language models" (JFE 2026).
  - The paper cites the look-ahead literature but treats its own setting only as out-of-sample (target date after the cutoff). It does not estimate a memorisation premium.
- **FinCutBench** (2611.11588)
  - *Forward:* 0 citers yet.
  - *Backward (42 refs):* the US look-ahead papers (LAP, Look-Ahead-Bench, DatedGPT, the Memorization Problem, Profit Mirage, HindsightBench, "Simulated Ignorance Fails" (IJCAI 2026)), plus Chinese dynamic QA and FinEval. No cross-market or cross-language memorisation study.
  - *Full-text check, Appendix D.3:*
    - The authors write that "some models show differences consistent with coverage of their home markets". DeepSeek and Qwen3.8 have Chinese knowledge boundaries one month later than their English ones, while Claude-Haiku-5.5's English boundary is two months later. Yet GPT ("Sol") and Gemini also show later Chinese boundaries.
    - They state that "each language corresponds to one market in the question sets", so language and market are confounded by construction.
    - Their downstream asset-ranking test (30 assets per market, Chinese questions for CN, English questions for US) finds a significant pre/post decline in the US but not in China.

## Closest prior work
1. [FinCutBench: A Continually Updated Benchmark for Measuring the Temporal Boundaries of LLM Financial Knowledge](https://arxiv.org/abs/2611.11588) (Li et al., arXiv preprint, Nov 2026)
   - *What it does:* monthly closed-book questions for CN (in Chinese) and US (in English) markets, answered by Qwen/DeepSeek and GPT/Gemini/Claude models. It estimates per-model knowledge boundaries plus a small pre/post asset-ranking and earnings test. An appendix notes home-market-consistent boundary shifts for some models.
   - *How it differs:* the home-market pattern is a descriptive side remark with mixed direction, and language is confounded with market. The outcome is knowledge recall, not the look-ahead premium of a return signal. The study has no JP/KR markets, no triple difference and no causal estimator. **This is the main scoop risk.**
2. [When LLMs Go Abroad: Foreign Bias in AI Financial Predictions](https://doi.org/10.2139/ssrn.5440116) (Cao, Wang & Xiang, SSRN 2025 / HBS WP 26-013)
   - *What it does:* GPT-4.1 vs DeepSeek-R1 forecasting about 5,000 Chinese A-share prices out-of-sample. The US model is more optimistic and less accurate on Chinese firms ("foreign bias"); feeding it Chinese-sourced news removes the gap.
   - *How it differs:* the model origin × market contrast is the same, but the outcome is forecast *bias* (optimism), not memorisation or look-ahead. It has no pre/post-cutoff contrast and no language manipulation.
3. [Detecting Lookahead Bias in LLM Forecasts](https://arxiv.org/abs/2512.23847) (Gao, Jiang & Yan, arXiv preprint, Dec 2025)
   - *What it does:* the LAP statistic and LAP × forecast test on US news and returns.
   - *How it differs:* it is the measurement tool the triple difference would use as its outcome. It covers one market, one language and no origin contrast.
4. [From Knowing to Doing: A Memory-Controlled Benchmark for LLM Trading Agents on Stock Markets (KTD-Fin)](https://arxiv.org/abs/2605.28359) (Zhu et al., arXiv preprint, May 2026)
   - *What it does:* A-share agents under identifier and calendar masking.
   - *How it differs:* it covers a single market and no language or origin contrast.
5. [Impartial Intelligence? Evidence of Country-Label Sensitivity in AI Financial Analysis](https://doi.org/10.1007/s10551-026-06385-7) (Motoki & Pinto, Journal of Business Ethics 2026)
   - *What it does:* LLM financial judgments shift with the country label attached to the firm.
   - *How it differs:* it studies label bias, not memorisation, with no cutoff design.
- *Also relevant:*
  - [Beyond the Reported Cutoff](https://arxiv.org/abs/2504.00042) (CoLM 2025): US knowledge gaps by firm size and attention.
  - [Aligning Multilingual News for Stock Return Prediction](https://arxiv.org/abs/2510.19203) (ICAIF'25 workshop): EN/JP news signals.

## Delta statement
No paper separates **language** from **market** and from **model origin** when measuring the look-ahead premium of LLM return signals. FinCutBench only observes descriptively that knowledge boundaries shift toward a model's "home" market, with language and market confounded. Cao et al. show an origin × market gap in forecast bias, not memorisation. A triple-difference using parallel local-language/English text of the *same* event, plus a staggered-cutoff DiD across Chinese- and US-origin models, would be the first identified test of "memorisation home bias".

## Verdict: NOVEL (novelty: medium)
The specific identified design is unclaimed: none of the 15 new queries or the two traversals found a triple difference of origin × market × language on look-ahead premia. Novelty is medium, not high, for two reasons:
- The hypothesis has been *seen* descriptively in FinCutBench's appendix, with mixed signs.
- The origin × market contrast for LLM forecasts is published, though for bias rather than memorisation.

A reviewer may also argue that "home" simply means "more pretraining tokens in that language/market". The paper should own that interpretation and add per-model corpus-share proxies where documented (e.g. OLMo's open data).

The FinCutBench group (HKUST-GZ) could extend its CN/US design within months, so speed matters.

## Feasibility
- **Data.** None of these hosts were opened from this sandbox; links are given for the student to check.
  - **Parallel text:**
    - **HKEXnews** (https://www.hkexnews.hk) is the best single source. HK-listed issuers publish announcements in both Chinese and English, giving real same-event, same-time parallel text without machine translation.
    - Japan **TDnet** (https://www.release.tdnet.info) has English versions for many larger firms. This raises a selection issue: English availability correlates with size and foreign ownership, so control for it or match on it.
    - **EDINET** (https://disclosure2.edinet-fsa.go.jp) for Japanese filings.
    - Korea **OpenDART** (https://opendart.fss.or.kr) for local-language filings; English filings are sparse.
    - **SEC EDGAR** 8-K/press releases (https://www.sec.gov/edgar) for US firms. US firms have no native Chinese version, so machine translation is needed, which is an asymmetry to flag.
  - **Prices:** [yfinance](https://pypi.org/project/yfinance/) for .HK/.SS/.SZ/.T/.KS tickers, and [AKShare](https://github.com/akfamily/akshare) for China.
- **Models (staggered cutoffs).**
  - Chinese-origin bases: Qwen2.5/Qwen3, GLM-4-9B, InternLM, Yi, DeepSeek-V2-Lite.
  - US-origin bases: Llama-3.x, Gemma-2/3, OLMo-2, which has open pretraining data and a known cutoff.
  - Use *base-model* origin. DeepSeek-R1-Distill-Llama is Llama-based and must not count as Chinese.
  - Cutoff dates are often undocumented. Estimate them with a FinCutBench-style probe first and treat them as estimated treatment times.
- **Compute.** 7–14B inference only, on one consumer GPU. Roughly 5 models × about 20k events × 2 languages is a few GPU-days with vLLM.
- **Effort.** About 5–6 person-months. A narrowed version covering HK (bilingual) and US, plus one of JP or KR, takes about 4.
- **Skills gap:**
  - Event-study and DiD econometrics: staggered DiD needs a heterogeneity-robust estimator. The standard staggered-adoption estimators come from the econometrics literature and were not checked in this screening.
  - The LAP test.
  - Asian market microstructure (A-share price limits, halts).
  - Reading Chinese, Japanese or Korean helps for QA.
- **Main risk:** statistical power. Memorisation premia of small open models on mid-cap Asian firms may be tiny. Pre-register, use large event counts, and report minimum detectable effects.
- **[WRDS]:** not needed.
- **Score: 3/5.**

## Venue fit
- **ACL/EMNLP (main or Findings):** the multilingual memorisation and model-origin story suits NLP reviewers, and EMNLP'26 accepted look-ahead work (2605.24564, FinCAD).
- **KDD ADS or CIKM:** if framed as a cross-market audit benchmark.
- **ICAIF:** safe fallback.
- **ACM EC:** only if the economic interpretation (information asymmetry, home bias) is developed.
