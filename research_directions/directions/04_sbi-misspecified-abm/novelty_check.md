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

## Phase 7 citation audit
Run 2026-12-13. DOIs via `lit.py verify` (Crossref; one via OpenAlex). arXiv ids: the API returned 429 (a `lit.py verify` batch hung on retries and was stopped), so every id was **verified via its abs page** (`citation_title` / `citation_author` / `citation_date` meta tags). Venue notes were checked against the arXiv comments field or the venue page. Status OK = title, authors and year match the claims in all five files.

| id | status | fix |
|---|---|---|
| 1705.03233 Ntakaris FI-2010 | OK (abs page) | — |
| 1708.01974 Frazier–Robert–Rousseau | OK (abs page) | — |
| 1804.06788 Talts SBC | OK (abs page) | — |
| 1902.05938 Platt | OK (abs page) | — |
| 2110.06581 Hermans Trust Crisis | OK (abs page; comment "TMLR version") | — |
| 2112.08866 Schmitt (GCPR) | OK (abs page); GCPR venue confirmed via Crossref doi 10.1007/978-3-031-54605-1_35 (LNCS, 2024 issue) | DOI added to bib |
| 2208.14207 Gao Chiarella | OK (abs page) | — |
| 2209.01845 Cannon | OK (abs page) | — |
| 2210.06564 RNPE | OK (abs page; "Accepted at NeurIPS 2022") | — |
| 2301.13368 RSNL | OK (abs page) | — |
| 2305.15208 Gao ACE | OK (abs page) | — |
| 2305.15340 Quera-Bofarull | OK (abs page) | — |
| 2305.15871 Huang robust stats | OK (abs page; "Published at NeurIPS 2023") | — |
| 2311.11913 Stillman | OK (abs page + DOI 10.1145/3604237.3626881) | none (Crossref spells "Dingqui", arXiv "Dingqiu"; bib keeps arXiv spelling) |
| 2405.08719 RoPE | OK (abs page) | — |
| 2406.03154 Schmitt extended | OK (abs page) | — |
| 2407.16566 Wang non-identifiability | OK (abs page) | — |
| 2409.07486 MarS | OK (abs page; comment "ICLR 2025") | — |
| 2411.17337 sbi reloaded | OK (abs page) | — |
| 2412.15100 Anau Montel | OK (abs page) | — |
| 2503.12315 Kelly review | OK (abs page) | — |
| 2504.00538 Yang HF calibration | OK (abs page) | — |
| 2504.09475 Wang–Evans–Nott | OK (abs page; arXiv lists first author as "Yuyan, Wang") | — |
| 2508.02404 Tomaselli | OK (abs page) | — |
| 2509.03303 Quera-Bofarull AD | OK (abs page) | — |
| 2509.05724 RVNP | OK (abs page; "Accepted to NeurIPS 2026") | — |
| 2509.23385 FMCPE | OK (abs page); ICML 2026 confirmed on icml.cc/virtual/2026 paper search | — |
| 2510.22206 Right Place Right Time | OK (abs page; "accepted to ICAIF 2025") | — |
| 2601.06920 ANTR | OK (abs page) | — |
| 2601.07413 Zhang adapting NPE | OK (abs page) | — |
| 2601.22367 GB-NPE | OK (abs page; "Accepted at ICML 2026") | — |
| 2602.09161 Khoo | OK (abs page) | — |
| 2602.15572 Lopes Alves labour ABM | OK (abs page) | — |
| 2602.18004 PRNPE | OK (abs page) | — |
| 2605.05652 SPIN | OK (abs page) | — |
| 2606.16923 MA-SBI | OK (abs page) | — |
| 2606.22981 Wang–Nott distance | OK (abs page) | — |
| 2606.29556 Persona MC | OK (abs page) | — |
| 2608.13082 LOB-ID | OK (abs page) | — |
| 2609.22563 NEE | OK (abs page) | — |
| 2609.24012 Shao et al. | OK (abs page) | — |
| 2609.36950 Zaballa diffusion SBI | OK (abs page) | — |
| 2610.12537 Thumm impact | OK (abs page) | — |
| 2610.35442 DF-NPE | OK (abs page) | — |
| 2606.17098 Akbari (new, Phase 7) | OK (abs page) | added to bib |
| doi 10.1016/S0165-1889(98)00011-6 Brock–Hommes | OK | — |
| doi 10.1016/j.jebo.2026.107658 Kukačka–Zila | OK | — |
| doi 10.1016/j.jedc.2014.10.006 Grazzini SMD | OK | — |
| doi 10.1016/j.jedc.2017.01.014 Grazzini Bayesian | OK | — |
| doi 10.1016/j.jedc.2019.103791 Majewski Chiarella | OK | — |
| doi 10.1016/j.jedc.2021.104082 Shiono | OK | — |
| doi 10.1016/j.jedc.2024.104827 Dyer | OK | — |
| doi 10.1016/j.jedc.2026.105444 Manzan–Wang | OK (Crossref year 2027; bib already notes it) | — |
| doi 10.1016/j.simpat.2026.103351 EvoMarket | OK | — |
| doi 10.1080/713665670 Cont | OK | — |
| doi 10.1111/rssb.12312 Bernton | OK | — |
| doi 10.1145/3383455.3422561 Get Real | OK | — |
| doi 10.1145/3604237.3626857 Dyer gradient | OK | — |
| doi 10.1145/3768292.3770338 Hashimoto–Izumi | OK | — |
| doi 10.1209/epl/i2006-10139-0 Preis PGPS | OK | — |
| doi 10.18564/jasss.6393 Renzini (review.md only) | OK | — |
| doi 10.5204/thesis.eprints.266874 Kelly thesis | OK (Crossref, no year; 2026 from QUT eprints) | — |
| doi 10.5287/ora-koqbarkqn Limmer thesis | OK (OpenAlex) | — |
| https://data.binance.vision | 200 | — |
| https://fred.stlouisfed.org/series/SP500 | connection failed from this host (curl 000/exit 56, twice); reviewer opened it 2026-12-13 | none; Yahoo is the main source anyway |
| Yahoo chart API ^GSPC, ^NDX, ^RUT, ^STOXX50E, ^N225 | all 200 (^NDX from 1985, ^N225 from 1984) | proposal's [unverified] tag on extra indices removed |
| github sbi-dev/sbi, danielward27/rnpe, huangdaolang/robust-sbi | 200; licences Apache-2.0 / MIT / MIT (GitHub API) | licences added to proposal Data |

**Counts:** 65 checked (44 arXiv ids, 19 DOIs, plus 1 new DOI for the GCPR version and 1 new arXiv id); URLs: 10 checked. 0 failed and 0 removed. 3 fixes: GCPR DOI added to bib; [unverified] index tag removed after the check; licences added to Data. The MarS venue (ICLR 2025) is confirmed by its arXiv comment. Remaining [unverified] text in review.md (RSNL run time) is a compute estimate, not a citation, and is not used as evidence.

## Phase 7 novelty re-check
Window: 2026-06-13 → 2026-12-13. The arXiv API returned 429, so arXiv queries used the arxiv.org advanced-search listing (all fields, submitted-date range, cross-lists included, newest first).

| # | source | query | hits | relevant |
|---|---|---|---|---|
| P7-1 | arXiv listing, last 6 months | misspecification "simulation-based inference" agent-based | 0 | — |
| P7-2 | arXiv listing, last 6 months | misspecification simulation-based inference | 50+ (first page read) | known: 2609.36950, 2609.22563, 2606.16923. New adjacent: **2606.17098** (Akbari, X-ray spectra): a misspecification *detection* benchmark with injected families, AUC per spectrum, PPC/importance-sampling/evidence checks. Astrophysics, per-observation detection, no per-summary localisation, no robust-SBI arms, no market. **Not a threat**, but useful precedent for "detection benchmark with injected families". Also 2610.35311 (TD calibration of black-box simulators under misspecification): parameter-calibration theory, no diagnostics. |
| P7-3 | arXiv listing, last 6 months | agent-based market calibration posterior | 2 | 0 (LLM forecasting; buying agents) |
| P7-4 | arXiv listing, last 6 months | misspecification summary statistics localisation robust neural posterior | 0 | — |
| P7-5 | arXiv listing, last 6 months | agent-based model simulation-based inference financial | 1 | 0 (2611.18613: LLM-agent market simulator, no SBI) |
| P7-6 | arXiv listing, last 6 months | robust neural posterior estimation misspecified | 2 | 0 new (2509.05724 known) |
| P7-7 | arXiv listing, last 6 months | stylized facts simulator calibration misspecification | 0 | — |
| P7-8 | OpenAlex from 2026-06-13 | misspecification simulation-based inference agent-based market model per-summary diagnostic benchmark | 117 (top 15) | 0 (HANK benchmark, Cournot ABM causal estimators, others off-topic) |

**Verdict: unchanged, NOVEL — novelty medium-low to medium.** No paper from the last 6 months runs robust SBI on market ABMs or benchmarks per-summary localisation against ground-truth labels. The only new adjacent work, 2606.17098, benchmarks *whether* misspecification is detectable in X-ray spectra (per observation), not *which* summary is at fault, and has no market or robust-SBI arms. It can be cited in Gap as a detection-benchmark precedent outside finance.

## Phase 7 format check
| # | criterion | result | reason |
|---|---|---|---|
| 1 | Template, ≤2,800 words, Scores with weighted total | **pass** | All 12 template headings plus pitch/area/contribution/venues present; 2,799 words (`wc -w`) after trimming two notes (was 2,800, then 2,825 after the licence line); Scores table has the weighted total 25.0/37.5. |
| 2 | ≥15 annotated, verified papers incl. closest 3–5 | **pass** | ~46 annotated entries across 6 sections; closest marked [closest]; all verified in the audit above. |
| 3 | ≥8 queries, ≥3 sources, ≥2 last-6-months, traversal on 2 closest, comparison table, verdict | **pass** | 22 Phase 4 queries + 8 Phase 7 queries over arXiv, OpenAlex, WebSearch/SSRN, citation graph; 4 + 8 last-6-months; forward/backward on Stillman and DF-NPE (plus Dyer); closest-papers table; verdict. |
| 4 | Every dataset link opened; cost and licence stated; WRDS flagged | **pass** | Yahoo (5 tickers) and Binance returned 200 today; FRED opened by the reviewer on 2026-12-13 (unreachable from this host today); cost (free), licences and "no [WRDS]" now stated in Data. |
| 5 | All citations pass verification; no [unverified] used as evidence | **pass** | 65/65 ids and DOIs verified; the only [unverified] left is a compute estimate in review.md. |
| 6 | Fresh review.md with Author response covering every required change | **pass** | All 3 ranked required changes (and each novelty/evaluation/feasibility point) have an "Accepted" response with the edit made. |
| 7 | Timeline reaches a first submittable result for 2027 on one consumer GPU | **pass** | First AUROC table by M3; ICAIF 2027 (~Aug) submission in M7; ~1,000 CPU-h plus hours of GPU for flows. |
