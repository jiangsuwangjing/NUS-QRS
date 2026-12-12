# iv-transfer-illiquid — Novelty screening

**Idea:** Few-shot transfer of IV-surface models from liquid to illiquid underlyings, judged by hedging error (gap GM-F5). Examples: SPX to single names, or BTC to ETH/SOL.
- Clarification: the claimed difference from IV-surface work so far is twofold. First, the target is a *genuinely illiquid* underlying with few days or quotes, adapted few-shot. Second, success is measured *downstream* (delta/vega hedging P&L, or pricing of later-traded strikes), not by IV RMSE.

## Search log
| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `("implied volatility" OR "volatility surface" OR "option pricing") AND ("transfer learning" OR "few-shot" OR "meta-learning" OR "domain adaptation" OR "cross-asset" OR pretrain*)` | 10 | 5 (VNP meta-learning 2509.11928; AddMart 2610.25671; Transfer Learning (Il)liquidity 2512.11731; domain-adaptation pricing 2409.08205; transfer for American options under data scarcity 2409.18168) |
| 2 | arXiv API (sort=submittedDate) | `("implied volatility surface*" OR "volatility surface*" OR "volatility smile*") AND (stocks OR "single-name" OR "cross-section*" OR "multiple underlying*" OR universal OR "foundation model")` | 33 (top 20) | 3 (Universal Diffusion 2609.22893; diffusion hedging 2609.13402; 2607.29220) |
| 3 | OpenAlex (from 2023-01-01) | transfer learning implied volatility surface illiquid underlying few-shot pretrained liquid index options | 6 | 3 (frontier-market transferability, Research Square 2026; AddMart; 2605.24031) |
| 4 | OpenAlex (from 2025-06-01) | implied volatility surface ethereum solana bitcoin options model cross-asset generalization | 7 | 0 |
| 5 | WebSearch (Google-style) | HyperIV real-time implied volatility smoothing hypernetwork multiple underlyings generalize | 10 | 1 (HyperIV, ICML 2025: "strong cross-asset generalization" across 8 index options) |
| 6 | WebSearch (Google-style) | transfer learning implied volatility surface from liquid to illiquid underlyings single stocks fine-tune hedging error | 10 | 3 (2512.11731; 2509.11928; SABR-informed multitask GP 2506.22888) |
| 7 | OpenAlex | HyperIV Real-time Implied Volatility Smoothing | 11 (top 5) | 2 (HyperIV SSRN record; invariant operator learning for IV forecasting, ICAIF 2026) |
| 8 | arXiv API (sharper version) | `("implied volatility" OR option*) AND ("negative transfer" OR "data budget" OR adaptation) AND (illiquid OR "thinly traded" OR "sparse quotes" OR "single stock*")` | 2 | 0 |
| 9 | OpenAlex (from 2025-06-01, sharper version) | pretrained implied volatility model fine-tuned illiquid options evaluated hedging pricing subsequent trades out-of-sample | 8 | 1 (frontier-market transferability, semi-synthetic only) |

## Citation traversal
- **Universal Diffusion Models for Implied Volatility Surfaces: Learning Shared Dynamics Across Stocks ([2609.22893](https://arxiv.org/abs/2609.22893))**
  - Backward (33): VolGAN, arbitrage-free VAE, arbitrage-free IVS simulation (AMF 2023), IV-surface dynamics (QF 2002), CSDI, TimeGAN. No cross-underlying transfer or few-shot work.
  - Forward (1): Diffusion models for dynamic volatility surface generation and data-driven hedging ([ICAIF 2026](https://doi.org/10.1145/3858063.3858716)). That paper does downstream hedging, but on SPX only, with no transfer.
- **Operator Deep Smoothing for Implied Volatility ([2406.11520](https://arxiv.org/abs/2406.11520), ICLR 2025)**
  - Forward (25), the relevant ones:
    - [HyperIV](https://proceedings.mlr.press/v267/yang25d.html) (ICML 2025)
    - [AddMart](https://arxiv.org/abs/2610.25671)
    - [Continual learning for IV surfaces under regime shifts](https://doi.org/10.1016/j.frl.2026.110046) (FRL 2026)
    - SABR-informed multitask GP ([2506.22888](https://arxiv.org/abs/2506.22888))
    - [Inverse Learning of Latent RNDs](https://doi.org/10.1145/3858063.3858705) (ICAIF 2026), which uses *test-time adaptation* on NIFTY options; closest in spirit to "adapting to a new market"
- **Meta-Learning Neural Process with SABR priors ([2509.11928](https://arxiv.org/abs/2509.11928))**
  - Forward (5): AddMart, 2605.24031, continual-learning FRL 2026. Nothing closer.

## Closest prior work
1. [HyperIV: Real-time Implied Volatility Smoothing](https://proceedings.mlr.press/v267/yang25d.html) (ICML 2025; Yang, Chen, Shu, Hospedales; confirmed via PMLR page and SSRN DOI 10.2139/ssrn.5078198)
   - What it does: a hypernetwork maps 9 quotes to an arbitrage-free surface in about 2 ms. Evaluated on 8 index options, with "strong cross-asset generalization".
   - How it differs: liquid indices only, judged by fit. There is no illiquid target, no few-shot data budget and no hedging evaluation. Cross-asset generalisation is already an A* claim.
2. [Universal Diffusion Models for Implied Volatility Surfaces: Learning Shared Dynamics Across Stocks](https://arxiv.org/abs/2609.22893) (arXiv preprint, 2026)
   - What it does: trained on pooled data from 50 stocks and tested on 50 *unseen* stocks. Evaluated by arbitrage violations, stock-risk prediction and PCA structure.
   - How it differs: zero-shot pooling with no few-shot adaptation, no liquidity stratification and no hedging-error metric.
3. [Transfer Learning (Il)liquidity](https://arxiv.org/abs/2512.11731) (arXiv preprint, 2025; Conti & Morelli)
   - What it does: a Deep Log-Sum-Exp network with transfer learning to recover risk-neutral densities from as few as 3 quotes. Illiquidity is emulated by censoring SPX quotes.
   - How it differs: the "transfer" is within one underlying (dense days to censored days). The target is RND accuracy, not hedging.
4. [Meta-Learning Neural Process for Implied Volatility Surfaces with SABR-induced Priors](https://arxiv.org/abs/2509.11928) (arXiv preprint, 2025)
   - What it does: meta-learns across trading days to map sparse quotes to a surface, pre-trained on SABR-simulated data and then fine-tuned on market data.
   - How it differs: transfer from synthetic to real data on one market, not from a liquid to an illiquid underlying.
5. [Arbitrage-Free Implied Volatility Surface Reconstruction via Additive Martingales](https://arxiv.org/abs/2610.25671) (arXiv preprint, 2026)
   - What it does: few-shot, sparse-quote, arbitrage-free surface reconstruction on ten real option datasets, with VaR/CVaR outputs.
   - How it differs: "few-shot" means few quotes per surface, not few days of history for a new underlying. There is no hedging evaluation.

## Delta statement
None of these papers adapts a model pre-trained on liquid underlyings to genuinely illiquid ones under an explicit few-shot data budget. None measures success by hedging P&L or by out-of-sample pricing of strikes that later trade, and none reports when transfer hurts (negative transfer).

## Verdict: INCREMENTAL
- **The core claim is largely taken.** Cross-asset generalisation of IV-surface models is already claimed at ICML (HyperIV) and shown on 50 unseen stocks (2609.22893). Few-shot and meta-learned surface reconstruction is crowded: AddMart, the VNP meta-learner, SABR-GP, and Transfer Learning (Il)liquidity.
- **What remains is mostly a change of evaluation.** Swapping IV RMSE for hedging error on illiquid targets would read as an application study, and the 2025–26 generative IV wave makes the architecture side crowded.
- **Sharper version (medium; could become NOVEL as a benchmark-plus-finding):** a liquidity-stratified transfer study.
  - Pre-train on BTC (and optionally SPX [WRDS]), then adapt with k ∈ {1, 5, 20, 60} days to progressively less liquid crypto option markets.
  - Targets: ETH, then SOL/XRP on Deribit, and Bybit/OKX chains.
  - Evaluate by (i) error against *subsequently traded* prints (trade-print validation using Deribit per-trade `iv`) and (ii) delta-hedging P&L.
  - Show when negative transfer occurs as a function of the similarity of return dynamics.
- Extra queries 8–9 found nothing on negative transfer or trade-print validation for IV models.

## Feasibility
- **Data:**
  - Deribit public trades endpoint, with per-trade `iv`, `mark_price` and `index_price` ([docs](https://docs.deribit.com/api-reference/market-data/public-get_last_trades_by_currency_and_time.md)). How far back it goes for expired instruments, and whether SOL/XRP options exist with usable depth, still need checking.
  - Tardis free first-of-month snapshots for Deribit, OKX options and Bybit options ([Deribit docs](https://docs.tardis.dev/historical-data-details/deribit)).
  - Single-name equity targets need OptionMetrics [WRDS].
- **Compute:** small operator, hypernetwork or MLP surface models plus fine-tuning fit easily on one consumer GPU.
- **Effort:** about 5–6 person-months.
- **Skills gap:**
  - Surface construction (SVI/SSVI) and static-arbitrage checks.
  - Fine-tuning and meta-learning protocols.
  - Hedging backtests for inverse options.
- **Main risk:** thin, illiquid crypto chains may give too few clean surfaces, so results become noisy.
- **Feasibility score: 3/5.**

## Venue fit
- ACM ICAIF is the most plausible.
- The KDD Applied Data Science track or CIKM applied track is possible for the sharper benchmark version. KDD has accepted IV-surface work: [Hexagon-Net, KDD 2025](https://doi.org/10.1145/3711896.3736996) and [Zheng et al., KDD 2021](https://arxiv.org/abs/1904.12834).
- Not a NeurIPS/ICML fit without a methodological transfer contribution.
