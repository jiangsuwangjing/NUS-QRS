# LOB-WILDS: Cause-Labelled Shifts in Crypto Limit-Order-Book Forecasting, with Tick-Rule Natural Experiments

**One-line pitch:** A free crypto LOB benchmark whose test splits are labelled by shift *cause*: product (Bybit perp↔spot), venue (Bybit↔Hyperliquid), and dated tick-size rule changes analysed as DiD on the *oracle-refit-minus-frozen* gap, plus a null control. It scores 5 forecasters and 4 adaptation families under proper scoring rules.

**Area(s):** LOB forecasting / microstructure + ML distribution shift (benchmarks, TTA)
**Contribution type:** (d) dataset / benchmark, with an (f) evaluation finding (does the shift cause determine model breakage and the adaptation gain?)

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027** (main; the 2026 crypto-LOB drift papers appeared there): 2027 TBA, expect ~early Aug 2027 (2026: 2 Aug, extended to 9 Aug).
- **KDD 2028 Datasets & Benchmarks, cycle 1:** 2028 TBA, expect ~late July 2027. KDD 2027 cycle 2 (paper 25 Jan 2027; verified 2026-12-12 on kdd2027.kdd.org) is too early.
- Dropped after review: NeurIPS 2027 E&D (~May 2027), unrealistic at this scope.

## Problem & motivation
**Finance.** A desk that deploys an LOB model meets shifts with *known causes*. It ports a model from perpetual to spot, or from one venue to another. The exchange changes the tick size: Bybit spot on 2025-05-29, 2025-06-19 and 2025-11-17; Binance, 12 USDⓈ-M perpetuals on 2025-12-22 (see Data). The question is not whether accuracy falls out of sample (LOBCAST showed it does) but *which* cause breaks *which* model, and whether that is the model's fault or the market's. Tick size drives LOB predictability across instruments ([Briola et al., QF 2025](https://doi.org/10.1080/14697688.2025.2522911)). A crypto tick increase also moved depth, trading costs and short-term volatility ([Dyhrberg, Foley & Svec, JFQA](https://doi.org/10.1017/S0022109022001077)). No study has measured forecasting models across a tick change of the *same* instrument.

**ML.** WILDS ([Koh et al. 2020](https://arxiv.org/abs/2012.07421)) showed real, cause-labelled shifts differ from synthetic ones; the only LOB shift benchmark, DSLOB ([Cao et al. 2022](https://arxiv.org/abs/2211.11513)), is simulated, and finance TTA papers ([2602.00073](https://arxiv.org/abs/2602.00073), [DPAL 2610.14376](https://arxiv.org/abs/2610.14376)) use daily OHLCV. Dated rule changes add a quasi-causal handle, and an oracle-refit anchor separates *model breakage* from *loss of intrinsic predictability*.

## Gap in the literature
- **DSLOB** (NeurIPS 2022 DistShift workshop): WILDS-style, but the shifts are synthetic. No real venues, costs or adaptation methods.
- **LOBCAST** ([Prata et al., AI Review 2024](https://doi.org/10.1007/s10462-024-10715-4)): 15 models and one "new data" window on LOBSTER equities. No cause labels; not redistributable.
- **OSF dzkv7, "Beyond Accuracy"** (Manoharan & Kanniainen; registered 2026-11-17; OSF API on 2026-12-13: not withdrawn, file list empty). It benchmarks FI-2010 and Kraken L2/L3, with RQs on equity→crypto ranking transfer, after-cost profit and cross-sectional microstructure (incl. tick size). The group's **UQ-LOB** ([2609.31491](https://arxiv.org/abs/2609.31491)) already has a Kraken pipeline. **This is the main scoop risk, and it covers time and asset shifts on one venue most easily.** It registers no product pairs, no second venue, no dated rule events and no adaptation methods. Those are the core of this proposal; time and asset shifts are relegated to an appendix.
- **ICAIF 2026:** [Shuai & Yang](https://doi.org/10.1145/3858063.3858828) (OKX, cost hurdles), [Dutta](https://doi.org/10.1145/3858063.3858713) (gated replacement) and [Mulyawan et al.](https://doi.org/10.1145/3858063.3858710) (recovery fraction) define shift by calendar time on one venue; [METT](https://doi.org/10.1145/3858063.3858779) forecasts equity event streams with no shift causes.
- **Data:** the Hyperliquid L4 dataset (Albers, Cucuringu, Howison & Shestopaloff, [Zenodo 10.5281/zenodo.18184441](https://doi.org/10.5281/zenodo.18184441), CC-BY-4.0, Dec 2025 book diffs) is a dataset release with no forecasting-under-shift protocol. We use it as S2's second venue.
- **Transfer evidence** ([Sirignano & Cont](https://arxiv.org/abs/1803.06917); [Pindza 2026](https://doi.org/10.3389/fbloc.2026.1811716): spot↔futures transfers, cross-coin does not; [2611.14117](https://arxiv.org/abs/2611.14117)) never isolates venue, product or tick rule, or tests adaptation.
- **Crypto tick-size economics** (Dyhrberg et al.) measures market, not model, effects.

**Missing:** a real-data LOB benchmark with (i) splits indexed by shift cause, (ii) dated tick-rule natural experiments that identify *model* breakage net of predictability change, (iii) adaptation methods scored per cause under label-shift-controlled metrics, and (iv) a hosted, redistributable component.

## Proposed approach
**Representation (matched across models).** The primary input is the same for all models, so that a "break" is never a unit bug:
- top-10 levels as prices in **bps from mid**, z-scored with *strictly trailing* 1-day statistics;
- sizes normalised by a trailing 1-day median;
- multi-level OFI ([Cont et al.](https://arxiv.org/abs/1011.6402)) and signed trade flow;
- a 250 ms grid, subsampled to 1 s for training.

A **tick-unit ablation** is reported separately as the "trivial mechanism", never the headline.

**Labels.** For h ∈ {1 s, 10 s, 60 s}:
- **L-fixed (primary):** the 3-class sign of the mid return with a **fixed threshold in bps**, identical across venues, products and dates. It is calibrated per horizon on the pooled source so that the classes are roughly balanced.
- **L-cost (secondary):** the threshold is the venue's taker round-trip cost (fee + half-spread), following TLOB ([2502.15757](https://arxiv.org/abs/2502.15757)). This changes p(y) by construction across S1/S2/S3, so it is only used for the tradability track.
- **Regression:** the h-ahead mid return in bps.

**Splits (core).**

| Cause | Construction | Data |
|---|---|---|
| S0 measurement (null control) | Bybit archive switches from 500 to 200 levels on 2025-08-21; ±14 days | Bybit perp L2 |
| S1 product | same coin, Bybit USDT-perp → Bybit spot (and reverse), same dates | Bybit L2, spot from 2025-04-29; 6 coins |
| S2 venue | BTC/ETH/SOL, Bybit perp ↔ Hyperliquid perp, Dec 2025 | Bybit archive + Hyperliquid book diffs (CC-BY) |
| S3 tick rule | same instrument, ±14 days around a dated tick change; ≥3 matched controls | Bybit spot (and perp, if found) events |

**Appendix only:** S4 (time; quarterly folds, 4 coins, ex-ante regime tags from trailing realised vol and funding) and S5 (unseen asset; point-in-time universe from the archive directory listing at each date, delisted symbols included).

**S3 estimand.** Tick changes are endogenous: exchanges retick after large price moves. Each treated instrument i gets 3–5 control instruments matched on pre-event price change, volume and volatility. Controls must show **no tick change in the window, verified from the archive's own price grid** (the minimum price increment in the deltas), not from announcements. Let Gap(j, t) = Score_oracle-refit(j, t) − Score_frozen(j, t), where the oracle is refit on post-event data held out from the scored window. Then

Δ_i^model = [Gap(i, post) − Gap(i, pre)] − mean_c [Gap(c, post) − Gap(c, pre)]

measures *model breakage*. The raw-score DiD, Δ_i^market, built from Score_oracle in the same way, is reported separately as the *change in intrinsic predictability*. The event is the unit of inference: pairs re-ticked together are clustered, not counted as independent. Event estimates are pooled with a random-effects meta-estimate.

**Pre-registration (OSF, before unblinding treated events):** placebo distribution of Δ^model from ≥50 non-event dates; minimum detectable effect at 80% power for the realised event count; test family = cause × adapter interactions, Holm-corrected.

**Models (5).** Logistic/ridge on multi-level OFI; LightGBM; DeepLOB ([Zhang et al.](https://arxiv.org/abs/1808.03668)); MLPLOB and TLOB. LiT ([Xiao et al. 2025](https://doi.org/10.3389/frai.2025.1616485)) is optional.

**Adaptation (4 families, by label-access tier, Wild-Time style, [2211.14238](https://arxiv.org/abs/2211.14238)).**
- *Tier 0 (no target data):* ERM.
- *Tier 1 (unlabelled target):* normalisation (Dish-TS, [2302.14829](https://arxiv.org/abs/2302.14829)); TTA ([2602.00073](https://arxiv.org/abs/2602.00073); Tent, [2006.10726](https://arxiv.org/abs/2006.10726), with a class-balance prior, since plain entropy minimisation collapses to the "flat" class).
- *Tier 2 (labelled first N hours of target):* few-shot fine-tune, scored only after hour N.

Group DRO is dropped, because S1 and S3 have a single source domain. Each method is summarised by recovery fraction (Mulyawan et al.): RF = (Score_adapt − Score_frozen) / (Score_oracle − Score_frozen).

**Metrics.**
- **Primary:** log-loss and Brier on L-fixed; IC (Spearman) and out-of-sample R² on the regression target.
- **Label-shift decomposition:** each gap G = Score_source-test − Score_shifted is split into a label-shift part (re-weighting the source evaluation by p_t(y)/p_s(y)) and a residual conditional-shift part. Per-domain p(y) is reported.
- **Secondary (tradability track):** after-cost taker P&L and net Sharpe on L-cost, with trade counts, base-tier fees and a one-tick latency labelled as a retail-API assumption. No maker "upper bound" is reported.

## Why this should work
- **Data are free and confirmed** (Bybit full-depth L2, Hyperliquid Dec 2025 CC-BY): S0–S3 need no paid data or forward recording.
- **Mechanisms for cause-dependence.** A tick change alters book discreteness and queues, which should hit depth-shape models (DeepLOB) more than OFI models; Kolm et al. and Briola et al. tie predictability to tick/price ratios; Pindza predicts small S1 gaps.
- **The oracle anchor makes findings interpretable:** "the tick change cut intrinsic predictability by X; frozen models lost a further Y".
- **Negative results stay measurable.** Proper scoring rules remain informative even if after-cost P&L is ≈0 everywhere (likely, per Pindza and Shuai & Yang).

## Novelty delta
| | Real data | Shift cause labelled | Dated rule events (DiD) | Breakage vs predictability separated | Adaptation scored | Redistributable |
|---|---|---|---|---|---|---|
| DSLOB (2211.11513) | ✗ (ABIDES) | ✓ synthetic | ✗ | ✗ | ✗ | ✓ |
| LOBCAST (AI Rev 2024) | ✓ equities | ✗ | ✗ | ✗ | ✗ | ✗ |
| OSF dzkv7 (2026 reg.) | ✓ FI-2010 + Kraken | equity→crypto only | ✗ (cross-sectional tick) | ✗ | ✗ | partial |
| Mulyawan et al. (ICAIF'26) | ✓ crypto | time only | ✗ | partial (oracle refit) | ✓ freeze/condition/refit | ? |
| Hyperliquid L4 (Zenodo 2026) | ✓ | ✗ (dataset only) | ✗ | ✗ | ✗ | ✓ CC-BY |
| **LOB-WILDS (this)** | ✓ | ✓ (3 causes + null) | ✓ placebo + pre-reg. MDE | ✓ | ✓ (4 families, 3 tiers) | ✓ hosted HL slice + Bybit loaders |

## Data
Links checked 2026-12-12/13 (`curl -sIL`, archive listings, Zenodo API). Access: free.
- **Bybit order-book archive (core):** [quote-saver.bycsi.com/orderbook/](https://quote-saver.bycsi.com/orderbook/). **OK.**
  - `linear/`: 2,160 symbols; BTCUSDT `ob500` from 2023-01-18, `ob200` from 2025-08-21, through 2026-12-11. Zips are 88–278 MB/day for BTC.
  - `spot/`: 879 symbols; BTCUSDT from 2025-04-29.
  - JSON `snapshot`/`delta` lines; the depth change matches Bybit's 21 Aug 2025 API notice.
  - Trades: [public.bybit.com/trading/](https://public.bybit.com/). **OK.**
  - **Licence [unverified]:** Bybit's ToS page (fetched 2026-12-13) is JS-rendered with no extractable text. Week 1: request written terms from Bybit API support; until then release loaders, SHA-256 manifests and feature *code* only.
- **Hyperliquid L4 (S2, hosted component):** [Zenodo 18184441](https://doi.org/10.5281/zenodo.18184441), Albers et al., published 2026-03-25, **CC-BY-4.0**.
  - `book_diffs_202512.tar` is 49.6 GB (BTC/ETH/SOL, Dec 2025).
  - Trades cover 250+ perps, Oct 2025–Jan 2026.
  - Derived features will be hosted on Zenodo with a datasheet.
- **Binance** ([data.binance.vision](https://data.binance.vision/)): 30 s depth bands only, no full L2; licence unstated; optional coarse check of the 2025-12-22 event.
- **Event catalogue:**
  - Bybit spot tick changes on 2025-05-29, 2025-06-19 and 2025-11-17 (seen in a search result of the Bybit API Telegram relay); pair lists [unverified].
  - Bybit perp events: not yet found.
  - Binance perp event on 2025-12-22 (announcement fetched; coarse track only).
  - **Week-1 gate:** detect tick changes directly from the archive price grid across all spot/linear symbols. Require ≥6 events whose treated pairs are liquid (median ≥1 mid change/s) and each have ≥3 matched controls.
- **Dropped:** self-recorded websockets, Tardis (HTTP 429 transfer limit on 2026-12-12), LOBSTER. **[WRDS]:** not needed.

## Experiments & evaluation
- **Leakage:** chronological splits, 1-hour embargo; strictly trailing normalisation; tuning on an in-domain validation week; ±24 h around rule changes excluded; ex-ante S4 regime tags; Tier-1 sees unlabelled target only, Tier-2 scored after hour N.
- **Point-in-time universe:** symbols are taken from the archive listing at each date, never from current listings.
- **Statistics:** 1-hour block-bootstrap CIs; S3 as above (clustered events, placebo null, pre-registered MDE, random effects); Model Confidence Set per cause; Holm over cause × adapter interactions; 3 seeds. Kendall τ across causes is descriptive only (5 models cannot carry a claim).
- **S0 check:** null under top-10 inputs; shown non-null with depth beyond level 200 (positive control).
- **Costs (tradability track):** dated base-tier fee schedules, crossed spread, one-tick latency, fee sensitivity at 0.5× and 2×.
- **Scale:** coin-days ≈ S3 2.7k (8 events × ~12 instruments × 28 d, minus overlap) + S1 0.7k + S2 0.2k + S0 0.1k + appendix 0.9k ≈ **4–5k**; raw download ~1–2 TB (BTC 88–278 MB/day, most spot pairs far smaller) + 50 GB Hyperliquid. Runs: 5 models × 4 adapters × ~25 splits × 3 seeds ≈ 1.5k, ~50–100 GPU-hours.

## Expected results & what would count as failure
- **Expected:**
  - S0 null.
  - Small S1/S2 gaps under L-fixed but large label-shift components under L-cost, i.e. venue-specific labelling manufactures much apparent "venue shift".
  - S3: Δ^market < 0 for tick increases on spread-constrained pairs, and Δ^model > 0 mainly for depth-shape models.
  - Tier-1 normalisation helps on S1/S2 but not S3; Tent-style TTA is unstable; Tier-2 fine-tuning dominates given ≥1 day of target data.
  - After-cost P&L ≈ 0 everywhere, reported with trade counts.
- **Failure:**
  - (a) <6 liquid S3 events at the week-1 gate: S3 becomes a case study; the paper shrinks to an S0/S1/S2 "label vs real shift" study for ICAIF.
  - (b) Δ^model within the placebo null everywhere: "models do not break; markets change" — reportable but weaker.
  - (c) dzkv7 publishes multi-venue or adaptation results first.

## Risks & mitigations
| Risk | Severity | Mitigation |
|---|---|---|
| Scoop by the dzkv7 / UQ-LOB group | High | Core is S1/S2/S3 + oracle-anchored estimand, which is not in their registration; arXiv by ~Jun 2027; cite dzkv7 |
| Too few clean S3 events | High | Week-1 count from the price grid; pool spot and perp; fallback (a) |
| Endogenous tick changes | Medium | Matched controls, placebo dates, narrow windows, Δ^market reported separately |
| Bybit redistribution terms | Medium | Written request in week 1; CC-BY Hyperliquid slice hosted; Bybit loaders + SHA-256 manifests; archive snapshot checksums |
| Reconstruction cost | Medium | Top-10 incremental book in polars/orjson + numba; throughput benchmarked in week 2 (target ≤1 CPU-min per coin-day ≈ 80 CPU-h; Python fallback ~10 min ≈ 800 CPU-h, ~1 week on 8 cores) |

## Compute & timeline
The bottleneck is CPU and bandwidth (≈1–2 TB of downloads, 80–800 CPU-hours), not GPU (≈50–100 GPU-hours).
- **M1 (Jan 2027):**
  - Week 1: S3 event detection from the archive price grid → **go/no-go**; Bybit licence email.
  - Weeks 2–4: compiled top-10 reconstructor and throughput benchmark; Hyperliquid reader; labels.
- **M2 (Feb):** S0 and S2 (Dec 2025, BTC/ETH/SOL) with 5 models under ERM. First result: S0 null + S2 gap with label-shift decomposition.
- **M3 (Mar):** S1; OSF pre-registration of the S3 placebo MDE and test family; S3 controls and placebo run.
- **M4 (Apr):** Unblind S3; oracle-refit DiD; meta-estimate.
- **M5 (May):** 4 adaptation families × 3 tiers; recovery fractions; Holm-corrected interactions.
- **M6 (Jun):** Appendix S4/S5 (quarterly folds); datasheet; Zenodo release of the Hyperliquid-derived component; arXiv preprint.
- **M7 (Jul):** Tradability track, robustness, write-up for KDD 2028 D&B cycle 1 (~late Jul) and ICAIF 2027 (~Aug).
- **M8–M9:** revisions.

## Skills to learn + reading list
Skills: compiled order-book reconstruction; DiD with placebo inference; label-shift correction; TTA; block bootstrap; datasheets.

1. Koh et al., *WILDS* ([2012.07421](https://arxiv.org/abs/2012.07421)).
2. Cao et al., *DSLOB* ([2211.11513](https://arxiv.org/abs/2211.11513)).
3. Prata et al., *LOBCAST* ([2308.01915](https://arxiv.org/abs/2308.01915)).
4. Briola et al., *microstructural guide* ([QF 2025](https://doi.org/10.1080/14697688.2025.2522911)).
5. Dyhrberg, Foley & Svec ([JFQA](https://doi.org/10.1017/S0022109022001077)): crypto tick-size effects.
6. Albers et al., Hyperliquid L4 ([Zenodo](https://doi.org/10.5281/zenodo.18184441)).
7. Berti & Kasneci, *TLOB* ([2502.15757](https://arxiv.org/abs/2502.15757)).
8. Kolm, Turiel & Westray, *Deep OFI* ([Math. Finance 2023](https://doi.org/10.1111/mafi.12413)).
9. Mulyawan, Ma & Cong ([ICAIF 2026](https://doi.org/10.1145/3858063.3858710)): recovery fraction.
10. Manoharan & Kanniainen, OSF dzkv7 ([10.17605/osf.io/dzkv7](https://doi.org/10.17605/osf.io/dzkv7)).

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 3 | Dated tick-rule natural experiments with an oracle-anchored breakage estimand, plus product/venue cause labels, are unclaimed. The benchmark genre overlaps dzkv7, and the method is a design (novelty: medium) |
| Significance | 3 | Separating model breakage from predictability loss is useful to practitioners and the shift community; impact still depends on adoption |
| Feasibility (×1.5) | 3 | Data confirmed and the scope is cut. But the S3 event count is unverified, CPU/bandwidth engineering is non-trivial, and the Bybit licence is open |
| Venue fit | 4 | ICAIF and KDD D&B are a direct fit; a hosted CC-BY component helps the D&B case |
| Risk (higher = lower risk) | 3 | Lower scoop exposure on the core, but the paper now hinges on the week-1 S3 gate |
| Time to first result | 4 | S0 + S2 on Dec 2025 BTC/ETH/SOL within ~6 weeks |
| **Weighted total** | **24.5 / 37.5** | 3×2 + 3 + 3×1.5 + 4 + 3 + 4 |

Pre-review score: 26.0 → post-review: 24.5. Feasibility falls from 4 to 3 because the original compute and event claims were under-estimated (CPU/TB scale, unverified events), and cutting scope does not fully remove that. The fixed estimands improve rigour, but they do not raise novelty or significance.
