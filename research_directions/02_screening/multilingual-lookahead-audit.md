# multilingual-lookahead-audit — Novelty screening

**Idea:** Measure look-ahead bias of LLM signals in Chinese, Japanese and Korean markets using local-language news and market-specific cutoffs, and test whether the bias is larger where pretraining coverage is thinner (gap GM-A3).
*Clarification:*
- **Signals:** LLM sentiment or return scores from local-language news and timely disclosures (CNINFO, TDnet/EDINET, DART), and the same events in English.
- **Bias measurement:** pre- versus post-cutoff performance gaps, plus the Lookahead Propensity (LAP) interaction test (2512.23847).
- **Coverage proxies:** firm size, analyst and media coverage, and the language of the text.
- **Models:** Chinese-origin open LLMs (Qwen, DeepSeek) against US-origin ones (Llama).

## Search log
| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `("look-ahead" OR lookahead OR memorization OR "knowledge cutoff" OR contamination OR "temporal leakage") AND (Chinese OR "A-share" OR Japanese OR Korean OR multilingual OR "cross-lingual" OR "emerging market") AND (stock OR financial OR returns)` (sort=submittedDate) | 41 | **2605.28359 KTD-Fin** (A-share CSI300 memory-controlled benchmark), 2611.18130 JFinBench, 2611.11588 FinCutBench. Most other hits are off-topic. |
| 2 | arXiv API | `(Qwen OR DeepSeek OR "Chinese LLM") AND ("A-share" OR CSI OR "Chinese stock") AND ("look-ahead" OR leakage OR memorization OR "data snooping" OR cutoff)` | 10 | 0 |
| 3 | OpenAlex | `look-ahead bias large language model Chinese stock market news return prediction` from 2025-06-01 | 964 | 2605.24564 (EMNLP'26 FinCAD; US mega-caps), **2510.19203 multilingual (EN/JP) news alignment** (no look-ahead test) |
| 4 | WebSearch | `"Aligning Multilingual News for Stock Return Prediction" …` | 10 | 2510.19203: Bloomberg EN/JP news for about 3,500 Tokyo stocks, 2012–2024. No look-ahead control. |
| 5 | WebSearch-SSRN | `site:papers.ssrn.com look-ahead bias large language model China A-share OR Japan OR Korea memorization local language news` | 10 | Only US papers (2512.23847, 2504.14765, 2603.11838, 2512.06607) |
| 6 | WebSearch | `LLM look-ahead bias memorization Chinese stocks Qwen DeepSeek knowledge cutoff A-share backtest 2026` | 10 | 2605.28359, 2605.24564, 2601.13770. No CJK local-language look-ahead audit. |
| 7 | Citation traversal (OpenAlex cites) | LAP test 2512.23847 | 12 shown | **SSRN 7666459** (Indian company financials, look-ahead by firm size), 2608.02985 (TMLR temporal leakage), 2611.21554 |
| 8 | Citation traversal (OpenAlex cites) | KTD-Fin 2605.28359 | 27 | **SSRN 7573358** (Korean listed firms, filing fidelity of LLM valuation agents), AlphaLeak, 2610.18602, 2607.18867 HindsightBench |
| 9 | WebSearch | `"Do AI Models Remember Indian Company Financials" look-ahead bias firm size` | 10 | **2504.00042** (CoLM'25: cross-sectional knowledge gaps by firm size and attention, US), 2603.26797 |
| 10 | Semantic Scholar | `look-ahead bias large language models non-English stock market memorization` | — | HTTP 429 (dropped) |
| 11 | OpenAlex | `LLM memorization firm visibility coverage look-ahead bias small firms emerging markets` from 2025-06-01 | 26 | 2612.13003 survey only |
| 12 | arXiv API (sharper version) | `("home bias" OR "language bias" OR "cultural bias" OR "country bias") AND (LLM OR "language models") AND (stock OR financial OR firms OR investment)` | 0 | — |
| 13 | OpenAlex (sharper version) | `Chinese versus American large language models knowledge of Chinese firms stock memorization comparison` from 2025-01-01 | 265 | 0 relevant |

## Citation traversal
- **Detecting Lookahead Bias in LLM Forecasts (LAP test, 2512.23847)**
  - *Forward:*
    - Chandavarapu, "Do AI Models Remember Indian Company Financials? Evidence on Look-Ahead Bias by Firm Size" (SSRN 2026). This is a non-US market with a firm-size (coverage) gradient, but the text is English.
    - 2608.02985 (TMLR 2026, temporal leakage measurement).
    - "Reading or Remembering?" 2611.21554.
    - ICAIF'26 availability-contract paper.
    - None covers CJK local-language text.
  - *Backward:* US disclosure and LLM papers only.
- **KTD-Fin (2605.28359)**
  - *Forward* (27 citers): AlphaLeak, HindsightBench, "Auditing Future-Memory Use" (2610.18602), and Park, "Do LLM Valuation Agents Read the Filing? Metamorphic Tests … on Korean Listed Firms" (SSRN 2026). The Korean paper's title and author are confirmed via Crossref; no abstract was available, so its content is unread.
  - None measures look-ahead across languages or markets.

## Closest prior work
1. [From Knowing to Doing: A Memory-Controlled Benchmark for LLM Trading Agents on Stock Markets (KTD-Fin)](https://arxiv.org/abs/2605.28359) (arXiv preprint, 2026)
   - *What it does:* ten frontier LLM agents trade A-share CSI300 stocks (2024–26) under identifier and calendar masking, with a de-anonymization probe and Barra attribution. It finds that masking changes rationales and that returns are mostly beta and style.
   - *How it differs:* it covers a single market and does not compare languages. It masks memory rather than measuring the look-ahead premium of news signals, and it does not test the coverage gradient or model origin.
2. [Beyond the Reported Cutoff: Where Large Language Models Fall Short on Financial Knowledge](https://arxiv.org/abs/2504.00042) (CoLM 2025)
   - *What it does:* shows LLM financial knowledge varies with time, market cap, and retail and institutional attention (US firms).
   - *How it differs:* it measures knowledge, not the look-ahead premium of a trading signal. It is US-only and English-only.
3. Chandavarapu, "Do AI Models Remember Indian Company Financials? Evidence on Look-Ahead Bias by Firm Size" (SSRN, 2026, doi:10.2139/ssrn.7666459)
   - *What it does:* look-ahead and memorisation of Indian firms' financials by firm size. Title and author confirmed via Crossref; abstract unavailable.
   - *How it differs:* it uses English text and a single market.
4. [Detecting Lookahead Bias in LLM Forecasts](https://arxiv.org/abs/2512.23847) (arXiv preprint, 2025)
   - *What it does:* the LAP statistic and LAP×forecast test (US news→returns).
   - *How it differs:* it is the off-the-shelf tool this idea would apply. US only.
5. [Lookahead Bias in Large Language Models: Measurement and Mitigation](https://arxiv.org/abs/2612.05165) (arXiv preprint, 2026)
   - *What it does:* includes a section on "where lookahead bias might be greatest" (cross-section, asset class, aggregation, model size).
   - *How it differs:* it is US-centric, with no non-English markets.
- *Also relevant:*
  - [Aligning Multilingual News for Stock Return Prediction](https://arxiv.org/abs/2510.19203) (ICAIF'25 workshop): EN/JP news signals with no look-ahead control. This is a candidate signal to audit.
  - [EDINET-Bench](https://arxiv.org/abs/2506.08762) (ICLR 2026): Japanese statements; probes company-name recall.
  - [CSMD](https://arxiv.org/abs/2511.01318) (CIKM 2025): Chinese stock dataset.

## Delta statement
No paper measures the look-ahead premium of LLM news or disclosure signals using *local-language* text in China, Japan and Korea. None compares that premium across markets under market-specific cutoffs, or tests whether it scales with pretraining coverage. The adjacent work is A-share masking for agents (KTD-Fin), US cross-sectional knowledge gaps (Shah et al.), and an English-language Indian firm-size study.

## Verdict: INCREMENTAL (medium; close to NOVEL)
- The gap the landscape files identified still holds for local-language CJK text: queries #1–#6 found no direct competitor.
- However, the coverage-gradient hypothesis has been studied in the US (Shah et al., CoLM'25; Engelberg et al.) and in India by firm size (SSRN 2026). The A-share market has a memory-controlled agent benchmark (KTD-Fin).
- Methodologically, it re-applies existing tests (LAP, pre/post-cutoff) to new markets. A reviewer would call it "the same test in another language" unless it has a sharper identifying contrast.
- **Sharper version (likely NOVEL):** a fully crossed "memorisation home-bias" design. Chinese-origin and US-origin open LLMs with documented cutoffs are compared on CN/HK, JP, KR and US firms, with the same events presented in local-language and English text. A triple-difference then tests whether the look-ahead premium follows the *language and origin of the pretraining corpus* rather than firm size alone.
  - Two extra queries (#12, #13) found nothing on home bias or model origin in LLM financial memorisation.

## Feasibility
- **Data:**
  - Local-language disclosures from public portals: CNINFO (China), TDnet/EDINET (Japan), DART OpenAPI (Korea), as listed in the landscape data table. These links could not be tested from this sandbox because the proxy blocks them. EDINET use is shown in [EDINET-Bench](https://arxiv.org/abs/2506.08762).
  - Chinese prices and news through the open-source [AKShare](https://github.com/akfamily/akshare) library, or the [CSMD](https://arxiv.org/abs/2511.01318) dataset.
  - Prices for .SS/.SZ/.T/.KS tickers from [yfinance](https://pypi.org/project/yfinance/).
  - Local-language *news* with exact timestamps is the hardest part. Licensed sources such as Bloomberg or Nikkei are not public, so disclosures are the realistic substitute.
- **Compute:** 7–14B open LLMs (Qwen2.5/3, DeepSeek-distill, Llama) for inference on one consumer GPU. No training is needed.
- **Effort:** about 5–6 person-months, mostly data engineering across three markets and point-in-time timestamping. Narrowing to two markets (CN and JP, or CN and KR) brings this to about 4.
- **Skills gap:** event-study and return-predictability econometrics, the LAP test, and Asian market microstructure (price limits, trading halts). Reading Chinese, Japanese or Korean helps.
- **[WRDS]:** not needed.
- **Feasibility score:** 3/5. It is feasible, but the timestamped local-language data pipeline is the main risk.

## Venue fit
- ACL/EMNLP (main or Findings), given the multilingual memorisation angle. FinCAD on look-ahead appeared at EMNLP'26 main.
- CIKM or KDD ADS for the data and benchmark angle.
- ICAIF is a safe fallback.
