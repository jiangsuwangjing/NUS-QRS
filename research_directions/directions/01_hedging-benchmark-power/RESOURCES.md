# Resources — Hedging Reality Check: A Rebuildable Multi-Regime Benchmark and Power Design for Deep vs Classical Option Hedging

*Direction 01 of 10. A self-contained resource pack for whoever carries out this direction. Generated 2026-12-13 from
every file written for this idea in Phases 1–7 (landscape, screening, deep dive, review, verification).*

**Pitch.** A rebuildable real-quote hedging benchmark (Deribit BTC 2021–26, ETH 2024–26, SPX 2010–23, all from free sources) on which tuned Whalley–Wilmott/no-trade-band rules and the published deep/RL hedgers with released code are tested *jointly* on one pre-registered expected-shortfall hypothesis, plus an empirical power *design table* ("how many independent weeks at tenor T and frequency Δ are needed to detect a δ% ES gain").

**Start here:** [proposal.md](proposal.md) (plan, method, evaluation, timeline) → [review.md](review.md) (what a hostile
reviewer attacked and how the plan changed) → [related_work.md](related_work.md) (annotated closest work) →
[novelty_check.md](novelty_check.md) (search logs you can re-run, Phase 7 citation audit) → [references.bib](references.bib).

Contents: 1. Reading list · 2. Closest prior work · 3. Datasets · 4. Code repositories · 5. Venues and deadlines ·
6. All papers cited in this direction (69) · 7. More papers found while screening this idea (5) · 8. Wider
context · 9. Tools for keeping the literature current · 10. Open checks before starting

## 1. Reading list and skills (in reading order)

Skills: stationary bootstrap, StepM/SPA/MCS, power under dependence, ES estimation, inverse option P&L.

1. Buehler, Gonon, Teichmann & Wood, "Deep hedging", Quantitative Finance 2019.
2. Whalley & Wilmott, Mathematical Finance 1997; Leland, Journal of Finance 1985.
3. Kumar 2608.29025; Chen et al. 2611.10956; Bracha et al. 2510.09247; Ruf & Wang, JBES 2021.
4. Politis & Romano, "The Stationary Bootstrap", JASA 1994.
5. Romano & Wolf, Econometrica 2005; Hansen, JBES 2005; Hansen, Lunde & Nason, Econometrica 2011.
6. Kazak & Pohlmeier, "Testing out-of-sample portfolio performance", IJF 2019.
7. Fissler & Ziegel, Annals of Statistics 2016; Patton, Ziegel & Chen, J. Econometrics 2019.
8. Hashimoto et al. 2608.20842; Imaki et al., NTBN (JFDS 2023) and pfhedge.

## 2. Closest prior work (novelty delta)

These are the papers a reviewer will compare you against. Re-check them for new versions before submitting.

| Dimension | Kumar 2608.29025 | Chen et al. 2611.10956 | Bracha et al. 2510.09247 | FNUG (ICAIF 2026) | Kazak & Pohlmeier (IJF 2019) | **This work** |
|---|---|---|---|---|---|---|
| Task | BTC single-option hedging | SPX market-maker book | SPX ATM-call hedging | SPX delta-vega | portfolio horse races | BTC/ETH/SPX single-option hedging |
| Test length | 16 sampled days | 6 years, one path | ~17 years | 2018–25 | n/a | ~250 BTC weeks + SPX 2010–23 |
| Tuned cost-aware classical baselines | WW, Leland (5 bps) | hedge-ratio rules, no-trade band | BS delta | delta-vega | n/a | WW, Leland, band, delta, tuned walk-forward |
| Joint test across published hedgers | no | no | no | Holm, own method | n/a | StepM on ES differences |
| Power analysis | no | no | no | no | yes (Sharpe/variance, portfolios) | yes (ES, hedging, empirical alternatives) |
| Release | no | no | no | no | n/a | scripts + hashes |

## 3. Datasets

Copied from the proposal. "Link checked" notes come from alex's machine (2026-12-12/13); the cloud sandbox could not
open data hosts.

Checked 2026-12-12; re-checked 2026-12-13 where noted.

| Dataset | Use | Status | Licence / cost |
|---|---|---|---|
| **Deribit history API** (`history.deribit.com/api/v2/public/get_last_trades_by_currency_and_time`) | BTC/ETH option trades (mark, mark IV, index); daily marks Nov 2024→ | Trades only from ~2024-11-21; **rolling ~2-year retention → download in Dec 2026** | Free; API terms; scripts only |
| Deribit delivery prices, chart data, DVOL | Settlement, perpetual, regime label | Back to ~2019; DVOL from ~mid-2021 | Free |
| **OptionsDX BTC Option Chains [Deribit]** ([product](https://www.optionsdx.com/product/btc-option-chains/)) | Daily BTC chains with bid/ask, mark IV and Greeks, **2021-06→2024-09** | Re-checked 2026-12-13 via the shop's public Store API (plain curl gets 406): 40 periods; **End-of-Day priced 0**, 30-min 500 cents/month. **Licence not stated**; written request in week 1 | Free EOD (account); ~$65 for 30-min Sep 2023–Sep 2024 if Kumar's intraday setting is replicated |
| **OptionsDX SPX Option Chains** ([product](https://www.optionsdx.com/product/spx-option-chain/)) | SPX chains 2010–2023 | 2010–2023; EOD free per 2026-12-12 check; licence unstated | Free EOD (assumed non-redistributable) |
| SPY daily prices + dividends (Yahoo chart endpoint, unofficial) | Tradable SPX hedge instrument | Endpoint returned SPY JSON 2026-12-13 | Free; unofficial |
| **Tardis.dev Deribit** first-of-month `options_chain`/`quotes` | Option-leg spread model for all BTC periods; OptionsDX cross-check | First-of-month free (206); other days 401; 429 throttling → scripted retries | Free first-of-month |
| Cboe VIX history | SPX covariate | OK | Free |
| OptionMetrics [WRDS] | Optional SPX cross-check | Not needed | [WRDS] |

**Fallback if OptionsDX is unusable:** BTC = Tardis first-of-month days (2021–24) plus Deribit history (Nov 2024→, ~110 weeks); the primary hypothesis is restricted to Nov 2024→; SPX needs WRDS or is dropped.

**Regime windows (descriptive labels, fixed before testing).** BTC: 2021-H2, 2022-H1, 2022-H2, 2023, 2024-Q1–Q3, 2025, 2026. ETH: 2025, 2026. SPX: 2011, 2015–16, 2018, 2020, 2022, 2023. Each window has a 3-month validation period and a gap equal to the longest tenor. Oct–Nov 2024 is a buffer.

## 4. Code repositories

- No code repositories were linked in this direction's files. Check related_work.md for papers that say they release code.

## 5. Venues and deadlines

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027** (primary). 2027 TBA, expect ~early Aug 2027 (2026: 2 Aug, extended to 9 Aug).
- **KDD 2028 D&B cycle 1** (expect ~late Jul 2027) or **NeurIPS 2027 D&B** (TBA, expect ~May 2027) *only if* OptionsDX confirms a redistribution-compatible licence in writing.

## 6. All papers cited in this direction

Every arXiv id and DOI that appears in this folder. Titles come from the arXiv API and OpenAlex (2026-12-13); all
were checked with `lit.py verify` in Phase 7. "Cited in" names the file(s) to open for the annotation.

| Title | First author | Year | Link | Cited in |
|---|---|---|---|---|
| Observable-Augmented Martingale Optimal Transport for Robust Pricing and Hedging of Multi-Asset Exotics | Che et al. | 2026 | [arXiv:2612.02887](https://arxiv.org/abs/2612.02887) | novelty_check |
| Exact finite superhedging on conditional return supports under trading constraints | Zhang | 2026 | [arXiv:2612.01659](https://arxiv.org/abs/2612.01659) | novelty_check |
| HARP-Net: Hedging-Aware Refinement Pricing Network for Option Pricing | Bhambu et al. | 2026 | [arXiv:2611.40654](https://arxiv.org/abs/2611.40654) | novelty_check, references, related_work |
| Delta-Vega Hedging with Deep Reinforcement Learning: From Simulation to Reality | Colombi et al. | 2026 | [arXiv:2611.32790](https://arxiv.org/abs/2611.32790) | novelty_check, proposal, references, related_work, review |
| Distributional Deep Hedging | Cherrat et al. | 2026 | [arXiv:2611.26652](https://arxiv.org/abs/2611.26652) | novelty_check, references |
| X Hedging: towards an eXplainable artificial intelligence option Hedging framework | Aaslund et al. | 2026 | [arXiv:2611.25870](https://arxiv.org/abs/2611.25870) | novelty_check, references |
| Risk-Sensitive Reinforcement Learning for an Options Market Maker: An Empirical Study with Real S&P 500 Options | Chen et al. | 2026 | [arXiv:2611.10956](https://arxiv.org/abs/2611.10956) | novelty_check, proposal, references, related_work, review |
| Objective Diversification of Dynamic Hedging | Chan et al. | 2026 | [arXiv:2611.10333](https://arxiv.org/abs/2611.10333) | novelty_check |
| Quantifying Repair Risk in Crypto Option Surfaces | Zhong | 2026 | [arXiv:2611.00958](https://arxiv.org/abs/2611.00958) | novelty_check, references, related_work |
| Adversarial Training for Deep Hedging in Nonstationary Markets | Schneider et al. | 2026 | [arXiv:2610.07162](https://arxiv.org/abs/2610.07162) | novelty_check, references |
| Deep kernel hedging | Dupret et al. | 2026 | [arXiv:2609.34474](https://arxiv.org/abs/2609.34474) | novelty_check, references, review |
| Taming the Greeks: Option Portfolios with Inductive Biases | Tan et al. | 2026 | [arXiv:2609.33767](https://arxiv.org/abs/2609.33767) | novelty_check |
| Diffusion models for dynamic volatility surface generation and data-driven hedging | Han et al. | 2026 | [arXiv:2609.13402](https://arxiv.org/abs/2609.13402) | novelty_check, review |
| Insights on Time-consistent Deep Hedging under Elicitable Dynamic Risk Measures | Zhang et al. | 2026 | [arXiv:2609.02014](https://arxiv.org/abs/2609.02014) | novelty_check, references, review |
| Deep Hedging Under Realistic Market Frictions: A Regime-Conditional Empirical Study of Dynamic Option Hedging on Bitcoin Options | Kumar | 2026 | [arXiv:2608.29025](https://arxiv.org/abs/2608.29025) | novelty_check, proposal, references, related_work, review |
| What survives honest evaluation? Leakage-safe, search-aware assessment of LLM-driven trading strategy discovery | Gençay | 2026 | [arXiv:2608.27734](https://arxiv.org/abs/2608.27734) | novelty_check, references, related_work |
| Rethinking Synthetic Scenario Realism: Compatibility, Not Fidelity, Drives Hedging Performance | Hashimoto et al. | 2026 | [arXiv:2608.20842](https://arxiv.org/abs/2608.20842) | novelty_check, proposal, references, related_work, review |
| Tradable Itô Signatures: A Model-Free, Interpretable Framework for Dynamic Hedging | Guo et al. | 2026 | [arXiv:2608.18120](https://arxiv.org/abs/2608.18120) | novelty_check, review |
| Climate-Dyna Deep Hedging for XVAs: Model-Based Reinforcement Learning, Residual Climate HVA, and Hedge-Instrument Discovery | Wang et al. | 2026 | [arXiv:2608.01208](https://arxiv.org/abs/2608.01208) | novelty_check |
| Robust Hedging Valuation Adjustment for Deep Hedging Policies under Market Frictions | Sakuma | 2026 | [arXiv:2607.25258](https://arxiv.org/abs/2607.25258) | novelty_check, references |
| Is Deep Hedging Reinforcement Learning? | Godin | 2026 | [arXiv:2607.13353](https://arxiv.org/abs/2607.13353) | novelty_check, references |
| Robust Hedging Valuation Adjustment under Liquidity--Demand Stress | Sakuma | 2026 | [arXiv:2606.26731](https://arxiv.org/abs/2606.26731) | novelty_check |
| What Does Deep Hedging Actually Learn? Delta Corrections, Regime Fragility, and Symbolic Distillation | Zernikov | 2026 | [arXiv:2605.21696](https://arxiv.org/abs/2605.21696) | novelty_check, proposal, references, related_work, review |
| Spurious Predictability in Financial Machine Learning | Nikolopoulos | 2026 | [arXiv:2604.15531](https://arxiv.org/abs/2604.15531) | novelty_check, references, related_work |
| Bridging Stochastic Control and Deep Hedging: Structural Priors for No-Transaction Band Networks | Arzel et al. | 2026 | [arXiv:2603.29994](https://arxiv.org/abs/2603.29994) | novelty_check, proposal, references, related_work |
| Uncertainty-Aware Deep Hedging | Poddar | 2026 | [arXiv:2603.10137](https://arxiv.org/abs/2603.10137) | novelty_check, proposal, references, related_work, review |
| The Alpha Readiness Level: A Calibrated Evidence Scale for Trading-strategy Backtests | Shcherbyna | 2026 | [doi:10.2139/ssrn.7764318](https://doi.org/10.2139/ssrn.7764318) — SSRN Electronic Journal | novelty_check, references, related_work |
| Conformal Trust Control for Learned Sequential Policies under Regime Shift | Li et al. | 2026 | [doi:10.1145/3858063.3858769](https://doi.org/10.1145/3858063.3858769) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, references, related_work |
| Can We Stop the Backtest Yet? Anytime-Valid Promotion Tests for Adaptive Financial Research Agents | Benhamou et al. | 2026 | [doi:10.1145/3858063.3858759](https://doi.org/10.1145/3858063.3858759) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, references, related_work |
| FNUG: Factor-Neutral Update Gating for Anchored Option Hedging | Zhong et al. | 2026 | [doi:10.1145/3858063.3858697](https://doi.org/10.1145/3858063.3858697) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, references, related_work |
| Deep hedging 0DTE options | Egebjerg | 2026 | [doi:10.1016/j.jfs.2026.101535](https://doi.org/10.1016/j.jfs.2026.101535) — Journal of Financial Stability | novelty_check, references, related_work |
| Deep Diffusion Reinforcement Learning for Options Hedging | Liu et al. | 2026 | [doi:10.1007/s10614-026-11415-7](https://doi.org/10.1007/s10614-026-11415-7) — Computational Economics | novelty_check, references, related_work |
| Deep Hedging with Reinforcement Learning: A Practical Framework for Option Risk Management | Lucius et al. | 2025 | [arXiv:2512.12420](https://arxiv.org/abs/2512.12420) | novelty_check, proposal, references, related_work, review |
| Application of Deep Reinforcement Learning to At-the-Money S&P 500 Options Hedging | Bracha et al. | 2025 | [arXiv:2510.09247](https://arxiv.org/abs/2510.09247) | novelty_check, proposal, references, related_work, review |
| Distributional Adversarial Attacks and Training in Deep Hedging | He et al. | 2025 | [arXiv:2508.14757](https://arxiv.org/abs/2508.14757) | novelty_check, references, related_work |
| Uncertainty-Aware Strategies: A Model-Agnostic Framework for Robust Financial Optimization through Subsampling | Buehler et al. | 2025 | [arXiv:2506.07299](https://arxiv.org/abs/2506.07299) | novelty_check, review |
| The bias of IID resampled backtests for rolling-window mean-variance portfolios | Paskaramoorthy et al. | 2025 | [arXiv:2505.06383](https://arxiv.org/abs/2505.06383) | novelty_check, references, related_work |
| Deep Hedging with Options Using the Implied Volatility Surface | François et al. | 2025 | [arXiv:2504.06208](https://arxiv.org/abs/2504.06208) | novelty_check, proposal, references, related_work, review |
| Deep Reinforcement Learning Algorithms for Option Hedging | Neagu et al. | 2025 | [arXiv:2504.05521](https://arxiv.org/abs/2504.05521) | novelty_check, proposal, references, related_work |
| Deep Hedging Under Market Frictions: A Comparison of DRL Models for Options Hedging with Impact and Transaction Costs | Huang et al. | 2025 | [doi:10.3390/jrfm18090497](https://doi.org/10.3390/jrfm18090497) — Journal of risk and financial management | novelty_check, references, related_work |
| ProtoHedge: Interpretable Hedging with Market Prototypes | Faloughi et al. | 2025 | [doi:10.1145/3768292.3770347](https://doi.org/10.1145/3768292.3770347) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, references |
| Data-driven hedging with generative models | Cont et al. | 2025 | [doi:10.1007/s10479-025-06867-3](https://doi.org/10.1007/s10479-025-06867-3) — Annals of Operations Research | novelty_check, references, related_work |
| Enhancing Deep Hedging of Options with Implied Volatility Surface Feedback Information | François et al. | 2024 | [arXiv:2407.21138](https://arxiv.org/abs/2407.21138) | novelty_check, review |
| Is the difference between deep hedging and delta hedging a statistical arbitrage? | François et al. | 2024 | [arXiv:2407.14736](https://arxiv.org/abs/2407.14736) | novelty_check, references, related_work, review |
| Is the difference between deep hedging and delta hedging a statistical arbitrage? | François et al. | 2024 | [doi:10.1016/j.frl.2024.106590](https://doi.org/10.1016/j.frl.2024.106590) — Finance research letters | novelty_check |
| No-Transaction Band Network: A Neural Network Architecture for Efficient Deep Hedging | Imaki et al. | 2023 | [doi:10.3905/jfds.2023.1.125](https://doi.org/10.3905/jfds.2023.1.125) — The Journal of Financial Data Science | novelty_check, references, related_work |
| Empirical deep hedging | Mikkilä et al. | 2022 | [doi:10.1080/14697688.2022.2136037](https://doi.org/10.1080/14697688.2022.2136037) — Quantitative Finance | novelty_check, references, related_work |
| Data-driven Hedging of Stock Index Options via Deep Learning | Chen et al. | 2021 | [arXiv:2111.03477](https://arxiv.org/abs/2111.03477) | novelty_check, review |
| Inverse and Quanto Inverse Options in a Black-Scholes World | Alexander et al. | 2021 | [arXiv:2107.12041](https://arxiv.org/abs/2107.12041) | novelty_check, proposal, references, related_work, review |
| No-Transaction Band Network: A Neural Network Architecture for Efficient Deep Hedging | Imaki et al. | 2021 | [arXiv:2103.01775](https://arxiv.org/abs/2103.01775) | novelty_check, related_work |
| Hedging With Linear Regressions and Neural Networks | Ruf et al. | 2021 | [doi:10.1080/07350015.2021.1931241](https://doi.org/10.1080/07350015.2021.1931241) — Journal of Business and Economic Statistics | novelty_check, references, related_work |
| Learning sequential option hedging models from market data | Nian et al. | 2021 | [doi:10.1016/j.jbankfin.2021.106277](https://doi.org/10.1016/j.jbankfin.2021.106277) — Journal of Banking & Finance | novelty_check, references, related_work |
| Hedging with Linear Regressions and Neural Networks | Ruf et al. | 2020 | [arXiv:2004.08891](https://arxiv.org/abs/2004.08891) | novelty_check, related_work, review |
| Deep Hedging of Derivatives Using Reinforcement Learning | Cao et al. | 2020 | [doi:10.3905/jfds.2020.1.052](https://doi.org/10.3905/jfds.2020.1.052) — The Journal of Financial Data Science | novelty_check, references |
| Neural networks for option pricing and hedging: a literature review | Ruf et al. | 2019 | [arXiv:1911.05620](https://arxiv.org/abs/1911.05620) | novelty_check, references, related_work |
| Deep hedging | Buehler et al. | 2019 | [doi:10.1080/14697688.2019.1571683](https://doi.org/10.1080/14697688.2019.1571683) — Quantitative Finance | novelty_check, references, related_work |
| Dynamic semiparametric models for expected shortfall (and Value-at-Risk) | Patton et al. | 2019 | [doi:10.1016/j.jeconom.2018.10.008](https://doi.org/10.1016/j.jeconom.2018.10.008) — Journal of Econometrics | novelty_check, references, related_work |
| Testing out-of-sample portfolio performance | Kazak et al. | 2019 | [doi:10.1016/j.ijforecast.2018.09.010](https://doi.org/10.1016/j.ijforecast.2018.09.010) — International Journal of Forecasting | novelty_check, references, related_work, review |
| Dynamic Semiparametric Models for Expected Shortfall (and Value-At-Risk) | Patton et al. | 2017 | [doi:10.2139/ssrn.3000465](https://doi.org/10.2139/ssrn.3000465) — SSRN Electronic Journal | novelty_check, related_work, review |
| Higher order elicitability and Osband’s principle | Fissler et al. | 2016 | [doi:10.1214/16-aos1439](https://doi.org/10.1214/16-aos1439) — The Annals of Statistics | novelty_check, references, related_work, review |
| The Model Confidence Set | Hansen et al. | 2011 | [doi:10.3982/ecta5771](https://doi.org/10.3982/ecta5771) — Econometrica | novelty_check, references, related_work |
| A Test for Superior Predictive Ability | Hansen | 2005 | [doi:10.1198/073500105000000063](https://doi.org/10.1198/073500105000000063) — Journal of Business and Economic Statistics | novelty_check, references, related_work |
| Stepwise Multiple Testing as Formalized Data Snooping | Romano et al. | 2005 | [doi:10.1111/j.1468-0262.2005.00615.x](https://doi.org/10.1111/j.1468-0262.2005.00615.x) — Econometrica | novelty_check, references, related_work |
| Optimization of conditional value-at-risk | Rockafellar et al. | 2000 | [doi:10.21314/jor.2000.038](https://doi.org/10.21314/jor.2000.038) — The Journal of Risk | novelty_check, references |
| A Reality Check for Data Snooping | White | 2000 | [doi:10.1111/1468-0262.00152](https://doi.org/10.1111/1468-0262.00152) — Econometrica | novelty_check, references, related_work |
| An Asymptotic Analysis of an Optimal Hedging Model for Option Pricing with Transaction Costs | Whalley et al. | 1997 | [doi:10.1111/1467-9965.00034](https://doi.org/10.1111/1467-9965.00034) — Mathematical Finance | novelty_check, references, related_work |
| The Stationary Bootstrap | Politis et al. | 1994 | [doi:10.1080/01621459.1994.10476870](https://doi.org/10.1080/01621459.1994.10476870) — Journal of the American Statistical Association | novelty_check, references, related_work |
| The Jackknife and the Bootstrap for General Stationary Observations | Künsch | 1989 | [doi:10.1214/aos/1176347265](https://doi.org/10.1214/aos/1176347265) — The Annals of Statistics | novelty_check, references, related_work |
| Option Pricing and Replication with Transactions Costs | Leland | 1985 | [doi:10.1111/j.1540-6261.1985.tb02383.x](https://doi.org/10.1111/j.1540-6261.1985.tb02383.x) — The Journal of Finance | novelty_check, references, related_work |

## 7. More papers found while screening this idea

Papers that appear in the screening notes for this idea ([hedging-reality-check](../../02_screening/hedging-reality-check.md), [no-trade-band-offline-hedging](../../02_screening/no-trade-band-offline-hedging.md), [hedging-benchmark-power](../../02_screening/hedging-benchmark-power.md)) but not in the final folder. They include the
papers that killed earlier versions of the idea, and adjacent work. Use them for related-work sections and for
avoiding ideas that are already taken.

| Title | First author | Year | Link | Screening note |
|---|---|---|---|---|
| Reinforcement Learning for Option Hedging: Static Implied-Volatility Fit versus Shortfall-Aware Performance | Chen et al. | 2026 | [arXiv:2601.01709](https://arxiv.org/abs/2601.01709) | no-trade-band-offline-hedging |
| No-Transaction Band Action Parameterization in Deep Reinforcement Learning for Option Hedging under Transaction Costs | Bragança et al. | 2026 | [doi:10.5753/eniac.2026.31528](https://doi.org/10.5753/eniac.2026.31528) | no-trade-band-offline-hedging |
| Model-Free Deep Hedging with Transaction Costs and Light Data Requirements | Brugière et al. | 2025 | [arXiv:2505.22836](https://arxiv.org/abs/2505.22836) | no-trade-band-offline-hedging |
| Analysis of Hedging Strategies for Multiple Options in the BTC Market Using Deep Smoothing and Deep Hedging | Fujiwara et al. | 2024 | [doi:10.1527/tjsai.39-4_fin23-h](https://doi.org/10.1527/tjsai.39-4_fin23-h) — Transactions of the Japanese Society for Artificial Intelligence | no-trade-band-offline-hedging |
| Data-driven Approach for Static Hedging of Exchange Traded Options | Dhandapani et al. | 2023 | [arXiv:2302.00728](https://arxiv.org/abs/2302.00728) | hedging-benchmark-power |

## 8. Wider context

- Area landscapes (state of the art 2023–26, open problems quoted from papers, weaknesses, public data, gaps): [derivatives](../../00_landscape/derivatives.md), [stats_methods](../../00_landscape/stats_methods.md).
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

OptionsDX redistribution licence (matters only for a D&B-track version); how far back free Deribit history for expired options goes.
