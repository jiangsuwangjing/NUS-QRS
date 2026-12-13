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

## Phase 7 citation audit (2026-12-13)
Scope: every arXiv id, DOI and URL in proposal.md, related_work.md, novelty_check.md, review.md and references.bib. DOIs via `lit.py verify` (Crossref). arXiv ids: the arXiv API returned HTTP 429, so all 36 were verified via abs page (title, citation_author, citation_date meta tags). URLs: one `curl -sIL`.

| id | status | fix |
|---|---|---|
| 10.1016/j.jeconom.2020.12.001 (Callaway & Sant'Anna 2021) | OK | — |
| 10.1016/j.jeconom.2025.106123 (Barde 2026) | OK | — |
| 10.1081/ETC-120028836 (Politis & White 2004) | OK | — |
| 10.1093/rfs/hhv059 (Harvey, Liu & Zhu) | OK (Crossref year 2015 = online date; vol. 29 is 2016) | related_work year 2015 → "2016 [vol. 29; Crossref online date 2015]" to match bib |
| 10.1111/jofi.12365 (McLean & Pontiff 2016) | OK | — |
| 10.1111/jofi.13249 (Jensen, Kelly & Pedersen 2023) | OK | — |
| 10.1145/3770854.3785702 (FINSABER, KDD 2026) | OK | — |
| 10.1145/3858063.3858830 (Klinger, ICAIF 2026) | OK | — |
| 10.1561/104.00000112 (Chen & Zimmermann 2022) | OK | — |
| 10.1609/aaai.v36i4.20369 (FactorVAE, AAAI 2022) | OK | — |
| 10.21203/rs.3.rs-11480555/v1 (Bhatti et al., *Illusion of Accuracy*) | OK | — |
| 10.2139/ssrn.4702406 (Azevedo, Hoegner & Velikov 2024) | OK | — |
| 10.2139/ssrn.7653679 (Chernets, *Sealed Before the Open*) | OK | — |
| 10.2139/ssrn.7687481 (Zhang, *Short Windows …*) | OK | — |
| 10.2307/1913610 (Newey & West 1987) | OK | — |
| 10.3982/ECTA5771 (Hansen, Lunde & Nason 2011) | OK | — |
| 1809.09441, 1902.10811, 1907.06902, 2009.11189, 2010.01265, 2103.03098, 2103.08402, 2105.01380, 2106.12950, 2108.04443, 2110.00115, 2110.13716 | OK (verified via abs page) | — |
| 2201.04038, 2210.01948, 2212.10317, 2306.09862, 2308.01915, 2312.15235, 2404.18678, 2409.19839, 2502.18834, 2504.20879, 2505.07078, 2510.13654 | OK (verified via abs page) | — |
| 2504.18600 (QuantBench) | title mismatch: arXiv title (v1 and current) is "QuantBench: Benchmarking AI Methods for Quantitative Investment" | removed "from a Full Pipeline Perspective" in related_work.md and references.bib |
| 2611.12141 (Upadhyay) | short title in related_work | full title "… A Preregistered Evaluation of Models, Metrics, and Input Representations" (bib already correct) |
| 2511.03628, 2511.05840, 2603.01820, 2603.16886, 2605.23905, 2609.07122, 2609.32211, 2611.07751, 2611.19530, 2611.37108 | OK (verified via abs page; 2605.23905 current title "Published Return Predictors from Machine Learning to Large Language Models") | — |
| OFR WP 26-05 (financialresearch.gov page) | HTTP 200; page title matches bib | — |
| github.com/chenditc/investment_data/releases | HTTP 200 | — |
| github.com/microsoft/qlib; …/examples/benchmarks | HTTP 200 / 200 | — |
| github.com/SJTU-DMTai/MASTER; github.com/SJTU-DMTai/DoubleAdapt | HTTP 200 / 200 | — |
| dblp.org | HTTP 200 | — |
| PriceSeer, QFRS checklist (search log row 16) | [unverified], appear only in the search log | not cited, not used as evidence; left as is |
| Two titles in review.md search row 11 (EFM 2025 research-design paper; SSRN 2026 trading-costs paper) | no id; reviewer search notes only | not cited elsewhere, not used as evidence |

Totals: 52 ids checked (36 arXiv + 16 DOI) + 7 URLs; 3 fixed (QuantBench title, Upadhyay title, Harvey year consistency); 0 removed. references.bib (53 entries) matches.

## Phase 7 novelty re-check (2026-12-13)
arXiv API returned HTTP 429, so queries ran on the arXiv advanced-search listing (all fields, submitted 2026-06-13 → 2026-12-13, newest first).

| # | source | query | hits | relevant |
|---|---|---|---|---|
| P1 | arXiv listing (6 mo) | "stock prediction" reproducibility | 2 | 0 |
| P2 | arXiv listing (6 mo) | stock prediction out-of-sample published models | 1 | 0 (2611.30584, technical indicators) |
| P3 | arXiv listing (6 mo) | qlib | 1 | 0 (2611.07751, already logged, tangential) |
| P4 | arXiv listing (6 mo) | CSI300 benchmark | 1 | 0 |
| P5 | arXiv listing (6 mo) | stock return prediction replication | 3 | 0 |
| P6 | arXiv listing (6 mo) | post-publication decay machine learning | 2 | 2605.23905 (already known) |
| P7 | arXiv listing (6 mo) | stock forecasting models revisited | 0 | — |
| P8 | arXiv listing (6 mo) | cross-sectional return prediction deep learning evaluation | 4 | 0 (2610.33453 convertible-bond "reality check", different object) |
| P9 | arXiv listing (6 mo) | stock prediction benchmark | 49 (all titles read) | 2612.08834, 2611.27978 (abstracts read, see below) |
| P10 | arXiv listing (6 mo) | stock prediction random seeds | 5 | 0 |
| P11 | OpenAlex ≥2026-06-13 | published deep learning stock prediction models re-evaluated after their test period … Qlib | 1 | 0 |
| P12 | OpenAlex ≥2026-06-13 | replication of machine learning stock return prediction models out-of-sample after publication | 1,833 (top 15) | 0 (reviews, China growth-board OOS study) |

Abstracts read (verified via abs page):
- **QuantCrew** (2612.08834, Song & Ding, 2026-12-05): multi-agent LLM system for paper-to-code replication of 5 quant-finance studies (online portfolio selection, factor pricing, stock-movement prediction). Same "replicate published claims" spirit, but the contribution is the agent system, it re-runs on the papers' own sample periods, and it does not test the Qlib/CS-venue zoo after their test windows. Adjacent; add to the watch-list.
- **Sitaula & Opitz** (2611.27978, 2026-11-20): S&P 500 index-level LR/RNN/LSTM benchmark that names sources of performance inflation (denoised targets, no persistence baseline, best-of-N). Genre crowding, not a threat: generic models, one series, no post-test-window design.

**Verdict: no new threat.** No paper from the last 6 months re-runs published cross-sectional stock-prediction models on data after their own test windows or splits reproduction gap from decay. Verdict stays **NOVEL — novelty: medium**. The audit/replication genre keeps getting more crowded (QuantCrew, 2611.27978).

## Phase 7 format check (2026-12-13)
| # | criterion | result | reason |
|---|---|---|---|
| 1 | Template, ≤2,800 words, Scores with weighted total | PASS | All 12 template headings plus header fields present; 2,667 words (`wc -w`); Scores table gives 25.0 / 37.5 |
| 2 | ≥15 annotated, verified papers incl. closest 3–5 | PASS | 47 annotated papers + 1 repo notice, all verified in Phase 7; section A + #44 cover the closest |
| 3 | ≥8 queries, ≥3 sources, ≥2 last-6-months, traversal, table, verdict | PASS | 18 Phase 4 rows + 12 Phase 7 rows over arXiv/OpenAlex/WebSearch/WebFetch; last-6-month rows 11–13, P1–P12; traversal on Klinger and Meng & Chen; comparison table; verdict |
| 4 | Data links opened, cost and licence, WRDS flagged | PASS | investment_data, Qlib, MASTER, DoubleAdapt links HTTP 200 today; free; scripts Apache-2.0 and raw-data redistribution "unclear" stated; US leg flagged [WRDS] and dropped |
| 5 | All citations verified, no [unverified] used as evidence | PASS | 52 ids + 7 URLs pass after 3 fixes; the [unverified] items appear only in a search log |
| 6 | Fresh review + Author response covers required changes | PASS | review.md "Author response" answers required changes 1–3 and every attack point |
| 7 | Timeline to a 2027 submittable result on one consumer GPU | PASS (tight) | First result Month 3 (Mar 2027), write-up for ICAIF 2027 (~Aug); ≈500–1,000 GPU-h = 4–6 GPU-weeks fits Months 3–5, with a stated fallback (biennial HPO refits) |
