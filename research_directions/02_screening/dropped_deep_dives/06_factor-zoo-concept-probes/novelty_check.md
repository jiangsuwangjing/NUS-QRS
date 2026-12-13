# Novelty check — factor-zoo-concept-probes (Phase 4, 2026-12-12)

## Search log
Queries 1–9 are from the Phase 3 screening note (`02_screening/factor-zoo-concept-probes.md`, run 2026-12-12). Queries 10–17 are new and were run today for this deep dive.

| # | Date | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|---|
| 1 | 2026-12-12 (screening) | arXiv API | `("latent factor" OR "deep factor" OR autoencoder OR "stochastic discount factor") AND (interpretab*) AND (anomalies OR characteristics OR "factor zoo")` | 233 | 2602.20856 only |
| 2 | 2026-12-12 (screening) | arXiv API | `("sparse autoencoder" OR "concept bottleneck" OR "dictionary learning" OR "linear probe" OR probing) AND ("asset pricing" OR "stock returns" OR "factor model" OR q-fin)` | 59 | 2412.02605, 2610.39205, 2505.14420 (none label pricing factors) |
| 3 | 2026-12-12 (screening) | OpenAlex ≥2023 | `interpreting deep learning latent factors asset pricing known anomaly characteristics` | 4,241 | Interpretable ML for AP (E&S 2026); NeurIF; KAPM; C-IPCA |
| 4 | 2026-12-12 (screening) | OpenAlex ≥2025-06 | `what do machine learning return predictions load on anomalies factor zoo spanning interpretation` | 109 | Factor Zoo Meets the News Library; KAPM |
| 5 | 2026-12-12 (screening) | WebSearch-SSRN | KAPM / C-IPCA / KAN-PCA titles | 10 | 2611.41373, 2508.02253, 2603.28257 |
| 6 | 2026-12-12 (screening) | WebSearch | `deep learning asset pricing latent factors explained by known anomalies "factor zoo" decomposition ...` | 10 | 1805.01104; KAPM; survey 2403.06779 |
| 7 | 2026-12-12 (screening) | arXiv API, newest first | `(interpretability OR mechanistic OR probe OR "sparse autoencoder" OR concept) AND ("asset pricing" OR ...)` | 399 | KAPM; CAP-T 2611.19783 |
| 8 | 2026-12-12 (screening) | OpenAlex ≥2022 | `machine learning factors spanned by anomalies double-selection lasso taming factor zoo ...` | 28 | FGX; Bayesian factor zoo; ML portfolio zoo |
| 9 | 2026-12-12 (screening) | WebSearch-SSRN | `machine learning latent factors spanning test against "factor zoo" anomalies JKP 153 ...` | 10 | "Factors or Fake" (title only) |
| 10 | 2026-12-12 **new** | arXiv API, newest first | `("sparse autoencoder" OR concept OR probing OR dictionary) AND ("stochastic discount factor" OR "latent factors" OR "factor zoo" OR "asset pricing")` | — | **Did not run: HTTP 429** (arXiv was rate-limited by parallel jobs). Covered instead by #12–#13 (OpenAlex indexes arXiv) |
| 11 | 2026-12-12 **new, last 6 months** | OpenAlex ≥2026-06-01 | `decompose machine learning factors into known anomalies factor zoo attribution deep learning asset pricing` | 32 | Nothing on target. "Autoencoders for International Equity Markets" (SSRN 2026, Bo Yuan; no abstract indexed); "Is the cross-asset spillover network real?" (SSRN 2026) |
| 12 | 2026-12-12 **new, last 6 months** | OpenAlex ≥2026-06-01 | `interpretability latent factors autoencoder asset pricing anomalies explain` | 1,474 | KAPM (SSRN copy 10.2139/ssrn.7739758); VAE AP with economic restrictions (IREF 2026); Inferential theory for pricing errors with latent factors (MS 2026); none audits deep latents against the zoo |
| 13 | 2026-12-12 **new, last 6 months** | OpenAlex ≥2026-06-01 | `sparse dictionary learning factor zoo published anomalies machine learning stochastic discount factor` | 13 | Factor Zoo Meets the News Library; "From Factor Zoo to Factor Refinery" (review). No hit on target |
| 14 | 2026-12-12 **new** | OpenAlex ≥2024 | `concept bottleneck asset pricing` | 28,973 (noisy) | Information-bottleneck AP (2507.23218); Consensus-bottleneck AP (SSRN 5165817 / 2512.16251) |
| 15 | 2026-12-12 **new** | WebSearch | `"sparse autoencoder" OR "concept probing" deep asset pricing latent factors anomalies interpretability 2026` | 10 | 2610.39205 (SAE crypto; disclaims factor identity); 2505.06795 (RSAE commodities); 2408.02694; 1805.01104. No concept-probe audit |
| 16 | 2026-12-12 **new** | WebSearch (SSRN-targeted) | `site:papers.ssrn.com machine learning factors "known anomalies" decomposition what do deep factors capture 2026` | 10 | Large and Deep Factor Models (SSRN 6225778 / arXiv 2402.06635); 1805.01104; 1903.07677; KAPM. No hit on target |
| 17 | 2026-12-12 **new** | WebSearch | `deep learning asset pricing factors spanned by anomaly portfolios "Open Source Asset Pricing" latent factor interpretation 2026 arXiv` | 10 | 1805.01104, 2206.10014 (deep PLS), 2512.16251. No hit on target |

**Coverage.**
- Sources: arXiv API (screening), OpenAlex, WebSearch (general and SSRN-targeted), and the KAPM full-text PDF.
- New queries run successfully today: 7 (#11–#17); #10 failed with HTTP 429.
- Queries restricted to the last 6 months: #11, #12, #13 (and #7 from screening, sorted newest first).

## Citation traversal (2 closest)
**A. KAPM, arXiv 2611.41373 (posted 2026-11-30).**
- **Forward:** OpenAlex `cites` on W7241961565 (SSRN copy) and on the arXiv id returned 0 citing works, as expected 12 days after posting.
- **Backward:** read from the PDF reference list (~59 entries). It cites GKX 2020 and 2021, CPZ, FGX 2020, KNS 2018, Kelly & Xiu's survey, the two-quadrillion-models factor-zoo paper (JF 2023), glass-box ML (Bell et al. 2026), Avramov et al. 2023, Wang & Singh KAN-AE, and Lu–Spiegel–Zhang 2025. **None decomposes deep latents of other models onto the anomaly dictionary.**
- **Full text read for the delta:**
  - Theme attribution (Sec. VI, Fig. 5) uses *inner-layer spline-coefficient importance* of the 760 inputs, aggregated into the 13 JKP themes. This is input-side attribution of KAPM's own factors.
  - Fig. 4 runs 152 *separate* Fama–MacBeth regressions, adding KAPM3 next to one anomaly at a time.
  - Data: CRSP–Compustat via the JKP stock-level file, 1957–2023, excluding micro and nano caps (needs WRDS).

**B. C-IPCA, arXiv 2508.02253.**
- **Forward (OpenAlex, 4):** Econometric Reviews 2026 (simulation-based multiple testing); art-market DL (SSRN 2025); Sankhya A 2025 (variants of factor models); a conditional factor model for currency options. Nothing closer.
- **Backward (OpenAlex, 37):** FF93, FF5, GKX 2020, HXZ, Harvey–Liu–Zhu, McLean–Pontiff, Hou–Xue–Zhang 2020, KPS 2019 (IPCA), FGX 2020, KNS 2020, CPZ, Freyberger–Neuhierl–Weber, clustering references. No deep-model audit.

## Closest 3–5 papers
| Paper | What it does | What it lacks relative to this work |
|---|---|---|
| KAPM, arXiv 2611.41373 (2026) | Own KAN model; input-side theme shares; one-at-a-time anomaly FM tests | No model-agnostic audit, no joint sparse spanning, no rotation-invariant or selection-valid inference, no placebo null, no anticipation test, WRDS-only data |
| C-IPCA, arXiv 2508.02253 (2025) | Factor labels via characteristic-cluster restrictions in linear IPCA | Labels by construction; no audit of nonlinear deep models; clusters are characteristics, not anomaly portfolios |
| NeurIF, CIKM 2025 | Attention factor model with alignment penalties toward characteristics | Single model; alignment imposed in training; no dictionary or inference |
| FGX, JF 2020 | Double-selection test of one new factor against about 150 factors | Not applied to deep latents; no rotation issue; no unit probes or anticipation |
| Feng–He–Polson–Xu, arXiv 1805.01104 | Deep characteristic-sorted factors used to explain anomalies | Opposite direction: deep factors explain anomalies, not anomalies explaining deep factors |

## Verdict: NOVEL — novelty: medium
No work found audits *trained deep factor or SDF models from several architectures* against the published-anomaly dictionary with rotation-invariant, selection-valid inference, a placebo negative-control dictionary, or a publication-date anticipation test.

KAPM (Nov 2026) is the closest and confirms the topic is live. Its contribution is architecture-specific and input-side, so the delta stands, but scoop risk over 2027 is real.

**New threat papers found today:** none beyond KAPM. Two titles to watch, both not deep-read and so not threats on current evidence:
- "Autoencoders for International Equity Markets" (SSRN 2026, doi 10.2139/ssrn.7461560): may overlap with testbed T2.
- "Large and Deep Factor Models" (arXiv 2402.06635): separates characteristic discovery from the pricing rule.

**Public-data verdict:** survives without WRDS.
- OSAP's public release (CC-BY-4.0) provides long–short and decile portfolio returns, placebo portfolios and 209 firm-level signals. Only the CRSP-derived Price, Size and STreversal are withheld.
- JKP provides free factor and tercile-portfolio returns for 93 countries (CC BY-NC); JKP stock-level data are WRDS-only.
- The A-share Qlib-format data are Apache-2.0.
- US stock-level replication remains [WRDS].
