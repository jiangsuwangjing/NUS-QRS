# Novelty check — lob-wilds-natural-shift (Phase 4, 2026-12-12)

**Claim being checked:** a real-data LOB forecasting benchmark whose splits are labelled by shift cause. The causes are:
- product (spot↔perp);
- venue;
- dated tick-size rule changes, analysed as natural experiments with matched controls and placebo dates;
- time/regime;
- unseen asset;
- plus a null "measurement" control.

Forecasters *and* adaptation methods (normalisation, Group DRO, TTA, fine-tune, gated refit) are scored per cause on after-cost metrics.

## Search log
Rows 1–22 are from the two screening files (`02_screening/crypto-lob-shift-bench.md` #1–13, `02_screening/lob-wilds-natural-shift.md` #1–9) and are summarised. Rows 23–31 were run today.

| # | date | source | query | hits | relevant |
|---|---|---|---|---|---|
| 1 | screening | arXiv API | (benchmark OR dataset) AND (order book OR LOB) AND crypto* | 15 | 2506.05764, TLOB, OpenMarket |
| 2 | screening | arXiv API | (order book OR LOB) AND (distribution/domain shift OR OOD OR concept drift) | 6 | DSLOB 2211.11513 |
| 3 | screening | arXiv API | LOB AND transaction cost AND benchmark AND forecast | 3 | TLOB |
| 4 | screening | OpenAlex ≥2024 | crypto LOB benchmark dataset deep learning forecasting | 862 | **OSF dzkv7**, 2403.09267, UQ-LOB |
| 5 | screening | OpenAlex ≥2025-06 | LOB benchmark distribution shift cross-venue temporal generalization | 213 | 0 |
| 6 | screening | arXiv API | order book AND benchmark AND mid-price | 21 | LOBCAST, FI-2010 |
| 7 | screening | WebSearch | "Beyond Accuracy" "Market-Validity Benchmark" | 10 | LOB-Bench, LOBCAST, 2505.02139 |
| 8 | screening | WebSearch (OpenReview) | crypto LOB benchmark D&B track | 10 | DSLOB, FI-2010 |
| 9 | screening | WebSearch | crypto LOB benchmark multiple exchanges distribution shift 2026 | 10 | 2506.05764, DSLOB, 2602.00776 |
| 10 | screening | OpenAlex cites | forward cites of LOBCAST (62) | 30 | ICAIF'26 Shuai & Yang; Dutta |
| 11 | screening | arXiv API | "tick size" AND LOB AND (deep learning OR generaliz*) | 1 | 0 |
| 12 | screening | arXiv API | (TTA OR continual OR domain adaptation OR transfer) AND (order book OR HFT) | 3 | 0 |
| 13 | screening | OpenAlex ≥2025-06 | cross-exchange crypto order book forecasting generalization | 3 | 0 |
| 14 | screening | arXiv API | WILDS / natural distribution shift AND finance | 192 | 0 |
| 15 | screening | arXiv API | tick size AND (pilot OR change OR natural experiment) AND ML | 6 | 0 |
| 16 | screening | arXiv API | (TTA OR DRO) AND (stock OR order book OR crypto) | 42 | 2602.00073, 2610.14376 |
| 17 | screening | OpenAlex ≥2025-06 | LOB benchmark distribution shift tick size fee change natural experiment | 66 | 2611.14117 |
| 18 | screening | arXiv API | LOB AND (cross-venue OR cross-asset OR zero-shot OR foundation model) | 90 | 2611.14117, 2610.28753, 2608.21888 |
| 19 | screening | arXiv API | (maker-taker OR fee change) AND (order book OR liquidity) AND crypto | 12 | 0 |
| 20 | screening | OpenAlex ≥2025-06 | DL order book generalization across exchanges regime shift TTA | 92 | 0 |
| 21 | screening | WebSearch (SSRN/OpenReview) | LOB DL tick size change natural experiment cross-exchange | 10 | 0 |
| 22 | screening | WebSearch | benchmark shift financial TS TTA order book crypto venues | 10 | 2602.00073, 2308.10846 |
| 23 | **today**, last 6 months | OpenAlex from 2026-06-01 | limit order book cross-exchange distribution shift benchmark deep learning | 3,096 (top 15 read) | 0 threats. Seen: ReLOBGen 2609.35867, a Zenodo LOB survey (Dec 2026), "Latent Continuum of Regimes in LOB Dynamics" (SSRN 2026, no abstract), FAP-Bench (ICAIF'26, a different task) |
| 24 | **today**, last 6 months | OpenAlex from 2026-06-01 | tick size change order book forecasting machine learning cryptocurrency | 65 | 1 new and relevant: **Pindza, Frontiers in Blockchain 2026 (10.3389/fbloc.2026.1811716)**. Spot↔futures transfer works, cross-coin does not; minute bars, no adaptation. Supports the S1/S5 hypotheses; not a threat |
| 25 | **today** | arXiv API (sort=submittedDate) | `("order book" OR LOB) AND (venue OR exchange OR "tick size") AND (shift OR generaliz* OR robust* OR transfer*) AND (deep OR neural OR learning)` | — | **did not run: arXiv HTTP 429** (shared with sibling agents) |
| 26 | **today** | WebSearch | limit order book deep learning generalization across exchanges tick size change distribution shift 2026 | 10 | 0 new (2403.09267, HLOB 2405.18938, LiT). The search tool's own summary: "no direct evidence on cross-exchange transfer after a tick-size regime change" |
| 27 | **today** | WebSearch | Manoharan Kanniainen limit order book benchmark Kraken market validity preprint 2026 | 10 | No dzkv7 results paper found. **UQ-LOB 2609.31491 is by the same group** and uses Kraken L2/L3 (Nov 2025–Feb 2026), so their pipeline exists |
| 28 | **today** | OSF API | `api.osf.io/v2/registrations/dzkv7` (+ contributors, files) | 1 | Registered 2026-11-17; withdrawn=false, embargoed=false; contributors Manoharan, Kanniainen; only an empty osfstorage root, no results |
| 29 | **today** | WebSearch | Bybit announcement "tick size" adjustment USDT perpetual 2025 | 17 | Event-catalogue evidence: Binance 12-contract tick update 2025-12-22 (fetched); Bybit spot tick changes 2025-05-29 / 06-19 / 11-17; OKX Apr 2025; BitMEX Aug 2025. No ML paper uses them |
| 30 | **today** | WebSearch | announcements.bybit.com tick size adjustment perpetual derivatives | 15 | BitMEX 23 Jun 2026 tick reduction (incl. SOLUSDT, ADAUSDT). No research hits |
| 31 | **today** | OpenAlex refs | backward refs of Shuai & Yang (ICAIF'26), 20 refs | 20 | Fang et al. EJF 2021 (crypto universality), Jeon 2607.09230 (Binance L2 2023–26 event windows), LiT, Deep OFI. None uses cause-labelled shifts |

Sources: arXiv API (failed today, 429), OpenAlex search, OpenAlex citation graph, OSF API, WebSearch (Google-style), WebFetch (Binance and Bybit announcements). That is ≥3 sources, with 9 queries today (2 limited to the last 6 months: #23, #24).

## Forward / backward traversal on the 2 closest papers
**DSLOB (2211.11513), the closest shift benchmark**
- Forward (OpenAlex, 10 cites, all read): LOB-Bench (ICML'25), SimLOB (IEEE TAI 2025), LSTM with agent-based synthetic data (DSS 2025), an entity-based tabular synthesis paper (ICAIF'24), and unrelated wind/PV/urban-trajectory papers. **None builds a real-data LOB shift benchmark.**
- Backward (from screening, 39 refs): WILDS, Shifts, OoD-Bench, AdaRNN, DeepLOB, FI-2010. Nothing on venues or tick rules.

**OSF dzkv7 (Manoharan & Kanniainen, 2026), the closest planned benchmark**
- Forward: none possible (registration only; OpenAlex shows no citing works). Sibling output: **UQ-LOB 2609.31491** (same first and last authors; Kraken L2/L3), forward cites 0.
- Backward: not available for an OSF record. Its abstract names FI-2010, Kraken, PRISMA and spoofing. The overlap with us is RQ3 ("how predictability varies with microstructure", incl. tick size, *across assets*) and RQ4 (after-cost; ranking transfer equity→crypto).

**Also traversed — Shuai & Yang (ICAIF'26, 10.1145/3858063.3858828):** backward 20 refs (row 31); forward 0.

## Closest 3–5 papers
| Paper | Real LOB | Shift cause labelled | Rule-change natural experiment | Venues / products | Adaptation methods | After-cost |
|---|---|---|---|---|---|---|
| DSLOB 2211.11513 | ✗ | synthetic | ✗ | 1 simulated | ✗ | ✗ |
| OSF dzkv7 (2026 reg.) | ✓ | equity→crypto only | ✗ | FI-2010 + Kraken | ✗ | ✓ |
| LOBCAST (AI Rev 2024) | ✓ | ✗ | ✗ | NASDAQ | ✗ | partial |
| Mulyawan et al. ICAIF'26 | ✓ (returns) | time only | ✗ | crypto, 1 venue | freeze/condition/refit | partial |
| Pindza 2026 (Frontiers Blockchain) | minute bars | implicit (asset, product) | ✗ | Binance spot + perp | ✗ | ✓ |
| **This work** | ✓ | ✓ 5 causes + null | ✓ DiD + placebo | Bybit spot/perp + 3–4 venues | ✓ 6 | ✓ |

## Verdict: NOVEL (novelty: medium)
- **What is unclaimed:** as of 2026-12-12, nothing found uses dated exchange tick-rule changes as LOB-forecasting natural experiments, labels real LOB shifts by cause, or scores adaptation methods per cause after costs.
- **Why the novelty is only medium:**
  - The contribution is a design and benchmark, not a method.
  - The registered dzkv7 benchmark covers after-cost crypto LOB evaluation and microstructure sensitivity, and its authors already have a Kraken pipeline (UQ-LOB). A results paper could land in 2027.
  - Pindza (2026) already reports the spot↔futures vs cross-coin transfer contrast at minute frequency.
- **What keeps the delta:** the S3 natural-experiment arm and the per-cause adaptation scoring. Prioritise these.

## Phase 7 citation audit
Run 2026-12-13 over proposal.md, related_work.md, novelty_check.md, review.md and references.bib. The arXiv API returned HTTP 429, so every arXiv id was **verified via abs page** (`curl https://arxiv.org/abs/<id>`, `citation_title` / `citation_author` / `citation_date` meta tags). DOIs were verified with `lit.py verify` (Crossref; OpenAlex for the OSF and Zenodo DOIs). Status OK = title, authors and year match what the files claim.

| id | status | fix |
|---|---|---|
| 1011.6402 Cont, Kukanov, Stoikov | OK (abs page) | related_work said "J. Financial Econometrics 2013 per OpenAlex"; arXiv journal-ref says JFEc 12(1), **2014**. Fixed in related_work and the bib note |
| 1705.03233 Ntakaris et al. (FI-2010) | OK (abs page) | — |
| 1803.06917 Sirignano & Cont | OK (abs page) | — |
| 1808.03668 / 10.1109/tsp.2019.2907260 DeepLOB | OK (abs page; Crossref, IEEE TSP 2019) | — |
| 1911.08731 Sagawa et al. Group DRO | OK (abs page) | — |
| 2006.10726 Tent | OK (abs page; comments: ICLR 2021) | — |
| 2012.07421 WILDS | OK (abs page); venue ICML 2021 confirmed on proceedings.mlr.press/v139/koh21a | "[venue unverified]" replaced by "ICML 2021, PMLR v139"; bib note added |
| 2106.00170 Gibbs & Candès ACI | OK (abs page) | — |
| 2205.14415 Non-stationary Transformers | OK (abs page) | — |
| 2211.11513 DSLOB | OK (abs page); comments confirm NeurIPS 2022 DistShift workshop | — |
| 2211.14238 Wild-Time (Yao et al.) | OK (abs page; NeurIPS 2022 D&B) | Was named in proposal without a citation; link and bib entry added |
| 2302.14829 Dish-TS | OK (abs page) | — |
| 2308.01915 / 10.1007/s10462-024-10715-4 LOBCAST | OK (abs page; Crossref, AI Review 2024) | — |
| 2308.10846 Pasula | OK (abs page) | — |
| 2403.09267 / 10.1080/14697688.2025.2522911 Briola et al. | OK (abs page; Crossref, Quant. Finance 2025) | — |
| 2405.18938 HLOB | OK (abs page) | — |
| 2502.09172 LOB-Bench | OK (abs page; journal-ref ICML 2025, PMLR 267); 8 authors match bib | — |
| 2502.15757 TLOB | OK (abs page) | — |
| 2505.02139 Zhong, Lin, Yang | OK (abs page) | — |
| 2506.05764 Wang | OK (abs page) | — |
| 2602.00073 Wu et al. TTA | OK (abs page) | — |
| 2602.00776 Bieganowski & Ślepaczuk | OK (abs page) | — |
| 2605.08005 STEPS | OK (abs page) | — |
| 2605.21707 Asadulaev | OK (abs page) | — |
| 2607.09230 Jeon | OK (abs page) | — |
| 2607.26245 OpenMarket (Young) | OK (abs page) | Search-log mention only; bib entry added |
| 2608.21888 Kitron & Wengrowicz | OK (abs page) | — |
| 2609.31491 UQ-LOB | OK (abs page; 5 authors match) | — |
| 2609.35867 ReLOBGen (Kang, Lee, Han) | OK (abs page) | Search-log mention only; bib entry added |
| 2610.02917 Schaurecker et al. | OK (abs page) | — |
| 2610.14376 DPAL | OK (abs page) | — |
| 2610.27100 LOB-Impact (Nigmatulin et al.) | OK (abs page) | Search-log mention only; bib entry added |
| 2610.28753 Mohl et al. | OK (abs page; 9 authors match bib) | — |
| 2611.14117 Shabashev | OK (abs page) | — |
| 10.1017/S0022109022001077 Dyhrberg, Foley & Svec | OK (Crossref, JFQA 2022); OpenAlex abstract supports the depth / cost / short-term-volatility claim | — |
| 10.1080/1351847x.2021.1908390 Fang et al. | OK (Crossref, EJF 2021) | — |
| 10.1111/mafi.12413 Kolm, Turiel, Westray | OK (Crossref, Math. Finance 2023) | — |
| 10.1145/3858063.3858710 Mulyawan, Ma, Cong | OK (Crossref, ICAIF 2026) | — |
| 10.1145/3858063.3858713 Dutta | OK (Crossref, ICAIF 2026) | — |
| 10.1145/3858063.3858779 METT | OK (Crossref, ICAIF 2026) | — |
| 10.1145/3858063.3858828 Shuai & Yang | OK (Crossref, ICAIF 2026) | — |
| 10.17605/osf.io/dzkv7 Manoharan & Kanniainen | OK (OpenAlex; OSF API re-checked: withdrawn=false, embargoed=false, not modified since 2026-11-17, 0 citing works) | — |
| 10.2139/ssrn.3704098 Jha et al. | OK (Crossref, SSRN 2020) | — |
| 10.3389/fbloc.2026.1811716 Pindza | OK (Crossref, Frontiers in Blockchain 2026) | — |
| 10.3389/frai.2025.1616485 LiT | OK (Crossref, Frontiers in AI 2025) | — |
| 10.5281/zenodo.18184441 Albers et al. Hyperliquid L4 | OK (OpenAlex, Zenodo 2026-03-25) | — |
| AUT 7-exchange tick-size working paper | **FAIL: unverifiable** (PDF 403 in Phase 5; not found by an OpenAlex query today) | **Removed from proposal.md** (Gap, crypto tick-size economics now cites only Dyhrberg et al., which supports the same claim). Kept in related_work "not cited" list and review.md R11/N3 as explicitly [unverified]; not used as evidence |
| https://quote-saver.bycsi.com/orderbook/ | HTTP 200 | — |
| https://public.bybit.com/ | HTTP 200 | — |
| https://data.binance.vision/ | HTTP 200 | Licence not stated; "licence unstated" added in Data |

Totals: 49 items checked (34 arXiv ids, 15 DOIs; plus 3 data URLs and 1 unverifiable working paper); 6 fixed (Cont year/venue, WILDS venue, Wild-Time link + bib, 3 bib entries added for search-log mentions); 1 removed from the proposal (AUT working paper). references.bib now has 46 entries and matches every cited paper.

## Phase 7 novelty re-check
Run 2026-12-13. The arXiv API returned HTTP 429, so queries ran on the arxiv.org advanced-search listing (all fields, cross-lists included, **submitted 2026-06-13 → 2026-12-13**, newest first).

| # | source | query | hits | relevant |
|---|---|---|---|---|
| P1 | arXiv listing, last 6 months | `"order book" "distribution shift"` | 0 | — |
| P2 | arXiv listing, last 6 months | `"order book" "tick size"` | 1 | 2607.01550 (trend-following microstructure; not ML forecasting under shift) |
| P3 | arXiv listing, last 6 months | `"order book" benchmark cross-exchange` | 1 | 2611.02616 (on-chain order-flow persistence); not relevant |
| P4 | arXiv listing, last 6 months | `"limit order book" forecasting` | 17 | TensorLOB 2611.02866 (FI-2010 only), LOBGrad 2610.25495 (diffusion; BTC + 2 stocks), Latent Continuum of Regimes 2610.05740 (EURO STOXX futures regimes), 2610.02917, UQ-LOB 2609.31491 (known). Abstracts read: none has venue/product/tick-rule shift splits or adaptation scoring |
| P5 | arXiv listing, last 6 months | `"order book" generalization` | 35 | StochLOB 2610.21081 (robust training, no shift splits), 2610.20104 (controlled simulator study of LOB foundation models), 2610.25604 (adversarial post-training), LOB-ID 2608.13082, FlowLOB, M3 (generative). No threat |
| P6 | arXiv listing, last 6 months | `"order book" adaptation` | 8 | No LOB forecasting adaptation paper |
| P7 | arXiv listing, last 6 months | `"order book" cryptocurrency benchmark` | 1 | 2608.21888 (known) |
| P8 | arXiv listing, last 6 months | `tick size change natural experiment` | 0 | — |
| P9 | OpenAlex, from 2026-06-13 | limit order book forecasting distribution shift venue tick size test-time adaptation benchmark cryptocurrency | 11 | A Neurocomputing survey on drift detection and adaptation in financial TS (10.1016/j.neucom.2026.134647; survey, not read in full) and a Zenodo LOB-simulator survey; no benchmark or tick-rule study |
| P10 | OSF API + OpenAlex | dzkv7 status | 1 | Unchanged since 2026-11-17; 0 citing works; no results paper |

**Verdict: unchanged, NOVEL (novelty: medium).** No paper submitted in the last 6 months builds a real-data LOB forecasting benchmark with cause-labelled (product/venue/tick-rule) splits, tick-change natural experiments, or per-cause adaptation scoring. The main scoop risk is still the dzkv7 / UQ-LOB group, with no new output since UQ-LOB (2026-09-25).

## Phase 7 format check
| # | criterion | result | reason |
|---|---|---|---|
| 1 | Template, ≤2,800 words, Scores with total | **Pass** | All 12 template sections and the header fields present; 2,799 words (`wc -w`) after the Phase 7 edits; Scores table gives 24.5 / 37.5 and the arithmetic checks out |
| 2 | ≥15 verified annotated papers incl. closest 3–5 | **Pass** | 42 annotated entries, all verified above; closest (dzkv7, UQ-LOB, DSLOB, LOBCAST, ICAIF'26 papers) are in section A |
| 3 | ≥8 queries, ≥3 sources, ≥2 last-6-months, traversal, table, verdict | **Pass** | 31 Phase-4 queries over 5 sources (#23–24 last 6 months) plus P1–P10; DSLOB traversed both ways, dzkv7 as far as an OSF record allows (no refs, 0 cites), Shuai & Yang added; table and verdict present |
| 4 | Datasets exist, links opened, cost and licence stated, WRDS flagged | **Pass (with an open item)** | Bybit, Hyperliquid/Zenodo and Binance links return 200; "Access: free" added; Hyperliquid CC-BY-4.0; Binance "licence unstated" added; Bybit redistribution licence is explicitly [unverified] with a week-1 action; WRDS "not needed" |
| 5 | All citations verified; no [unverified] item used as evidence | **Pass** | All 49 ids/DOIs pass; the unverifiable AUT working paper was removed from proposal.md; remaining [unverified] tags are data facts (Bybit licence, spot pair lists), flagged as risks, not citations |
| 6 | Fresh review + author response to every required change | **Pass** | review.md has N1–N5, E1–E8, F1–F5 and Required changes 1–3, each answered; Bybit licence and S3 event count are honestly left open |
| 7 | Timeline to first submittable result in 2027 on one consumer GPU | **Pass** | First result in M2 (Feb 2027); submission to ICAIF 2027 / KDD 2028 D&B cycle 1 in Jul–Aug 2027; ~50–100 GPU-hours (CPU/bandwidth is the bottleneck, stated) |
