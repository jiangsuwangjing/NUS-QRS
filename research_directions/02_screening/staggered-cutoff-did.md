# staggered-cutoff-did — Novelty screening

**Idea:** Identify the memorisation premium of LLM trading signals as a staggered difference-in-differences (DiD) across model families with different training cutoffs (gap GM-A4).
*Clarification:*
- **Unit:** an (event, model) pair, such as a news item or filing scored by a model.
- **Treatment:** the event's outcome lies before the model's training cutoff.
- **Staggering:** cutoffs differ across models and vintages, so the same event is treated for some models and untreated for others.
- **Estimators:** heterogeneity-robust staggered-DiD estimators (Callaway–Sant'Anna, Sun–Abraham) with model and event-date fixed effects, giving event-time dynamics of the premium.

## Search log
| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `("difference-in-differences" OR "difference in differences" OR staggered OR "natural experiment" OR "regression discontinuity") AND (LLM OR "language model(s)") AND (cutoff OR "look-ahead" OR lookahead OR memorization OR contamination)` | 8 | 2310.10628 (Data Contamination Through the Lens of Time: cutoffs as a natural experiment, code tasks), 2411.03923 |
| 2 | arXiv API | `("training cutoff" OR "knowledge cutoff" OR vintage(s) OR "chronologically consistent") AND (LLM OR "language model") AND (returns OR trading OR stock) AND (premium OR causal OR identification OR "in-sample")` (sort=submittedDate) | 5 | 2512.23847 (LAP test), 2605.23905 |
| 3 | OpenAlex | `staggered difference-in-differences training cutoff language models look-ahead premium stock returns` from 2025-06-01 | 11 | **2609.20554** (matched vintage comparisons, TSFMs), **2612.03106 Scaling Past Memorization** |
| 4 | OpenAlex | `knowledge cutoff natural experiment large language model forecasting memorization causal` from 2024-01-01 | 277 | ChronoGPT (**JFE 2026**, doi:10.1016/j.jfineco.2026.104374), EMNLP'25 prompted cutoffs (2510.02340) |
| 5 | arXiv API | `("look-ahead premium" OR "lookahead premium" OR "memorization premium" OR "look-ahead bias") AND (LLM OR "language model" OR GPT)` (sort=submittedDate) | 32 | **2603.11838 DatedGPT** (look-ahead premium 26.4 bp/SD), 2601.13770 Look-Ahead-Bench, 2611.11588, 2609.30316 PALM, 2605.24564, 2512.06607 |
| 6 | Citation traversal (OpenAlex cites) | TMLR 2608.02985 | 9 | SSRN 7751438 ("The Knowing-Using Gap and the Size of Look-Ahead Bias"), 2610.18602, 2611.19530 |
| 7 | Citation traversal (OpenAlex cites) | DatedGPT 2603.11838 | 40 | NBER w35247 (monthly PIT checkpoints), 2612.03106, EMNLP Findings 2026 "All Leaks Count", MemGuard-Alpha, IJCNLP-AACL'26 PIT knowledge tracking |
| 8 | WebSearch | `"Knowing-Using Gap" "Look-Ahead Bias" LLM financial forecasts Li Taylor Xie` | 10 | Not indexed beyond OpenAlex; returned 2512.23847, 2504.14765 |
| 9 | WebSearch-SSRN | `site:papers.ssrn.com difference-in-differences LLM training cutoff look-ahead premium multiple models knowledge cutoff stock return prediction` | 10 | 2510.11677, 2603.11838, 2502.21206 (AEA 2026 session page) |
| 10 | WebSearch-OpenReview | `site:openreview.net knowledge cutoff regression discontinuity difference-in-differences temporal leakage language model forecasting` | 10 | **2608.02985** (TMLR, RD and DiD estimators), 2602.17234 (All Leaks Count), 2601.13717 (Simulated Ignorance Fails) |
| 11 | WebFetch (AEA 2026 program page) | ChronoGPT session paper | 1 | Confirms the ChronoGPT vintage comparison is *descriptive* (Sharpe "envelope" across vintages), with no DiD estimator. |
| 12 | arXiv API (sharper version) | `("point-in-time" OR "chronologically consistent" OR checkpoints OR vintages) AND ("event study" OR "event-time" OR exposure OR "dose-response" OR "time since") AND (lookahead OR "look-ahead" OR memorization) AND (returns OR stock OR news)` | 2 | 2609.20554 only |
| 13 | OpenAlex (sharper version) | `event-study memorization premium monthly point-in-time language model checkpoints exposure time news returns` from 2025-01-01 | 13 | **2612.03106** (randomized exposure timing and frequency, plus 160+ checkpoints) |

## Citation traversal
- **DatedGPT (2603.11838)**
  - *Forward* (about 33 citers):
    - Scaling Past Memorization (2612.03106; 160+ checkpoints, randomized exposure timing).
    - Scaling PIT LMs (NBER w35247; monthly checkpoints, 2013–2024).
    - TMLR 2608.02985, PALM (2609.30316), Look-Ahead-Bench, MemGuard-Alpha.
    - All Leaks Count (EMNLP Findings 2026).
    - 2609.20554 (matched vintages).
  - All measure the premium with vintages or controls. None uses a formal staggered-DiD estimator across third-party families.
  - *Backward:* ChronoGPT, LAP, the standard LLM papers. Nothing closer.
- **Temporal Leakage in LLM Backtesting (2608.02985, TMLR 2026)**
  - *Forward* (9 citers): Knowing-Using Gap (SSRN 2026; content unread), 2611.19530, 2610.18602, 2609.20554, 2612.13003.
  - *Backward:* LAP, ForecastBench, the contamination literature. Nothing closer.

## Closest prior work
1. [Temporal Leakage in LLM Backtesting: Measurement, Validation, and Adjusted Scores](https://arxiv.org/abs/2608.02985) (TMLR 2026)
   - *What it does:* proposes regression discontinuity at a known cutoff and **difference-in-differences against a clean control model** to estimate temporal leakage. It validates them with planted leakage in twin models and reports leakage-adjusted scores (on ForecastBench market questions).
   - *How it differs:* it uses prediction-market questions rather than trading signals, and a single treated/control pair rather than a staggered multi-family design. The identification recipe itself is already there.
2. [DatedGPT: Preventing Lookahead Bias in LLMs with Time-Aware Pretraining](https://arxiv.org/abs/2603.11838) (arXiv preprint, 2026)
   - *What it does:* 12 vintages with annual cutoffs (2013–2024). It estimates a look-ahead premium of 26.4 bp per SD for models whose training covers the outcome period.
   - *How it differs:* it already identifies the premium with vintages that differ *only* in cutoff, which is a cleaner design than cross-family DiD.
3. [Chronologically Consistent Large Language Models](https://doi.org/10.1016/j.jfineco.2026.104374) (Journal of Financial Economics, 2026; [arXiv 2502.21206](https://arxiv.org/abs/2502.21206))
   - *What it does:* yearly vintages from 1999 to 2024. It compares return-prediction Sharpe ratios across cutoffs and finds a "modest" look-ahead premium.
   - *How it differs:* the cross-vintage comparison is descriptive, not a formal staggered-DiD estimator.
4. [Scaling Past Memorization](https://arxiv.org/abs/2612.03106) (arXiv preprint, 2026; Levy & Merchant)
   - *What it does:* a controlled experiment that randomizes exposure timing and frequency, plus observational evidence from 160+ checkpoints on financial look-ahead. Memorisation persists for repeated content (macro, headline results).
   - *How it differs:* it already covers the "dynamics of the premium by exposure", which is what an event-time DiD would estimate.
5. [Does Training on Future Data Pay? Look-Ahead Bias in Forecasting with Pretrained Models](https://arxiv.org/abs/2609.20554) (arXiv working paper, 2026)
   - *What it does:* matched comparisons of annual model vintages at the information boundary, separating direct from indirect exposure.
   - *How it differs:* it covers numerical TSFMs rather than LLM text signals, but uses the same quasi-experimental logic.
- *Also relevant:*
  - [Data Contamination Through the Lens of Time](https://arxiv.org/abs/2310.10628) (2023): training cutoffs as a natural experiment for contamination, on code.
  - NBER w35247 Scaling PIT LMs (doi:10.3386/w35247): monthly PIT checkpoints.
  - Li, Taylor & Xie, "The Knowing-Using Gap and the Size of Look-Ahead Bias in LLM Financial Forecasts" (SSRN 2026, doi:10.2139/ssrn.7751438). Title and authors confirmed via OpenAlex; content unread, and possibly close.

## Delta statement
The residual delta is narrow. It would apply heterogeneity-robust staggered-DiD estimators to *third-party* model families, whose cutoffs are set by vendors and differ, to estimate the trading-signal premium and its event-time profile. The quantity itself has already been estimated with purpose-built vintage families (DatedGPT, ChronoGPT, NBER PIT), with an RD/DiD recipe (TMLR), and with exposure-randomized experiments (Scaling Past Memorization).

## Verdict: INCREMENTAL (low; close to TAKEN)
- The causal "memorisation premium" was estimated in 2026 with cleaner designs than cross-family DiD:
  - point-in-time vintage families that differ only in cutoff (DatedGPT; ChronoGPT in JFE 2026);
  - RD and DiD estimators validated on planted leakage (TMLR 2608.02985);
  - randomized exposure timing and frequency (2612.03106).
- A cross-family staggered DiD is *weaker* identification. Vendor cutoffs are mismeasured (2611.06808 shows they can be off by quarters), which mis-times treatment. Families also differ in tokenizer, size and RLHF, in ways that interact with event type, which breaks parallel trends.
- A reviewer would see this as "DatedGPT's premium re-estimated with a fancier estimator on noisier variation".
- **Sharper version (medium at best):** a *fuzzy-timing* staggered DiD in which each model's effective knowledge boundary is estimated jointly with the premium (a changepoint-in-treatment DiD), validated on PIT vintages whose cutoffs are known.
  - Extra queries #12–#13 found no such estimator. However, 2612.03106 and 2611.06808 cover most of the substance.
- **Recommendation:** do not pursue standalone. Reuse the staggered-DiD machinery as the identification strategy inside `multilingual-lookahead-audit` (the triple difference model-origin × market × language), where it adds real value.

## Feasibility
- **Data:**
  - News with timestamps from [FNSPID](https://arxiv.org/abs/2402.06698), a public dataset of financial news and prices.
  - Prices from [yfinance](https://pypi.org/project/yfinance/).
  - PIT model checkpoints: DatedGPT on Hugging Face (`hf.co/datedGPT`, per the paper), ChronoGPT and the NBER PIT models (release status as stated in those papers; not checked here).
  - Open families with documented cutoffs: Llama, Qwen, Mistral, OLMo.
  - CRSP would be cleaner **[WRDS]** but is not required.
- **Compute:** inference with about 1–8B models on one consumer GPU. Scoring tens of thousands of headlines across about 10–20 checkpoints takes days.
- **Effort:** about 3 person-months.
- **Skills gap:** modern staggered-DiD econometrics (Callaway–Sant'Anna, Sun–Abraham, Goodman-Bacon decomposition), which is new for a CS undergrad but learnable.
- **Feasibility score:** 4/5 for feasibility. Novelty is the binding constraint.

## Venue fit
- ICAIF main track, or an econometrics-flavoured finance outlet.
- At CS A/A* venues (KDD, ACL), this would read as incremental unless it is merged into a broader audit, such as the multilingual triple difference.
