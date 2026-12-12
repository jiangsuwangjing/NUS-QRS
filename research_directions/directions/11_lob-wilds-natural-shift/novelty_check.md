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
