# Phase 5 review: 11 lob-wilds-natural-shift (LOB-WILDS)

Reviewer 2 (fresh subagent, not the author). Venue: KDD Datasets & Benchmarks (KDD 2028 cycle 1, ~late Jul 2027, because the KDD 2027 cycle-2 deadline of 25 Jan 2027 is too early) or NeurIPS 2027 Evaluations & Datasets. Date: 2026-12-13.

**No killing paper found.** The registered OSF dzkv7 benchmark is still the main scoop risk. As of today it has no result files. I also found a new free data source that the proposal misses, and it changes the S2 plan (see N4).

## Summary

The proposal is a real-data crypto LOB forecasting benchmark. Its test splits are tagged by the *cause* of the shift:
- S1: product (Bybit perp↔spot);
- S2: venue;
- S3: dated tick-size changes, analysed as DiD with matched controls and placebo dates;
- S4: time or regime;
- S5: unseen asset;
- S0: a null "measurement" control, the change from 500 to 200 archive levels.

It would run 8–10 forecasters × 6 adaptation families per cause. The primary metric is after-cost taker P&L/Sharpe, together with generalisation gap, recovery fraction and Kendall τ of rankings across causes. The data core is Bybit's free full-depth L2 archive.

My verdict:
- The gap is real. I found no work that labels real LOB shifts by cause or uses exchange tick-rule changes as forecasting natural experiments.
- The S0 null control and the S3 natural-experiment idea are good benchmark design.
- As written, though, it is a WILDS-shaped plan with three structural problems:
  1. The primary metric will be degenerate: after-cost P&L at 1–60 s horizons is ≈0 or negative everywhere.
  2. The cause labels are confounded by the label construction: the venue- or product-specific cost threshold changes the label distribution itself.
  3. S3 measures a change in *market* predictability, not model breakage, unless it is anchored to an oracle refit.
- The scope (5 causes, about 6k runs, 4 venues, 12 coins × 4 years of L2 reconstruction) is too large for one undergraduate in about 6 months.
- A D&B track will also penalise a "scripts only, licence unknown" release.

## Novelty attack

### Search log (independent of novelty_check.md; run 2026-12-13)

| # | Source | Query / action | Relevant result |
|---|---|---|---|
| R1 | OpenAlex (from 2025-06) | `limit order book forecasting cross-venue transfer cryptocurrency exchanges deep learning` | 117 hits. Only Pindza 2026 (already cited) and Shabashev 2611.14117 (cited). No cross-venue LOB transfer study |
| R2 | OpenAlex (from 2025-01) | `order book benchmark out-of-distribution generalization tick size` | LiT, Briola QF 2025, 2610.02917 (MBOFormer: equity and electricity L3, no shift protocol), a 2025 thesis "On the generalization of ML models in finance" (title only, not LOB-specific per its record). No threat |
| R3 | arXiv API | `"order book" AND ("tick size" OR "cross-exchange" OR "domain adaptation" OR "distribution shift")`, sorted by date | **HTTP 429** (not run) |
| R4 | OpenAlex (last 6 months: from 2026-06) | TTA + high-frequency LOB; tick-size natural experiment crypto | Request failed (OpenAlex returned non-JSON / timed out); not counted |
| R5 | OpenAlex forward cites | Briola et al. QF 2025 (10.1080/14697688.2025.2522911), 40 citers, newest 25 read | ICAIF'26 Shuai & Yang and Dutta (cited); METT (ICAIF'26, 10.1145/3858063.3858779: NYSE TAQ, cross-stock, no shift causes); UQ-LOB; "Matching Algorithm Design and Short-Horizon Price Predictability in CME Futures" (SSRN 2026, Howard; abstract not retrievable, SSRN 403); "Latent Continuum of Regimes in LOB Dynamics" (SSRN 2026). None is a cause-labelled LOB shift benchmark |
| R6 | OpenAlex forward cites | DSLOB 2211.11513 (10 citers, all read) | Same set as novelty_check.md. No real-data successor |
| R7 | WebSearch | LOB DL model portability across exchanges Bybit/Binance/OKX 2026 | Nothing that does it |
| R8 | WebSearch | `"order book" forecasting "tick size change" deep learning before after event study` | Only cross-sectional tick-size results (Briola, HLOB, Lucchese & Pakkanen). **No pre/post-tick-change ML study** |
| R9 | WebSearch | benchmark distribution shift HF crypto order book NeurIPS D&B 2026 spot perpetual | DSLOB; **Hyperliquid L4 dataset (Albers et al. 2026)**, see N4; OpenMarket 2607.26245 (Polymarket–Binance, not a shift benchmark) |
| R10 | WebSearch (OpenReview) | LOB benchmark TTA / domain generalisation crypto venues 2026 | 2605.21707 (Asadulaev, "Zero-shot adaptation to order book dynamics": a market-making policy, not forecasting or benchmark; verified from the arXiv abs page); 2610.27100 LOB-Impact (generative). No threat |
| R11 | WebSearch (SSRN) | tick size reduction crypto exchange DiD order book liquidity Binance perpetual | An AUT working paper on tick-size changes across 7 crypto exchanges (420 increases / 434 decreases; depth and short-term volatility change) **[unverified: PDF returned 403, title and authors not confirmed]**. It is economics, not ML |
| R12 | WebSearch | Kanniainen LOB benchmark Kraken 2026 arXiv | No dzkv7 results paper |
| R13 | OSF API | `registrations/dzkv7` + `files/osfstorage` | Registered 2026-11-17, withdrawn=false, last modified 2026-11-17. Files list is **empty**. Unchanged since 12-12 |
| R14 | arXiv abs pages | 2609.31491, 2211.11513, 2610.02917 | Titles and authors confirmed (UQ-LOB: Manoharan, Linna, Baltakys, …, dated 2026-09-25) |

That makes 12 executed queries/traversals over 5 sources: OpenAlex search, OpenAlex citation graph, WebSearch (Google-style, OpenReview, SSRN), the OSF API and arXiv abs pages. Two queries were lost to rate limits.

### Findings

- **N1. No killer.** Nothing found uses exchange tick-rule changes as natural experiments *for forecasting models*. Nothing labels real LOB shifts by cause or scores adaptation methods per cause.
- **N2. The dzkv7 risk is unchanged and serious.** The registration is a few weeks old. The same group already has a Kraken L2/L3 pipeline (UQ-LOB, [2609.31491](https://arxiv.org/abs/2609.31491)), and its RQ3 ("predictability vs microstructure incl. tick size") is cross-sectional. If they add "across time" for Kraken, the S4 and partly S5 arms lose novelty. What they cannot easily replicate is the S1 product pair and dated S3 events. **The defensible paper is S3 + S1 + S0, not the full five-cause benchmark.**
- **N3. The finance literature on crypto tick changes exists (R11, [unverified]) and shows that tick changes move depth and volatility.** That is the treatment effect on the *market*. The proposal frames S3 as a shift that "breaks models". The reviewer question will be: "did the model break, or did the market become less predictable?" See E3.
- **N4. The proposal misses a free, historical second venue.** "An Open Book: Level 4 Order Book Data from the Hyperliquid Exchange" (Albers, Cucuringu, Howison, Shestopaloff), Zenodo record 18184441, published 2026-03-25, **CC-BY-4.0**. I verified this via the Zenodo API today. It contains:
  - raw book diffs for BTC/ETH/SOL perps for **Dec 2025** (~50 GB tar);
  - order lifecycles;
  - trades for 250+ perps, Oct 2025–Jan 2026.

  This overlaps the Bybit archive in time. So S2 (Bybit perp → Hyperliquid perp, same coins, same month) can be built **now**, with a redistributable licence, instead of from 4 months of self-recorded websockets. It also lets you cite a peer dataset paper by a known LOB group.
- **N5. The precedent for S1/S5 (Pindza 2026, verified [10.3389/fbloc.2026.1811716](https://doi.org/10.3389/fbloc.2026.1811716)) weakens the "surprise" of the expected S1/S5 results.** The benchmark's headline therefore has to come from S3 and from the adaptation-by-cause interaction.

## Evaluation attack

- **E1. The primary metric will almost surely be degenerate.** Taker round-trip cost on Bybit is roughly 11 bps for perp and ~20 bps for spot at base tier, plus the crossed spread. Mid moves at 1–10 s horizons for liquid coins are mostly below that.
  - Pindza (verified) reports no strategy survives fees.
  - Shuai & Yang (ICAIF'26, verified) is about exactly this cost hurdle.
  - With almost no trades, after-cost Sharpe and P&L per trade are either undefined or noise. Then G, RF and the Kendall τ "ranking stability" computed on them are meaningless.
  - Fix: make a **proper scoring rule** (log-loss/Brier on the cost-threshold labels, plus regression R²/IC) primary, and keep after-cost P&L as a secondary "tradability" track. Report trade counts.
- **E2. The cause labels are confounded by the label definition.** The label threshold is the *venue's* taker round-trip cost. For S1 (perp→spot, different fees and spreads) and S2 (Bybit→Hyperliquid/Binance), the label marginal p(y) changes by construction, so the measured "product/venue shift" partly reflects your labelling. For S3, the half-spread is mechanically tied to the tick, so p(y) changes as well.
  - Fix: release a **fixed-threshold (bps) label variant**, and decompose each gap into label-shift and covariate-shift parts, for example by importance weighting on p(y) or by reporting balanced metrics.
- **E3. S3 identifies a change in predictability, not model breakage.** Δ_i is a DiD of a frozen model's score. If the tick change makes the instrument less predictable (wider effective spread, different depth), Δ<0 even for a perfect adaptive model.
  - The quantity a benchmark should report is the **frozen vs post-event oracle-refit gap, differenced against controls**. You already define an oracle refit for RF; use it here. Report the DiD of (oracle − frozen), not of the raw score.
  - Also report the "trivial" mechanism separately: tick-unit price inputs change scale at the event. A result of "DeepLOB-on-tick-units breaks, bps inputs don't" will be read as a unit bug, not a finding. Standard DeepLOB pipelines z-score prices anyway. Lead with a representation-matched comparison.
- **E4. S3 power.** The proposal targets ≥10 Bybit events and accepts ≥6. Contract lists for the Bybit spot events are [unverified], and the perp events are "hand-collected" and not yet found.
  - A random-effects meta-estimate over 6–10 events, each with 14-day windows and block-bootstrap noise, has very wide between-event variance.
  - A spot tick change often hits many pairs at once. Treat pairs within an event as clustered, not independent, and the event count is what matters.
  - Matched controls on the same date share the same market shock, which is good. But "no tick change in the window" for Bybit spot needs to be verified from instrument-info snapshots, not announcements.
  - Pre-register a minimum detectable effect from the placebo distribution **before** looking at treated events.
- **E5. Multiple testing.** The design has 5 causes × 8–10 models × 6 adapters × 3 horizons × 2 label types. Model Confidence Sets per cause are fine, but the cross-cause claims ("cause X predicts which adaptation helps") need a stated family and a correction, for example Holm over the cause × adapter interaction tests. Kendall τ over 8 models has a huge CI; τ≈0.3–0.6 will be indistinguishable from each other and almost from 0.
- **E6. Some adaptation baselines do not fit the splits.**
  - Group DRO needs ≥2 labelled training groups, but S1, S3 and S4 have one source domain. Say which groups apply, or drop it there.
  - Tent on a 3-class problem dominated by the "flat" class will collapse to that class; expect it to look bad for trivial reasons.
  - "Few-shot fine-tune on the first N hours of D_t" for S3 uses post-event labelled data, which is a different information set from TTA. Separate the label-access tiers clearly, WILDS/Wild-Time style.
- **E7. Leakage and realism.**
  - Rolling 1-day median normalisation must be strictly trailing.
  - A 1-hour embargo is fine for ≤60 s horizons.
  - In S4, "regimes tagged by realised-vol and funding" must use ex-ante tags, or the regime label leaks the test period.
  - The S0 null (500→200 levels) is only null under top-10. Show it, it's a nice check.
  - A one-tick latency slippage is optimistic for retail-tier API latency but acceptable if labelled as such.
  - The "maker upper bound with queue-free fills" will be wildly optimistic. Either drop it or clearly label it as non-attainable.
- **E8. Survivorship in S5.** "Train on liquid large-tick coins, test on unseen small-tick coins" uses coins chosen by *current* Bybit listings. Use a point-in-time universe from the archive directory listing at each date, and include delisted symbols if present in the archive.

## Feasibility attack

Data availability tested today with `curl -sIL`:
- `quote-saver.bycsi.com/orderbook/linear/BTCUSDT/` returned HTTP 200. Linear has 2,160 hrefs (symbols); SOLUSDT runs 2023-01-18 (ob500) → 2026-12-11 (ob200).
- `…/spot/BTCUSDT/` returned 200 and runs 2025-04-29 → 2026-12-11. Spot has 879 hrefs.
- The 2026-12-11 BTCUSDT linear zip is **278 MB** (HEAD returned 200).
- `public.bybit.com/trading/BTCUSDT/` and `/spot/BTCUSDT/` returned 200.
- Binance `bookDepth` BTCUSDT 2026-12-10 returned 200 (561 KB).
- The Hyperliquid Zenodo record is live and CC-BY-4.0. Its book-diffs tar is ~49.6 GB.

So the core data claims hold. Remaining problems:

- **F1. Reconstruction cost is badly under-estimated.** BTC alone is 88–278 MB of zipped JSON deltas per day. 12 coins × (S4: 48 folds × 14 days ≈ 670 days) plus spot and event windows comes to roughly **8–10k coin-days and several TB of downloads**. Python JSON parsing and book replay of ob200 deltas runs at minutes per coin-day, which means thousands of CPU-hours.
  - The bottleneck is CPU and bandwidth, not the GPU. The proposal's "150–250 GPU-hours" is beside the point.
  - Cut S4 to quarterly folds and 4–6 coins. Write the reconstructor once, in a compiled path (polars/orjson + numba) or as a top-10-only incremental book.
- **F2. Scope versus one person in about 6 months.** The plan has five causes, four websocket recorders, 8–10 models, 6 adapters and about 6k runs. That is a team-sized benchmark. M3 also puts S1, S3, S5 *and* all 8 models into two months.
  - The NeurIPS E&D (May 2027) option is unrealistic.
  - The realistic first paper is **S0 + S1 + S3 (+ S2 via Hyperliquid Dec 2025)** with 4–5 models and 3–4 adapters, aimed at ICAIF 2027 or KDD 2028 D&B.
- **F3. Licence versus D&B track norms.** KDD D&B and NeurIPS E&D reviewers expect a hosted, documented, licensed dataset with a datasheet and long-term access. "Download scripts + derived features, Bybit ToS [unverified]" is a known weak point: derived features at 250 ms are arguably still redistribution of Bybit data. A script-only benchmark is also only as durable as the archive URL.
  - Mitigations: check the Bybit terms now. Make the CC-BY Hyperliquid slice a fully hosted, redistributable component. Archive SHA-256 manifests.
- **F4. The S3 event catalogue is the critical path and is unverified.** The perp events are not identified, and the spot pair lists are not fetched. Bybit spot archives exist from 2025-04-29, so the May/Jun/Nov 2025 events are covered, but many re-ticked spot pairs will be illiquid, with sparse books and few label events.
  - **Do the event count in week 1**, before any model code. If fewer than 6 liquid events with ≥3 matched controls each exist, S3 becomes a case study and the paper's main novelty leg collapses.
- **F5. Theory and skills fit the profile.** DiD with placebo inference, block bootstrap and standard TTA baselines are all learnable. No WRDS is needed. The skill gap is not a risk; the engineering scale is.

## Score & recommendation

**5 / 10 for KDD D&B / NeurIPS E&D: Weak reject (as proposed).** With the changes below, I'd expect 6–7 at ICAIF 2027 or KDD 2028 D&B.

- *For:* the gap is real and unclaimed as of 2026-12-13; the data are free and confirmed; S0 null control; the dated-rule natural-experiment framing is new to LOB ML; clear WILDS lineage.
- *Against:* the primary metric is likely degenerate (E1); cause labels are confounded by venue-specific thresholds (E2); S3 conflates market-predictability change with model failure (E3); the S3 event count is unverified (F4); team-sized scope (F1–F2); weak licence story for a D&B track (F3); live scoop risk from dzkv7 on the S4/S5 legs (N2).

## Required changes

1. **Re-centre the paper on what dzkv7 cannot do, and cut scope.** Make the paper S0 + S1 + S3, plus S2 via the CC-BY Hyperliquid Dec-2025 book diffs (Zenodo 18184441) instead of self-recorded websockets. Use 4–5 models and 3–4 adapters. Drop or shrink S4/S5 to an appendix with quarterly folds. Count S3 events (with liquid pairs and ≥3 matched controls) in week 1 as a go/no-go gate.
2. **Fix the estimands.**
   - Make a proper scoring rule (log-loss/Brier/IC) primary and after-cost P&L secondary, with trade counts.
   - Add a fixed-bps label variant, so that venue- and product-specific cost thresholds do not manufacture label shift.
   - Define the S3 effect as the DiD of (oracle-refit − frozen) versus controls, so "model broke" is separated from "market became less predictable".
   - Pre-register the placebo-based minimum detectable effect and the multiple-testing family.
3. **Make it a D&B-grade artifact.** Resolve the Bybit redistribution terms now. Host a fully redistributable component (the Hyperliquid slice plus derived Bybit features if permitted) with a datasheet, point-in-time symbol universe, SHA-256 manifests and fixed loaders. Engineer the reconstruction pipeline for CPU and bandwidth (multi-TB, thousands of CPU-hours as specified), not for GPU.

## Author response


Author revision, 2026-12-13. proposal.md was cut from 3,455 to 2,799 words, and all template headings were kept.

**Novelty findings**
- **N1 (no killer):** Accepted. No change was needed.
- **N2 (dzkv7 covers S4/S5 most easily):** Accepted — changed in Gap, Proposed approach and Risks. The core is now S0+S1+S2+S3, with S4/S5 moved to an appendix with quarterly folds. The Gap section states explicitly what dzkv7 does not register.
- **N3 (tick changes move the market):** Accepted — changed in Problem & motivation, Gap and the S3 estimand. Dyhrberg, Foley & Svec (JFQA, DOI 10.1017/S0022109022001077, verified) is now cited for market-level tick effects. The AUT working paper is logged in related_work.md as [unverified]; it is not cited in the proposal's evidence.
- **N4 (Hyperliquid L4, Zenodo 18184441):** Accepted — changed in Data, the S2 split, Novelty delta, related_work #38 and the bib. I verified it via the Zenodo API: CC-BY-4.0, and book_diffs_202512.tar is 49.6 GB. Self-recorded websockets and Tardis were dropped.
- **N5 (Pindza weakens S1/S5 surprise):** Accepted. The headline is now S3's breakage-vs-predictability split and the label-shift decomposition. S1 is presented as expected-small.

**Evaluation findings**
- **E1 (degenerate P&L metric):** Accepted — changed in Metrics. Log-loss/Brier on fixed-bps labels plus IC/R² are now primary. After-cost P&L is a secondary tradability track, reported with trade counts.
- **E2 (labels manufacture label shift):** Accepted — changed in Labels and Metrics. L-fixed (same bps threshold everywhere) is now primary and L-cost secondary. Each gap is decomposed into a p_t(y)/p_s(y)-reweighted label-shift part and a residual, and per-domain p(y) is reported.
- **E3 (S3 identifies predictability change, and the unit-bug confound):** Accepted — changed in the S3 estimand and Representation. Δ^model is now the DiD of (oracle − frozen); Δ^market is reported separately. The primary input is bps, z-scored and matched across models; tick-unit inputs are an ablation only.
- **E4 (S3 power, clustering, control verification, MDE):** Accepted — changed in the S3 estimand, Data (week-1 gate) and Pre-registration. The event is the unit and pairs are clustered. "No tick change" for controls is verified from the archive price grid, which replaces instrument-info snapshots: those are not available point-in-time. The placebo MDE is pre-registered on OSF before unblinding. Power is still unknown until the week-1 count.
- **E5 (multiple testing, τ CI):** Accepted. Holm correction now applies over the cause × adapter interaction family, and Kendall τ is descriptive only.
- **E6 (Group DRO, Tent collapse, label-access tiers):** Accepted. Group DRO is dropped, Tent is run with a class-balance prior, and the adapters are grouped into Tier 0/1/2 by label access.
- **E7 (leakage and realism):** Accepted. The proposal now specifies strictly trailing normalisation and ex-ante regime tags. S0 is shown as null under top-10 and non-null beyond level 200 as a positive control. Latency is labelled a retail-API assumption, and the maker upper bound is dropped.
- **E8 (survivorship in S5):** Accepted. S5 now uses a point-in-time universe from the archive listing, with delisted symbols included.

**Feasibility findings**
- **F1 (CPU/bandwidth under-estimated):** Accepted — changed in Scale, Risks and Compute. The plan now states ≈4–5k coin-days, ~1–2 TB of downloads and 80–800 CPU-hours, with a compiled top-10 incremental reconstructor whose throughput is benchmarked in week 2. GPU is re-estimated at ~50–100 h. The CPU figure is lower than the reviewer's "thousands" only because the scope was cut; it is an estimate, not a measurement.
- **F2 (scope):** Accepted. The plan now has 5 models and 4 adapter families. NeurIPS E&D is dropped and the targets are ICAIF 2027 and KDD 2028 D&B.
- **F3 (licence / D&B norms):** Partly addressed. The Hyperliquid-derived CC-BY component will be hosted on Zenodo with a datasheet, SHA-256 manifests and loaders. **Not addressable today:** the Bybit redistribution terms. The ToS page fetched on 2026-12-13 is JS-rendered with no extractable text, so a written request to Bybit is scheduled for week 1, and the status stays [unverified].
- **F4 (event catalogue is the critical path):** Accepted. A week-1 go/no-go gate now uses tick changes detected from the archive itself, requiring ≥6 liquid events with ≥3 controls each, with a fallback paper defined. **Not addressable without running the count:** the Bybit perp events and the spot pair lists are still unverified.
- **F5:** Accepted; no change needed.

**Required changes 1–3:** all addressed as above. The exceptions are the Bybit licence and the S3 event count, which need week-1 actions and cannot be resolved on paper.

**Re-score:** 26.0 → 24.5 / 37.5. Feasibility drops from 4 to 3; the other scores are unchanged.
