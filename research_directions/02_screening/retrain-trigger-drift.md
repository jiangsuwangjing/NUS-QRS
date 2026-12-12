# retrain-trigger-drift — Novelty screening

**Idea:** Use conformal-martingale shift detection plus a theory-backed training-window choice to decide when and how much to retrain return models, and trade compute for accuracy (gap GM-F2). Clarification: the target is cross-sectional equity return models (monthly or daily characteristic panels), evaluated by IC, Sharpe and GPU-hours.

## Search log
Searches were run on 2026-12-12.

| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `all:retraining AND all:drift AND (cat:q-fin.* OR all:stock)` | 4 | 1 (2510.00205, semantic shift in financial NLP; weak match) |
| 2 | arXiv API | `all:"conformal martingale" OR (all:conformal AND all:martingale AND all:retrain)` | 18 | 5 (Vovk et al. 2102.10439 "Retrain or not retrain"; 2610.17343; 2609.27179; WATCH 2505.04608; 2406.15760) |
| 3 | arXiv API (sort=submittedDate) | `all:"when to retrain" OR all:"retraining schedule" OR all:"retraining trigger"` | 30 | 6 (PILOT 2609.39789; 2608.19488; 2603.09024; 2505.14903; Steland 2302.07198; 2310.04216) |
| 4 | OpenAlex (from 2023-01-01) | `retraining frequency machine learning stock return prediction concept drift` | 933 | 4 (**ICAIF'26 Mulyawan/Ma/Cong**; DoubleAdapt KDD'23; DACH-DDPG 2026; 2607.23120) |
| 5 | OpenAlex (from 2023-01-01) | `optimal estimation window structural breaks return forecasting` | 9,100 | 2 (IJF 2026 flexible rolling windows; J. Forecasting 2024 RV window size) |
| 6 | OpenAlex (from 2025-06-01) | `drift detection triggered retraining financial forecasting` | 2,834 | 4 (ICAIF'26 again; Neurocomputing 2026 survey on drift in financial TS; ADWIN-triggered replay for Thai bank stocks 2026; IJCAI'26 drift-pattern-aware online forecasting) |
| 7 | WebSearch (general) | `"When Drift Does Not Warrant Retraining" in-context adaptation retraining markets` | 10 | 3 (RCCDA 2505.24149; PILOT; ICL under regime change) |
| 8 | arXiv API (sort=submittedDate) | `(all:retrain OR all:"rolling window" OR all:"training window") AND (all:"cross-sectional" OR all:"asset pricing" OR all:"stock return") AND all:drift` | 0 | 0 |
| 9 | arXiv API (sort=submittedDate) | `(all:"anytime-valid" OR all:"e-process" OR all:"test martingale") AND (all:forecast OR all:retrain) AND (all:financial OR all:stock OR all:returns OR all:market)` | 4 | 2 (comparative e-backtesting 2511.05840; e-backtesting 2209.00991) |
| 10 | WebSearch-SSRN | `site:papers.ssrn.com machine learning return prediction retraining frequency rolling window expanding window cross-section` | 10 | 3 (**Capponi et al., Nonstationarity-Complexity Tradeoff, SSRN 5980654 / arXiv 2512.23596**; HARd to Beat 2406.08041; "Design Choices in ML and the Cross-Section") |
| 11 | OpenAlex (from 2024-01-01) | `comparing sequential forecasters e-process refit versus frozen model retraining decision` | 242 | 2 (cost-sensitive re-specification trigger 2606.06670; SSRN 6749440 cost-sensitive retraining) |
| 12 | Semantic Scholar | `when to retrain stock prediction model concept drift` | HTTP 429 | 0 (rate-limited; skipped) |
| 13 | arXiv API | `(all:"retraining frequency" OR all:"refit frequency" OR all:"update frequency" OR all:"retraining cost") AND (all:stock OR all:return OR all:portfolio OR all:asset)` | 4 | 0 |

Sources used: arXiv API, OpenAlex, WebSearch-SSRN, WebSearch (general), Semantic Scholar (failed). Recent-only queries: #3, #6, #8, #9.

## Citation traversal
Closest two: (A) Mulyawan, Ma & Cong, ICAIF 2026 (doi:10.1145/3858063.3858710); (B) Capponi et al., arXiv 2512.23596.
- **A, backward (19 refs):** Pesaran & Timmermann 2006, "Selection of estimation window in the presence of breaks"; cost-aware retraining (KBS 2024); ReCAP (KDD 2026, regime-adaptive continual learning for portfolios); "When to Retrain after Drift" (ICLR 2026, 2603.09024); TTA for non-stationary TS (2602.00073); Kronos. Nothing closer than A itself.
- **A, forward:** 0 citations so far.
- **B, backward (46 refs):** classical break and window literature (Bai–Perron, Andrews 1993, Pesaran–Timmermann 2006, Inoue–Jin–Rossi 2016 rolling-window selection, Pesaran–Pick forecast combination across windows). There is no ML retraining trigger in it.
- **B, forward (5):** Song & Ding 2611.04116 (closed-form optimal memory for ridge under drift, financial panels); fold weighting for CV under drift 2611.23184; deep hedging under nonstationarity. Nothing closer.
- **Vovk et al. 2102.10439, forward (74):** "When the Martingale Never Stops Firing" (2608.30502): conformal test martingales fired in 135 of 135 clean real forecast-stream runs, so exchangeability fails on dependent data. Also PPRM (ICML 2026) and conditional conformal test martingales (ICML 2026). The first is a direct threat to the method premise.

## Closest prior work
1. [When Drift Does Not Warrant Retraining: A Held-Out Test for In-Context Adaptation versus Retraining in Markets](https://doi.org/10.1145/3858063.3858710) (ICAIF 2026; Mulyawan, Ma, Cong). It asks whether a market change calls for freezing, conditioning on state, or retraining. It shows that 4 of 5 standard drift detectors fire on 30–92% of transitions regardless of whether refitting is warranted, and it proposes a held-out "recovery fraction" test plus an SNR window-selection benchmark. **Difference:** crypto data, linear-regression analogue only, a retrospective test rather than an online trigger, and no compute trade-off or cross-sectional equity model. It directly undercuts "detector fires, so retrain".
2. [The Nonstationarity-Complexity Tradeoff in Return Prediction](https://arxiv.org/abs/2512.23596) (arXiv / SSRN 2025; Capponi, Huang, Sidaoui, Wang, Zou). It proposes ATOMS, which jointly selects model complexity and training-window length with formal guarantees, on 30 years of US equity and portfolio data. **Difference:** this already covers "how much history" with theory. It does not decide *when* to refit under a compute budget, and it uses no sequential detector.
3. [Retrain or not retrain: Conformal test martingales for change-point detection](https://arxiv.org/abs/2102.10439) (arXiv preprint, 2021; Vovk et al.). It uses conformal test martingales as the retrain alarm in general ML. **Difference:** not finance, and it assumes exchangeability before the change. The finance application is the only new element.
4. [When the Martingale Never Stops Firing: Anytime-Valid Gating on Real Forecast Streams](https://arxiv.org/abs/2608.30502) (arXiv preprint, 2026; Han & Qu, 4-page paper). It shows that conformal-martingale gates on real (dependent) forecast streams fire in 135 of 135 clean runs. **Difference:** a negative result rather than a method for return models. It implies the candidate's core detector would fail on financial data without a new null calibration.
5. [Decomposing Rank Reversals under Temporal Nonstationarity](https://arxiv.org/abs/2611.04116) (arXiv preprint, 2026; Song & Ding). It gives closed-form optimal memory for ridge under local drift, benchmarking 14 models on financial panels. **Difference:** it covers window theory but has no retraining trigger and no compute axis.

Also relevant: PILOT, a learned retrain trigger from forecast errors for generic TS ([2609.39789](https://arxiv.org/abs/2609.39789), arXiv 2026, accepted at WSDM 2027), and Steland's sequential monitoring "when to retrain deep learners or update portfolios" ([2302.07198](https://arxiv.org/abs/2302.07198), arXiv 2023).

## Delta statement
None of these papers gives an online, compute-budgeted *when-to-refit* policy for cross-sectional equity return models whose false-alarm control survives serial dependence and that is evaluated on the IC/Sharpe-versus-GPU-hours frontier. Window choice (ATOMS, Song & Ding) and detector critique (ICAIF'26, 2608.30502) are already covered.

## Verdict: INCREMENTAL
The "how much history" half is covered by ATOMS (Capponi et al.) and Song & Ding. The "when" half is covered in general ML by Vovk et al., PILOT and 2603.09024. For markets, ICAIF'26 shows that drift detectors cannot tell whether a refit is warranted, and 2608.30502 shows that conformal martingales fire constantly on real forecast streams. The original combination would therefore be both incremental and likely to fail empirically. Novelty is low-to-medium.

**Sharper version (could reach NOVEL, medium):** "Budgeted refit policies for cross-sectional return models. The trigger is a dependence-robust comparative e-process (block-bootstrap- or reference-null-calibrated) on the *economic* loss gap between the frozen model and an ATOMS-windowed shadow refit. Evaluate on the IC/Sharpe-versus-compute frontier against fixed schedules, ATOMS, PILOT and the ICAIF'26 recovery-fraction test." Extra queries #9, #11 and #13 found comparative e-backtesting for risk forecasts (2511.05840) and generic cost-sensitive triggers (2606.06670), but nothing for cross-sectional return-model refits. This slice remains open, but it is narrow and close to three 2025–26 papers.

## Feasibility
- **Data:**
  - OSAP signals and portfolios ([Fed page](https://www.federalreserve.gov/econres/feds/open-source-cross-sectional-asset-pricing.htm); [CRAN downloader](https://archive.linux.duke.edu/cran/web/packages/OpenSourceAP.DownloadR/index.html)).
  - JKP global factor portfolios ([ReplicationCrisis repo](https://github.com/bkelly-lab/ReplicationCrisis); [tidyfinance downloader](https://rdrr.io/cran/tidyfinance/man/download_data_jkp.html)).
  - Qlib CSI300/500 daily panels (public).
  - Stock-level US characteristics require CRSP/Compustat **[WRDS]**. Portfolio-level panels avoid this.
- **Compute:** one consumer GPU is enough. Models are small (ridge, GBM, MLP, small transformer). The method saves compute by design.
- **Effort:** about 5–6 person-months.
- **Skills gap:** e-processes and Ville's inequality, block-bootstrap null calibration, and a careful walk-forward backtest. Moderate for this researcher.
- **Risk:** the ICAIF'26 result suggests the refit gain is small at daily horizons, so a null result is plausible.
- **Feasibility score: 4/5** (data and compute are easy; the risk is scientific).

## Venue fit
- ICAIF (natural home; the closest paper is ICAIF'26).
- KDD or CIKM applied data-science track, if the compute–accuracy frontier and the dependence-robust trigger are both convincing.
- ECML-PKDD, as a concept-drift-themed paper.
- An A* methods venue (NeurIPS or ICML) is unlikely without new theory on dependent-data e-processes.
