# tsfm-membership-inference — Novelty screening

**Idea:** Adapt membership-inference attacks (MIAs) to time-series foundation models (TSFMs) to test, per series and per window, whether financial test data sat in their pretraining corpora, and show how much of their "zero-shot" skill in finance this explains (gap GM-A1).
*Clarification:* the intended unit is a (series, window) pair, for example the S&P 500 daily return path over March 2020. The targets are general TSFMs (Chronos, TimesFM, Moirai, Toto) and finance-native ones (Kronos, the Rahimikia et al. finance vintages). The end goal is to break reported zero-shot accuracy down into a "seen" part and an "unseen" part.

## Search log
| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `all:"membership inference" AND all:"time series"` (relevance) | 12 | 2407.02870, 2509.04169, 2505.03490: MIAs on small task-specific forecasters (medical, user-level). None on TSFMs or finance. |
| 2 | arXiv API | `(contamination OR memorization OR memorisation OR leakage) AND "time series foundation"` (relevance) | 32 | **2605.26161 TSFMAudit**, **2611.35071**, 2510.13654, 2609.10357, 2607.02623 (electricity), 2512.20761 |
| 3 | arXiv API | `("membership inference" OR memorization OR "pretraining data detection" OR contamination) AND ("time series" OR forecasting) AND foundation` (sort=submittedDate) | 34 | 2611.35071, 2605.26161, 2609.10357, 2603.08707 |
| 4 | arXiv API | `(Kronos OR Chronos OR TimesFM OR Moirai OR "foundation model") AND (leakage OR contamination OR "look-ahead" OR memorization) AND (stock OR financial OR returns OR volatility)` | 14 | **2609.20554** (finance vintages, look-ahead), 2605.30393 (NumLeak, about LLMs) |
| 5 | OpenAlex | `membership inference time series foundation model pretraining data` from 2024-01-01 | 3766 | 2611.35071, 2605.26161, 2612.00890 (TimeCanary). The rest are LLM or VLM MIA papers. |
| 6 | OpenAlex | `time series foundation model contamination look-ahead financial returns` from 2025-06-01 | 994 | 2609.20554 (SSRN version), 2607.05291, 2611.12141, 2601.13770 (LLM) |
| 7 | WebSearch-OpenReview | `site:openreview.net time series foundation models membership inference OR contamination pretraining data detection` | 10 | Only arXiv mirrors (2605.26161, 2510.13654). No OpenReview-only paper. |
| 8 | WebSearch-SSRN | `site:papers.ssrn.com time series foundation models memorization pretraining stock returns zero-shot contamination` | 10 | 2511.18578, 2607.05291, 2611.35071 |
| 9 | Semantic Scholar | `membership inference time series foundation model` | 15 | 0 (all off-topic) |
| 10 | arXiv API | `("membership inference" OR memorization OR "training data attribution") AND (Chronos OR TimesFM OR Moirai OR Kronos OR "time series foundation")` (sort=submittedDate) | 7 | 2612.00890 TimeCanary (training-data attribution for TSFMs) |
| 11 | WebSearch | `Hou "Know Their Tails" time series foundation models Value-at-Risk contamination SSRN 2026` | 10 | Found the ICML 2026 workshop paper "Recall Residualisation" (same author as NumLeak; about LLM recall). The Hou SSRN paper is only reachable through Crossref. |
| 12 | arXiv API (sharper version) | `(Kronos OR "time series foundation" OR "pretrained forecasting") AND (crash OR crisis OR COVID OR "tail risk" OR "value-at-risk") AND (contamination OR leakage OR memoriz* OR vintage)` | 1 | 0 |
| 13 | OpenAlex (sharper version) | `vintage time series foundation models crisis memorization finance tail` from 2025-06-01 | 8 | 0 |

## Citation traversal
- **TSFMAudit (2605.26161)**
  - *Forward* (12 citers): 2611.35071 (bounds the membership gap) and 2609.10357 (temporal hold-out plus corpus familiarity). Also two finance papers: **Ta-Hoang & Pham, "Better on most days, worse on average… under a release-date control"** (Finance Research Open, doi:10.1016/j.finr.2026.100199), and **Hou, "Do TSFMs Know Their Tails? A … Contamination-Aware Audit of Zero-Shot VaR and ES"** (SSRN, doi:10.2139/ssrn.7157498). Further citers are 2612.00890 TimeCanary and 2611.31619 (leaderboard resolution).
  - *Backward*: the standard LLM MIA and contamination canon (Shokri 2017; Carlini 2022 LiRA; Min-K% 2310.16789; ConStat), plus 2510.13654 and 2511.18578. Nothing finance-specific is closer.
- **2611.35071 (How much does pretraining contamination help TSFMs?)**
  - *Forward*: 0 citers yet (posted 25 Nov 2026).
  - *Backward*: "Do MIAs work on LLMs?" (2402.07841), "Blind baselines beat MIAs" (SPW 2025), TSFMAudit, Meyer et al. Nothing closer.

## Closest prior work
1. [TSFMAudit: Data Contamination Auditing in Forecasting Time Series Foundation Models](https://arxiv.org/abs/2605.26161) (arXiv preprint, 2026)
   - *What it does:* the first contamination audit for TSFMs. It is dataset-level, uses fine-tuning-probe dynamics, and covers 6 TSFMs on 187 datasets against 10 LLM-style baselines.
   - *How it differs:* it audits whole datasets rather than finance windows, and it does not convert membership into a zero-shot skill premium.
2. [How much does pretraining contamination help time series foundation models?](https://arxiv.org/abs/2611.35071) (arXiv preprint, 2026)
   - *What it does:* membership is verified value by value against the released Chronos corpus. The membership-associated gap is below about 5% of cross-entropy. **Four loss-based MIAs and the TSFMAudit weight-movement signal fail to detect membership.** Planted copies become detectable only after 8–80 exposures.
   - *How it differs:* it uses rain gauges, not finance. Even so, it already answers the core question ("how much does membership explain zero-shot skill?") for a released TSFM, and it reports that per-window MIAs fail.
3. [Does Training on Future Data Pay? Look-Ahead Bias in Forecasting with Pretrained Models](https://arxiv.org/abs/2609.20554) (arXiv working paper, 2026)
   - *What it does:* uses annual model vintages to measure how post-origin training changes return-forecast accuracy and certainty-equivalent return. It separates direct from indirect exposure.
   - *How it differs:* it measures the finance look-ahead premium by vintage design, not by per-window membership inference.
4. [Rethinking Evaluation in the Era of TSFMs: (Un)known Information Leakage Challenges](https://arxiv.org/abs/2510.13654) (arXiv preprint, 2025)
   - *What it does:* defines direct and indirect leakage and demonstrates indirect leakage with stock indices around COVID.
   - *How it differs:* it is a conceptual and evaluation-protocol paper, with no membership test.
5. [A Later Test Set Is Not a New Domain: Pretraining Familiarity Survives a Contamination-Free Hold-Out](https://arxiv.org/abs/2609.10357) (arXiv preprint, 2026)
   - *What it does:* on post-release data, models still do better on domains that are in their corpus.
   - *How it differs:* it covers domain-level familiarity, not finance windows.
- *Also relevant (not read in full):*
  - Hou, "Do TSFMs Know Their Tails? … Contamination-Aware Audit of Zero-Shot VaR and ES" (SSRN, 2026, doi:10.2139/ssrn.7157498). Title and author confirmed via Crossref; content unread.
  - [TimeCanary](https://arxiv.org/abs/2612.00890) (arXiv, 2026): training-data attribution for TSFMs.

## Delta statement
The remaining delta is narrow: no paper runs per-window MIAs on *financial* series for TSFMs, including finance-native Kronos. That delta is weak, though. 2611.35071 shows that per-window MIAs do not work on TSFMs that see each window about once. TSFMAudit already covers dataset-level membership, and 2609.20554 already measures the finance look-ahead premium through vintages.

## Verdict: INCREMENTAL (low; close to TAKEN)
- The general question ("can we detect TSFM pretraining membership, and how much skill does it explain?") was answered in 2026 by 2605.26161 and 2611.35071. The finance quantity ("how much accuracy comes from exposure to the test period?") was answered by 2609.20554 using vintages.
- Worse, 2611.35071 reports that loss-based MIAs and adaptation probes do **not** detect membership. A finance-returns version is likely to give a null result: return series are close to noise, so membership leaves even less signal than precipitation does. A reviewer would ask "what is new beyond changing the domain?"
- **Sharper version (still at most medium novelty):** a membership-verified finance testbed. Windows of financial series that are verifiably in released corpora are compared with matched out-of-corpus assets on the same dates, and a vintage plus planted-dose design bounds the membership gap separately for (a) returns, (b) realised volatility and (c) crisis windows, where indirect cross-asset leakage is strongest. Two extra queries on the crisis/tail angle (#12, #13) found nothing. However, Hou (SSRN 2026, contamination-aware VaR/ES audit) may overlap and must be read first.
- **Recommendation:** fold this into `tsfm-cutoff-live-bench` as its "diagnostic" section rather than pursuing it as a standalone paper.

## Feasibility
- **Data:**
  - Free daily prices from [Yahoo Finance via yfinance](https://pypi.org/project/yfinance/) or [Stooq](https://stooq.com/db/).
  - Realised volatility from the [Oxford-Man RV library](https://realized.oxford-man.ox.ac.uk/) (archived; availability now limited, so check). As an alternative, compute RV from free intraday data for crypto ([Binance public data](https://data.binance.vision/)).
  - Released pretraining corpora: [Chronos training data on Hugging Face](https://huggingface.co/datasets/autogluon/chronos_datasets) and [LOTSA for Moirai](https://huggingface.co/datasets/Salesforce/lotsa_data).
  - Finance vintages: Rahimikia et al. 2511.18578. Availability of the released weights was not verified.
- **Compute:** inference and short fine-tuning probes on small and base TSFMs. This fits one consumer GPU. Planted-dose continued training is feasible only for small checkpoints (Chronos-small, Moirai-small).
- **Effort:** about 4–5 person-months.
- **Skills gap:** the MIA and LiRA literature, and careful matched-control statistical design. This is moderate for a CS undergrad with basic probability.
- **[WRDS]:** not needed.
- **Feasibility score:** 3/5. It is doable, but the most likely outcome is a "nothing detectable" result, which is hard to publish at A/A* because 2611.35071 already has that framing.

## Venue fit
- The likeliest fit is the ICAIF main track, or a KDD/CIKM applied or short paper if it is reframed as a finance contamination testbed.
- NeurIPS Datasets & Benchmarks is plausible only if it is merged into a larger benchmark (see `tsfm-cutoff-live-bench`).
- Standalone, it is closer to a workshop paper (e.g., the NeurIPS FMTS or ICML memorisation workshops), given 2611.35071.
