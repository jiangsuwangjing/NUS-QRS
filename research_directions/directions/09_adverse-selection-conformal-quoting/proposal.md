# Toxicity-Budgeted Quoting: Distribution-Free Control of Per-Fill Adverse Selection for Market Makers, Robust to Unobserved Queue Position

**One-line pitch:** An online conformal controller sets quote offsets so that each day's excess of *clipped* per-fill markout over a budget α is bounded by an explicit constant, for any price path and any queue history consistent with public data. Since a kill switch has the same kind of guarantee, the paper is judged on efficiency (more fills at matched toxicity than equally guaranteed baselines, on free Bybit L2 2023–26) and on the measured cost of fill-selected training data.

**Area(s):** Market microstructure (market making, adverse selection) + statistics/methods (online conformal decision-making)
**Contribution type:** (a) new method, with a short and precise guarantee and a careful empirical study. This is not a new theorem class.

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027** (main): 2027 TBA, expect ~early Aug (2026: 2 Aug, extended to 9 Aug).
- **KDD 2027** cycle 2: paper 25 Jan 2027 (verified 2026-12-12, kdd2027.kdd.org), too early; realistic: KDD 2028 cycle 1 ADS, ~late Jul 2027.
- **CIKM 2027** (applied): 2027 TBA, expect ~May. Not NeurIPS/ICML: the theory is a corollary of CDT/OCS.

## Problem & motivation
**Finance.** A passive market maker loses on *toxic* fills, which come just before the price moves against the quote (Glosten & Milgrom 1985). Desks cap the **markout** (mid move h s after a fill) with a daily limit, today by hand-tuned spreads or switching off (Wang et al., ICAIF 2023). Model-based quoting (Avellaneda & Stoikov 2008; Barzykin 2603.07752) and toxicity forecasters (Cheung et al. 2612.12087) carry no regime-robust guarantee. On Binance BTC perps, fill probability and post-fill return are negatively correlated (Albers et al. 2502.18625).

**ML.** Per-fill markout is **action-dependent, outcome-selected observation**: only fills reveal a markout, fills are adversely selected, fill probability depends on the offset, and the loss is non-monotone in it. So split conformal risk control (exchangeability, monotone loss, full feedback) fails.

## Gap in the literature
- **Fill/toxicity models** (2306.05479, 2512.05734, 2612.12087, 2502.18625): point predictions or descriptive evidence, no guarantee. **LOB UQ** (2609.31491, 2610.25495): calibrated forecasts, no quoting decision.
- **Regret-optimal online market making** (2605.19584; Vischi et al. 2610.09691; Cesa-Bianchi et al. 2611.06159): adversarial, stylised feedback, no risk/toxicity budget, no real data.
- **Conformal decisions with safe/abstain actions** already give the theorem: CDT (2310.05921), ACI with boundary actions (2605.14953), online conformal abstention (2506.14067), and **Online Conformal Shielding** (2612.10763), which charges safety cost only on *executed* actions, structurally our setting. Trading uses: energy arbitrage (2511.01032); CRC trust control of option hedging (Li et al., ICAIF 2026).
- **Queue partial identification** (Danait et al. 2609.13597): sensitivity envelopes, no policy guarantee.

**Missing:** a quoting rule with a per-day bound on per-fill adverse selection under fill selection, unidentified queue position and delayed markouts, shown to beat *equally guaranteed* baselines on real L2 data; and a measurement of the cost of fill-only training data.

## Proposed approach
**Setup (bid side; the ask side is symmetric).**
- Decisions are taken every Δ = 1 s. Offsets are δ ∈ 𝒟 = {0, 0.5, 1, 2, 4} **bps** behind the best bid b_t, rounded to the tick and capped by the visible depth (ob200 on BTC ≈ 4 bps). The no-quote action is ∅.
- **Orders rest** while the target price is unchanged; they are cancelled only when it moves or ∅ is chosen (no re-posting every second).
- Fixed-clock markout: A_t = 10⁴(p_t − m_{t+Δ+h})/m_t, for an order live during (t, t+Δ].
- **Upper clip only:** Ā_t = min(A_t, B₀), with B₀ = 20 bps for h ≤ 5 s and 50 bps for h = 30 s. The proof never uses a lower bound.

**Step 1: per-fill target → per-quote loss.** ℓ_t = F_t(Ā_t − α), F_t the fill indicator in (t, t+Δ], ℓ(∅) = 0, so ℓ ≤ B := B₀ − α. An unfilled quote has observed loss 0, so the chosen action's loss is always observed.

**Step 2: queue-robust loss for replay.** The virtual order's FIFO position is unobserved, so the true fill is bracketed:
- **F^U_t = 1{a non-RPI sell print at ≤ p in (t+L, t+Δ]}.** This is a possible fill. L is the posting latency: 50 ms by default, with sensitivity runs at {0, 200} ms.
- **F^L_t = 1{trade-through below p} OR 1{cumulative non-RPI sell volume at p since posting ≥ displayed depth at p at posting + own size}.** A certain fill under FIFO (cancellations only move us forward), assuming no hidden/iceberg size [unverified for Bybit perps]. RPI prints never count towards F^L: RPI quantity sits in a separate book matched only by retail takers.
- **History-independent actions.** In guarantee mode an order is treated as ended (filled or cancelled) at the first step with F^U = 1 and a fresh one is posted, so the action path is identical under every consistent queue history and F^L_t ≤ F_t ≤ F^U_t.
- **Worst-case loss.** ℓ^U_t = F^U_t(Ā_t−α)⁺ − F^L_t(Ā_t−α)⁻ ≥ ℓ_t.
- **Fallback.** If the bracket is too wide, use the F^L-free ℓ^U = F^U(Ā−α)⁺ instead. It is more conservative.
- **Point estimates:** front/random/back queue rules with orders resting through touches, as in Danait et al. Live, ℓ^U = ℓ.

**Step 3: policy and controller.**
- A forecaster (LightGBM, or a small DeepLOB-style CNN) gives a fill probability q̂_t(δ) and a clipped expected markout â_t(δ).
- For λ < λ_max: δ_t = argmax_δ q̂_t(δ)[(s_t/2 + δ) − (1+λ)â_t(δ)] − κ·(inventory skew). Post ∅ if every value is ≤ 0.
- For λ ≥ λ_max: post ∅. This is the safe boundary action.
- Markouts arrive with delay d = ⌈(Δ+h)/Δ⌉ (d = 6 at h = 5 s). The update is **projected from below:**

  λ_{t+1} = max(λ_min, λ_t + η ℓ^U_{t−d}),  with λ_min = 0.

  So 1+λ ≥ 1: predicted toxicity is always penalised (no sign flip at λ < −1), and credit "banking" from benign periods is limited.
- **Windowed version.** λ restarts at λ_1 ∈ [λ_min, λ_max] each window w (UTC day; 4 h as ablation). A quote's loss belongs to the window in which it was posted.

**Proposition.** Assume ℓ^U ≤ B. For every price/trade sequence (it may be adversarial), every queue history consistent with the tape, and every window w,

Σ_{t∈w} F_t(Ā_t − α) ≤ Σ_{t∈w} ℓ^U_t ≤ S := (λ_max − λ_1)/η + (2d+1)B.

Hence the per-fill clipped markout in window w is at most α + S/N_w, where N_w is the window's fill count.

*Proof sketch.* Lower projection only raises λ, so λ_end − λ_1 ≥ ηΣℓ^U over losses received in the window. Positive losses need a quote and none is posted once λ ≥ λ_max, so λ_end < λ_max + (d+1)ηB. At most d losses (each ≤ B) are pending at the window end.

Only ℓ ≤ B is used; no monotonicity or exchangeability. This is CDT's eventual-safety argument (cf. 2605.14953, 2612.10763, 2610.15011). We claim no new theorem.

**What the bound does not cover (stated in the paper):**
- **Tail.** Fills with A > B₀ are excluded; we report daily Σ F(A − B₀)⁺, clip frequency, and crash days separately.
- **Slack.** S is a daily *budget in bp-fills*, not O(1/N). At h = 30 s, (2d+1)B ≈ 3,100 bp-fills (~1.6 bps at 2,000 fills/day). We report realised S/N_w; h = 5 s (S ≈ 250 bp-fills + (λ_max−λ_1)/η) is primary.
- **Absorption.** λ ≥ λ_max with no pending negative losses stops quoting for the rest of the window; its frequency is reported.

**Step 4: where selection bites (efficiency).** Fills kept at a given α depend on â and q̂. Training regimes: (T1) own fills only; (T2) own fills logged under ε-randomised offsets in *training months only*, with IPW (cf. 2609.30811); (T3) counterfactual tape labels on the whole δ-grid. Labels use one fixed queue rule; T3 is reported under both front and back rules. All forecasters run inside the same deterministic controller on held-out months, so ε never touches test data. The T1→T3 gap in fills at fixed α is the **economic cost of fill selection**.

## Why this should work
- **Validity is by construction** and shared by a kill switch, so it is *not* the claim. The claim is that a forecaster-driven controller drops toxic fills *selectively*, while a kill switch stops all quoting.
- **Toxicity is partly predictable** from order-flow imbalance and trade signs (Cheung et al.; Cartea et al. 2312.05827; Albers et al. find maker profits concentrated in imbalance reversals). A fixed spread or λ-only controller cannot exploit this.
- **The bracket can be narrowed:** the queue-volume F^L is far tighter than trade-through alone; its width is an M1 go/no-go gate.

## Novelty delta
| | Decision-level guarantee | Cost only on executed actions / selection | Per-fill (ratio) toxicity budget | Queue-robust | Delayed feedback | Real LOB data + economics |
|---|---|---|---|---|---|---|
| CDT (2310.05921, ICRA 2024) | **yes** (adversarial) | no | no | no | no | toy stock demo |
| Gollapudi et al. (2605.14953) | **yes** (ACI + boundary actions) | **yes** (bandit) | no | no | no | no |
| Choi et al., OCS (2612.10763) | **yes** (executed-action safety cost) | **yes** | no | no | no | robotics |
| Cesa-Bianchi et al. (2611.06159); Vischi et al. (2610.09691) | regret only | partial (LOB-style feedback) | no | no | no | no |
| Cheung et al. (2612.12087); Albers et al. (2502.18625) | no | models / measures toxicity of fills | no | no (Albers: exact live queue position) | — | yes (crypto) |
| Danait et al. (2609.13597) | no | no | no | **yes** (envelopes) | — | TSE |
| **This work** | yes (CDT-type, windowed, with delay) | yes | **yes** (linearised clipped loss) | **yes** (queue-volume bracket) | **yes** | **yes**, Bybit (+ Binance), vs equally guaranteed baselines |

The theory is **not** new. Contributions: (1) the market-making formulation (linearised clipped per-fill loss, windowing, queue-robust bracket with RPI/latency handling); (2) evidence on whether forecaster-driven control beats a kill switch at equal guarantees; (3) the measured cost of fill selection. **Novelty: medium-low.**

## Data
- **Bybit L2, linear perpetuals:** BTC/ETH/SOL-USDT plus one wide-tick small-cap (reported separately). Daily `*_ob500` (2023) / `*_ob200` (later) `.data.zip` (~280 MB/day BTC), JSON snapshot/delta lines with ms `ts`, at https://quote-saver.bycsi.com/orderbook/linear/BTCUSDT/. Free, no login. *Checked 2026-12-12; parsed by the reviewer 2026-12-13; re-checked 2026-12-13.* The δ-grid is capped at the common visible depth.
- **Bybit trades:** https://public.bybit.com/trading/BTCUSDT/, daily CSV with aggressor `side` and `RPI` flag (checked 2026-12-13).
- **Binance USDⓈ-M** (https://data.binance.vision/), cross-venue check: `bookTicker` 2023-05-16 → 2024-03-30 only; `aggTrades` to 2026-11.
- **Fees:** Bybit non-VIP maker 2 bps (Bybit help centre, per the reviewer's check); best-tier maker rebate −0.5 bps (Binance, reported by Albers et al.); zero.
- **Licence:** none stated on the Bybit/Binance download pages or Binance's public-data repo (checked 2026-12-13); exchange terms apply; no redistribution.
- **[WRDS]:** not needed. **Cost:** free. ~100 GB raw, streamed to 100 ms book features plus a trade tape.

## Experiments & evaluation
**Sample (pre-registered).** The 1st and 15th of every month, 2023-02 → 2026-11 (92 days per symbol), plus top-decile volatility days chosen *ex ante* from the previous day's volatility. Walk-forward by month over an expanding window of sampled days (≥ 10 training days at the first fold; per-fold counts reported), with a Δ + h label embargo. Features use only data strictly before t; forecaster labels obey the same delay d as the controller.

**Baselines (all evaluated at matched realised toxicity).**
- **(a) Kill-switch baselines with the same guarantee:** a fixed spread at each δ, or Avellaneda–Stoikov, stopped for the day once the received Σℓ^U ≥ S − dB (so its bound is also S).
- **(b) ACI-on-spread:** δ = g(λ) with the same controller and no forecaster. This isolates the forecaster's value.
- **(c) Oracle:** an ex-post tuned fixed spread at the same realised toxicity.
- Also: AS + markout skew; a point-forecast threshold (quote if â < α); and CDT on ℓ under a point queue rule instead of ℓ^U.

**Primary test (pre-registered).** h = 5 s, α = 1 bps, daily window, BTC/ETH/SOL pooled, guarantee mode. Statistic: daily fills of our controller minus baseline (a)-fixed-spread, with (a)'s offset tuned on training months to match our realised clipped toxicity. One-sided day-block bootstrap; the minimum detectable effect is reported. Everything else (3 h × α ∈ {0, 0.5, 1, 2} × symbols × regimes × baselines) is exploratory, with Benjamini–Hochberg over the full grid.

**Metrics.** Per-day clipped per-fill markout and S/N_w; tail beyond B₀; absorption frequency; fills; **gross P&L** (primary economic measure), net P&L under the three fee tiers secondary (BTC touch half-spread ≈ 0.01 bps, so gross P&L ≈ −markout); inventory variance; the fills-versus-toxicity frontier.

**Additional analyses.** Bracket width (share of steps with F^L ≠ F^U); queue sensitivity (front/random/back rules, fallback loss); latency; RPI exclusion; T1/T2/T3; ablations of η, λ_min, window length and d.

**Stated assumption.** Small orders, no market impact. The replay guarantee covers the replay world only; live validity comes from ℓ being observed exactly.

## Expected results & what would count as failure
- **Expected.** Per-day clipped toxicity ≤ α + S/N_w everywhere (guaranteed; a check). 10–40% more fills than baseline (a) at matched toxicity [hypothesis], with (b) in between. T1 forecasters underestimate deep-offset toxicity and lose fills relative to T3.
- **Failure.** (i) The M1 bracket is so wide that guarantee mode cannot quote at δ ≤ 1 bps on BTC (then: fallback loss, or guarantee-mode results only on wider-tick symbols). (ii) No win over (a) or (b) on the primary test. (iii) S/N_w ≥ α on typical days (bound vacuous at that horizon). Outcome (ii) is a negative result, publishable at ICAIF only with a careful frontier.

## Risks & mitigations
- **"Just CDT/OCS; a kill switch does the same."** Conceded; baselines (a) and (b) are central.
- **Replay realism.** Resting orders, latency, RPI and the FIFO queue-volume bound are modelled; no impact (stated); results by liquidity.
- **Tail toxicity.** Explicit clip; unclipped tail reported.
- **Scoop** (Kanniainen group, Cheung et al., Park group). arXiv preprint ~M5.
- **Bybit data quirks** (resets, gaps). Validate reconstruction against trades; drop gap intervals.

## Compute & timeline
CPU plus one consumer GPU. The main cost is a numba replay of ms deltas with snapshot resets, run once per day and cached; a BTC day should take minutes [estimate, measured in M1].
- **M1 (Jan 2027):** loaders, book reconstruction, resting-order replay, the F^L/F^U bracket, latency and RPI handling, on 2 symbols × 20 days. **Go/no-go gate:** the bracket width at δ ≤ 1 bps.
- **M2:** baselines (a) and (b), the controller with a naive forecaster, and the proposition written out. *First result: per-day toxicity within α + S/N_w, and fills against the kill switch.*
- **M3:** forecasters and the T1/T2/T3 regimes.
- **M4:** the full 92-day sample, queue and latency sensitivity, the Binance check.
- **M5:** the primary test, the frontier, ablations, the arXiv preprint.
- **M6–7:** write up for ICAIF 2027 (~Aug).
- **M8–9:** revise for KDD 2028 ADS or CIKM.

## Skills to learn + reading list
Skills: L2 reconstruction, queue/markout accounting, the telescoping argument, block bootstrap. Reading in order: (1) Glosten & Milgrom (1985); (2) Avellaneda & Stoikov (2008); (3) Albers et al. (2502.18625); (4) Gibbs & Candès, ACI (2106.00170); (5) Lekeufack et al., CDT (2310.05921); (6) Gollapudi et al. (2605.14953) and Choi et al., OCS (2612.10763); (7) Danait et al. (2609.13597); (8) Cheung et al. (2612.12087), Cartea et al. (2312.05827); (9) Cesa-Bianchi et al. (2611.06159); (10) Qiao et al. (2609.30811).

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 2 | Theory has three precedents (CDT, 2605.14953, 2612.10763); the new parts are the formulation, the queue-robust bracket and the efficiency-at-equal-guarantee evidence. |
| Significance | 3 | An auditable daily toxicity budget with honest comparisons; limited ML impact. |
| Feasibility (×1.5) | 4 | The free data was re-verified and parsed by the reviewer; the proof is one page; the resting-order replay adds engineering. |
| Venue fit | 3 | Strong for ICAIF; KDD ADS or CIKM plausible. |
| Risk (higher = lower) | 2 | The paper now rests entirely on beating an equally guaranteed kill switch, behind a bracket-width gate. |
| Time to first result | 4 | Per-day tracking and the kill-switch comparison by M2. |
| **Weighted total** | **2×2 + 3 + 4×1.5 + 3 + 2 + 4 = 22.0 / 37.5** | |

Pre-review score: 23.0 → post-review: 22.0. The guarantee is now correctly stated (clip, λ floor, daily windows) and the replay is more realistic, but Risk drops 3 → 2: validity no longer differentiates the method from a kill switch, and 2612.10763 further crowds the theory.
