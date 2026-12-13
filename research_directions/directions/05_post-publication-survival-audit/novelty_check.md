# Novelty check — post-publication-survival-audit (Phase 4, 2026-12-12)

## Search log
Rows 1–8 are carried over from the two screening files (`02_screening/seed-mcs-reevaluation.md`, `02_screening/post-publication-survival-audit.md`; 26 queries in total, the most relevant listed). Rows 9–16 were run today. arXiv API calls today returned HTTP 429 (shared rate limit across parallel agents); those rows are marked and were replaced by OpenAlex/WebSearch.

| # | date | source | query | hits | relevant |
|---|---|---|---|---|---|
| 1 | screening | arXiv API | `all:"stock prediction" AND (reproducibility OR reproducible OR "random seeds")` | 4 | 0 |
| 2 | screening | OpenAlex ≥2023 | reproducibility deep learning stock prediction random seeds benchmark re-evaluation | 4956 | LOBCAST; FinBench |
| 3 | screening | WebSearch | stock prediction DL re-evaluation seeds "model confidence set" KDD CIKM | 10 | LOBCAST, 2603.16886 |
| 4 | screening | arXiv API (by date) | `(McLean OR "post-publication" OR "after publication" …) AND (ML/DL) AND (stock OR return …)` | 1 | 2605.23905 (anomalies, not ML models) |
| 5 | screening | OpenAlex ≥2025-06 | out-of-sample performance of published ML stock return prediction models after publication decay replication | 697 | 0 |
| 6 | screening | arXiv API (by date) | `("living benchmark" OR "live benchmark" OR "prospective evaluation") AND (stock OR "return prediction" …)` | 1 | 0 |
| 7 | screening | WebSearch (SSRN/OpenReview) | "after publication" performance ML stock prediction models CS conferences decay audit | 10 | 2212.10317, 2105.01380 (framing) |
| 8 | screening | OpenAlex ≥2024 | sequential model confidence set forecast comparison e-values leaderboard time series | 671 | 0 finance |
| 9 | **today** | arXiv API (by date) | `("stock prediction" OR "stock forecasting" OR "return prediction") AND ("post-publication" OR "out-of-time" OR "after publication" OR replication)` | HTTP 429 (not run) | — |
| 10 | **today** | arXiv API (by date) | `(qlib OR "A-share" OR CSI300) AND (reproducibility OR reproduce OR revisit OR "model confidence set" OR decay)` | HTTP 429 (not run) | — |
| 11 | **today, last 6 mo** | OpenAlex ≥2026-06-01 | post-publication out-of-sample performance of deep learning stock prediction models replication | 9321 (top 15 read) | 0 |
| 12 | **today, last 6 mo** | OpenAlex ≥2026-06-01 | sequential model confidence set e-process forecast comparison stock return prediction | 6489 (top 15) | 0 direct; Barde fast MCS (J. Econometrics 2026) as tool |
| 13 | **today, last 6 mo** | OpenAlex ≥2026-06-01 | reproducibility re-evaluation deep learning stock return prediction Chinese A-share CSI300 seeds | 17 | 0 (2611.07751 re-anchoring audit of alpha grammars, tangential) |
| 14 | **today** | WebSearch | published deep learning stock prediction models re-evaluated on data after publication date out-of-sample decay HIST MASTER FactorVAE 2026 | 10 | 0 (2603.01820 futures benchmark; Osaka DP on single A-share stocks) |
| 15 | **today** | WebSearch | "Qlib" model zoo reproduction 2026 benchmark seeds CSI300 HIST MASTER DoubleAdapt re-run recent data | 10 | 0 |
| 16 | **today** | WebSearch | live leaderboard stock return prediction models evaluated prospectively after training cutoff 2026 anytime-valid e-values ICAIF | 10 | LiveTradeBench 2511.03628, PriceSeer [unverified] (LLM, live), QFRS standards checklist (Brunel) [unverified] — all LLM or checklists, none audits published DL models |
| 17 | **today** | WebSearch | "Sealed Before the Open" verifiable standard AI forecasts SSRN | 10 | OFR WP 26-05 open TSF benchmark (univariate methods, no published DL models); Foresight Arena (prediction markets) |
| 18 | **today** | WebFetch | arxiv.org/abs/2609.32211, arxiv.org/abs/2603.01820, OFR WP 26-05 page | 3 | read abstracts: none does post-publication audit |

Sources: arXiv API, OpenAlex, WebSearch (Google-style, SSRN, OpenReview), WebFetch. Recent-only (last 6 months) queries: #11, #12, #13 (plus forward-citation lists below, which are newest-first).

## Citation traversal (2 closest papers)
**1. Klinger, *Simpler Is Sometimes Better* (ICAIF 2026, 10.1145/3858063.3858830).**
- Forward (OpenAlex, 2026-12-12): 0 citing works.
- Backward (19 refs): Zeng et al. AAAI 2023 (are Transformers effective), Makridakis et al. PLoS ONE 2018, Dacrema et al. RecSys 2019, Bailey et al. (PBO), FINSABER (KDD 2026), 2603.16886, plus LLM/news stock papers. None uses publication date as the holdout or audits HIST/TRA/MASTER-type models.

**2. Meng & Chen (arXiv 2605.23905; OpenAlex title "AI-Driven Alpha Decay …").**
- Forward: 2 — *Sealed Before the Open* (SSRN 2026, Chernets; prospective sealed-forecast protocol) and a 13F benchmark paper (irrelevant).
- Backward: 28 refs; filtering for learn/neural/deep/replic/decay/publication returns none about ML-model post-publication performance.

**Extra: FINSABER (KDD 2026, 10.1145/3770854.3785702) forward citations (54, newest 24 read).** All LLM-trading audits (e.g. *Short Windows, Unmodelled Costs, Unknown Cutoffs: A Pre-Registered Evidence Audit of 91 LLM Trading Papers*, SSRN 2026, 10.2139/ssrn.7687481; *LLM Trading Agents Earn Beta, Not Alpha*, 2611.19530) or UK index GARCH vs ML (*The Illusion of Accuracy*, Research Square 2026). None re-tests published deep cross-sectional models after publication.

**Extra: Sequential MCS (2404.18678) forward citations (16).** Newest include *Rank Confidence Sequences: Anytime-valid Leaderboards* (2609.32211), *Anytime-Valid Model Evaluation with Selective Queries* (2611.37108), *Comparative e-backtesting* (2511.05840). Tools only; no finance model-zoo application.

## Closest 3–5 papers
| Paper | What it does | Publication-date holdout | Published stock DL models | Seeds × HPO × period | Anytime-valid ordering inference |
|---|---|---|---|---|---|
| Klinger, ICAIF 2026 | seeding audit + shared-condition harness | no | no (generic) | seeds only | no |
| Meng & Chen, 2605.23905 | McLean–Pontiff for 210 anomalies through 2024 | yes | no (signals) | n/a | no |
| FINSABER, KDD 2026 | LLM strategies over longer windows | no (longer window) | no (LLM) | no | no |
| QuantBench, 2504.18600 | full-pipeline benchmark | no | partly | seeds | no |
| Khosravi & Huo, 2609.32211 | anytime-valid rank confidence sequences | n/a | no (generic leaderboards) | n/a | yes |
| **This work** | three-period audit of the published zoo | **yes** | **yes** | **yes** | **yes** |

## New threat check
No new threat paper found today. Watch-list: Khosravi & Huo (2609.32211) — if a follow-up applies rank confidence sequences to finance models, the inference part loses novelty, but the publication-date design would remain. *Short Windows …* (SSRN 7687481) does a pre-registered evidence audit of LLM trading papers — same audit genre, different object (LLM papers, literature-level, no re-runs).

## Data-freshness check (lead's question)
- Official Qlib CN dataset: **disabled** per the Qlib README ("The official dataset is disabled temporarily"), so it cannot supply 2025–26 data.
- Public substitute: `chenditc/investment_data` GitHub releases (README of Qlib links it). Latest release `2026-12-12`, manifest `target_trade_date: 2026-12-11`, archive 575 MB, scripts Apache-2.0. **A-share data therefore does extend through Dec 2026.**
- US: no free survivorship-free daily panel was confirmed; Qlib's Yahoo collector (OK, survivorship-biased) or CRSP [WRDS]. Stooq bulk US file returned HTML instead of a zip (gated) — FAIL for scripted use.

## Verdict: NOVEL — novelty: medium
The publication-date (three-period, staggered) holdout applied to published deep stock-prediction models, with anytime-valid survival tests for published orderings, was not found in any of 18 query rows across 4 sources or in the traversals. Novelty stays *medium*, not high: the re-evaluation genre is crowded in 2026 (Klinger, FINSABER, QuantBench, LOBCAST, 918-experiment study, the LLM-paper evidence audit), and the inference tools are off-the-shelf. The new elements are the identification design, the ordering-survival statistic and the decomposition.

## Post-review update (2026-12-13)
The Phase 5 reviewer found **Azevedo, Hoegner & Velikov, "The Expected Returns on Machine-Learning Strategies"** (SSRN 4702406, verified via `lit.py verify`), which this search missed. It applies post-publication logic to finance ML strategies (through publication-dated anomaly inputs). So the earlier claim that no one had applied the McLean–Pontiff design to ML is withdrawn. The remaining delta is CS-venue architectures audited against the end of their own test windows, with a separated reproduction gap. FinTSB (2502.18834) was also added (benchmark, not a threat). The verdict stays **NOVEL — novelty: medium**, with a narrower claim. The anytime-valid inference is no longer claimed as a contribution.
