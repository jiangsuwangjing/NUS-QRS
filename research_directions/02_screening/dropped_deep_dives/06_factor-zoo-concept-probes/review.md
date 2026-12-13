# Phase 5 review — 06 factor-zoo-concept-probes

**Reviewer 2, ACM ICAIF 2027 (CIKM 2027 noted where it differs). Date: 2026-12-13. Fresh reviewer; I did not write the proposal.**

**Verdict at a glance:** NOT KILLED. Score **4/10, Weak reject** in the current form. No paper found does the model-agnostic, dictionary-based audit of deep latents. But two of the three "new" pieces are weaker than claimed:
- The **anticipation test** is pre-empted in spirit by Chen, Lopez-Lira & Zimmermann (arXiv 2212.10317). The design as written is also nearly degenerate on OSAP's own dates.
- The **placebo dictionary** is not a null.

The public-data route also cannot support the probe component.

## Summary
The proposal treats the ~212 OSAP anomaly long–short returns (and JKP factors) as a "ground-truth concept dictionary". It plans to measure how much of a trained deep factor or SDF model's latent space lies in the span of that dictionary. The proposed tools are:
- a rotation-invariant completeness curve CC_m(s), the sum of squared canonical correlations under a sparsity budget;
- stability selection and FGX double selection on the residual;
- unit- and head-level linear probes on firm signals;
- an "anticipation" test of whether models trained on pre-T inputs span anomalies published after T.

The plan audits 5–6 architectures on three public testbeds: T1 OSAP US decile portfolios, T2 JKP international terciles, T3 China A-shares (Qlib). T4 uses WRDS and is optional.

## Novelty attack

### Search log (independent of novelty_check.md; run 2026-12-13)
| # | Source | Query / action | Result |
|---|---|---|---|
| 1 | arXiv API | `all:"factor zoo" AND (deep OR autoencoder OR neural)`, newest first | HTTP 429 (rate-limited); covered by #4–#9 and abs-page checks |
| 2 | arXiv API | `all:"asset pricing" AND (probe OR probing OR "concept activation" OR mechanistic)` | HTTP 429 |
| 3 | OpenAlex ≥2023 | `spanning test machine learning stochastic discount factor anomaly factors redundant` | Cross-asset spillover SDF; "Exploring the factor zoo with a ML portfolio" (IRFA 2024). Neither audits deep latents |
| 4 | OpenAlex ≥2026-06-01 (last 6 months) | `latent factors deep learning asset pricing anomaly portfolios spanning explained known factors` | KAPM (SSRN copy); E&S 2026 interpretable ML for AP; Choi–Yuan (MS 2026). Nothing new on target |
| 5 | OpenAlex forward citations | KAPM SSRN 10.2139/ssrn.7739758 | 0 citing works |
| 6 | OpenAlex forward citations | FGX "Taming the Factor Zoo" (10.1111/jofi.12883), 25 newest of 844 | Sparsity test of loadings (RFS 2026), "Sharpe Ratio Inference after ML" (SSRN 2026), KAPM, two ICAIF 2026 papers. None audits deep latents against the zoo |
| 7 | WebSearch | `deep learning latent factors explained by anomaly factors "factor zoo" autoencoder spanning interpretation 2026` | Feng–Polson–Xu; MIT CAP slides "Chimeras in the Factor Zoo" (autoencoders on >150 anomaly portfolios) **[unverified: slides only; no paper page found]** |
| 8 | WebSearch | `"what do deep factors" OR "opening the black box" SDF neural network anomalies decomposition SSRN` | **Large and Deep Factor Models (arXiv 2402.06635, v2 2026)**, read below |
| 9 | WebSearch | `machine learning return predictions anticipate anomalies before publication ... McLean Pontiff` | **Chen, Lopez-Lira & Zimmermann (arXiv 2212.10317)**, read below; Gonçalves, Loudis & Ogden "Out-of-Sample Alphas Post-Publication" (2025 conference PDF) **[unverified: PDF text not extractable]** |
| 10 | WebSearch | `arxiv 2026 interpretability deep SDF "sparse autoencoder" OR "linear probe" anomalies hidden units` | Only generic SAE/probe papers and LLM-SAE finance work; no deep-SDF probe audit |
| 11 | WebSearch | `concept completeness ground truth concepts interpretability benchmark finance ...` | **Yeh et al., "On Completeness-aware Concept-Based Explanations in Deep Neural Networks" (arXiv 1910.07969, 2019)**: the term "concept completeness" already exists and is not cited |
| 12 | WebSearch | `rotation invariant canonical correlation latent factors ... IPCA spanned by anomaly factors` | Canonical correlations of latent factors with FF factors are standard (e.g. time-varying latent factor papers). Nothing on target |
| 13 | WebSearch | `2026 working paper "machine learning factors" "anomalies" span ...` | LDFM again; ZCAPM chapter; KAPM. Nothing on target |

Coverage: 13 queries across arXiv (rate-limited), OpenAlex (incl. forward citations), WebSearch, and arXiv abstract/HTML pages. All ids I cite were verified from the arXiv abs page metadata (title, authors, date).

### Findings
1. **KAPM, arXiv 2611.41373** (Liu, Wang, Xu & Zhang, 2026-11-30; abstract verified). The abstract confirms what the novelty check says: KAPM is its own KAN model, and it concludes that its "factors draw on information from a broad range of anomaly themes". It does not audit other models. **It does not kill the idea.** It does, however, pre-empt the headline *finance* message ("deep factors are diffuse mixtures of the zoo"). The paper must therefore sell the *method* and the *cross-architecture comparison*, not the finding.
2. **Large and Deep Factor Models, arXiv 2402.06635** (Kelly, Kuznetsov, Malamud & Zhang; v1 2024, revised 2026; HTML read).
   - It decomposes a trained DNN-SDF into "nonlinear characteristic discovery" and a pricing rule, through the Portfolio Tangent Kernel.
   - It explicitly runs **spanning tests** of DNN SDFs to ask "whether it discovers risk premia that are unspanned by existing models". Its benchmark is random-feature SDFs on the 153 JKP characteristics.
   - It finds that DNNs learn "priced nonlinear characteristics that are not spanned by random features".
   - It is **missing from the proposal's positioning**, which lists it only as "one to watch". It is the strongest existing answer to the proposal's finance question, from the leading group. Its random-feature benchmark is exactly the null the proposal lacks (see Evaluation attack, point 2).
   - It does not use an anomaly dictionary, selection inference or probes, so it does not kill the idea.
3. **Does Peer-Reviewed Research Help Predict Stock Returns?, arXiv 2212.10317** (Chen, Lopez-Lira & Zimmermann; 2022, revised to 2025; abstract verified). It mines 29,000 accounting ratios and compares them with published predictors. Search-result text attributes to the paper the finding that data-mined strategies uncover themes such as investment, issuance and accruals decades before publication (I verified the abstract, not that sentence).
   - This is the "anticipation" question with a data-mining learner instead of a deep model. Its 29k strategy returns are public (flex-mining repo).
   - The proposal claims "No paper found today also asks whether a model ... *anticipates* [later anomalies]". **That claim is too strong and must be revised.** The deep-model version remains new only as an increment over this baseline.
4. **Yeh et al., arXiv 1910.07969** (2019; verified). This paper defines "completeness" for concept-based explanations and validates it on synthetic data with ground-truth concepts. The ML pitch that "completeness cannot be scored in the usual setting" must engage with this work. CC_m(s) needs to be related to (or contrasted with) Yeh et al.'s completeness score. Otherwise a CIKM or ICAIF ML reviewer will see the transfer as renaming.

**Novelty conclusion:** medium-low. Of the proposal's four "new" pieces:
- The **rotation-invariant subspace statistic** is a modest repackaging of canonical-correlation spanning.
- The **anticipation test** is partly pre-empted by 2212.10317.
- The **placebo validation** is flawed (below).
- What genuinely survives is a **cross-architecture, selection-valid audit of trained deep latents against a dated anomaly dictionary**. That is enough for ICAIF if executed cleanly, but not a strong A* pitch.

## Evaluation attack
1. **The T1 testbed is circular, and split-dictionary cross-fitting does not fix it.**
   - Test assets are OSAP decile portfolios. Any anomaly's long–short return is literally a linear combination of two test-asset returns (D10 − D1). Any latent factor model fitted to those assets will therefore span the dictionary up to estimation noise.
   - Splitting the dictionary into halves A and B does not break this. Anomalies are heavily correlated *across* halves within the same theme: OSAP has many value, accrual and momentum variants. Random splits leave near-duplicates on both sides.
   - At least split by OSAP `Cat.Economic` theme, and report CC on held-out *themes*. Even then, a high T1 CC is close to guaranteed and uninformative.
   - At portfolio level, with ~2,000 highly collinear assets, deep models will collapse to something close to KNS/RP-PCA PCs. The "deep vs linear" contrast will be weak. The proposal then audits models trained on non-standard inputs, not the published CA/CPZ/AIPM models it names.
2. **The placebo dictionary is not a null.** I checked OSAP's `SignalDoc.csv` (2026.10 release): of 114 placebos, **100 are "indirect"**, i.e. related variables, and only **14 are "not" predictive**. Placebo sorts are characteristic sorts correlated with the predictors. CC(P) will be close to CC(D) at moderate s, so failure mode 1 is the *expected* outcome, not a tail risk.
   Usable nulls are:
   - random-feature portfolios as in LDFM (2402.06635);
   - random characteristic-weighted portfolios matched on the dictionary's correlation spectrum;
   - phase-randomised or block-permuted atoms that keep the marginal dynamics but break the cross-sectional link.

   Report CC as an *excess over a matched null* at equal effective rank, not as raw D versus P.
3. **CC_m(s) is ill-posed as written.**
   - "max over |S| ≤ s of out-of-sample R²" is best-subset selection, approximated by group lasso. The OOS claim holds only if both S and the CCA are chosen inside each training window. With J≈200 atoms and ~300–600 months, in-sample CCA is badly biased upward.
   - The market factor must be in (or partialled out of) both sides. Otherwise CC mostly measures how well zero-cost long–shorts proxy market beta, which latent CA factors load on heavily.
   - Normalising by K makes CC depend on the arbitrary choice of K. Report the full canonical-correlation spectrum, or a pricing-weighted version.
4. **The anticipation test is nearly degenerate on OSAP's own dates.** OSAP `Year` counts of the 212 predictors:

   | T | Published before T | Published in T or later |
   |---|---|---|
   | 1990 | 13 | 199 |
   | 2000 | 48 | 164 |
   | 2010 | 165 | 47 |
   | 2016 | 208 | 4 |

   - At T=1990 the model has 13 inputs.
   - The stated design ("the 94 GKX-era signals as of 2016") leaves only 4 later anomalies, so it cannot work.
   - `Year` is the journal year, while working papers circulate 2–5 years earlier. This contaminates "pre-publication" in the anticipation direction.
   - The right null is not "placebo atoms". It is the share of post-T anomalies *already spanned by the pre-T published anomalies themselves*, plus the Chen–Lopez–Lira–Zimmermann data-mined benchmark. Without the incremental-over-span(D_{<T}) test, a positive "anticipation share" is mechanical, because later anomalies are refinements of earlier ones.
   - T2 and T3 cannot carry this test. Publication dates refer to US evidence, and post-publication decay is mainly a US phenomenon.
5. **The probes are trivially high on T1 and impossible on T3.**
   - On T1 the probe concepts are the model's own inputs, i.e. portfolio means of the same signals. Probe R² on first-layer units is high by construction, and the "completeness gap" mostly measures nonlinearity.
   - Control tasks are needed, as is standard in the probing literature: probe random-init networks and shuffled-label targets.
   - On T3, the chenditc/investment_data Qlib release is **end-of-day price and limit data only** (README checked 2026-12-13: tables `final_a_stock_eod_price`, `final_a_stock_limit`; sources Tushare/Akshare/Baostock). There are no fundamentals, so no firm-level concept signals and Alpha158 is price-volume only. The probe and the "Accounting" themes (99 of 212 OSAP predictors) cannot be studied on China.
   - The 20% float-cap microcap filter also needs shares-outstanding data that this release may not contain [to verify].
6. **Multiple testing and power.**
   - There are 6 models × 3 testbeds × an s-grid × many units/heads × 13 themes × 3 T values. Apart from stability selection, there is no family-wise or FDR plan across this grid.
   - Residual-SDF alpha tests on ~300 OOS months with 10 seeds need a pre-registered primary statistic.
   - Seed variation should be treated as part of the estimator, not as 10 independent tests.
7. **Baselines.**
   - Missing: the random-feature SDF (Didisheim et al., as used in LDFM), the LDFM/PTK decomposition itself, and the KNS "Shrinking the Cross-Section" SDF as a dictionary-native SDF.
   - Comparing deep CC against "KNS PCs of D" is circular: PCs of D are in span(D) by definition.
8. **Costs and realism** are secondary and handled acceptably. Note that A-share costs should include stamp duty and the T+1 and price-limit constraints present in the limit table.

## Feasibility attack
- **Data.** Checked 2026-12-13 with `curl -sIL` and the HF API:
  - The OSAP HF dataset (release 2026.10) is live. The proposal's resolve paths are **wrong**: `.../resolve/main/PredictorLSretWide.parquet` returns 404. The files live under `Portfolios/Full Sets OP/` (PredictorLSretWide 1.4 MB, PlaceboPortsFull 7.9 MB) and `Portfolios/Full Sets Alt/` (DecilesEW 25 MB). The firm-level `signed_predictors_dl_wide.parquet` is 1.93 GB. These are minor fixes, and the data are obtainable.
  - JKP data and documentation return 200.
  - chenditc's latest release is `2026-12-12`.
  - Dacheng Xiu's site returns 200.
  - **The binding constraint:** without WRDS there is no US stock-level panel, and T3 has no fundamentals. So the only stock-level testbed is price-volume China, where the concept dictionary (JKP China factors, built from Compustat Global) and the model inputs come from different data. That is fine for circularity but makes "probes" and "themes" incomparable to T1. The direction is effectively **[WRDS]** for the version a reviewer would find convincing (T4). A first-year-to-paper timeline should not assume access.
- **Compute.** Fine (monthly panels, a consumer GPU).
- **Theory and skills.** Canonical correlation under sparsity, block-bootstrap stability selection, double selection with serially dependent factors, and probes with control tasks are each manageable. All four, plus re-implementing 5–6 deep asset-pricing models on non-standard panels, is too much for a solo undergraduate in 5 months. CPZ's GAN-SDF and an AIPM transformer are notoriously finicky to reproduce.
- **Timeline.** CIKM (~late May 2027) is unrealistic at this scope. ICAIF (~early Aug 2027) is plausible only with the scope cut below.

## Score & recommendation
**4 / 10, Weak reject (ICAIF 2027).** No killing paper. As a CIKM full paper, 3/10.

The question is relevant and timely: KAPM and LDFM show that the leading groups are asking it. The dataset choice is smart. But as written:
- the T1 evidence is circular;
- the negative control is not a null;
- the anticipation test is mechanically positive and partly pre-empted;
- the probe component is uninformative on T1 and unavailable on T3.

A reviewer would see an ambitious plan whose headline numbers ("60–90% completeness") are near-guaranteed by construction.

## Required changes (top 3)
1. **Replace the null and the circular testbed.**
   - Use random-feature / matched-random-portfolio nulls (as in LDFM 2402.06635) instead of OSAP placebos (100 of 114 are "indirect" cousins).
   - Make the primary US evidence come from test assets *not* sorted on dictionary signals, e.g. JKP/FF size–B/M-independent portfolios, or industry portfolios, or T4 if WRDS is confirmed.
   - Do held-out-*theme* cross-fitting on T1.
   - Report CC as excess over the null, with selection and CCA done inside each training window, and with the market partialled out.
2. **Rebuild the anticipation test as an incremental test, and cite and benchmark against Chen–Lopez-Lira–Zimmermann (arXiv 2212.10317).**
   - Use T ∈ {2000, 2005} (48–~100 inputs and 160+ targets), with dates shifted to the first working-paper year.
   - The statistic should be the share of post-T anomaly returns spanned by the deep model *beyond* span(D_{<T}), compared with the data-mined-signals benchmark.
   - Drop the "no paper asks this" claim.
3. **Cut the scope and fix the positioning.**
   - Audit 3 models (IPCA, CA, one of KAN-AE or a transformer SDF) rather than 6.
   - Drop unit/head probes unless they come with control tasks and a non-input concept set.
   - Position explicitly against LDFM's spanning/PTK analysis and KAPM's theme attribution.
   - Relate CC_m(s) to Yeh et al.'s concept completeness (arXiv 1910.07969).
   - Fix the OSAP file paths. State plainly that the convincing version needs WRDS, and that the public version is a US-portfolio + China-price-volume study.

## Author response

*Lead (2026-12-13):* No point-by-point revision was made. In Phase 6 this direction was re-scored at 19.5/37.5 after this review and was **not selected** for the final 10 (see `research_directions/03_selection/scores.md`). The reviewer's points are accepted as the main reasons; the folder was moved to `02_screening/dropped_deep_dives/` and kept as a record.
