# LOB-WILDS: Shift-Cause-Labelled Benchmark for Limit-Order-Book Forecasting under Natural Venue, Tick-Rule and Regime Shifts

**One-line pitch:** A free, script-reproducible crypto LOB benchmark whose test splits are labelled by the *cause* of the distribution shift: (i) the same asset on another venue or product, (ii) a dated tick-size rule change, used as a natural experiment with matched controls, (iii) a time or regime break, (iv) an unseen asset. It scores 8–10 forecasters and 6 adaptation methods per shift type on after-cost metrics, and asks whether model rankings and adaptation gains are stable across shift causes.

**Area(s):** Market microstructure / LOB forecasting + ML distribution shift (benchmarks, test-time adaptation)
**Contribution type:** (d) dataset / benchmark, with an (f) evaluation finding (do rankings and adaptation gains depend on the shift cause?)

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027** (main target; the competing 2026 crypto-LOB drift papers appeared there). 2027 TBA, expect ~early August 2027 (ICAIF 2026 deadline was 2 Aug, extended to 9 Aug 2026, per deep dive 01).
- **KDD 2028 Datasets & Benchmarks track, cycle 1:** 2028 TBA, expect ~late July 2027. KDD 2027 cycle 2 (abstract 18 Jan, paper 25 Jan 2027; verified 2026-12-12 by deep dive 07 on kdd2027.kdd.org) is too early.
- **NeurIPS 2027 Evaluations & Datasets track** (stretch; WILDS precedent): 2027 TBA, expect ~early May 2027 (NeurIPS 2026 E&D: abstract 4 May, paper 6 May 2026, per deep dive 07). Only realistic if the Bybit-only core (Milestone M3) is done by April.
- **CIKM 2027** resource track: 2027 TBA, expect ~mid/late May 2027.

## Problem & motivation
**Finance.** A desk that deploys an LOB model meets shifts with *known causes*:
- it ports a model from one venue or product to another (spot vs. perpetual; Binance vs. Bybit);
- the exchange changes the tick size (Binance changed tick sizes of 12 USDⓈ-M perpetuals on 2025-12-22; Bybit changed spot tick sizes on 2025-05-29, 2025-06-19 and 2025-11-17; OKX on 2025-04-30 — see Data);
- volatility regimes break;
- new listings appear.

The useful question is not "does accuracy fall out of sample?" (LOBCAST already showed it does) but "*which* kind of shift breaks *which* model, and does any adaptation method recover after-cost value for that shift?" Tick size is known to drive LOB predictability ([Briola et al., QF 2025](https://doi.org/10.1080/14697688.2025.2522911)). Yet no study has measured model behaviour across a tick change of the *same* instrument, where everything except the rule is held near-constant.

**ML.** WILDS ([Koh et al. 2020](https://arxiv.org/abs/2012.07421)) showed that real, cause-labelled shifts behave differently from synthetic ones, and that methods like Group DRO rarely beat ERM on them. Financial time series are the canonical non-stationary domain, but the only LOB shift benchmark, DSLOB ([Cao et al. 2022](https://arxiv.org/abs/2211.11513)), uses ABIDES-simulated shifts. Time-series TTA papers in finance ([2602.00073](https://arxiv.org/abs/2602.00073), [DPAL 2610.14376](https://arxiv.org/abs/2610.14376)) evaluate on daily OHLCV with calendar splits. A real LOB testbed with *identifiable* shift causes gives the TTA and robustness community a new, high-frequency, cost-aware domain. Because the tick events are dated, it also gives a quasi-causal handle that WILDS lacks.

## Gap in the literature
- **DSLOB** (NeurIPS 2022 DistShift workshop): WILDS-style, but the shifts are synthetic. There are no real venues, costs or adaptation methods.
- **LOBCAST** ([Prata et al., AI Review 2024](https://doi.org/10.1007/s10462-024-10715-4)): 15 models, one "new data" window on LOBSTER. It is equity-only, does not label shift causes and is not redistributable.
- **OSF dzkv7, "Beyond Accuracy"** (Manoharan & Kanniainen; OSF registration 2026-11-17; status checked 2026-12-12 via the OSF API: not withdrawn, not embargoed, no result files). It plans to benchmark models on FI-2010 and Kraken L2/L3. Its research questions are: equity→crypto ranking transfer (Kendall τ), after-cost profit, spoofing robustness, and "how predictability varies with microstructure", including tick size. The same group's **UQ-LOB** ([2609.31491](https://arxiv.org/abs/2609.31491)) already uses Kraken L2/L3 for 7 assets, Nov 2025–Feb 2026, so their pipeline exists. **This is the main scoop risk.** But the registration has a single crypto venue, FI-2010 labels, no venue/product pairs, no dated rule-change events and no adaptation methods.
- **ICAIF 2026 crypto drift papers:**
  - Shuai & Yang ([10.1145/3858063.3858828](https://doi.org/10.1145/3858063.3858828)): OKX, cost hurdles, evaluation-population artefacts.
  - Dutta ([10.1145/3858063.3858713](https://doi.org/10.1145/3858063.3858713)): Binance, gated model replacement.
  - Mulyawan, Ma & Cong ([10.1145/3858063.3858710](https://doi.org/10.1145/3858063.3858710)): freeze vs. condition vs. refit "recovery fraction".

  All three define shift by calendar time on one venue.
- **Transfer evidence is scattered and contradictory:**
  - Universal features across assets: Sirignano & Cont ([1803.06917](https://arxiv.org/abs/1803.06917)); Fang et al. (EJF 2021) for crypto.
  - No cross-coin transfer, but good spot↔futures transfer of the same coin: Pindza (Frontiers in Blockchain 2026, minute bars, Binance).
  - Zero-shot cross-asset transfer of an order-flow foundation model: Shabashev ([2611.14117](https://arxiv.org/abs/2611.14117)).

  None of these isolates venue, product or tick rule as the shift cause, or tests adaptation methods.

**Missing:** a real-data LOB benchmark with (i) splits indexed by shift cause, (ii) dated tick-rule natural experiments with matched controls, (iii) after-cost scoring of forecasters *and* adaptation methods per cause, and (iv) a free, script-reproducible data path.

## Proposed approach
**Representation.** We use one venue-agnostic input so that every source can be scored by every model:
- top-K = 10 price levels, expressed in ticks from the mid and also in bps from the mid (both are kept, because a tick change alters the first but not the second);
- sizes in base units, normalised by a rolling 1-day median;
- event-time features: order-flow imbalance (OFI; [Cont et al. 2010](https://arxiv.org/abs/1011.6402)) at multiple levels and signed trade flow;
- sampling on a 250 ms grid, plus a trade-clock variant.

**Labels (cost-aware).** For each horizon h ∈ {1 s, 10 s, 60 s}, the label is the 3-class sign of the mid return, with a threshold equal to the venue's *taker round-trip cost* (fee + half-spread). This follows TLOB's spread-threshold idea ([2502.15757](https://arxiv.org/abs/2502.15757)) but makes the threshold venue-specific. A regression target (h-ahead mid return in bps) is also released.

**Shift taxonomy and splits.** Each split is a pair (train domain D_s, test domain D_t), tagged with one cause.

| Cause | Construction | Free data that support it |
|---|---|---|
| S1 product shift | same coin, Bybit USDT-perp → Bybit spot (and reverse) | Bybit L2 archives, spot from 2025-04-29 |
| S2 venue shift | same coin, Bybit → Binance / OKX / Kraken / Coinbase | Self-recorded WS L2 from Jan 2027; optional Tardis first-of-month days; Binance 30 s depth bands as a "coarse-view" track |
| S3 tick-rule shift | same instrument, pre vs. post a dated tick change (±14 days), with matched control coins | Bybit spot tick events (2025-05-29, 06-19, 11-17), Bybit perp events (hand-collected), Binance perp event 2025-12-22 (coarse track) |
| S4 time/regime shift | rolling monthly origin, 2023-01 → 2026-12; regimes tagged by realised-vol and funding-rate states | Bybit perp L2, 4 years |
| S5 asset shift | train on liquid large-tick coins, test on unseen small-tick coins | Bybit perps (>100 symbols) |
| S0 measurement shift (control) | the Bybit archive changed from 500 to 200 levels on 2025-08-21 | Same archive. Under top-10 inputs this should be a null shift, which makes it a pipeline sanity check |

**Natural-experiment logic for S3.** Tick changes are endogenous: exchanges retick after big price moves. So each treated instrument i gets 3–5 control coins matched on pre-event price-level change, volume and volatility, with no tick change in the window. The shift effect is a difference-in-differences of after-cost score:

Δ_i = [Score(i, post) − Score(i, pre)] − mean_c [Score(c, post) − Score(c, pre)].

We add placebo event dates (no rule change) to obtain a null distribution for Δ. Events are pooled with a random-effects meta-estimate.

**Models (8–10).** Naive and persistence baselines; logistic or ridge regression on multi-level OFI; LightGBM; DeepLOB ([Zhang et al. 2019](https://arxiv.org/abs/1808.03668)); DeepLOB-OFI-style ([Kolm et al. 2023](https://doi.org/10.1111/mafi.12413)); MLPLOB and TLOB; LiT ([Xiao et al. 2025](https://doi.org/10.3389/frai.2025.1616485)); optionally a small pretrained order-flow model if one is released with weights.

**Adaptation methods (6).**
1. ERM (no adaptation);
2. normalisation-based (Non-stationary Transformer de-stationarisation, [2205.14415](https://arxiv.org/abs/2205.14415); Dish-TS, [2302.14829](https://arxiv.org/abs/2302.14829));
3. Group DRO over training domains ([1911.08731](https://arxiv.org/abs/1911.08731));
4. TTA: Tent-style ([2006.10726](https://arxiv.org/abs/2006.10726)) and a TS-TTA ([2602.00073](https://arxiv.org/abs/2602.00073));
5. few-shot fine-tune on the first N hours of D_t;
6. gated refit (Dutta-style), scored with Mulyawan et al.'s recovery fraction:

RF = (Score_adapt − Score_frozen) / (Score_oracle-refit − Score_frozen).

**Metrics.**
- Primary: **after-cost P&L per trade and net Sharpe** of a simple taker strategy. It trades when the predicted probability exceeds a threshold tuned on D_s, pays taker fees and the crossed spread on the venue's own schedule, with one-tick adverse latency.
- Secondary: macro-F1, Brier score, and calibration (ECE), since a shift may degrade calibration before accuracy.
- Per cause: the *generalisation gap* G = Score_in-domain − Score_shifted; RF for each adaptation method; and *ranking stability*, Kendall τ of model rankings across causes. This complements dzkv7's equity→crypto τ.

## Why this should work
- **The ingredients exist and are free.** Bybit's public archive gives full-depth L2 (snapshot + delta, JSON) for every USDT perpetual daily from 2023-01-18 to 2026-12-11, and for spot from 2025-04-29. This was checked today, see Data. That alone supports S0, S1, S3 (Bybit events), S4 and S5 with no paid data.
- **There are reasons to expect the shift cause to matter.** Tick size changes the discreteness of the book, so tick-unit inputs (DeepLOB-style raw levels) should break at S3 while bps-normalised or OFI inputs should not. Kolm et al. and Briola et al. both tie predictability to tick/price ratios. Pindza's finding (same-asset spot↔futures transfers, cross-asset does not) predicts small S1 gaps and large S5 gaps. If that holds, the benchmark's headline is "shift cause, not shift magnitude, predicts which adaptation helps", which is the WILDS-style insight reviewers reward.
- **A negative result is still a result.** "No adaptation method recovers after-cost value under any shift cause" is publishable at ICAIF, given the ICAIF 2026 interest. The DiD design with placebo dates keeps it rigorous rather than anecdotal.

## Novelty delta
| | Real data | Shift cause labelled | Dated rule-change events | Multi-venue / product | Adaptation methods scored | After-cost metric | Free / reproducible |
|---|---|---|---|---|---|---|---|
| DSLOB (2211.11513) | ✗ (ABIDES) | ✓ (synthetic) | ✗ | ✗ | ✗ | ✗ | ✓ |
| LOBCAST (AI Rev 2024) | ✓ equities | ✗ | ✗ | ✗ | ✗ | partial | ✗ (LOBSTER) |
| OSF dzkv7 (2026 reg.) | ✓ FI-2010 + Kraken | ✗ (equity→crypto only) | ✗ | 1 crypto venue | ✗ | ✓ | partial (Kraken collected by authors) |
| Mulyawan et al. (ICAIF'26) | ✓ crypto | time only | ✗ | ✗ | freeze / condition / refit | partial | ? |
| Shuai & Yang (ICAIF'26) | ✓ OKX | ✗ | ✗ | ✗ | ✗ | ✓ | ? |
| **LOB-WILDS (this)** | ✓ | ✓ (5 causes + null control) | ✓ (DiD + placebo) | ✓ | ✓ (6 families) | ✓ | ✓ (Bybit archive + scripts) |

## Data
All links were checked on 2026-12-12 with `curl -sIL` or by listing the archive.
- **Bybit order-book archive (core):** [quote-saver.bycsi.com/orderbook/](https://quote-saver.bycsi.com/orderbook/). Link checked 2026-12-12: **OK**.
  - `linear/BTCUSDT/` has 1,424 daily files: `ob500` from 2023-01-18, then `ob200` from 2025-08-21, through 2026-12-11. BTCUSDT daily zips are ~88 MB (2023) to ~278 MB (2026).
  - The format is JSON lines of `snapshot` and `delta` messages (`orderbook.200.BTCUSDT`), verified by streaming the first bytes.
  - `spot/BTCUSDT/` runs 2025-04-29 → 2026-12-10, and `inverse/BTCUSD/` runs 2023-01-18 → 2026-12-11.
  - The depth change matches Bybit's API notice of 21 Aug 2025 (Telegram relay `t.me/s/Bybit_API_Announcements/357`, fetched).
  - Trades are at [public.bybit.com/trading/](https://public.bybit.com/). Link checked 2026-12-12: **OK**.
  - Licence: Bybit's terms on redistribution are [unverified]. We plan to release **download scripts plus derived features**, not raw files.
- **Binance public data:** [data.binance.vision](https://data.binance.vision/), docs at [github.com/binance/binance-public-data](https://github.com/binance/binance-public-data). Link checked 2026-12-12: **OK**.
  - USD-M `bookDepth` is a ±0.2/1/2/3/4/5 % cumulative depth band every ~30 s. BTCUSDT runs 2023-01-01 → 2026-12-11; the 2026-11-30 file is 560 KB with 34,560 rows.
  - `bookTicker` (L1) **stops at 2024-03-30**.
  - `trades` and `aggTrades` are available for spot and futures.
  - **There is no full-depth L2**, so Binance is used only for a "coarse-view" track (S2/S3 at band resolution) and as a self-recorded L2 venue from 2027.
- **Self-recorded websocket L2** (Binance, OKX, Kraken, Coinbase public depth streams) from Jan 2027, for S2. These streams are free but only run forward from the start date (~4 months by May 2027). Endpoints not tested today [unverified].
- **Tardis.dev:**
  - Docs say "Data for the first day of each month is free for every exchange and data type … without a Data API key" ([docs.tardis.dev FAQ](https://docs.tardis.dev/faq/billing-and-subscriptions.md); fetched 2026-12-12: **OK**).
  - But an anonymous download of `datasets.tardis.dev/v1/binance-futures/book_snapshot_25/2024/01/01/BTCUSDT.csv.gz` returned **HTTP 429 "This account has reached its data transfer limit"** (retry after ~30 days). **FAIL today.** It is treated as optional (cross-venue test-only days), not as a dependency.
- **OKX historical data page:** [okx.com/en-sg/data-download](https://www.okx.com/en-sg/data-download). Link checked 2026-12-12: **OK (HTTP 200)**. Whether it offers order-book depth history was not confirmed [unverified].
- **FI-2010** (equity sanity check, optional): [Etsin record 73eb48d7](https://etsin.fairdata.fi/dataset/73eb48d7-4dbc-4a10-a52a-da745b47a649). Link checked 2026-12-12: **OK**, licence CC BY 4.0 per the Fairdata metadata API.
- **LOBSTER samples:** lobsterdata.com is now a JS app, and the sample-file URL could not be confirmed. **FAIL (not confirmed)**. Dropped from the plan; it is not needed.
- **Event catalogue (hand-collected from exchange announcements):**
  - Binance "Updates on Tick Size for Multiple USDⓈ-M Perpetual Futures Contracts (2025-12-22)": 12 contracts, effective 07:00 UTC. Fetched: **OK**.
  - Bybit spot tick changes on 2025-05-29, 2025-06-19 and 2025-11-17, seen in a search result of the Bybit API Telegram relay. Contract lists [unverified until fetched].
  - OKX tick adjustment, effective Apr 2025 (okx.com help page, search result).
  - BitMEX tick changes in Aug 2025 and 23 Jun 2026 (blog, search result).
  - Target: ≥10 Bybit events with full L2.
- **[WRDS]:** not needed. The SEC Tick Size Pilot was dropped, because it would need TAQ.

## Experiments & evaluation
- **Leakage safeguards:**
  - Strictly chronological splits with a 1-hour embargo between train and test.
  - Normalisation statistics computed on the training domain only (except for methods whose *point* is test-time statistics, which are flagged).
  - Hyper-parameters tuned on an in-domain validation month.
  - The adaptation methods see only unlabeled D_t data (TTA) or the first N hours (fine-tune), with evaluation after those N hours.
  - Event windows exclude the 24 h around each rule change.
- **Costs:**
  - The venue's taker fee for the base tier (Bybit and Binance standard schedules at each date, hand-recorded), plus the crossed half-spread and a one-tick latency slippage.
  - A sensitivity analysis at 0.5× and 2× fees, and a maker variant with queue-position-free fills marked as an upper bound.
- **Statistics:**
  - Per-split block-bootstrap CIs (block = 1 h).
  - DiD on S3 with a placebo-date null and a random-effects meta-estimate across events.
  - Ranking stability via Kendall τ with a bootstrap CI.
  - Multiple models compared with a Model Confidence Set per cause.
  - Seeds: 3 per model × split.
- **Scale (sized for one consumer GPU):**
  - 12 perpetual coins, 6 of which also have Bybit spot (2025-04 onwards).
  - Top-10 levels on a 250 ms grid gives ~345k samples per coin-day. We subsample to 1 s for training (86k/day).
  - S4 uses monthly folds over 48 months with a 7-day train window and 7 test days per fold.
  - 8 models × 6 adapters × ~40 split families × 3 seeds ≈ 6k runs. Most are minutes long on ≤1M-parameter models, so ~150–250 GPU-hours in total. That fits an RTX 4070/4090-class card over 2–3 months.
- **Storage:** we stream-process each raw day to features and then delete it, keeping <150 GB of features. The raw BTC alone is ~100–280 MB/day, and small coins are much smaller.

## Expected results & what would count as failure
- **Expected:**
  - S0 null (pipeline sanity).
  - Small S1 gap.
  - Large S5 gap.
  - S3 breaks tick-unit-input models (DeepLOB, TLOB on raw levels) but not bps or OFI models.
  - Normalisation-style adaptation helps for S3/S4 but not S5. TTA is unstable. Fine-tuning dominates when ≥1 day of target data exists.
  - Model rankings are only moderately stable across causes (τ ≈ 0.3–0.6).
- **Failure:**
  - (a) Fewer than 6 usable S3 events with full L2, so the natural-experiment arm becomes anecdotal.
  - (b) All after-cost scores are ≈0 under every split, so shift effects are unmeasurable. Mitigation: report the cost-free regression R² and calibration as a "pre-cost" track, and use maker-cost variants.
  - (c) OSF dzkv7 publishes first with multi-venue and adaptation content. Then we pivot to the S3 natural-experiment paper alone.

## Risks & mitigations
| Risk | Severity | Mitigation |
|---|---|---|
| Scoop by the Kanniainen group (OSF dzkv7 + UQ-LOB pipeline) | High | Move fast on the parts they did not register (tick events, product/venue pairs, adaptation). Post the arXiv version by ~May 2027 and cite dzkv7 explicitly |
| Endogenous tick changes | Medium | Matched controls, placebo dates, narrow windows; report Δ in bps-space and in tick-space |
| Few clean events | Medium | Pool Bybit spot and perp events. Add the Binance coarse track. Count events in month 1 and drop S3 to a case study if <6 |
| Redistribution licence | Medium | Release scripts and derived features only, with SHA-256 manifests of the source files |
| Self-recorded S2 too short | Medium | Treat S2 as test-only (4 months is enough to *test*). Tardis first-of-month days are a bonus if the transfer limit resets |
| Archive disappears | Low–Med | Archive features plus checksums; Zenodo for the derived data if the licence allows |

## Compute & timeline
- **M1 (Jan 2027):**
  - Bybit downloader and order-book reconstructor (snapshot + delta), top-10 features, OFI, labels.
  - Start websocket recorders.
  - Hand-collect the event catalogue (target ≥10 events).
- **M2 (Feb):** Baselines plus DeepLOB, MLPLOB and TLOB on S4 (time) for BTC/ETH, to reproduce the known decay. S0 null check.
- **M3 (Mar–Apr):**
  - S1, S3 (DiD) and S5 splits.
  - All 8 models with ERM.
  - First result: per-cause generalisation gaps. *Go/no-go:* is S3 Δ distinguishable from placebo?
- **M4 (Apr–May):** Six adaptation methods, recovery fractions, ranking stability. arXiv preprint (scoop defence). NeurIPS E&D submission only if M3 is done by mid-April.
- **M5 (Jun):** S2 venue splits from 4–5 months of recorded data; coarse Binance track; datasheet; loader package.
- **M6 (Jul):** Robustness (fee sensitivity, horizons, seeds); write-up for ICAIF 2027 (~Aug) / KDD 2028 cycle 1 (~late Jul).
- **M7–M8:** Revisions; extend events and venues for the journal or NeurIPS version.

## Skills to learn + reading list
Skills: order-book reconstruction from snapshot/delta feeds; difference-in-differences with placebo inference; TTA and Group DRO implementation; block bootstrap; writing a datasheet.

Reading order:
1. Koh et al., *WILDS* ([2012.07421](https://arxiv.org/abs/2012.07421)): benchmark design and the shift taxonomy.
2. Cao et al., *DSLOB* ([2211.11513](https://arxiv.org/abs/2211.11513)): the only LOB shift benchmark.
3. Prata et al., *LOBCAST* ([2308.01915](https://arxiv.org/abs/2308.01915)): reproduction protocol and model zoo.
4. Briola, Bartolucci & Aste, *Deep LOB forecasting: a microstructural guide* ([QF 2025](https://doi.org/10.1080/14697688.2025.2522911)): tick size and predictability.
5. Berti & Kasneci, *TLOB* ([2502.15757](https://arxiv.org/abs/2502.15757)): spread-threshold labels, MLPLOB.
6. Kolm, Turiel & Westray, *Deep OFI* ([Math. Finance 2023](https://doi.org/10.1111/mafi.12413)): stationary OFI inputs.
7. Cont, Kukanov & Stoikov, *Price impact of order book events* ([1011.6402](https://arxiv.org/abs/1011.6402)).
8. Mulyawan, Ma & Cong, *When drift does not warrant retraining* ([ICAIF 2026](https://doi.org/10.1145/3858063.3858710)): recovery fraction.
9. Wang et al., *Tent* ([2006.10726](https://arxiv.org/abs/2006.10726)), and Sagawa et al., *Group DRO* ([1911.08731](https://arxiv.org/abs/1911.08731)).
10. Manoharan & Kanniainen, OSF dzkv7 registration ([10.17605/osf.io/dzkv7](https://doi.org/10.17605/osf.io/dzkv7)): know the competitor's exact RQs.

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 3 | The shift-cause taxonomy and tick-rule natural experiments are unclaimed. But the benchmark half overlaps the registered dzkv7 (after-cost crypto LOB benchmark, microstructure/tick sensitivity), and the method novelty is in the design only (novelty: medium) |
| Significance | 3 | Useful to practitioners and to the TTA/shift community. A benchmark paper's impact depends on adoption |
| Feasibility (×1.5) | 4 | Full-depth Bybit L2 for 4 years is free and confirmed. It is mostly data engineering on a consumer GPU. S2 venue data are short, and Tardis was blocked today |
| Venue fit | 4 | ICAIF and KDD D&B are a direct fit; NeurIPS E&D fits if breadth is reached |
| Risk (higher = lower risk) | 3 | Real scoop risk (dzkv7 + UQ-LOB pipeline). Event count and endogeneity are uncertain; licence for raw redistribution is unclear |
| Time to first result | 4 | S4 + S0 on Bybit BTC/ETH within ~6 weeks; per-cause gaps by ~month 3 |
| **Weighted total** | **26.0 / 37.5** | 3×2 + 3 + 4×1.5 + 4 + 3 + 4 |
