# Is It Already in the Zoo? Concept-Completeness Audits of Deep Asset-Pricing Factors, With a Public-Data Route

**One-line pitch:** Treat the roughly 200 published anomaly portfolios as a ground-truth concept dictionary. Measure, with rotation-invariant and selection-valid inference, how much of what deep factor and SDF models learn is "already in the zoo". Then test whether models that see only pre-publication information anticipated anomalies published later.

**Area(s):** Return prediction and empirical asset pricing (primary); interpretable ML and statistics (secondary).
**Contribution type:** (c) principled transfer from another ML field (concept probes and sparse dictionary attribution from mechanistic interpretability); (g) cross-disciplinary bridge. Secondary: (e) a selection-valid, rotation-invariant completeness statistic.

**Target venues + 2027 deadlines:**
- **CIKM 2027, full papers (main target).** CIKM 2026 had full papers due May 23, 2026 and abstracts due May 16, 2026 (official CIKM 2026 call checked 2026-12-12). 2027 TBA, expect ~late May 2027. CIKM published NeurIF, the closest CS-venue interpretable factor model.
- **ACM ICAIF 2027 (safe option).** ICAIF 2026 papers were due August 9, 2026 after a one-week extension (mailing-list announcement; the official site returned no dates when fetched). 2027 TBA, expect ~early August 2027.
- **KDD 2028 Research Track, cycle 1 (stretch).** KDD 2027's second-cycle deadline was checked on the official site: abstracts due January 18, 2027 and papers due January 25, 2027. That is too early for this project. KDD 2027's first cycle closed in July 2026, so the next realistic KDD slot is the cycle-1 deadline in ~late July 2027 (TBA).
- **IJCAI 2027:** abstracts due January 4, 2027 and full papers due January 11, 2027 (official site checked 2026-12-12). Too early; not a target.

## Problem & motivation
Deep asset-pricing models now report striking out-of-sample Sharpe ratios. Examples are the conditional autoencoder (Gu, Kelly & Xiu, 2021), the GAN-based deep SDF (Chen, Pelger & Zhu, 2024), transformer SDFs (Kelly et al., NBER w33351; CAP-T, arXiv 2611.19783) and KAN-based models (arXiv 2408.02694; KAPM, arXiv 2611.41373). These latent factors are usually presented as *new* sources of priced risk or mispricing.

Finance has a ready-made catalogue of what is already known: about 212 replicated anomaly signals in the Chen–Zimmermann Open Source Asset Pricing (OSAP) library and 153 factors in 93 countries in the Jensen–Kelly–Pedersen (JKP) data. Each item comes with a publication date and a theme.

**Finance question.** Are deep factors new economics, or a nonlinear re-packaging of published anomalies? The answer matters for three things:
- the "factor zoo" debate, because a deep model that only re-discovers the zoo adds no new risk dimension;
- post-publication decay, because if deep factors load on anomalies that decayed after publication, their out-of-sample performance should decay too;
- practice, because an investor cannot tell whether a deep model's alpha survives once the known factors are hedged out.

**ML question.** Mechanistic interpretability (sparse autoencoders, linear probes, TCAV-style concept vectors) has no ground-truth concepts in its usual LLM setting, so "completeness" of an explanation cannot be scored. Finance supplies a rare *ground-truth concept dictionary*: dated, curated, and with a known economic theme. This makes it a test bed where concept-completeness metrics can be validated. Placebo signals act as negative controls, and publication dates allow "concept anticipation" tests.

## Gap in the literature
- **KAPM (Liu, Wang, Xu & Zhang, arXiv 2611.41373, Nov 2026).** This is the main threat; its PDF was read on 2026-12-12.
  - It estimates its own interpretable-by-design two-layer KAN on JKP stock-level data (CRSP–Compustat, 1957–2023, 152 anomalies).
  - It attributes each of its three synthetic factors to the 13 JKP themes, using *input-side* spline-coefficient importance (its Figure 5: largest theme share about 13%).
  - It compares KAPM3 with each of the 152 anomaly factors *one at a time* in Fama–MacBeth regressions (its Figure 4).
  - It does **not** decompose other models' latents. It has no *joint* sparse spanning of factor returns on the dictionary, no selection-valid inference, no rotation-invariant measure, no placebo or negative-control dictionary, no unit- or head-level probes, no publication-date ("anticipation") analysis, and no public-data route.
- **C-IPCA (Jiao, Zhou, Zhu & Zhu, arXiv 2508.02253)** and **NeurIF (Uddin, CIKM 2025)** make factors interpretable *by restriction during training*. They do not audit already-trained deep models.
- **Feng, He, Polson & Xu (arXiv 1805.01104)** go the other way: they use deep factors to explain anomalies.
- **Feng, Giglio & Xiu (JF 2020)** test one hand-made factor against about 150 factors with double-selection LASSO. They never consider deep latents, rotation non-identification, or many factors from one model.
- **Kozak, Nagel & Santosh (JF 2018)** relate principal components of anomaly portfolios to the SDF. This is the linear ancestor of the idea, with no deep models.
- **Bottleneck models (arXiv 2512.16251, arXiv 2507.23218)** and **interpretable ML for asset pricing (Econometrics & Statistics 2026)** explain at the level of features or characteristic sensitivities, not with a factor dictionary.

**Missing piece:** a model-agnostic audit that answers, with valid inference, three questions:
1. What fraction of the priced subspace of a trained deep model lies in the span of published anomalies?
2. Which anomalies, and which themes, account for it?
3. Is the remainder priced, robust out of sample, and robust after publication?

No paper found today also asks whether a model trained without later-published signals *anticipates* them.

## Proposed approach
**Objects.** A trained model *m* produces K latent factor returns F_t ∈ ℝ^K, or an SDF-weight portfolio return f^SDF_t, and internal activations h_{i,t} ∈ ℝ^H for each asset *i*. The dictionary is D_t ∈ ℝ^J, the long–short anomaly returns with J ≈ 150–212. Each atom *j* has a publication date τ_j and a theme g(j). The placebo dictionary P_t contains OSAP's placebo signals, which did not replicate, plus random characteristic sorts.

**1. Rotation-invariant completeness (output side).** Latent factors are identified only up to rotation, so per-factor labels are meaningless without fixing a rotation. The primary statistic is therefore subspace-level: the *concept-completeness* of model *m* under a sparsity budget s,

  CC_m(s) = max over S ⊂ {1..J}, |S| ≤ s, of the out-of-sample R² from projecting the span of F onto span(D_S),

computed as the sum of squared canonical correlations divided by K. It is estimated with group-sparse multi-response regression of F on D, which is invariant to rotations of F. It is reported as a curve over s, with the analogous curve for P as the negative control. Pricing-weighted completeness uses the SDF portfolio alone:
- the out-of-sample R² of f^SDF on D_S;
- the alpha and Sharpe ratio of the residual (orthogonalised) SDF portfolio, with HAC t-statistics.

**2. Selection-valid attribution.**
- Stability selection over dictionary atoms (block-bootstrap subsamples to respect serial dependence), with per-family error control.
- FGX-style double selection to test whether the residual f^SDF − Π_{D_S} f^SDF carries a significant risk price.
- Per-factor labels only after a sparse rotation, using varimax or the rotation that minimises the ℓ1 dictionary code. Each label carries a seed-stability score, the fraction of 10 training seeds that recover the same atom.

**3. Concept probes (input and representation side).**
- For each hidden unit, attention head or KAN inner function, fit cross-sectional ridge or lasso probes from the 209 public OSAP firm-level signals to the activation, month by month.
- Report the probe R², the top concepts, and a *concept-completeness gap*: the activation variance that is not explained by any dictionary signal, but that does predict returns.
- A TCAV-style directional test checks whether moving a signal along its anomaly direction moves the SDF weight in the published sign.

**4. Anticipation test (the new finance question).**
- Train every model using only inputs available *and published* before year T. Input signals are restricted to those with τ_j < T, for example the 94 Gu–Kelly–Xiu-era signals as of 2016.
- Then ask whether span(F^(T)) explains the post-T returns of anomalies published *after* T.
- Benchmark against linear IPCA and RP-PCA on the same inputs. Calibrate the null with the placebo dictionary and with time-shifted atoms.
- This connects to McLean–Pontiff publication decay: a positive anticipation share means deep models "knew" some later anomalies before publication.

**Models audited (5–6, from public code or re-implementation):** IPCA (linear reference), conditional autoencoder CA1–CA3, CPZ GAN-SDF, a small cross-asset-attention transformer SDF ("AIPM-lite"), KAN autoencoder, and a FactorVAE-style VAE.

## Why this should work
- Many anomalies are highly correlated and cluster into about 13 themes. Linear reductions such as KNS 2018 and RP-PCA already explain a large share of anomaly returns with a few PCs. Deep factors trained on the same characteristics should therefore lie largely in the dictionary span. *How much*, and what the residual does, is the open empirical question.
- KAPM's input-side analysis finds factors "draw on information from a broad range of anomaly themes". This is consistent with a high but diffuse completeness score that an output-side audit can quantify jointly.
- The placebo dictionary gives a built-in null. If CC(D) ≫ CC(P) at equal sparsity, the measure tracks real concepts and not dimensionality. This is exactly the validation interpretability lacks in LLMs.
- Compute is small: monthly panels, models of 10⁴–10⁶ parameters, and regressions on CPU.

## Novelty delta
| | Audits *other* trained deep models | Joint sparse spanning on full anomaly dictionary | Selection-valid, rotation-invariant inference | Unit- or head-level concept probes | Placebo negative-control dictionary | Publication-date anticipation test | Public-data route |
|---|---|---|---|---|---|---|---|
| KAPM (arXiv 2611.41373) | No (own KAN) | No (one-at-a-time FM; input-importance themes) | No | Partial (spline importance) | No | No | No (JKP stock-level via WRDS) |
| C-IPCA (arXiv 2508.02253) | No | No (cluster restriction) | Partial | No | No | No | No |
| NeurIF (CIKM 2025) | No | No (training penalty) | No | No | No | No | n/a |
| FGX "Taming the Factor Zoo" (JF 2020) | No (hand-made factors) | Yes (about 150 factors) | Yes (double selection), not rotation-aware | No | No | No | No |
| Feng–He–Polson–Xu (arXiv 1805.01104) | No (deep factors explain anomalies) | No | No | No | No | No | No |
| **This work** | **Yes, 5–6 architectures** | **Yes** | **Yes** | **Yes** | **Yes (OSAP placebos)** | **Yes** | **Yes (3 public testbeds)** |

**Novelty: medium.** The building blocks exist: spanning tests, double selection, probes. The combination, the rotation-invariant framing, the negative-control dictionary and the anticipation test are new.

## Data
All links checked 2026-12-12 with `curl -sIL` (HTTP 200 unless stated).

**Key finding: the direction survives without WRDS, but stock-level US returns are not public.** In OSAP's public firm-level file, the only return-derived signals (`Price`, `Size`, `STreversal` = −return) are explicitly withheld and need WRDS (`openassetpricing` package docs). JKP stock-level data are "available via WRDS" only. The public route therefore uses portfolio-level US data plus a stock-level non-US market.

| Dataset | Use | Link (checked 2026-12-12) | Licence / cost |
|---|---|---|---|
| OSAP Data Release 2026.10 (Hugging Face): long–short returns for ~212 predictors (`PredictorLSretWide`), decile/quintile EW and VW portfolios (`PredictorAltPorts_Deciles*`), daily portfolios, **placebo portfolios** (`PlaceboPortsFull`), firm-level signals (209 public; 1.9 GB) | Dictionary D; placebo P; US test assets; probe concepts | https://huggingface.co/datasets/OpenSourceAP/CrossSection: OK. File resolve URLs for `PredictorLSretWide.parquet`, `signed_predictors_dl_wide.parquet`, `PredictorAltPorts_DecilesEW.parquet` and `PlaceboPortsFull.parquet`: OK | CC-BY-4.0 (HF card); free |
| OSAP site, code, Python package | Signal docs, publication years, categories | https://www.openassetpricing.com/data/: OK; https://github.com/OpenSourceAP/CrossSection: OK; https://pypi.org/project/openassetpricing/: OK (v0.1.0) | Free |
| JKP Global Factor Data: factor returns for 153 characteristics, 13 themes, 93 countries plus regions, monthly or daily, capped-VW/VW/EW; **underlying tercile portfolios** (pf 1–3) | Dictionary for each country (incl. China, code CHN, per the documentation's country table); international test assets | https://jkpfactors.com/data: OK; documentation https://data.jkpfactors.com/documents/Documentation.pdf: OK; code https://github.com/bkelly-lab/jkp-data: OK | CC BY-NC 4.0 (site footer); free. Stock-level JKP data **[WRDS]** |
| China A-share daily stock data in Qlib format (community-maintained) | Stock-level testbed T3: train deep models on individual stocks | https://github.com/chenditc/investment_data: OK; latest release `2026-12-12` (`qlib_bin.tar.gz`): OK; https://github.com/microsoft/qlib: OK | Apache-2.0; free. Point-in-time and survivorship handling must be checked [unverified] |
| Kenneth French Data Library | FF factors, benchmarks | https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html: OK | Free |
| Dacheng Xiu's site (GKX 94-characteristic definitions) | Pre-2016 input set for the anticipation test | https://dachxiu.chicagobooth.edu/: OK (data file itself not opened) | Free; no returns |
| CRSP / Compustat or JKP stock-level US **[WRDS]** | Gold-standard testbed T4 (optional) | via WRDS | Institutional subscription |

**Testbeds.**
- **T1, US portfolios, fully public.** About 2,000 OSAP EW decile portfolios are the assets. Portfolio characteristics are EW means of the 209 public firm-level signals within each decile, rebuilt by re-sorting on the public signal. This is approximate, because OSAP's size and price screens use withheld CRSP fields; the mismatch will be documented. Circularity guard: atoms in D must not share a sorting signal with the training test assets. This is enforced by **split-dictionary cross-fitting**: train on the decile portfolios of anomaly half A, audit against dictionary half B, then swap.
- **T2, international portfolios, public.** JKP tercile portfolios for the top ~20 countries are the assets, with the same-country JKP factor dictionary.
- **T3, China stock-level, public.** Models are trained on A-share stocks with Alpha158-style characteristics. The dictionary is the 153 JKP China factors, built from independent data, so T3 has no circularity. This is the main stock-level evidence without WRDS.
- **T4 [WRDS], optional.** Replicates on CRSP/JKP US stocks if access is confirmed.

## Experiments & evaluation
- **Main results:**
  - CC_m(s) curves for D versus P, per model and testbed;
  - residual-SDF alpha and Sharpe ratio, with Newey–West t-statistics and GRS;
  - FGX double-selection t-statistics for the residual risk price;
  - theme shares of the selected atoms;
  - probe R² per unit or head;
  - seed stability (10 seeds) of labels and of CC.
- **Anticipation:** T ∈ {1990, 2000, 2010}. Inputs are restricted to signals published before T. The target is the post-T returns of anomalies published after T. Nulls come from the placebo dictionary and from IPCA/RP-PCA with the same inputs.
- **Baselines for completeness:** linear PCA, RP-PCA, IPCA and KNS-style PCs of D. These separate "deep adds nonlinearity" from "any factor model spans the zoo".
- **Synthetic sanity check:** a simulated panel with planted factors, half from the dictionary and half novel. This verifies that CC and the selection procedure recover the planted split. It is required for the ML venue.
- **Leakage and look-ahead safeguards:**
  - Expanding-window training with annual refits and a 1-month gap. All CC numbers are out-of-sample.
  - Dictionary atoms are used only from their sample start. In the anticipation test, signals are used only after τ_j for inputs.
  - Firm signals are lagged as OSAP prescribes.
  - Split-dictionary cross-fitting in T1.
  - Microcaps are excluded in T3 (bottom 20% by float cap), and suspended or ST stocks are flagged.
- **Regime splits:** pre and post 2000, pre and post 2008, 2020–2025. Post-publication windows are analysed per atom.
- **Costs:** where residual-SDF portfolios are traded, report turnover and net-of-cost Sharpe at 10–50 bps for US portfolios and 20–60 bps for A-shares. This is secondary, because the paper is not a trading-strategy paper.

## Expected results & what would count as failure
- **Expected:**
  - CC(D) of 60–90% of the deep-SDF variance at s ≈ 10–20, versus at most ~30% for P;
  - most of the residual is not robustly priced after publication;
  - transformer and attention SDFs have the largest residual;
  - in T1–T2, the anticipation share for later anomalies is positive but small (10–30%).
- **Failure modes:**
  1. CC(D) ≈ CC(P) at equal s. The measure would then be dimension-driven and uninformative.
  2. Labels are unstable across seeds and no stable rotation exists. Report this as a negative result about the identifiability of deep factor labels; it is still publishable at ICAIF.
  3. T1 circularity cannot be removed by cross-fitting. Rely on T3.

## Risks & mitigations
| Risk | Mitigation |
|---|---|
| Reviewer: "just a spanning regression" (FGX) | Lead with the rotation-invariant statistic, the placebo-validated completeness curve, unit- and head-level probes, the synthetic recovery study, and the anticipation test |
| KAPM authors extend to audit other models | Move fast. Position the paper as model-agnostic and public-data; cite KAPM as the input-side counterpart |
| No US stock-level data without WRDS | T1 (portfolio) + T3 (China stocks) + T2; T4 only if WRDS is confirmed. State that US stock-level replication is future work |
| A-share data quality (community dataset) | Cross-check against Baostock or Tushare samples; delisted-stock coverage check [unverified]; microcap filter |
| Deep models underperform on portfolio panels (small N) | Report predictive R² and Sharpe versus published numbers. The audit still applies to whatever is learned |
| Econometrics learning curve | Restrict inference to three tools (HAC/GRS, double selection, stability selection); use `linearmodels` and `skglm` |
| JKP CC BY-NC licence | Research use only; do not redistribute derived returns |

## Compute & timeline
Hardware: one consumer GPU (≥8 GB) plus a laptop. Each deep model trains on a monthly panel in minutes to about 1 hour; 6 models × 10 seeds × 3 windows × 3 testbeds ≈ 1–2 GPU-days in total.

| Month | Milestone |
|---|---|
| 1 (Jan 2027) | Download OSAP, JKP and A-share data. Build T1 portfolio characteristics and the T3 panel. Reproduce IPCA and CA on T1 |
| 2 | Implement the CC statistic, stability selection and double selection. Run the synthetic recovery study. **First result:** IPCA and CA completeness curves on T1 with the placebo null |
| 3 | Add the GAN-SDF, transformer SDF, KAN-AE and VAE. Run seeds. Complete the T1 audit |
| 4 | Run T3 (China stocks) and T2 (international). Implement probes on units and heads |
| 5 | Anticipation test (publication-date splits). Write ablations |
| 6 (Jun 2027) | Write the paper. Submit to **CIKM 2027** (~late May; use a 5-month plan if needed) or carry over to ICAIF 2027 (~Aug) |
| 7–8 | Extend for KDD 2028 cycle 1 (~Jul/Aug 2027) or a journal. Add the WRDS T4 replication if access appears |

## Skills to learn + reading list (in order)
1. Kozak, Nagel & Santosh, "Interpreting Factor Models" (JF 2018): PCs of anomalies and the SDF.
2. Kelly, Pruitt & Su, "Characteristics are covariances" (JFE 2019): IPCA.
3. Gu, Kelly & Xiu, "Autoencoder asset pricing models" (J. Econometrics 2021).
4. Chen, Pelger & Zhu, "Deep Learning in Asset Pricing" (Management Science).
5. Feng, Giglio & Xiu, "Taming the Factor Zoo" (JF 2020): double selection; plus Belloni, Chernozhukov & Hansen (arXiv 1201.0224).
6. Chen & Zimmermann, "Open Source Cross-Sectional Asset Pricing" (Critical Finance Review), and Jensen, Kelly & Pedersen, "Is There a Replication Crisis in Finance?" (JF 2023).
7. McLean & Pontiff, "Does Academic Research Destroy Stock Return Predictability?" (JF 2016).
8. Meinshausen & Bühlmann, "Stability selection" (arXiv 0809.2932).
9. Alain & Bengio, linear probes (arXiv 1610.01644); Kim et al., TCAV (arXiv 1711.11279); Cunningham et al., sparse autoencoders (arXiv 2309.08600).
10. KAPM (arXiv 2611.41373), read in full as the direct competitor.

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 3 | Medium. KAPM (Nov 2026) covers input-side theme attribution for its own model; the model-agnostic, rotation-invariant, placebo-validated and anticipation parts remain open |
| Significance | 4 | Speaks to the factor-zoo debate and to interpretability evaluation with ground-truth concepts |
| Feasibility (×1.5) | 3 | Public route works (T1–T3), but US stock-level data need WRDS and the econometrics is steep for the researcher |
| Venue fit | 3 | Natural for ICAIF and CIKM; A* ML venues need the synthetic-recovery and interpretability framing to land |
| Risk (higher = lower) | 3 | Scoop risk from the KAPM line; T1 circularity; A-share data quality |
| Time to first result | 4 | IPCA/CA completeness curve on T1 with placebo null in about 2 months |
| **Weighted total** | **3×2 + 4 + 3×1.5 + 3 + 3 + 4 = 24.5 / 37.5** | |
