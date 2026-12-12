# anytime-valid-es-backtest — Novelty screening

**Idea:** An e-process for Expected Shortfall, built from the joint elicitability / identification function of (VaR, ES), giving (i) an anytime-valid regulatory backtest of ES and (ii) an anytime-valid online calibration (recalibration) of ES forecasts. Clarification: part (i) is a sequential test; part (ii) is an algorithm that corrects the forecasts online so that the test does not reject.

## Search log
| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `("expected shortfall" OR ES) AND ("e-value" OR "e-values" OR "e-process" OR "anytime-valid" OR "testing by betting" OR "e-backtest*")` | 5 | 3 (E-backtesting 2209.00991; ES-only e-process 2610.17681; e-backtesting generalisations 2609.05089) |
| 2 | arXiv API (sort=submittedDate) | `("expected shortfall" OR "conditional value-at-risk" OR CVaR) AND (conformal OR "distribution-free" OR "online calibration" OR recalibrat*)` | 25 | 3 (risk functionals for conformal risk control 2612.14483; R-U conformal CVaR control 2606.00320; VaR/ES scale dynamics 2603.02357) |
| 3 | OpenAlex (from 2024-01-01) | online calibration expected shortfall forecasts conformal anytime-valid guarantee | 13 | 2 (Bet on Features 2607.11653; ACI for crypto market risk, JRFM 2024) |
| 4 | arXiv API | `("defensive forecasting" OR "game-theoretic" OR calibeating OR "online calibration") AND ("risk measure" OR quantile OR "expected shortfall" OR "value-at-risk")` | 14 | 1 (Bet on Features 2607.11653) |
| 5 | OpenAlex forward cites of E-backtesting (53 citers) | scanned for shortfall / calibration / conformal / anytime | 53 | 8 (2610.17681; 2609.05089; Backtesting high-dimensional ES 2611.13882; E-backtesting ES for Chinese regulators, Risks 2026; comparative e-backtesting 2511.05840; adaptive window selection 2603.01157; Bet on Features; ICAIF 2026 anytime-valid promotion tests) |
| 6 | arXiv API (sort=submittedDate, sharper version) | `"expected shortfall" AND ("adaptive conformal" OR "online conformal" OR "gradient equilibrium" OR "online learning" OR "identification function")` | 3 | 2 (2603.01157 BAWS; 2209.00991) |
| 7 | OpenAlex (from 2025-06-01, sharper version) | adaptive conformal inference expected shortfall Value-at-Risk joint calibration online | 243 (top 12) | 4 (Taming the Tail, SSRN 2026; finite-sample conformal risk bounds for joint VaR–ES, Mathematics 2026; monotone forward ES paths with joint conformal calibration, AIMS Math 2026; TCP 2507.05470) |
| 8 | WebSearch (Google-style) | "expected shortfall" conformal prediction online calibration anytime-valid "e-backtest" forecast recalibration 2026 | 10 | 4 (Management Science version of E-backtesting; comparative e-backtesting; anytime-valid conformal risk control 2602.04364; AIMS Math joint conformal ES) |
| 9 | OpenAlex | E-backtesting Wang Ziegel | 278 (top 5) | 3 (E-backtesting, Management Science; "Maximum Undetectable Lie" SSRN 2026 on limits of e-backtesting; 2609.05089) |

## Citation traversal
- **E-backtesting (2209.00991 / Management Science)** — forward cites (53): a whole 2025–26 line: the ES-only e-process for time series (2610.17681), generalisations and sample-size determination (2609.05089), comparative e-backtesting (2511.05840), backtesting high-dimensional ES (2611.13882), an applied ES e-backtest for Chinese regulators (Risks 2026), Bet on Features (2607.11653), BAWS adaptive windows (2603.01157), and anytime-valid strategy-promotion tests (ICAIF 2026).
- **E-Backtesting ES without VaR Forecasts (2610.17681)** — backward refs: Acerbi–Székely-type ES backtests (Management Science 2016), regression-based ES backtesting, *Monitoring Value-at-Risk and Expected Shortfall Forecasts* (Management Science 2022, sequential monitoring), e-value foundations. Forward cites: none yet. Nothing changes the verdict.

## Closest prior work
1. [E-backtesting](https://doi.org/10.1287/mnsc.2023.01659) (Management Science, 2025/26; [arXiv 2209.00991](https://arxiv.org/abs/2209.00991)) — builds backtest e-statistics and e-processes for risk measures, with a dedicated section on e-backtesting VaR and ES through the joint (VaR, ES) identification, and betting processes (GRO/GREE/GREL/GREM). — **This is the proposed backtest.** It does not recalibrate forecasts.
2. [E-Backtesting Expected Shortfall without Value-at-Risk Forecasts under Time-series Models](https://arxiv.org/abs/2610.17681) (arXiv preprint, 2026) — ES-only e-process for time-series losses after residual standardisation. — Removes the need for a reported VaR; again a test, not a calibration method.
3. [On E-Backtesting: Generalizations and Sample Size Determination](https://arxiv.org/abs/2609.05089) (arXiv preprint, 2026) — generalises backtest e-statistics and gives sample-size rules. — Test design only.
4. [Bet on Features: Anytime-Valid and Feature-Aware Auditing of Conditional Quantile Forecasters](https://arxiv.org/abs/2607.11653) (arXiv preprint, 2026) — testing-by-betting audits of *conditional* quantile calibration using features and online convex optimisation. — Quantiles (VaR) only, and auditing, not correcting; ES is not covered.
5. [Finite-Sample Conformal Risk Bounds for Joint Value-at-Risk and Expected-Shortfall Forecasting Under Non-Exchangeable Financial Time Series](https://doi.org/10.3390/math14152847) (Mathematics, 2026) and [Taming the Tail: Regime-Adaptive Conformal Calibration of VaR and ES](https://doi.org/10.2139/ssrn.7738181) (SSRN, 2026) — conformal calibration of joint VaR–ES forecasts. — Calibration with marginal/finite-sample bounds, not tied to an anytime-valid e-process. Venue quality is modest, but the space is occupied.

## Delta statement
The backtest half has no delta: anytime-valid ES e-backtests exist (E-backtesting; the ES-only e-process). What remains is an *online recalibration of (VaR, ES) forecasts that provably keeps a given ES e-backtest e-process bounded*, optionally conditional on features ("backtest-proof" ES), which none of the papers above provides.

## Verdict: TAKEN
The core claim, an e-process for ES via joint VaR–ES identification used as an anytime-valid regulatory backtest, is exactly Wang, Wang & Ziegel's **E-backtesting** (Management Science; arXiv 2209.00991), extended by 2610.17681 and 2609.05089. Conformal joint VaR–ES calibration is also already published (Mathematics 2026; SSRN 2026; AIMS Math 2026). **Sharper version (at best INCREMENTAL→NOVEL, medium-low):** a *defensive ES forecaster*: an online correction of (VaR, ES) pairs derived as the forecaster's best response to a feature-aware e-backtest bettor (the ES analogue of Bet on Features), with a guarantee that the e-backtest e-process stays below 1/α while the calibration error vanishes conditionally on features. Extra queries 6–7 found no such method, but the Waterloo/Ziegel e-backtesting groups are active and likely to cover it.

## Feasibility
- **Data:** daily index/portfolio returns from the [French data library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html); crypto daily data from Binance public klines [link not checked]. No [WRDS].
- **Compute:** CPU only.
- **Effort:** about 5–6 person-months for the sharper version; theory-heavy (game-theoretic probability, identification functions, online convex optimisation).
- **Skills gap:** large for a basic-probability undergraduate; the main competitors are leading risk-measure theorists.
- **Feasibility score: 2/5** (sharper version); the original idea is not worth doing.

## Venue fit
Sharper version: NeurIPS/ICML (online learning + e-values) is a stretch; ICAIF is realistic. The finance-statistics home for this line (Management Science, J. Econometrics) is not on the target list.
