# Novelty check — arb-free-conformal-iv (Phase 4, 2026-12-12)

**Claim checked (screening version):** conformal prediction sets of IV/call-price surfaces in which every member is statically arbitrage-free. The set is a conformal tube intersected with the no-arbitrage polytope, and it keeps coverage.

**Phase 4 finding:** **this core claim is TAKEN**.
- The paper: Herlau & Herlau, *Arbitrage-Free Conformal Prediction Sets and Scenarios for Option Surfaces*, ACM ICAIF 2026, published 13 Nov 2026, [doi:10.1145/3858063.3858754](https://doi.org/10.1145/3858063.3858754).
- Found by today's OpenAlex query 14 below.
- Phase 3 screening ran 12 queries and did not see it; it was probably not yet indexed.

**Residual claim checked:** a conformal guarantee for *observable* next-day quotes that are:
- interval-valued (bid–ask);
- possibly mutually arbitrage-inconsistent;
- observed on a changing strike set;
- with per-strike LP envelopes for illiquid quotes.

## Search log
Queries 1–12 are from Phase 3 screening (`02_screening/arb-free-conformal-iv.md`), summarised. Queries 13–22 were run today.

| # | date | source | query | hits | relevant |
|---|---|---|---|---|---|
| 1 | screening | arXiv API | (conformal OR distribution-free) AND (implied volatility OR option pric* OR volatility surface) | 7 | 0 |
| 2 | screening | arXiv API (by date) | conformal AND (implied volatility OR option OR derivatives) AND cat:q-fin.* | 16 | 0 for IV |
| 3 | screening | arXiv API | conformal AND (shape constraint* OR monotone OR convex OR structured prediction sets) | 1083 (top 25) | 3 ML tools |
| 4 | screening | arXiv API (by date) | conformal AND (functional data OR simultaneous band* OR surface*) AND (constraint* OR no-arbitrage) | 139 | 0 |
| 5 | screening | arXiv API | "conformal prediction" AND (shape constraint* OR monotonicity OR feasible set OR projection) | 77 | 2 (2605.12668, 2411.13479) |
| 6 | screening | OpenAlex ≥2023 | conformal prediction implied volatility surface uncertainty arbitrage-free | 131 | 4 (Cañete PMLR 2023; others context) |
| 7 | screening | OpenAlex ≥2025-06 | uncertainty quantification IV surface neural network prediction intervals | 721 | 5 (repair risk, 2607.29220, …) |
| 8 | screening | Semantic Scholar | conformal prediction implied volatility surface no-arbitrage | 14 | 0 conformal |
| 9 | screening | arXiv API (by date) | (implied volatility OR volatility surface) AND (uncertainty OR prediction interval* OR coverage) | 28 | 5 |
| 10 | screening | WebSearch | conformal option pricing IV arbitrage prediction intervals SSRN/arXiv 2025 2026 | 10 | 0 |
| 11 | screening | arXiv API | "conformal prediction" AND (polytope OR linear constraints OR hard constraints) | 59 | 2 |
| 12 | screening | OpenAlex ≥2024 | conformal bands yield curve/term structure/option surface shape constraints | many | 0 |
| 13 | **today** | arXiv API (by date) | `all:conformal AND (all:"implied volatility" OR all:"option prices" OR all:"volatility surface" OR all:"no-arbitrage")` | — | **did not run: HTTP 429** (arXiv rate limit under parallel subagents) |
| 14 | **today**, last 6 months | OpenAlex from 2026-06-01 | conformal prediction implied volatility surface arbitrage-free prediction set | 146 (top 15) | **1 KILLER: ArbCal, ICAIF 2026 (doi:10.1145/3858063.3858754)**; context: arbitrage-constrained denoising (JMFRM 2026), SPX-VIX neural operator 2511.06451 |
| 15 | **today**, last 6 months | OpenAlex from 2026-06-01 | conformal prediction option prices bid-ask noisy quotes arbitrage coverage | 13 | 0 (all off-topic) |
| 16 | **today**, last 6 months | OpenAlex from 2026-06-12 | uncertainty quantification option implied volatility surface calibration coverage distribution-free | 1572 (top 12) | 0 new (repair risk ICAIF 2026; 2605.24031 reconstruction; crisis-aware VAE) |
| 17 | **today** | Semantic Scholar | conformal prediction option surface arbitrage | — | **did not run: S2 HTTP 429** |
| 18 | **today** | WebSearch | "ArbCal" arbitrage-free conformal prediction sets option surfaces Herlau | 10 | 0 (search engine has not indexed ArbCal; surfaced SANOS 2601.11209, Chebyshev bid–ask fit 2512.01967, 2604.03499) |
| 19 | **today** | WebSearch | conformal prediction implied volatility surface no-arbitrage 2026 arXiv prediction set bid-ask | 10 | 0 conformal; bid–ask-consistent fitting 2512.01967 |
| 20 | **today** | WebSearch | conformal prediction interval-valued targets / interval-censored / set-valued response coverage 2026 | 10 | 1 tool: **Liu, de Paula, Tamer 2501.10117** (interval outcomes, scalar) |
| 21 | **today** | OpenAlex `cites` | forward citations of Bastos, *Conformal prediction of option prices* (ESWA 2024), 23 citers | 23 | 1 (ArbCal again); rest off-topic (block-conformal variance proxy, Comp. Econ. 2026) |
| 22 | **today** | OpenAlex `cites` | forward citations of Liu–de Paula–Tamer 2501.10117 | 6 | 0 function-valued or finance (fuzzy responses, clipped outcomes 2607.20736, competing risks 2610.08602) |

Sources used: arXiv API (failed today), OpenAlex search and citations, Crossref (verify), Semantic Scholar (failed today), and WebSearch. That makes three or more working sources. Queries 14, 15 and 16 are restricted to the last 6 months.

## Citation traversal
**1. ArbCal (doi:10.1145/3858063.3858754)**
- **Backward (24, OpenAlex):**
  - conformal: Angelopoulos & Bates (FnT 2023); distributional CP (PNAS 2021); copula CP for multi-target regression (2021); online monotone CP 2605.12668;
  - option conformal: Bastos (ESWA 2024);
  - no-arbitrage: Carr–Madan 2005; Davis–Hobson 2007; Aït-Sahalia–Duarte 2003; Fengler 2009; Gatheral–Jacquier 2014; "Prices of State-Contingent Claims Implicit in Option Prices" (J. Business 1978); "The Relationship Between Put and Call Option Prices" (J. Finance 1969);
  - generative: VolGAN, arbitrage-free VAE, GAN smoothing (ICAIF 2025);
  - backtesting: "Evaluating Interval Forecasts" (IER 1998), "Techniques for Verifying the Accuracy of Risk Measurement Models" (J. Derivatives 1995), "Evaluating Density Forecasts…" (IER 1998), "Testing Density Forecasts…" (JBES 2001). These are titles from OpenAlex; author names were not checked;
  - other: a well-conditioned covariance shrinkage estimator (JMVA 2003); Boyd–Vandenberghe.
- **Notable absences in the reference list:** Cohen–Reisinger–Wang (*Detecting and Repairing Arbitrage in Traded Option Prices*) is **not** cited, and neither is any interval-outcome conformal work (Liu–de Paula–Tamer). This weakly suggests that bid–ask/inconsistent targets are *not* the paper's focus. Davis–Hobson is cited, though, so they may treat quote ranges **[unverified]**.
- **Forward:** 0 citers (published four weeks ago).
- **Full text:** `dl.acm.org/doi/pdf/…` returned HTTP 403 to WebFetch, so it was **not read**. Reading it is the go/no-go task for the lead.

**2. Quantifying Repair Risk in Crypto Option Surfaces (arXiv 2611.00958 / doi:10.1145/3858063.3858699)**
- **Backward:** from screening (22 refs), including Cohen–Reisinger–Wang, Aït-Sahalia–Duarte, Davis–Hobson, SVI, Operator Deep Smoothing, and Zhong & Wu 2604.03499. No conformal work.
- **Full-text regex today** (conformal | future work | forecast | coverage):
  - It evaluates "median next-day pair coverage", which is quote-availability coverage, not conformal coverage.
  - It includes an NN-Proj forecaster projected into 𝒜.
  - It recommends validating "dispersion in Greeks and hedge quantities across matched repairs".
  - No conformal sets.
- **Forward:** 0 citers.

**Extra hop:** forward citations of Liu–de Paula–Tamer (query 22) show no function-valued or shape-constrained extension.

## Closest 3–5 papers
| Dimension | ArbCal (ICAIF 2026) | Repair Risk (ICAIF 2026) | Bastos (ESWA 2024) | Liu–de Paula–Tamer (2501.10117) | Hao & Ji (2607.29220) |
|---|---|---|---|---|---|
| Conformal / finite-sample guarantee | yes (+ACI) | no | yes | yes | no |
| Joint surface set, all members arbitrage-free | **yes** | same-day repair set | no | n/a | no |
| Target = bid–ask intervals | not in abstract [unverified] | yes (same-day) | no | yes (scalar) | no |
| Inconsistent (arbitrage-violating) targets | not in abstract [unverified] | yes, via repair | no | n/a | no |
| Changing/partial quote set | not in abstract [unverified] | yes | n/a | n/a | grid only |
| Per-strike envelopes / illiquid quotes | unknown | Greeks dispersion | per option | n/a | no |
| Market | SPX 2018–2023 | Deribit | option data [unverified which] | non-finance | CSI 300 |

## Verdict
- **Screening claim:** **TAKEN** by ArbCal (ICAIF 2026). The projection-restricted conformal ball with a coverage-preservation proof and ACI is exactly the screening's core construction, and it is on SPX.
- **Residual claim** (interval-valued, inconsistent, partially observed quote targets plus LP envelopes, on Deribit): **novelty: low–medium, conditional**.
  - It is new only if ArbCal's body does not already define coverage against bid–ask quotes.
  - Even if new, reviewers may see it as an incremental extension of ArbCal plus Liu–de Paula–Tamer.
- **Recommendation:** **demote, likely drop.** Keep it only if a read of the ArbCal PDF shows (a) its target is a fitted/mid surface on a fixed grid and (b) it does not handle inconsistent or partial quotes. If kept, frame it as "conformal prediction with interval-valued, partially observed function outcomes under polyhedral constraints". The interval-outcome identified-set theory and partial observation must carry the paper. Log ArbCal in `02_screening/rejected.md` as the TAKEN reason for the screening version.
