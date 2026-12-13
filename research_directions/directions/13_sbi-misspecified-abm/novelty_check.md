# Novelty check — sbi-misspecified-abm (Phase 4, 2026-12-12/13)

**Claim being checked:**
- Market ABMs (Brock–Hommes, extended Chiarella, PGPS, ZI) are calibrated with **misspecification-robust SBI**: RNPE, preconditioned robust NPE, generalised-Bayes NPE and robust statistics, compared against NPE.
- The robust methods' **per-summary error/adjustment parameters** serve as a stylized-fact "misspecification fingerprint".
- That fingerprint is **validated against injected ground-truth misspecification**, then applied to real equity-index and crypto data, with held-out posterior predictive coverage and regime stability.

**Killer search:** a 2025–26 paper doing robust or misspecification-aware SBI on financial ABMs would be decisive. **None found.**

## Search log
Queries 1–9 are from Phase 3 screening (`02_screening/sbi-misspecified-abm.md`), summarised. Queries 10–22 were run today.

| # | date | source | query | hits | relevant |
|---|---|---|---|---|---|
| 1 | screening | arXiv API | ("simulation-based inference" OR NPE OR ABC OR likelihood-free) AND "agent-based" AND (financial OR market OR "order book") | 2 | 2602.15572 (labour ABM) |
| 2 | screening | arXiv API | (misspecification OR "model criticism" OR "posterior predictive") AND (agent-based OR order book OR market simulator) | 7 | 2305.15340 (epi ABM) |
| 3 | screening | OpenAlex ≥2023 | misspecification robust SBI ABM financial market calibration | 413 | Dyer JEDC 2024; Stillman ICAIF 2023 |
| 4 | screening | OpenAlex ≥2025-06 | Bayesian estimation ABM LOB posterior predictive real data | 275 | 2601.06920, 2407.16566 |
| 5 | screening | arXiv API (by date) | robust NPE / generalized Bayesian / misspecification AND SBI AND econ/finance | 1 | 0 |
| 6 | screening | WebSearch | ABM financial estimation misspecification PPC SBI real data 2025 2026 | 10 | 2601.06920, 2610.35442, 2311.11913 |
| 7 | screening | arXiv API (by date) | (misspecif*) AND (SBI OR neural likelihood/posterior OR ABC) | 69 | robust-SBI methods; none financial (full-text grep) |
| 8 | screening | arXiv API (by date) | calibration AND (market simulator OR Chiarella OR Brock-Hommes OR ZI) | 39 | 2504.00538 etc.; none misspecification |
| 9 | screening | WebSearch-SSRN | ABM estimation financial misspecification Bayesian Chiarella Brock Hommes | 10 | Platt 2019/2021 |
| 10 | **today** | WebSearch (extended) | robust simulation-based inference misspecification agent-based model financial market 2026 | 9 | 0 threats (MA-SBI 2606.16923, Tomaselli 2508.02404, 2509.03303, FMCPE: none on markets) |
| 11 | **today** | arXiv API (by date) | (misspecif* OR "model criticism" OR "posterior predictive" OR robust) AND (SBI OR NPE OR likelihood-free OR ABC) AND (agent-based OR order book OR financial OR market) | — | **did not run: HTTP 429** (retried 3× over ~10 min, last at query 22) |
| 12 | **today** | WebSearch (extended) | "posterior predictive" OR misspecification calibration LOB ABM NPE real data Chiarella | 9 | 2609.24012 (social simulator, see below); RoPE 2405.08719 |
| 13 | **today**, last 6 months | OpenAlex from 2026-06-01 | misspecification SBI agent-based financial market model robust posterior | 307 (top 15) | 0 (Oxford DPhil thesis "Let's say we are not sure" by Limmer, 2025: robust hedging GAN and filters, **no SBI/ABM**, read via OpenAlex abstract) |
| 14 | **today**, last 6 months | OpenAlex from 2025-06-01 | generalized Bayesian robust posterior ABM calibration financial market misspecified simulator | 16 | 0 (2509.03303: GVI on SIR/Sugarscape/Axtell, not markets) |
| 15 | **today** | OpenAlex from 2026-01-01 | NPE limit order book ABM real data posterior predictive | 1,635 (top 15) | 0 new (ANTR; persona MC 2606.29556; LOB generators) |
| 16 | **today**, last 6 months | OpenAlex from 2026-06-01 | misspecified simulator robust NPE model criticism | 71 (top 15) | methods only: NEE 2609.22563 (epi), RVNP 2509.05724, SPIN 2605.05652, QUT thesis |
| 17 | **today** | WebSearch (extended) | arxiv 2026 agent-based financial SBI model misspecification stylized facts robust NPE | 9 | 0 threats |
| 18 | **today** | WebSearch (extended) | ICAIF 2026 calibration agent-based market simulator NPE misspecification real data | 9 | 0 threats (ICAIF '26 causal-foundation impact paper 2610.12537 is a different task) |
| 19 | **today** | WebSearch (extended) | SBI misspecification Brock / heterogeneous agent / LOB / stylized facts 2026 robust PPC market data | 9 | 0 (FMCPE, MA-SBI, SPIN: benchmarks/physics) |
| 20 | **today** | WebSearch-SSRN | ABM financial market Bayesian estimation misspecification neural network posterior 2025 2026 | 10 | 0 (no SSRN hits; Platt, Dyer, Zhang-Li-Tang again) |
| 21 | **today** | WebFetch + PDF stream grep | QUT PhD thesis, Kelly 2026, "Robust Methods for SBI under Model Misspecification" (eprints.qut.edu.au/266874) | 1 | **not a threat**: 0 hits for market/stock/order/Brock/stylized; examples are toad movement, SIR, etc. |
| 22 | **today** | OpenAlex cites | forward cites of ANTR 2601.06920 (1), DF-NPE 2610.35442 (0), Kelly 2602.18004 (3) | 4 | 0 threats (EvoMarket; distance-learning ABC 2606.22981; biology; QUT thesis) |

**Sources used:** arXiv API (failed: 429, as noted in STATUS), OpenAlex search and citation graph, WebSearch (general, extended, SSRN-restricted), WebFetch (QUT eprints), arXiv HTML full text via `lit.py text`.

**Counts:** 13 new queries today, 4 of them restricted to the last 6 months (13, 14, 16, 22).

## Forward / backward traversal on the 2 closest papers
**Stillman et al., ICAIF 2023 (10.1145/3604237.3626881)**
- *Backward* (41 refs, OpenAlex):
  - SBI classics: APT, SNPE, MAF, *Frontier of SBI*.
  - Cannon et al. 2209.01845 (misspecification), cited but not acted on.
  - Market ABMs: PGPS, extended Chiarella (Majewski 2020; Gao 2022).
  - Get Real (ICAIF 2020), ABIDES.
  - No robust-SBI arm.
- *Forward* (12 citations):
  - 2609.24012: social-simulator adequacy.
  - LOB-ID 2608.13082, EvoMarket, MarS (ICLR 2025).
  - Right Place Right Time (ICAIF 2025).
  - Interpretable market simulation via OT (ICAIF 2025): descriptive OT distance to data, no posterior.
  - Two ICAIF 2026 papers (prediction-market crowd beliefs; cold-start "market decompression"): different tasks.
  - **No threat.**

**DF-NPE, Zhang/Li/Tang 2026 (2610.35442)**
- *Backward* (33 refs): RNPE (NeurIPS 2022), Schmitt et al. (detection), SBC, Trust Crisis, Brock–Hommes, BayesFlow-ABM (JEDC 2021), Grazzini et al. 2017, Wasserstein ABC. Robust SBI appears only in the future-work sentence.
- *Forward:* 0.
- Full text: "applications to market data would also require checks for simulator misspecification (Ward et al., 2022; Schmitt et al., 2024)". **The gap is confirmed as open by the closest authors (Oct 2026).**

**Dyer et al., JEDC 2024 (10.1016/j.jedc.2024.104827)**
- *Forward*, newest 25 of 99 citations: DF-NPE; Wasserstein-SMD ABM estimation (JEDC 2026, Brock–Hommes, point estimation); mixed-frequency SMM for a financial–macro ABM (JEBO 2026); 2609.24012; EvoMarket; epidemiology and biology NPE.
- **None does robust SBI on a market ABM.**

## Closest 3–5 papers
| Paper | Market ABM | Real data | Robust SBI | Per-summary diagnosis | Ground-truth validation of diagnosis | Gap left |
|---|---|---|---|---|---|---|
| Stillman et al. ICAIF 2023 | ✓ | ✓ (1 case) | ✗ | ✗ | ✗ | assumes correct model |
| DF-NPE 2610.35442 | ✓ (B–H) | ✗ | ✗ | ✗ | ✗ | names misspecification checks as future work |
| ANTR 2601.06920 | ✓ (B–H, PGPS) | ✓ fit | ✗ | ✗ | ✗ | fit, not validity |
| RNPE 2210.06564 (+ Kelly 2602.18004) | ✗ | ✗ | ✓ | ✓ | toy tasks only | never applied to markets; indeterminacy unquantified |
| Shao et al. 2609.24012 | ✗ (LLM social sim) | ✓ | ✗ | ✓ (PPC localisation) | ✗ | non-market, no robust arms |

## Verdict: NOVEL — novelty: medium
- **No killer exists.** A deep search across arXiv (via WebSearch and full text), OpenAlex, SSRN and ICAIF 2026 found no 2025–26 paper applying robust or misspecification-aware SBI to financial ABMs. The most recent ABM-SBI paper (Oct 2026) lists it as future work.
- **Why only medium:**
  - The estimators already exist.
  - Per-summary model criticism is RNPE's own pitch.
  - A per-statistic adequacy protocol already exists for a social simulator (2609.24012).
  - The defensible delta is therefore three things together:
    - (i) the first robust-SBI coverage audit on market ABMs with real data;
    - (ii) a ground-truth validation of fingerprint localisation, including RNPE's indeterminacy, with injected culprits;
    - (iii) a cross-family, cross-regime "which stylized fact fails" map.
- **New-threat watch:**
  - Zhang/Li/Tang (2601.07413, 2610.35442) and Peng Yang's group (2601.06920, 2504.00538) publish ABM-SBI every few months.
  - Shao et al. could extend their protocol to markets.
  - **Mitigation:** release a preprint of the synthetic study by ~month 4.

**Post-review addendum (2026-12-13).** The Phase 5 reviewer's independent search (13 queries) found no killer. Three verified papers were added: the Kelly et al. 2025 review 2503.12315, which says misspecification benchmarks are missing; Schmitt et al. 2406.03154; and Wang–Evans–Nott 2504.09475. Two corrections follow:
- PRNPE (2602.18004) shares RNPE's spike-and-slab mechanism. The Γ_j parameters belong to RSNL (2301.13368).
- Per-summary criticism is RNPE's own selling point.

Verdict narrowed: **novelty: medium-low to medium**. It rests on the ground-truth localisation benchmark across mechanisms, plus the market domain.
