# Derivatives (deep hedging, neural option pricing, IV surfaces, neural SDEs, rough vol, signatures, RL hedging) — Landscape (Phase 1)

_Compiled December 2026. All papers below were seen in a fetched page (arXiv abs/html/pdf, OpenAlex record) or a search result with title and link. Titles marked † come from an OpenAlex listing that the fetch tool paraphrased (e.g. "IV" for "implied volatility"); the DOI/arXiv link is exact, but check the exact title before citing it in a paper. Venue/year are from OpenAlex or the arXiv page. If no venue was found the entry says "arXiv preprint"._

_Tooling note: the shared WebFetch budget ran out several times during this pass, so only 8 papers were opened in full or at abstract level (2406.11520, 2508.14757, 2504.06208, 2608.29025, 2504.05521, 2512.12420, 2611.32790, 2511.07571). The rest are listing-level verified only: title, link and venue, but abstract claims were not read._

## Scope

- **Deep hedging and extensions:** risk measures (CVaR, expectile, quadratic), frictions (proportional costs, market impact), model uncertainty and robustness (adversarial and Wasserstein-robust training), signature/transformer policies, and second-order training.
- **RL for hedging:** PPO, DDPG, DQN, policy gradient, distributional RL; delta-gamma-vega hedging; simulation-to-real transfer.
- **Neural option pricing and implied-volatility (IV) surface modelling:** smoothing/completion (operator learning, PINNs, graph neural networks), generative and forecasting models (VAE, GAN, diffusion, flow matching, neural processes), and arbitrage-free constraints.
- **Calibration:** deep calibration of (rough) stochastic-volatility models, neural SDE market models (including Bayesian ones), signature-based models (SPX/VIX joint calibration), and simulation-based inference.
- **Adjacent frontier:** LLM agents trading options (NeurIPS 2026 benchmark).
- **Data:** OptionMetrics/WRDS, Cboe, DeltaNeutral, and Deribit crypto options via Tardis.dev and academic mirrors.
- **Excluded:** pure numerical PDE solvers without ML; credit/XVA (except where it touches deep hedging); quantum finance beyond a mention.

## Query log

| # | source | query | notable hits |
|---|---|---|---|
| 1 | OpenAlex | `search=deep hedging`, from 2023, sorted by citations | Useless: full-text search returned generic LLM papers. Switched to `title.search` |
| 2 | OpenAlex | `filter=title.search:deep hedging`, from 2023, 40 per page by citations (141 results) | SigFormer (ICAIF'23), Adversarial Deep Hedging (ICAIF'23), Deeper Hedging (ICAIF'23), Fast Deep Hedging 2nd-order (ICAIF'24), Distributional Adversarial (NeurIPS'25), Deep Quadratic Hedging (MOR), Deep Hedging w/ Market Impact, Deep hedging 0DTE (JFS 2026), Hedging with memory (signatures) |
| 3 | OpenAlex | `search=neural SDE calibration option`, from 2023 | Signature-Based Models (SIFIN'23), Joint SPX/VIX signature calibration (MF'24), Arbitrage-Free Neural-SDE Market Models (AMF'23), Sig-Wasserstein GANs (MF'23) |
| 4 | OpenAlex | `filter=title.search:implied volatility surface`, from 2023 (102 results) | VolGAN, VAE IV surfaces (SIFIN'23), Hexagon-Net (KDD'25), Whack-a-mole PINN (ICAIF'24), diffusion/flow-matching IV models (ICAIF'26), continual learning under regime shifts (FRL'26), crypto IV ML vs parametric (RDR'26) |
| 5 | OpenAlex | `filter=title.search:rough volatility calibration`, from 2023 | Approximation rates for deep calibration (SIFIN'24), Unsupervised rough-vol calibration, ICAIF'25 MC calibration, NPE under non-identifiability (SSRN'26) |
| 6 | WebSearch (arXiv) | neural operator option pricing implied volatility surface operator learning | Operator Deep Smoothing for IV (ICLR 2025), PIVOT differentiable Jäckel operator (2606.17065) |
| 7 | WebSearch (web) | survey ML option pricing hedging calibration 2024 2025 "deep hedging" | Only Ruf & Wang review (JCF, arXiv 1911.05620). No recent comprehensive ML-venue survey found |
| 8 | WebSearch (openreview.net) | deep hedging OR option pricing OR implied volatility | Redirected to arXiv: 2504.06208, 2407.21138. Few OpenReview hits, so ML-venue presence is thin |
| 9 | WebSearch (arXiv) | "deep hedging" 2025 empirical real market data transaction costs | BTC deep hedging under realistic frictions (2608.29025), DRL ATM SPX hedging (2510.09247), RL practical framework (2512.12420) |
| 10 | WebSearch (web) | Deribit options historical data dataset academic tardis | Tardis.dev Deribit docs, UWA Deribit options dataset, Lai Hoang Deribit data page, Amberdata |
| 11 | WebFetch (Tardis docs) | downloadable CSV overview | First day of each month is free without an API key. Deribit options: options_chain, quotes, trades, book snapshots |
| 12 | WebSearch (arXiv) | signature methods derivatives pricing hedging 2025 rough volatility | Hedging with memory (2508.02759), signature American options under rough vol (2508.07151) |
| 13 | WebSearch (dl.acm.org) | ICAIF 2025 option hedging OR implied volatility | ICAIF'25 MC calibration of rough SV (10.1145/3768292.3771250), Hexagon-Net |
| 14 | WebSearch (web) | Hexagon-Net graph attention IV surface KDD 2025 | LSE eprint (SIGKDD'25), Graph-Based Modeling of Volatility Dynamics (2608.26127), Vol Surface Reconstruction under No-Arbitrage (2605.24031) |
| 15 | WebSearch (arXiv) | RL option hedging real data benchmark comparison | Delta-Vega Hedging with DRL: Simulation to Reality (2611.32790), DRL algorithms comparison (2504.05521) |
| 16 | WebSearch (arXiv) | neural SDE market model calibration options robust generative | Bayesian neural SDEs (2409.06551), Risk-Neutral Generative Networks (2405.17770) |
| 17 | WebSearch (arXiv) | diffusion model IV surface forecasting arbitrage 2025 | 2511.07571, Decoupled probabilistic forecasting + arbitrage refinement (2607.29220), diffusion for vol surfaces + data-driven hedging (2609.13402), DYSANOS (2608.12587), latent-diffusion multi-step (2608.22478) |
| 18 | WebSearch (web) | free historical options data EOD SPX academic alternative to OptionMetrics | OptionMetrics (WRDS), Cboe DataShop EOD summary, Cboe Hanweck on WRDS, LSEG EOD |
| 19 | WebSearch (arXiv) | robust deep hedging model uncertainty Wasserstein ambiguity | Adversarial training in nonstationary markets (2610.07162), Robust Risk-Aware Option Hedging (2303.15216), non-concave control under uncertainty (2404.05230) |
| 20 | WebSearch (arXiv) | LLM options trading derivatives LLM agent option pricing | LiveOption (NeurIPS 2026), LLM options-agent safeguards (2610.24289), LLM-generated Bayesian nets for wheel strategy (2512.01123) |
| 21 | WebSearch (arXiv) | conformal prediction OR uncertainty quantification option pricing IV | No conformal-for-IV paper surfaced; Bayesian neural SDE (2409.06551) is the main UQ hit |
| 22 | WebSearch (github/pypi) | deep hedging open-source library benchmark pfhedge | pfhedge (pfnet-research), hansbuehler/deephedging. No standard benchmark suite found |
| 23 | WebSearch (arXiv) | meta-learning neural process IV surface / "foundation model" IV | Meta-Learning Neural Process with SABR priors (2509.11928) |
| 24 | WebSearch (arXiv) | "deep hedging" market impact / illiquid / jump 2025–2026 | Robust Hedging Valuation Adjustment (2607.25258), Deep Hedging with Market Impact (2402.13326) |
| 25 | WebSearch (neurips/icml/iclr) | 2025 2026 option pricing OR hedging OR "volatility surface" | Latent-diffusion IV forecasting (2608.22478) |
| 26 | WebSearch (arXiv/ideas) | ids 2412.12213 / 2506.17511 | Empirical Models of the Time Evolution of SPX Option Prices (2506.17511), Tail-Safe SPX–VIX hedging (2510.15937) |

Sources used: OpenAlex API (5 queries), WebSearch restricted to arxiv.org, openreview.net, dl.acm.org, neurips.cc/icml.cc/iclr.cc and the general web, the Tardis.dev documentation, and arXiv abs/html/pdf fetches.

## State of the art 2023–2026

| paper | venue/year | link | contribution |
|---|---|---|---|
| Operator Deep Smoothing for Implied Volatility (Wiedemann, Jacquier, Gonon) | ICLR 2025 | [arXiv 2406.11520](https://arxiv.org/abs/2406.11520) | Neural operator maps raw, irregular option quotes to a smoothed, arbitrage-constrained IV surface. Trained on ten years of intraday SPX quotes and robust to subsampling. The main operator-learning reference |
| Distributional Adversarial Attacks and Training in Deep Hedging (He, Sutter, Gonon) | NeurIPS 2025 (per OpenAlex DOI 10.52202/085713-4392) | [arXiv 2508.14757](https://arxiv.org/abs/2508.14757) | Shows deep hedgers degrade under small distributional perturbations. Proposes Wasserstein-ball adversarial training, with gains out of sample and in regime changes |
| Hexagon-Net: Heterogeneous Cross-View Aligned Graph Attention Networks for Implied Volatility Surface Prediction | ACM SIGKDD 2025 (DOI 10.1145/3711896.3736996) | [LSE eprint](https://researchonline.lse.ac.uk/id/eprint/128236) | Graph attention over the strike/maturity grid for IV surface forecasting. Evidence that IV-surface work is accepted at KDD |
| Fast Deep Hedging with Second-Order Optimization | ACM ICAIF 2024 | [arXiv 2410.22568](https://arxiv.org/abs/2410.22568) | Second-order optimiser speeds up deep-hedging training, which is otherwise slow for path-dependent and exotic books |
| SigFormer: Signature Transformers for Deep Hedging | ACM ICAIF 2023 | [arXiv 2310.13369](https://arxiv.org/abs/2310.13369) | Path signatures combined with a transformer policy for hedging under rough or path-dependent dynamics |
| Adversarial Deep Hedging: Learning to Hedge without Price Process Modeling | ACM ICAIF 2023 | [arXiv 2307.13217](https://arxiv.org/abs/2307.13217) | Adversarial generator in place of a fixed price model, giving model-free robustness |
| Deeper Hedging: A New Agent-based Model for Effective Deep Hedging | ACM ICAIF 2023 | [arXiv 2310.18755](https://arxiv.org/abs/2310.18755) | Agent-based market simulator as a richer training environment than GBM or Heston |
| Deep Hedging with Options Using the Implied Volatility Surface (François, Gauthier, Godin, Pérez-Mendoza) | arXiv preprint / SSRN 2025 | [arXiv 2504.06208](https://arxiv.org/abs/2504.06208) | RL hedger that trades options with IV-surface state features. S&P 500 data 1996–2020 for training, 2021–23 backtest. Option-leg costs 0.5–2%. Strong baselines (Leland delta, delta-gamma, no-trade region) |
| Delta-Vega Hedging with Deep Reinforcement Learning: From Simulation to Reality (Colombi, Di Francesco, Rossi) | arXiv preprint, Nov 2026 | [arXiv 2611.32790](https://arxiv.org/abs/2611.32790) | PPO trained in a Heston simulator and tested on SPX quotes (DeltaNeutral, 2019–22). Halves P&L std vs delta-only, but mean differences are not significant |
| Deep Hedging Under Realistic Market Frictions: A Regime-Conditional Empirical Study of Dynamic Option Hedging on Bitcoin Options | arXiv preprint, Aug 2026 | [arXiv 2608.29025](https://arxiv.org/abs/2608.29025) | Negative result on Deribit BTC options, 2020–24: no deep hedger (LSTM/FFN, CVaR) beats any classical benchmark, and Whalley–Wilmott wins on costs |
| Deep Reinforcement Learning Algorithms for Option Hedging (Neagu, Godin, Kosseim) | arXiv preprint 2025 | [arXiv 2504.05521](https://arxiv.org/abs/2504.05521) | Compares 8 DRL algorithms on a GJR-GARCH simulator. Only Monte Carlo policy gradient beats BS delta within the budget |
| Deep Hedging with Market Impact | Canadian Conf. on AI 2024 | [arXiv 2402.13326](https://arxiv.org/abs/2402.13326) | Adds nonlinear market impact to the deep-hedging objective |
| Deep Quadratic Hedging | Mathematics of Operations Research 2024 | [arXiv 2212.12725](https://arxiv.org/abs/2212.12725) | Deep learning for quadratic hedging in incomplete markets, with theoretical grounding |
| VolGAN: a generative model for arbitrage-free IV surfaces† | Applied Mathematical Finance 2024/25 | [DOI 10.1080/1350486x.2025.2471317](https://doi.org/10.1080/1350486x.2025.2471317) | GAN that jointly simulates IV surfaces and underlying returns with arbitrage penalties |
| Arbitrage-free IV surface generation with variational autoencoders† | SIAM J. Financial Math 2023 | [arXiv 2108.04941](https://arxiv.org/abs/2108.04941) | VAE latent model of IV surfaces, the baseline for the later generative wave |
| Forecasting implied volatility surface with generative diffusion models (Jin, Agarwal) | arXiv preprint 2025 | [arXiv 2511.07571](https://arxiv.org/abs/2511.07571) | Conditional DDPM for one-day-ahead SPX surfaces with an SNR-weighted arbitrage penalty |
| Meta-Learning Neural Process for Implied Volatility Surfaces with SABR-induced Priors | arXiv preprint 2025 | [arXiv 2509.11928](https://arxiv.org/abs/2509.11928) | Neural process pretrained on SABR-generated surfaces, then adapted to market surfaces. A route to few-shot or cross-asset modelling |
| Robust financial calibration: a Bayesian approach for neural SDEs | arXiv preprint 2024 | [arXiv 2409.06551](https://arxiv.org/abs/2409.06551) | Posterior over neural-SDE parameters gives calibration uncertainty and robust price bounds |
| Joint calibration to SPX and VIX options with signature-based models | Mathematical Finance 2024 | [arXiv 2301.13235](https://arxiv.org/abs/2301.13235) | Signature-model calibration that fits SPX and VIX smiles jointly |
| Approximation Rates for Deep Calibration of (Rough) Stochastic Volatility Models | SIAM J. Financial Math 2024 | [arXiv 2309.14784](https://arxiv.org/abs/2309.14784) | Theory for the "learn the pricer, then calibrate" approach under rough volatility |
| Leveraging Deep Learning Optimization for Monte Carlo Calibration of (Rough) Stochastic Volatility Models† | ACM ICAIF 2025 | [DOI 10.1145/3768292.3771250](https://doi.org/10.1145/3768292.3771250) | Uses DL optimisers to calibrate rough SV directly through Monte Carlo |
| LiveOption: Evaluating LLM Agents in Structured Option Trading with Nonlinear Payoffs | NeurIPS 2026 (poster) | [arXiv 2609.33470](https://arxiv.org/abs/2609.33470) · [NeurIPS page](https://neurips.cc/virtual/2026/poster/139572) | Live benchmark of LLM agents trading options with nonlinear payoffs. First ML-venue benchmark crossing LLMs and derivatives |

Further verified papers that are useful as related work:
- Risk-Neutral Generative Networks ([2405.17770](https://arxiv.org/abs/2405.17770)).
- Arbitrage-Free Neural-SDE Market Models, AMF 2023 ([2105.11053](https://arxiv.org/abs/2105.11053)).
- Signature-Based Models: Theory and Calibration, SIFIN 2023 ([2207.13136](https://arxiv.org/abs/2207.13136)).
- Sig-Wasserstein GANs, MF 2023 ([2006.05421](https://arxiv.org/abs/2006.05421)).
- No-Transaction Band Network, JFDS 2023 ([2103.01775](https://arxiv.org/abs/2103.01775)).
- Enhancing Deep Hedging of Options with IV Surface Feedback Information ([2407.21138](https://arxiv.org/abs/2407.21138)).
- Is the difference between deep hedging and delta hedging a statistical arbitrage?, FRL 2024 ([2407.14736](https://arxiv.org/abs/2407.14736)).
- Hedging with memory: shallow and deep learning with signatures ([2508.02759](https://arxiv.org/abs/2508.02759)).
- Adversarial Training for Deep Hedging in Nonstationary Markets ([2610.07162](https://arxiv.org/abs/2610.07162)).
- Robust Hedging Valuation Adjustment for Deep Hedging Policies under Market Frictions ([2607.25258](https://arxiv.org/abs/2607.25258)).
- Robust Risk-Aware Option Hedging ([2303.15216](https://arxiv.org/abs/2303.15216)).
- Deep Hedging with RL: A Practical Framework for Option Risk Management ([2512.12420](https://arxiv.org/abs/2512.12420)).
- Application of DRL to At-the-Money S&P 500 Options Hedging ([2510.09247](https://arxiv.org/abs/2510.09247)).
- Whack-a-mole online learning: PINN for intraday IV surfaces†, ICAIF 2024 ([2411.02375](https://arxiv.org/abs/2411.02375)).
- Decoupled Probabilistic Forecasting and Arbitrage-Aware Refinement of IV Surfaces ([2607.29220](https://arxiv.org/abs/2607.29220)).
- Arbitrage-Aware Probabilistic Multi-Step Forecasting of IV Surfaces … Latent Diffusion ([2608.22478](https://arxiv.org/abs/2608.22478); ICAIF 2026 per OpenAlex).
- Diffusion models for dynamic volatility surface generation and data-driven hedging ([2609.13402](https://arxiv.org/abs/2609.13402)).
- DYSANOS ([2608.12587](https://arxiv.org/abs/2608.12587)).
- Latent flow matching for arbitrage-aware IV surface generation†, ICAIF 2026 ([2608.00616](https://arxiv.org/abs/2608.00616)).
- Universal diffusion models for IV surfaces across stocks† ([2609.22893](https://arxiv.org/abs/2609.22893)).
- Continual learning for IV surfaces under regime shifts†, FRL 2026 ([DOI](https://doi.org/10.1016/j.frl.2026.110046)).
- ML vs parametric and random-walk benchmarks for crypto IV surfaces†, Rev. Derivatives Research 2026 ([DOI](https://doi.org/10.1007/s11147-026-09254-7)).
- Deep hedging 0DTE options, J. Financial Stability 2026 ([DOI](https://doi.org/10.1016/j.jfs.2026.101535)).
- Neural Posterior Estimation for Rough Volatility Calibration Under Non-Identifiability, SSRN 2026 ([DOI](https://doi.org/10.2139/ssrn.6623978)).
- Unsupervised Learning-based Calibration Scheme for Rough Volatility Models ([2412.02135](https://arxiv.org/abs/2412.02135)).
- PIVOT: differentiable Jäckel operator ([2606.17065](https://arxiv.org/abs/2606.17065)).
- Empirical Models of the Time Evolution of SPX Option Prices ([2506.17511](https://ideas.repec.org/p/arx/papers/2506.17511.html)).
- Unbounded Losses, Unchecked Inputs: Measuring the Safeguards of LLM Options-Trading Agents ([2610.24289](https://arxiv.org/abs/2610.24289)).
- Survey (older, but the only one found): Neural networks for option pricing and hedging: a literature review, J. Computational Finance ([1911.05620](https://arxiv.org/abs/1911.05620)).

**Shape of the field:**
- **ICAIF** is the main CS venue: many deep-hedging and IV papers each year.
- **Big ML venues** are rare but real: ICLR 2025 (operator smoothing), NeurIPS 2025 (distributional adversarial hedging), KDD 2025 (Hexagon-Net) and NeurIPS 2026 (LiveOption).
- **Most theory-heavy work** appears in SIFIN, Mathematical Finance and Quantitative Finance.
- **Generative IV-surface modelling** became crowded in 2025–2026: VAE, GAN, diffusion, latent diffusion, flow matching and neural processes.

## Open problems stated by authors

- **Small samples and missing inaction bias.** On Deribit BTC options, the likely causes of deep hedgers' failure are "a small training set" and architectures with no built-in mechanism for sitting still; the deep models kept trading almost every hour. — [Deep Hedging Under Realistic Market Frictions … Bitcoin Options](https://arxiv.org/abs/2608.29025)
- **Regime dependence.** The advantage of classical cost-aware hedging (Whalley–Wilmott) "depends on market regime"; its P&L edge shrank or vanished in a calmer validation period. — [2608.29025](https://arxiv.org/abs/2608.29025)
- **Data length and frequency limit significance.** "A longer-horizon, higher-frequency dataset would allow a more rigorous assessment" of out-of-sample performance across regimes. The authors also call for richer simulators (rough or path-dependent vol), hybrid synthetic-plus-real training, and cost models that include market impact and time-varying spreads (paraphrased). — [Delta-Vega Hedging with DRL: From Simulation to Reality](https://arxiv.org/abs/2611.32790)
- **Sparse rewards hurt most DRL algorithms in hedging.** Most algorithms failed to beat BS delta, "possibly due to the sparsity of rewards in our environment." — [Deep Reinforcement Learning Algorithms for Option Hedging](https://arxiv.org/abs/2504.05521)
- **No statistical dominance on real data.** "Confidence intervals overlap with a long-SPY benchmark so we stop short of claiming formal dominance." — [Deep Hedging with RL: A Practical Framework](https://arxiv.org/abs/2512.12420)
- **Objectives and data frequency are open.** Future work named: "alternative objectives (e.g., drawdown or CVaR), and intraday data." — [2512.12420](https://arxiv.org/abs/2512.12420)
- **Arbitrage-contaminated training data.** The abstract notes that the surfaces involved "often contain arbitrage opportunities, particularly in the earlier part of the sample"; this motivates the SNR-weighted arbitrage penalty. — [Forecasting IV surface with generative diffusion models](https://arxiv.org/abs/2511.07571)
- **Brittleness under distribution shift (paraphrase from the abstract).** Standard deep-hedging models degrade sharply under small distributional perturbations, so robustness to shift is open. — [Distributional Adversarial Attacks and Training in Deep Hedging](https://arxiv.org/abs/2508.14757)

## Methodological weaknesses observed

1. **Simulation-only evaluation.**
   - The 8-algorithm DRL comparison uses only GJR-GARCH data ([2504.05521](https://arxiv.org/abs/2504.05521)).
   - Robustness papers mainly use Heston or GBM worlds with a small real-data add-on ([2508.14757](https://arxiv.org/abs/2508.14757)).
   - When tested on real quotes, gains shrink or vanish ([2608.29025](https://arxiv.org/abs/2608.29025), [2611.32790](https://arxiv.org/abs/2611.32790)).
2. **No significance testing, or significance not reached.**
   - Real-data hedging results are usually reported as point estimates.
   - Where tests are done, mean P&L differences are not significant ([2611.32790](https://arxiv.org/abs/2611.32790)) or confidence intervals overlap ([2512.12420](https://arxiv.org/abs/2512.12420)).
   - Typical tests cover about 1,000 episodes in 15 windows ([2611.32790](https://arxiv.org/abs/2611.32790)), which is underpowered for tail metrics such as CVaR.
3. **Weak baselines.**
   - Many papers compare only to Black–Scholes delta ([2504.05521](https://arxiv.org/abs/2504.05521)).
   - Cost-aware classical rules (Whalley–Wilmott, Leland, no-trade bands) are often omitted, yet they win on real BTC data ([2608.29025](https://arxiv.org/abs/2608.29025)).
   - [2504.06208](https://arxiv.org/abs/2504.06208) shows good practice: Leland delta, delta-gamma and a no-trade region for every benchmark.
4. **Costs of the hedging instrument ignored or idealised.**
   - Option-leg costs are large (the paper cites an average S&P 500 call cost of about 0.95%), yet the proportional-cost assumption is standard ([2504.06208](https://arxiv.org/abs/2504.06208)).
   - Market impact and time-varying spreads are flagged as missing ([2611.32790](https://arxiv.org/abs/2611.32790)).
   - Market impact is handled only in a few papers ([2402.13326](https://arxiv.org/abs/2402.13326)).
5. **Non-stationarity and regime dependence.**
   - Results flip between calm and volatile periods ([2608.29025](https://arxiv.org/abs/2608.29025)).
   - The PPO advantage is concentrated in 2020 high-vol episodes ([2611.32790](https://arxiv.org/abs/2611.32790)).
   - Few papers use rolling or expanding-window retraining or regime-stratified reporting.
6. **Surface-construction leakage risk (observation, not verified per paper).**
   - Many IV forecasting and generative papers train on pre-interpolated grids, e.g. vendor surfaces.
   - Smoothing applied over a day, or arbitrage repair using information from the full sample, can leak into "next-day" targets.
   - Raw-quote approaches avoid this ([2406.11520](https://arxiv.org/abs/2406.11520)), but most forecasting papers do not say how the grid was built.
7. **Arbitrage measured only on the grid.**
   - Generative IV models report penalty-based "approximately arbitrage-free" surfaces ([2511.07571](https://arxiv.org/abs/2511.07571)).
   - Violations off-grid, or after interpolation to traded strikes, are seldom measured.
8. **Evaluation stops at surface fit.** Many IV-surface models stop at RMSE/MAPE on IV and rarely report downstream utility: hedging P&L, pricing of illiquid strikes, or risk (VaR) of option books. Exception: [2609.13402](https://arxiv.org/abs/2609.13402) links diffusion surfaces to hedging.
9. **Single-underlying focus.** Almost all models are fitted to SPX/S&P 500 ([2406.11520](https://arxiv.org/abs/2406.11520), [2504.06208](https://arxiv.org/abs/2504.06208), [2511.07571](https://arxiv.org/abs/2511.07571), [2611.32790](https://arxiv.org/abs/2611.32790)), and cross-asset generalisation is rarely tested.
10. **No shared benchmark.** Libraries exist ([pfhedge](https://github.com/pfnet-research/pfhedge), [hansbuehler/deephedging](https://www.github.com/hansbuehler/deephedging)), but there is no common real-data task, split or metric suite. Every paper builds its own simulator and backtest.

## Underused transfers

- **Offline RL / batch RL** (CQL, IQL, decision-transformer-style sequence models).
  - Hedgers are trained online in simulators, then tested on short real samples; the sim-to-real gap is the stated problem ([2611.32790](https://arxiv.org/abs/2611.32790)).
  - Offline RL learns from logged real paths, regularised toward a behaviour policy such as delta or Whalley–Wilmott. This fits small real datasets and the need to "sit still".
- **Learned inaction / sparse-action inductive bias** (hysteresis or band parameterisations, event-triggered control, L1 or turnover-gated action heads).
  - The NTB network (2023) did this in simulation, but recent real-data failures cite the lack of it ([2608.29025](https://arxiv.org/abs/2608.29025)).
- **Conformal prediction and distribution-free UQ.**
  - No conformal IV-surface or option-pricing paper surfaced (query 21).
  - Option pricing needs calibrated intervals, e.g. for quoting illiquid strikes.
  - Arbitrage-consistent conformal bands would be new; Bayesian neural SDEs ([2409.06551](https://arxiv.org/abs/2409.06551)) are the only UQ line found.
- **Test-time adaptation and continual learning.**
  - Regime shift is the main failure mode ([2608.29025](https://arxiv.org/abs/2608.29025), [2508.14757](https://arxiv.org/abs/2508.14757)).
  - Only one continual-learning IV paper was found (FRL 2026†).
  - TTA and online meta-learning are standard in vision and time-series ML.
- **Pretrain-then-adapt (foundation-model style) across underlyings.**
  - The neural process with SABR priors ([2509.11928](https://arxiv.org/abs/2509.11928)) and universal diffusion across stocks† ([2609.22893](https://arxiv.org/abs/2609.22893)) are early steps.
  - Pretraining on liquid surfaces (SPX, BTC) and few-shot adapting to illiquid ones (ETH, SOL, single names) is underexplored.
- **Simulation-based inference (neural posterior estimation) for calibration.**
  - Rough-vol parameters are poorly identified. NPE gives full posteriors cheaply, but it has only just appeared (SSRN 2026, [DOI](https://doi.org/10.2139/ssrn.6623978)).
- **Proper scoring rules for probabilistic surface forecasts** (CRPS, energy/variogram score).
  - Generative IV papers mostly report point errors and arbitrage counts.
  - Probabilistic-forecasting ML has standard multivariate scores that would make generative-model comparisons rigorous.
- **Graph and set models across the strike–maturity–underlying tensor.**
  - Hexagon-Net (KDD'25) shows the appetite.
  - Set/point-cloud encoders (DeepSets, Perceiver-style) suit irregular raw quotes better than fixed grids.
- **LLM tool use with quantitative pricers.**
  - LiveOption ([2609.33470](https://arxiv.org/abs/2609.33470)) and the safeguards paper ([2610.24289](https://arxiv.org/abs/2610.24289)) show LLM agents mishandle nonlinear payoffs and risk.
  - Giving agents a verified Greeks/pricing tool plus risk-limit checking is an open systems question.

## Data and benchmark landscape

| dataset | what | access / licence | notes |
|---|---|---|---|
| [OptionMetrics IvyDB US via WRDS](https://wrds-www.wharton.upenn.edu/pages/about/data-vendors/optionmetrics) | US equity/index EOD option quotes, IV, Greeks, vendor-interpolated volatility surfaces | Institutional subscription (WRDS). **Unconfirmed** for this researcher | De-facto academic standard. Results cannot be shared as raw data. Vendor surfaces carry the smoothing-leakage risk noted above |
| [Cboe Hanweck options data on WRDS](https://wrds-www.wharton.upenn.edu/pages/data-announcements/cboe-hanweck-options-dataunderlying-securities-for-all-major-exchanges-across-the-us) | US options analytics | WRDS subscription | Alternative to OptionMetrics where licensed |
| [Cboe DataShop EOD options summary](https://datashop.cboe.com/end-of-day-options-summary) | EOD option summaries | Paid per dataset | Small samples sometimes affordable |
| DeltaNeutral LLC SPX quotes (used in [2611.32790](https://arxiv.org/abs/2611.32790)) | Daily SPX option quotes 2018–2022 | Commercial vendor (licence not checked) | Shows non-WRDS SPX data is used in published work |
| [Tardis.dev Deribit](https://docs.tardis.dev/historical-data-details/deribit) | Tick-level Deribit options: options_chain, quotes, trades, L2 book, book snapshots | **First day of every month free without API key** ([CSV overview](https://docs.tardis.dev/downloadable-csv-files/overview.md)). Full history is paid | Best free route to raw crypto option quotes. About 12 free days per year per instrument class, so roughly 60+ days over 2020–2025. Enough for cross-sectional surface work, too sparse for daily hedging backtests |
| [UWA "Deribit's options data"](https://research-repository.uwa.edu.au/en/datasets/deribits-options-data/) | Academic deposit of Deribit options data | Licence/coverage not checked [unverified details] | Potential free daily panel; verify span and licence |
| [Lai Hoang — Deribit Options Data](https://sites.google.com/view/lai-hoang/research/data) | Researcher-hosted Deribit options data | Not checked [unverified details] | Verify before use |
| Deribit public API | Live chains, mark IV, Greeks | Free, live only (not checked in this pass) | Can be self-recorded going forward. Historical depth would need Tardis or an archive |
| [Amberdata Deribit market data](https://amberdata.io/deribit-market-data) | Crypto derivatives historical data | Commercial | — |
| Simulators/libraries: [pfhedge](https://github.com/pfnet-research/pfhedge), [deephedging](https://www.github.com/hansbuehler/deephedging) | GBM/Heston and similar hedging environments | Open source | No real-data tasks. No standard splits or metrics |

**What's missing:**
1. A public, redistributable, real-quote options benchmark: surfaces plus hedging episodes with bid/ask, standard train/val/test splits by regime, and baseline implementations including Whalley–Wilmott and Leland. Crypto (Deribit) is the only realistic licence-friendly source.
2. A metric suite that covers arbitrage (on-grid and off-grid), probabilistic scores and downstream hedging/pricing utility.
3. Cross-asset panels for transfer studies outside WRDS.

## Gaps

### G-DV-1 — Real-data, cost-aware, statistically powered benchmark for deep and RL hedging
- **Gap:** There is no shared real-quote benchmark (splits, bid/ask costs, classical cost-aware baselines, significance tests) for deep and RL hedging, so claimed gains are mostly simulation artefacts.
- **Evidence:**
  - Simulation-only comparisons ([2504.05521](https://arxiv.org/abs/2504.05521)).
  - Deep hedgers lose to Whalley–Wilmott on BTC ([2608.29025](https://arxiv.org/abs/2608.29025)).
  - Non-significant real-data gains ([2611.32790](https://arxiv.org/abs/2611.32790), [2512.12420](https://arxiv.org/abs/2512.12420)).
  - Libraries offer no real tasks ([pfhedge](https://github.com/pfnet-research/pfhedge)).
- **Why A/A\*:** Datasets-and-benchmarks tracks (NeurIPS D&B, KDD/CIKM resource tracks) reward this. Strong negative or "reality-check" results are publishable when rigorous: block-bootstrap CIs, Diebold–Mariano-type tests, regime stratification.
- **Feasibility:** High.
  - Data: Deribit data via Tardis free days, the UWA/Lai Hoang mirrors, or self-recorded API snapshots.
  - Compute: small models on one GPU; the work is mostly careful engineering.
  - Risk: free Tardis days are too sparse for daily hedging, so a full daily panel may need a cheap Tardis month or an academic mirror.

### G-DV-2 — Learning when *not* to trade: inaction-biased hedging policies trained on real data
- **Gap:** Deep and RL hedgers over-trade under realistic costs because they lack an inductive bias toward inaction. No-trade-band architectures exist but have not been combined with real-data, regime-aware or offline-RL training.
- **Evidence:**
  - Deep models kept trading almost every hour and lack a built-in mechanism for sitting still (paraphrase; [2608.29025](https://arxiv.org/abs/2608.29025)).
  - NTB network (JFDS 2023, [2103.01775](https://arxiv.org/abs/2103.01775)) is simulation-based.
  - Sparse-reward failures of most DRL algorithms ([2504.05521](https://arxiv.org/abs/2504.05521)).
- **Why A/A\*:** A clean methodological contribution (learned band or hysteresis policy, plus offline RL regularised toward Whalley–Wilmott) that turns a known negative result into a positive one. Fits ICAIF, KDD applied track, or ECML-PKDD.
- **Feasibility:** High. Small networks and the same data as G-DV-1. The undergrad's RL background suffices.

### G-DV-3 — Robust and adaptive hedging under *real* regime shifts (beyond Wasserstein balls on simulators)
- **Gap:** Robustness methods for deep hedging are tested mostly on synthetic perturbations. Whether adversarial or DRO training, or test-time and continual adaptation, helps across actual market regimes (2020 crash, 2022 crypto drawdown, 0DTE era) is unresolved.
- **Evidence:**
  - Distributional adversarial training (NeurIPS 2025, [2508.14757](https://arxiv.org/abs/2508.14757)).
  - Adversarial training in nonstationary markets ([2610.07162](https://arxiv.org/abs/2610.07162)).
  - Regime-dependent outcomes ([2608.29025](https://arxiv.org/abs/2608.29025)) and gains concentrated in high-vol periods ([2611.32790](https://arxiv.org/abs/2611.32790)).
  - Continual-learning IV paper (FRL 2026†, [DOI](https://doi.org/10.1016/j.frl.2026.110046)).
- **Why A/A\*:** Distribution shift is a core NeurIPS/ICML theme, and the NeurIPS 2025 paper shows the venue fit. An empirical comparison of DRO, TTA and continual learning on real regime splits, with a simple new method, is a credible ML-venue paper.
- **Feasibility:** Medium-high. Needs multi-year data (Deribit 2019–2025 or SPX via WRDS/DeltaNeutral). Compute is light.

### G-DV-4 — Cross-asset pretrain-then-adapt IV surface models for illiquid underlyings, with downstream evaluation
- **Gap:** IV-surface models are almost all single-underlying (SPX). Few-shot transfer from liquid to illiquid surfaces (SPX → single names; BTC → ETH/SOL), evaluated by downstream pricing and hedging rather than IV RMSE, is largely unexplored.
- **Evidence:**
  - SPX-only operator smoothing ([2406.11520](https://arxiv.org/abs/2406.11520)) and diffusion forecasting ([2511.07571](https://arxiv.org/abs/2511.07571)).
  - Neural process with SABR priors as the first meta-learning step ([2509.11928](https://arxiv.org/abs/2509.11928)).
  - Universal diffusion across stocks† ([2609.22893](https://arxiv.org/abs/2609.22893)) is very recent.
  - Graph IV forecasting at KDD (Hexagon-Net).
- **Why A/A\*:** Transfer and meta-learning on irregular, sparse functional data is an ML-native problem, and KDD/CIKM have accepted IV-surface work. Crypto gives a licence-friendly multi-asset testbed.
- **Feasibility:** Medium-high. Deribit BTC/ETH (plus SOL, which may need checking) via Tardis free days; set or operator encoders fit on one GPU. Risk: 2025–26 work is crowded with generative IV models, so the novelty must come from the transfer and downstream-evaluation angle rather than the architecture.

### G-DV-5 — Arbitrage-consistent conformal / distribution-free uncertainty for neural IV surfaces and prices
- **Gap:** Neural surface and pricing models give point estimates or model-based posteriors. Distribution-free, coverage-guaranteed bands that respect no-arbitrage (monotone in strike, calendar-consistent), and their use for quoting or hedging, appear absent.
- **Evidence:**
  - Search for conformal/UQ in option pricing found no conformal IV work (query 21).
  - UQ exists only via Bayesian neural SDEs ([2409.06551](https://arxiv.org/abs/2409.06551)) and NPE for rough vol (SSRN 2026, [DOI](https://doi.org/10.2139/ssrn.6623978)).
  - Generative models are only "approximately" arbitrage-free ([2511.07571](https://arxiv.org/abs/2511.07571)).
- **Why A/A\*:** Conformal prediction under structural (shape) constraints and temporal dependence is an active ML-theory topic; finance gives a natural, high-stakes application. Fits NeurIPS/ICML/ECML-PKDD/ICDM.
- **Feasibility:** High. The methods are lightweight and can wrap any existing surface model. Data: Deribit snapshots, or SPX if WRDS is available.

### G-DV-6 — Standardised evaluation for generative and probabilistic IV-surface models (scoring rules + off-grid arbitrage + downstream utility)
- **Gap:** The 2024–26 flood of VAE, GAN, diffusion and flow-matching IV generators is compared with inconsistent metrics. Proper scoring rules, off-grid arbitrage checks and downstream hedging/VaR utility are rarely reported together.
- **Evidence:**
  - VolGAN† ([DOI](https://doi.org/10.1080/1350486x.2025.2471317)).
  - VAE† ([2108.04941](https://arxiv.org/abs/2108.04941)).
  - Diffusion ([2511.07571](https://arxiv.org/abs/2511.07571), [2608.22478](https://arxiv.org/abs/2608.22478), [2609.13402](https://arxiv.org/abs/2609.13402)), decoupled refinement ([2607.29220](https://arxiv.org/abs/2607.29220)), DYSANOS ([2608.12587](https://arxiv.org/abs/2608.12587)) and flow matching† ([2608.00616](https://arxiv.org/abs/2608.00616)).
  - None share a benchmark.
- **Why A/A\*:** A "re-evaluation" or benchmark paper with surprising rankings (simple baselines competitive) fits D&B tracks or KDD.
- **Feasibility:** Medium. Many methods lack code, so re-implementation effort is real. Can be scoped to 4–5 representative models on Deribit data.

### G-DV-7 — Tool-augmented, risk-checked LLM agents for option strategies
- **Gap:** LLM option-trading agents mishandle nonlinear payoffs and risk limits. Whether coupling them with verified pricing/Greeks tools and formal risk constraints fixes this is open.
- **Evidence:**
  - LiveOption benchmark (NeurIPS 2026, [2609.33470](https://arxiv.org/abs/2609.33470)).
  - Safeguards study ([2610.24289](https://arxiv.org/abs/2610.24289)).
  - LLM-generated Bayesian nets for wheel strategy ([2512.01123](https://arxiv.org/abs/2512.01123)).
- **Why A/A\*:** Timely for ACL/EMNLP (finance NLP or agents tracks), NeurIPS and IJCAI, and it builds on the researcher's LLM coursework.
- **Feasibility:** Medium.
  - Needs API budget or a small open model on one GPU.
  - Live benchmarks are hard to reproduce, so a fixed replay set from Deribit would be needed.
  - Weakness: abstracts were not read here, so what LiveOption already covers must be checked in Phase 2.
