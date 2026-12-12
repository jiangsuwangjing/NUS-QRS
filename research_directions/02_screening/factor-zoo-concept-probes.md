# factor-zoo-concept-probes — Novelty screening

**Idea:** Label the latent factors of deep asset-pricing models with the roughly 200 published anomaly signals (concept probes or a sparse dictionary), and test whether "new" deep factors are re-discovered anomalies (gap GM-H2).

Clarification: take trained deep factor or SDF models (conditional autoencoder, transformer SDF, KAN). Regress each latent factor's return, or probe each hidden unit or attention head, onto the Open Source Asset Pricing (OSAP) anomaly long-short portfolios and firm-level signals. Use sparse coding with valid inference (for example FGX-style double selection), and report how much of each factor is "already in the zoo".

## Search log
Searches were run on 2026-12-12.

| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(all:"latent factor" OR all:"deep factor" OR all:"autoencoder" OR all:"stochastic discount factor") AND (all:interpretability OR all:interpretable OR all:interpret) AND (all:anomalies OR all:characteristics OR all:"factor zoo")` | 233 | 1 (2602.20856 SDF with spillovers; the rest are anomaly *detection*, off-topic) |
| 2 | arXiv API | `(all:"sparse autoencoder" OR all:"concept bottleneck" OR all:"dictionary learning" OR all:"linear probe" OR all:probing) AND (all:"asset pricing" OR all:"stock returns" OR all:"factor model" OR cat:q-fin.*)` | 59 | 3 (SAE company similarity 2412.02605; SAE for crypto cross-section 2610.39205; SAE-FiRE earnings 2505.14420; none label pricing factors) |
| 3 | OpenAlex (from 2023-01-01) | `interpreting deep learning latent factors asset pricing known anomaly characteristics` | 4,241 | 6 (Interpretable ML for asset pricing, Econometrics & Statistics 2026; NeurIF CIKM'25; KAPM SSRN 2026; Interpretable Factors of Firm Characteristics 2025; AI-Q-factors SSRN 2026; VAE AP with economic restrictions IREF 2026) |
| 4 | OpenAlex (from 2025-06-01) | `what do machine learning return predictions load on anomalies factor zoo spanning interpretation` | 109 | 3 (Factor Zoo Meets the News Library, SSRN 2026; KAPM; spanning / measurement-quality SSRN 2026) |
| 5 | WebSearch-SSRN | `site:papers.ssrn.com "Interpretable Factors of Firm Characteristics" OR "The Hidden Structure of the Factor Zoo" Kolmogorov-Arnold` | 10 | 3 (KAPM 2611.41373; C-IPCA 2508.02253; KAN-PCA 2603.28257) |
| 6 | WebSearch (general) | `deep learning asset pricing latent factors explained by known anomalies "factor zoo" decomposition sparse interpret autoencoder factors relabel published anomalies` | 10 | 3 (Deep Learning in Characteristics-Sorted Factor Models; KAPM; survey 2403.06779) |
| 7 | arXiv API (sort=submittedDate) | `(all:interpretability OR all:"mechanistic" OR all:probe OR all:"sparse autoencoder" OR all:"concept") AND (all:"asset pricing" OR all:"return prediction" OR all:"cross-section of stock returns" OR all:"factor model")` | 399 | 3 (KAPM; Conditional Asset Pricing Transformer 2611.19783; Kelly–Su–Zhang Roll's R² 2611.22277) |
| 8 | OpenAlex (from 2022-01-01) | `machine learning factors spanned by anomalies double-selection lasso taming factor zoo deep learning factors new information` | 28 | 4 (Exploring the factor zoo with an ML portfolio, IRFA 2024; Glass-box ML for bond returns NBER/JFE; Bayesian solutions for the factor zoo JF 2022; Lasso and the factor zoo 2022) |
| 9 | WebSearch-SSRN | `site:papers.ssrn.com machine learning latent factors spanning test against "factor zoo" anomalies JKP 153 factors alpha deep SDF "beyond known anomalies"` | 10 | 1 ("Factors or Fake", PKU working paper, title-level only) |

Sources used: arXiv API, OpenAlex, WebSearch-SSRN, WebSearch (general). Recent-only queries: #4, #7. Semantic Scholar was skipped because it returned 429 errors in this session.

## Citation traversal
Closest two: (A) KAPM, "The Hidden Structure of the Factor Zoo" (arXiv 2611.41373); (B) C-IPCA, "Interpretable Factors of Firm Characteristics" (arXiv 2508.02253).
- **A, backward (55):**
  - Taming the Factor Zoo (FGX, JF 2020).
  - Interpreting Factor Models (Kozak–Nagel–Santosh, JF 2018).
  - Autoencoder AP (Gu–Kelly–Xiu, J. Econometrics, online 2020).
  - Deep Learning in AP (Chen–Pelger–Zhu, MS 2023).
  - Bayesian Solutions for the Factor Zoo (JF 2022).
  - Glass-box ML and corporate bond returns (JFE 2026).
  - APT or AIPT (NBER 2024).
  - ML from a "Universe" of signals (JFE 2025).
  - KAN autoencoders (2408.02694).
  - None decomposes deep latent factors onto the anomaly library.
- **A, forward:** 0 citations (posted 2026-11-30).
- **B, forward (4):** simulation-based multiple testing for non-nested models (Econometric Reviews 2026); a currency-option conditional factor model; art-market DL. Nothing closer.
- **B, backward:** IPCA lineage (from the paper's section list). Not run separately; the forward and A-backward traversal covered the area.

## Closest prior work
1. [The Hidden Structure of the Factor Zoo: When Asset Pricing Meets Kolmogorov-Arnold](https://arxiv.org/abs/2611.41373) (arXiv preprint, Nov 2026; Liu, Wang, Xu, Zhang). A two-layer KAN aggregates characteristics into 8 synthetic factors. Bayesian analysis favours 3 factors that explain the cross-section, "a task that traditional factors and individual anomalies fail to accomplish", plus layer-wise ablations. **Difference:** interpretable-by-architecture (KAN), with spanning against *traditional* factors and individual anomalies. It does not decompose other deep models' latents onto the full anomaly dictionary. It is very recent and signals that this space is heating up.
2. [Interpretable Factors of Firm Characteristics](https://arxiv.org/abs/2508.02253) (arXiv preprint, 2025; Jiao, Zhou, Zhu, Zhu). C-IPCA restricts IPCA loadings to characteristic clusters so that each latent factor has a characteristic-group label. **Difference:** labels come from model restrictions on linear IPCA, not post-hoc probes of nonlinear deep models, and the clusters are characteristics, not published anomaly portfolios.
3. [Neural Instrumented Factorization (NeurIF)](https://doi.org/10.1145/3746252.3761049) (CIKM 2025; Uddin). Attention-based factor model with orthogonality and deviation penalties that "ensure the interpretability and alignment of latent factors with observed firm characteristics". **Difference:** alignment is a training constraint inside one model. There is no dictionary over the anomaly zoo and no test of whether factors are re-discovered anomalies.
4. [Taming the Factor Zoo: A Test of New Factors](https://doi.org/10.1111/jofi.12883) (Journal of Finance, 2020; Feng, Giglio, Xiu). Double-selection LASSO tests whether a new factor adds pricing information beyond a zoo of about 150 factors. **Difference:** this is the natural inference tool for this idea, but it was designed for one hand-made factor at a time. It has not been applied systematically to deep-model latents, hidden units or attention heads.
5. [Interpretable machine learning for asset pricing](https://doi.org/10.1016/j.ecosta.2026.09.004) (Econometrics and Statistics, 2026; Kapetanios, Kempf, Massacci). Derivative-based local risk prices with Jacobian regularisation for NN return models. **Difference:** this is feature-level (characteristic) sensitivity, not factor-level labelling with anomalies.

Also relevant: [Interpreting Factor Models](https://doi.org/10.1111/jofi.12612) (JF 2018) relates principal components of anomaly portfolios to the SDF. That is the linear ancestor of this idea.

## Delta statement
No paper takes the latent factors, units or heads of *existing deep pricing models* and decomposes them, with valid sparse inference, onto the ~200-signal published-anomaly dictionary to measure how much of each "new" deep factor is a re-discovered anomaly and whether the unexplained residual carries priced, post-publication-robust information.

## Verdict: NOVEL (medium)
No paper doing the exact labelling or decomposition was found across 9 queries and the traversal. Interpretable-by-design deep factor models (KAPM Nov 2026, C-IPCA 2025, NeurIF CIKM'25) are appearing fast, so the window is open but narrowing. The main reviewer risk is "this is just a spanning regression with LASSO (FGX 2020)". The ML contribution must be a genuine concept-probe or sparse-dictionary method (for example stability-selected dictionary coding with post-selection inference, applied to units and heads, plus a "concept completeness" score), not only factor-on-factor regressions.

**Sharper framing:** "Concept-completeness audit of deep asset-pricing models. Decompose every latent factor and attention head of 4–5 published deep SDF/factor architectures onto the OSAP anomaly dictionary with double-selection inference. Report the share of priced variation that is 'already published', ranked by anomaly category, and test whether the unexplained residual survives out of sample and post-publication." This mostly restates the idea with inference made explicit. It needs no extra novelty check beyond queries #4, #7 and #8.

## Feasibility
- **Data:**
  - OSAP signal portfolios and firm-level signals ([Fed OSAP page](https://www.federalreserve.gov/econres/feds/open-source-cross-sectional-asset-pricing.htm); [CRAN `OpenSourceAP.DownloadR`](https://archive.linux.duke.edu/cran/web/packages/OpenSourceAP.DownloadR/index.html)).
  - Training stock-level deep factor models needs CRSP returns, plus Compustat for many characteristics **[WRDS]**.
  - Training deep models on the same anomaly portfolios used as the dictionary would be circular, so a stock-level panel is really needed. Fallbacks:
    - (a) JKP stock-level data (also WRDS).
    - (b) Use published code and replicate on whatever stock data is available.
    - (c) A Chinese A-share version with an A-share anomaly library (weaker).
- **Compute:** small. Training conditional autoencoders and small transformer SDFs on a monthly panel fits one consumer GPU. Probing and sparse coding run on CPU.
- **Effort:** about 5–6 person-months.
- **Skills gap:** asset-pricing econometrics (spanning tests, GRS, FGX double selection, post-selection inference). This is the steepest part for a CS undergraduate with CFA L1. Sparse coding and probing are standard ML.
- **Feasibility score: 3/5 with WRDS** (would be 4/5 if WRDS is confirmed; 2/5 without it).

## Venue fit
- KDD or CIKM (interpretable ML with a ground-truth concept dictionary; CIKM already published NeurIF).
- IJCAI.
- ICAIF as the safe option.
- A finance-journal-style version would need deeper econometrics. For an A* ML venue, the probe or dictionary method must be presented as a general concept-completeness tool, with finance as the flagship application.
