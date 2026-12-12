# Novelty check — 04 conformal-fdr-stock-selection (2026-12-12)

## Search log
Queries S1–S9 are from Phase 3 screening (`02_screening/conformal-fdr-stock-selection.md`). Queries N1–N9 are new and were run today. The arXiv API (export.arxiv.org) returned HTTP 429 all day, so today's arXiv coverage came from OpenAlex (which indexes arXiv DOIs), WebSearch and direct arxiv.org/html fetches.

| # | date | source | query | hits | relevant |
|---|---|---|---|---|---|
| S1 | screening | arXiv API | `("conformal selection" OR "conformalized selection" OR "conformal p-values") AND (stock OR financ* OR portfolio OR asset OR return)` | 5 | 0 finance |
| S2 | screening | arXiv API | conformal selection × (dependence OR time series OR online OR non-exchangeable), by date | 100 | 2611.26328; 2611.21509 |
| S3 | screening | OpenAlex ≥2023 | false discovery rate stock selection conformal prediction finite-sample guarantee | 301 | 1 (CAP) |
| S4 | screening | arXiv API | conformal selection × online/streaming/time series/mixing | 18 | 7 online-selection papers |
| S5 | screening | arXiv API | (conformal OR distribution-free) AND FDR AND (stock OR asset selection OR portfolio OR fund) | 0 | 0 |
| S6 | screening | OpenAlex ≥2025-06 | conformal selection online time series dependent data FDR | 2698 | 4 method papers |
| S7 | screening | WebSearch | conformal selection / p-values stock selection FDR factor dependence | 10 | 0 finance |
| S8 | screening | arXiv API | (conformal OR e-values OR e-BH) × (cross-sectional OR panel OR factor) × selection | 24 | 1 (e-BH closure) |
| S9 | screening | OpenAlex citers of 2210.01408 | finance terms among ~90 newest of 148 citers | — | 0 |
| N1 | today, **last 6 months** | OpenAlex from 2026-06-01 | conformal selection time series non-exchangeable groups false discovery rate e-values | 4441 | 2611.26328, ACS (JASA 2026), 2606.31954 (ITE). None handle time-ordered, non-exchangeable groups |
| N2 | today, **last 6 months** | OpenAlex from 2026-06-01 | false discovery rate stock selection machine learning predicted returns | 4597 | 0 (theses, an SSRN "False Confidence in ML Asset Pricing" not about selection FDR) |
| N3 | today | OpenAlex from 2025-01-01 | conformal prediction cross-sectional stock returns selection | 1230 | Manokhin SSRN 7757202 (panel CPD, Nov 2026); CA-GCP (intervals); Sanderink. No FDR selection |
| N4 | today | OpenAlex | "Selection from hierarchical data with conformal e-values" | — | Lee & Ren JASA 2026 (arXiv 2501.02514), read in full on arxiv.org/html. Hierarchical novelty detection (JKSS 2026) |
| N5 | today | WebSearch | conformal selection false discovery rate stock returns factor neutral 2026 | 10 | 0 combining the three; post-hoc CS 2604.11305; Kaya–Nguyen-type pdf |
| N6 | today | WebSearch | arXiv 2026 conformal selection non-exchangeable time series total variation FDR bound weighted e-values drift | 10 | 0 with a TV-type FDR bound; 2509.03297 (online, non-stationary non-nulls, mFDR) |
| N7 | today | WebSearch | "stock selection" "false discovery rate" conformal OR e-values long portfolio guarantee 2026 q-fin | 10 | Only fund-level FDR (2411.14016, BSW-type) and selection confidence sets (2510.14988) |
| N8 | today | OpenAlex `cites` | forward citations of Lee & Ren (W4406121800), all 13 | 13 | 0 finance; 0 time-ordered groups (conformal ordering 2610.40340, robust noisy selection 2607.22985, post-hoc e-variable TPAMI) |
| N9 | today | OpenAlex `cites`/`refs` | forward (0 citers yet) and backward (36 refs) of Sun et al. 2611.26328; backward (74 refs) of Lee & Ren | — | No finance; nearest non-exchangeability tools are Barber et al. 2023 and weighted conformal (known LR) |
| N10 | today | arXiv API | `all:conformal AND all:selection AND all:hierarchical` | — | **not run: HTTP 429** |

Sources used: arXiv API (screening), OpenAlex (screening + today), WebSearch (screening + today), arxiv.org/html full text (today), Crossref via `lit.py verify`. That is 4 sources and 19 queries; 9 run today, 2 restricted to the last 6 months.

## Citation traversal on the two closest papers
**Lee & Ren, Selection from Hierarchical Data with Conformal e-values (JASA 2026; arXiv 2501.02514)**
- Full text read today (v2, 23 Oct 2026). Assumption 1 is *hierarchical exchangeability*: groups are exchangeable, and observations within a group are exchangeable. Their App. D.4 simulates a group-level additive shock, which is equivalent to a market factor on a date. App. B.2 handles group-covariate shift only with a **known** likelihood ratio. The discussion names "time series" within- or between-group structure as open.
- Forward (13 citers, N8): none applies selection to finance, and none drops between-group exchangeability.
- Backward (74 refs): conformal/e-value foundations, Barber et al. 2023, weighted conformal (Tibshirani et al. 2019), cluster trials. No finance.

**Sun et al., Conformal Selection for Hierarchical Streaming Data (arXiv 2611.26328, Nov 2026)**
- Full text checked today. Assumption 1 again requires within-group *and* between-group exchangeability. The extensions cover covariate shift between calibration and screening, effect-related responses and new group arrivals. Applications are Beijing air quality and KIBA drug–target data.
- Forward: 0 citers yet. Backward (36): online FDR (LORD/SAFFRON/online e-BH), Lee & Ren, ACS, AAAI online CS. No finance.

## Closest 3–5 papers
| Paper | What it covers | What it does not cover (our delta) |
|---|---|---|
| Lee & Ren, JASA 2026 | Exact FDR selection with dates-as-groups if dates are exchangeable; arbitrary group shock | Time-ordered/drifting dates with unknown shift; factor-neutral null; finance; violation bound |
| Sun et al., arXiv 2611.26328 | Online hierarchical selection, e-values, feedback | Same exchangeability requirement; no finance |
| Jin & Candès, arXiv 2210.01408 / Biometrika 2025 (weighted) | Conformal BH selection; known-LR covariate shift | i.i.d. units; no factor dependence |
| Tu & Giesecke, arXiv 2605.17705 | Online conformal for non-exchangeable financial panels | Intervals/coverage, not selection FDR |
| Kaya & Nguyen, COPA 2025 | Conformal sets for stock selection | No FDR, no dependence |

## Change from screening
Screening treated factor-driven cross-sectional dependence as the core novelty. Today's full-text read of Lee & Ren shows that **with dates as groups, arbitrary common within-date shocks are already handled exactly under date exchangeability**. That part is therefore *not* novel. The novelty must come from:
1. **Time-ordered, non-exchangeable dates.** A weighted/mixing slack bound, which is Theorem 2 (target). This is open per Lee & Ren's own discussion.
2. **Reducing the needed exchangeability to a scalar, testable series** (the daily top-bucket losing-rate) via factor-neutral, median-centred outcomes (π₀ = ½ by construction).
3. **The first FDR-controlled stock-selection evaluation** with costs and regimes.

## Verdict: NOVEL — novelty: medium (leaning medium-low if Theorem 2 is not proven)
No paper found applies FDR-controlled conformal selection to stocks, and none handles time-ordered non-exchangeable groups with unknown drift. The exact exchangeable-date result is, however, a near-direct specialisation of Lee & Ren (JASA 2026). The groups behind that paper and Sun et al. publish monthly and have flagged the time-series case. **Scoop risk is high on the theory side.** The finance-specific design and evaluation are less likely to be pre-empted.
