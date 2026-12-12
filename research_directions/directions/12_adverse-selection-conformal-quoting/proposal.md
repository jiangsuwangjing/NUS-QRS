# Toxicity-Budgeted Quoting: Distribution-Free Control of Per-Fill Adverse Selection for Market Makers, Robust to Unobserved Queue Position

**One-line pitch:** An online conformal controller sets a market maker's quote offsets so that the *realised average markout per fill* stays below a budget α. The guarantee holds for any price path, with no stationarity or model assumptions. It also holds for every queue history consistent with public trade and L2 data, so it covers backtests as well as live trading. We then measure what the selection of adversely selected fills costs the forecaster, and what the guarantee costs in fills and P&L, on four years of free Bybit L2 data.

**Area(s):** Market microstructure (market making, adverse selection) + statistics/methods (online conformal decision-making)
**Contribution type:** (a) new method, with a short and precise guarantee and a careful empirical study. This is not a new theorem class.

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027** (main target): 2027 TBA, expect ~early August 2027. ICAIF 2026 closed 2 Aug, extended to 9 Aug 2026. icaif27.org resolves but showed no call on 2026-12-12.
- **KDD 2027** research track, cycle 2: abstract **18 Jan 2027**, paper **25 Jan 2027** (AoE). Verified 2026-12-12 on kdd2027.kdd.org/research-track-call-for-papers/. This is too early. A realistic slot is **KDD 2028 cycle 1** (ADS track), expected ~late July 2027.
- **CIKM 2027** (applied research): 2027 TBA, expect ~mid/late May 2027.
- Not NeurIPS/ICML: the theory is a corollary of Conformal Decision Theory (see Novelty delta).

## Problem & motivation
**Finance.** A passive market maker earns the spread but loses on *toxic* fills: fills that come just before the price moves against the quote (Glosten & Milgrom 1985). Desks monitor the **markout** (the mid-price move h seconds after a fill) against a toxicity budget, such as "average 5 s markout per fill ≤ 1.5 bps". Today they meet it by hand-tuning spreads or switching quoting off (Wang et al., ICAIF 2023). Model-based quoting (Avellaneda & Stoikov 2008; Barzykin et al. 2025) and toxicity forecasters (Cheung et al., 2612.12087) give no guarantee that survives a regime change.

**ML.** Per-fill markout is a textbook case of **action-dependent, outcome-selected observation**:
- Only filled quotes reveal a markout, and fills are adversely selected: E[A | fill] > E[A].
- The fill probability depends on the chosen offset.
- Deeper quotes fill less often but can be *more* toxic per fill, so the loss is not monotone in the control.

Split conformal risk control needs exchangeability, a monotone loss and a loss observed after every action, and all three fail here. The question is whether a decision-level guarantee is still possible, and what it costs.

## Gap in the literature
- **Fill and toxicity models** (2306.05479, KANFormer 2512.05734, Cheung et al. 2612.12087): point predictions, no guarantee.
- **LOB uncertainty quantification** (UQ-LOB 2609.31491, LOBGrad 2610.25495): calibrated forecasts, no quoting decision.
- **Decision-level conformal methods** are mature in general:
  - online risk control (2205.09095);
  - Conformal Decision Theory (CDT; ICRA 2024);
  - Conformal Policy Control (ICML 2026);
  - ACI with boundary actions under bandit feedback (2605.14953);
  - delayed-feedback online CRC (2611.17059).

  The only trading use is energy arbitrage (2511.01032), where the loss is always observed.
- **Queue partial identification** (Danait et al. 2609.13597) gives front/back sensitivity envelopes for L2 backtests, but no policy guarantee.
- **Conformal Kelly** (ICAIF 2026) shows that coverage need not pay.

**Missing:** a quoting rule with a distribution-free bound on **per-fill** adverse selection that handles fill selection, unidentified queue position and delayed markouts, evaluated on real L2 data for its economic cost. Also missing is a measurement of how much fill-only training data hurts toxicity forecasters.

## Proposed approach
**Setup (bid side; the ask side is symmetric).**
- Decisions are taken every Δ seconds (Δ = 1 s by default), at t = 1..T.
- At each t, post a unit bid at offset δ_t ∈ 𝒟 = {0, …, K} ticks behind the best bid b_t, or post nothing (δ = ∅). The quote lives until t+Δ.
- Price p_t(δ) = b_t − δ·tick. The offset is never negative, so the quote never improves the touch.
- Markout (bps) at a fixed clock time: A_t(δ) = 10⁴(p_t(δ) − m_{t+Δ+h})/m_t, clipped to [−B₀, B₀]. It does not depend on the fill time; a fill-time version is a robustness check.

**Step 1: turn the per-fill target into a per-quote loss (handles selection).** "Average markout per fill ≤ α" is equivalent to Σ_t F_t(A_t − α) ≤ 0, where F_t is the fill indicator. So define

ℓ_t(δ) = F_t(δ)·(A_t(δ) − α), with ℓ_t(∅) = 0 and |ℓ| ≤ B.

An unfilled quote has loss exactly 0, and that is *observed*. The loss of the action taken is therefore always observed, and no counterfactual is needed for the guarantee. Censoring and adverse selection sit inside the loss instead of being corrected for.

**Step 2: bracket counterfactual fills (handles queue position).** In L2 replay our order is virtual, and its fill depends on an unobserved FIFO position. For a bid at p during (t, t+Δ]:
- F^L = 1{a trade prints below p}. A trade-through is a certain fill.
- F^U = 1{a sell-initiated trade prints at or below p}. A touch is a possible fill.

Every queue history consistent with the tape gives F^L ≤ F ≤ F^U. Because A does not depend on fill time, the worst-case loss is

ℓ^U = F^U(A−α) if A > α, and F^L(A−α) otherwise.

So ℓ^U ≥ ℓ for every queue history. In live trading ℓ^U = ℓ. For point estimates we also report front, random and back queue rules, as in Danait et al.

**Step 3: policy and controller.**
- Any forecaster supplies a fill probability q̂_t(δ) and an expected markout â_t(δ): LightGBM, or a small DeepLOB-style CNN on L2 features.
- For λ < λ_max, choose δ_t(λ) = argmax_δ q̂_t(δ)[(s_t/2 + δ·tick) − (1+λ)â_t(δ)] − κ·(inventory skew), and post ∅ if every value is ≤ 0. Here s_t is the quoted spread.
- For λ ≥ λ_max, always post ∅. This is the *safe boundary action*.
- A markout is known only after a delay of d = ⌈(Δ+h)/Δ⌉ steps. The update is unprojected: λ_{t+1} = λ_t + η·ℓ^U_{t−d}.
- Separate controllers run per side, optionally also per volatility bucket for group-wise bounds.

**Proposition.** Assume |ℓ| ≤ B and λ_1 ≤ λ_max. For every price/trade sequence (it may be adversarial) and every queue history consistent with the tape,

Σ_{t≤T} F_t(A_t − α) ≤ Σ_{t≤T} ℓ^U_t ≤ (λ_max − λ_1)/η + (2d+1)B,

so the realised per-fill markout satisfies (1/N_T)Σ_t F_t A_t ≤ α + [(λ_max−λ_1)/η + (2d+1)B]/N_T, where N_T is the number of fills.

*Proof sketch.*
- The update telescopes: λ_{T+1} − λ_1 = ηΣ_{t≤T−d} ℓ^U_t.
- λ can rise only through positive losses, which need a quote. Quotes stop once λ ≥ λ_max, so λ ≤ λ_max + (d+1)ηB.
- The d losses still pending at time T add at most dB.

No monotonicity or exchangeability is needed. This is CDT's "eventual safety" argument, and the boundary-action argument of Gollapudi et al., with delays added.

**Step 4: where selection does bite (efficiency).** Validity holds for any forecaster, but the number of fills kept at a given α depends on â and q̂. We compare three training regimes for the forecaster:
- (T1) own fills only, which is what a live desk sees;
- (T2) own fills under ε-randomised offsets, with inverse-propensity weights (in the spirit of 2609.30811, with known propensities);
- (T3) full counterfactual tape labels on the whole δ-grid.

The T1→T3 gap in fills at fixed α is the **economic cost of fill selection**.

*Optional:* a conformalised-survival lower bound on time-to-fill (2103.09763) to choose Δ. Censoring there is type-I at Δ.

## Why this should work
- **Validity is by construction.** The bound is deterministic. It needs only a no-quote action and a bounded loss; we clip A at ±50 bps and report how often the clip binds.
- **The bracket is tight at the price level.** Robustness costs only the ambiguous "touch without trade-through" events, and we measure their share. Danait et al. find that front versus back cancellation rules shift passive shortfall by only ~0.4 bps on TSE data.
- **Toxicity is partly predictable** from order-flow imbalance and trade signs (Cheung et al.; Cartea et al. 2312.05827). The controller can therefore keep benign fills and drop toxic ones, and should beat a fixed spread at the same realised toxicity.

## Novelty delta
| | Decision-level guarantee | Per-fill (ratio) target with selection handled | Queue-robust (partial ID) | Delayed markouts | Real LOB data + economic cost | Selection-bias cost measured |
|---|---|---|---|---|---|---|
| Cheung et al. 2026 (2612.12087) | no | point toxicity prediction | no | — | yes (passive orders) | no |
| CDT (ICRA 2024) | **yes** (long-run, adversarial) | no (generic loss) | no | no | toy stock-trading demo | no |
| Gollapudi et al. 2026 (2605.14953) | **yes** (ACI + boundary actions, bandit feedback) | no (selection sets) | no | no | no | no |
| Wu et al. 2025 (2511.01032) | yes (online CRC) | no (loss always observed) | no | no | energy markets | no |
| Danait et al. 2026 (2609.13597) | no | no | **yes** (front/back envelopes) | — | TSE execution | no |
| **This work** | yes (CDT-type, with delay) | **yes** (linearised per-quote loss) | **yes** (trade-through/touch bracket) | **yes** | **yes**, Bybit + Binance, 2023–26 | **yes** (T1 vs T2 vs T3) |

The theory is **not** new: it is CDT or ACI-with-boundary-actions applied to a carefully chosen loss. The novelty is the formulation, which turns adverse selection under censoring into an always-observed linear loss and makes it queue-robust. The empirical findings on what the guarantee and fill selection cost are the second contribution. **Novelty: medium-low.**

## Data
- **Bybit public L2 order book, linear perpetuals:** BTCUSDT, ETHUSDT, SOLUSDT and one small-cap. Files are daily `*_ob500/ob200.data.zip`, about 280 MB/day for BTC, covering 2023-01-18 → 2026-12-11. Source: https://quote-saver.bycsi.com/orderbook/linear/BTCUSDT/. Free, no login. *Link checked 2026-12-12: OK (listing 200; 2026-12-11 ob200 file 200).* Format details follow Bybit's download page [schema to confirm on first parse].
- **Bybit public trades:** https://public.bybit.com/trading/BTCUSDT/, daily CSV through 2026-12-11. *Link checked 2026-12-12: OK.*
- **Binance USDⓈ-M futures** (https://data.binance.vision/, repo https://github.com/binance/binance-public-data), used as a cross-venue replication:
  - `bookTicker` (L1 tick-by-tick) is available only **2023-05-16 → 2024-03-30**. *Checked 2026-12-12: 2024-03-01 file OK (341 MB); 2026-11-01 file 404. The S3 listing ends at 2024-03-30.*
  - `aggTrades` and `bookDepth` run to 2026-11. *Checked: OK.*
  - The licence and terms are not stated on the data page [unverified].
- **LOBSTER free samples** (NASDAQ equities, 1 day): https://lobsterdata.com/info/DataSamples.php. Used only as an equity sanity check. *Page checked 2026-12-12: OK (JS app; sample file not individually fetched).*
- **Tardis.dev** free first-of-month files: the datasets endpoint returned **HTTP 429** on 2026-12-12, so this source is unconfirmed and **not needed**.
- **[WRDS]:** not needed. **Cost:** free. Storage is ~40–80 GB for 4 symbols × ~60 sampled days.

## Experiments & evaluation
**Protocol.**
- Walk-forward by month: train the forecaster on data up to month M−1 and test on month M. The controller runs online throughout.
- Regimes: sampled days from 2023–26, plus top-decile volatility days chosen *ex ante* from the previous day's volatility.
- Settings: h ∈ {1, 5, 30} s; α ∈ {0, 0.5, 1, 2} bps.

**Baselines.**
- Fixed spread at each δ.
- Avellaneda–Stoikov with rolling parameters.
- AS plus a markout-skew heuristic.
- A point-forecast threshold, "quote if â < α" (Cheung-style).
- ACI-interval quoting (the original screening idea).
- CDT on ℓ instead of ℓ^U, i.e. not queue-robust.

**Metrics.**
- Realised per-fill markout against α: overall, per day and per volatility bucket, plus the frequency of daily violations.
- Fills and spread captured.
- Net P&L under Bybit's published maker fee and under zero fee.
- Inventory variance.
- The **fills-versus-toxicity frontier** across α.

**Additional analyses.**
- Queue sensitivity: F^L, the front/random/back rules, and F^U.
- Selection study: T1 vs T2 vs T3 at matched α, including the calibration of â on offsets that were not filled.

**Statistics.** Day-block bootstrap confidence intervals, paired Diebold–Mariano-style tests on daily P&L against AS, and Holm correction across symbols.

**Leakage safeguards.**
- Features use only data timestamped before t.
- Labels enter the controller only after the delay d.
- Bybit book and trade timestamps are reconciled, and the lag is reported.

**Stated assumption.** Orders are small and have no market impact. The guarantee covers the replay world and the realised live world, not counterfactual reactions of other traders.

## Expected results & what would count as failure
- **Expected.**
  - Realised per-fill markout ≤ α + O(1/N) on every symbol and regime. This is guaranteed, so it serves as a sanity check.
  - At matched realised toxicity, 10–40% more fills than a fixed spread or AS [hypothesis].
  - The queue-robust version costs a modest fraction of fills.
  - T1 forecasters underestimate toxicity at deep offsets and need a larger λ, so they lose fills compared with T3.
- **Failure.**
  - The controller only meets the budget by mostly not quoting, so the frontier is dominated by a well-tuned fixed spread or AS.
  - The bracket is so wide that ℓ^U makes quoting at the touch infeasible.
  - Forecasts are uninformative at h ≥ 5 s.
  - Any of these turns the paper into a negative result, "guarantees are cheap, efficiency is not", which is publishable at ICAIF only with a careful frontier analysis.

## Risks & mitigations
- **"It is just CDT."** Be upfront and cite it. Frame the contribution as formulation + queue robustness + selection-cost measurement + real data. Do not claim a new theorem.
- **No market impact or reaction in replay.** State the assumption, use small sizes, and report results by symbol liquidity. Live paper-trading on a testnet is possible future work, not part of this plan.
- **Unbounded markouts in crashes.** Clip, report how often clipping binds, and add the crash days separately.
- **Scoop.** The Kanniainen group (UQ-LOB) or Cheung et al. could add calibrated quoting. Mitigate by posting an arXiv preprint early (~month 5).
- **Bybit data quirks** (snapshot/delta resets, gaps). Validate book reconstruction against trades and drop gap intervals.

## Compute & timeline
CPU plus one consumer GPU is enough: gradient boosting or small CNNs, and a replay that is vectorised in numpy/numba.
- **M1 (Jan 2027):** Bybit L2 and trade loader, book reconstruction, F^L/F^U bracket, fixed-clock markouts for 2 symbols × 20 days. Measure the bracket width.
- **M2:** baselines (fixed spread, AS), the controller with a naive forecaster, and the proposition written out with proof. *First result: realised toxicity tracks α.*
- **M3:** forecasters (LightGBM, small CNN) and the T1/T2/T3 training regimes.
- **M4:** full grid over 4 symbols × 2023–26 sampled days, queue sensitivity, and the Binance bookTicker replication.
- **M5:** statistics, frontier plots, ablations (delay, η, groups). arXiv preprint.
- **M6–7:** write up for ICAIF 2027 (~Aug). Optional conformal-survival extension.
- **M8–9:** revise for KDD 2028 cycle 1 ADS, or CIKM if timing fits.

## Skills to learn + reading list
Skills: L2 book reconstruction, markout accounting, the online-learning telescoping argument, and block bootstrap. Reading in order:
1. Glosten & Milgrom (1985), JFE: what adverse selection is.
2. Avellaneda & Stoikov (2008), Quantitative Finance: the baseline quoting model.
3. Gibbs & Candès, ACI (2106.00170): the update rule.
4. Lekeufack et al., Conformal Decision Theory (ICRA 2024; 2310.05921): the "eventually safe" theorem used here.
5. Gollapudi et al. (2605.14953): boundary actions under bandit feedback.
6. Angelopoulos et al., Conformal Risk Control (2208.02814), and Feldman et al. (2205.09095).
7. Danait et al. (2609.13597): queue partial identification.
8. Cheung et al. (2612.12087) and Cartea et al., Detecting Toxic Flow (2312.05827): toxicity features.
9. Ryan, Conformal Kelly (2608.01494): why coverage is not economics.
10. Qiao et al. (2609.30811): IPW for policy-biased calibration streams (regime T2).

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 2 | Selection is solved cleanly, but by a known CDT/boundary-action argument. New parts are the formulation, queue-robust bracket and selection-cost study. Novelty: medium-low. |
| Significance | 3 | A practical, auditable toxicity budget for market makers, plus evidence on fill-selection bias. Its impact on the ML side is limited. |
| Feasibility (×1.5) | 4 | Free Bybit L2 2023–26 confirmed; one-page proof; CPU-scale models; replay engineering is the main cost. |
| Venue fit | 3 | Strong for ICAIF; KDD ADS or CIKM plausible; not NeurIPS/ICML. |
| Risk (higher = lower) | 3 | The "just CDT" critique and an efficiency frontier that may not beat a tuned AS; the guarantee itself cannot fail. |
| Time to first result | 4 | Controller tracking α on real data by month 2. |
| **Weighted total** | **2×2 + 3 + 4×1.5 + 3 + 3 + 4 = 23.0 / 37.5** | |
