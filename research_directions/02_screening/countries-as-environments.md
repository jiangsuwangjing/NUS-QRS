# countries-as-environments — Novelty screening

**Idea:** Use the roughly 90 countries in public global factor data as natural environments for invariant, group-DRO or test-time-adaptive cross-sectional models, and test out-of-country generalisation (gap GM-F1).

Clarification: the ML methods would be IRM, V-REx, group-DRO and TTA, with "environment = country". The evaluation is leave-one-country-out and worst-country performance.

## Search log
Searches were run on 2026-12-12.

| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(all:"invariant risk minimization" OR all:"invariant learning" OR all:"domain generalization" OR all:"out-of-distribution generalization") AND (all:stock OR all:"asset pricing" OR all:"cross-section" OR all:"return prediction")` | 9 | 1 (2503.20987, causal perspective on stock prediction) |
| 2 | arXiv API | `(all:international OR all:"cross-country" OR all:countries OR all:"cross-market") AND all:"machine learning" AND (all:"return predictability" OR all:"stock returns" OR all:"asset pricing")` | 27 | 4 (Barunik et al. 2408.07497 global quantile NN; DIVINE 2610.02866 cross-market pretraining; Nakagawa et al. 1910.01491 transferable cross-sectional DL; US–China bipartite 2603.10559) |
| 3 | OpenAlex (from 2023-01-01) | `machine learning international stock returns transfer across countries out-of-sample` | 10,289 | 1 (SSRN 4925722 return distributions around the globe) |
| 4 | OpenAlex (from 2025-06-01) | `invariant learning distributionally robust stock return prediction environments` | 3,687 | 3 (Causal-DFM KDD'26; DDGL-Net KDD'26; invariant quantile regression 2603.19745) |
| 5 | WebSearch-SSRN | `site:papers.ssrn.com machine learning international stock returns trained on US applied to other countries transfer cross-sectional predictability` | 10 | 4 (Alpha Go Everywhere RAPS 2025; ML Goes Global JEDC 2023; Foreign Signal Radar 2504.07855; Nonlinear intl predictability from US variables) |
| 6 | WebSearch (general) | `"invariant risk minimization" OR "group DRO" countries environments asset pricing factor returns out-of-country generalization` | 10 | 1 (InvariantStock 2409.00671; others generic IRM) |
| 7 | OpenAlex (from 2020-01-01) | `Alpha Go Everywhere machine learning international stock returns` | 526 | 3 (RAPS 2025; Stock picking with ML 2023; pooling ML forecasts JEF 2024) |
| 8 | OpenAlex (from 2019-01-01) | `Machine Learning Goes Global cross-sectional return predictability international stock markets` | 2,001 | 3 (JEDC 2023; JAM 2023 anomalies and ML across the globe; JFE 2021 China) |
| 9 | arXiv API (sort=submittedDate) | `(all:"test-time adaptation" OR all:"domain adaptation" OR all:"domain generalization" OR all:"distributionally robust" OR all:"invariant") AND (all:"cross-market" OR all:countries OR all:international OR all:"multiple markets") AND (all:stock OR all:equity OR all:factor)` | 428 | 0 (all off-topic) |
| 10 | WebSearch (general) | `"leave-one-country-out" OR "out-of-country" machine learning stock return prediction characteristics international generalization` | 10 | 2 (**Hellum, Pedersen & Rønn-Nielsen, "How Global Is Predictability? The Power of Financial Transfer Learning"**; Alpha Go Everywhere) |
| 11 | OpenAlex (from 2025-06-01) | `global versus local training cross-country machine learning asset pricing transfer` | 4,223 | 1 (Chen, Hanauer & Kalsbach, Econ. Letters 2025) |
| 12 | arXiv API | `(all:"invariant risk minimization" OR all:IRM OR all:"group DRO" OR all:"V-REx") AND (cat:q-fin.* OR all:finance OR all:financial)` | 1 | 0 |
| 13 | OpenAlex | `How Global Is Predictability? The Power of Financial Transfer Learning` | — | 2 (SSRN 4620157; transfer-learning-in-finance review 2409.17183) |
| 14 | arXiv API (sharper version) | `(all:"worst-group" OR all:"minimax" OR all:"domain generalization benchmark") AND (all:"emerging markets" OR all:"global equity" OR all:countries) AND (all:return OR all:stock)` | 0 | 0 |

Sources used: arXiv API, OpenAlex, WebSearch-SSRN, WebSearch (general), and one WebFetch of the CBS research page for the Hellum et al. abstract. Recent-only queries: #4, #9, #11.

## Citation traversal
Closest two: (A) Hellum, Pedersen & Rønn-Nielsen (SSRN 4620157; EFA 2025); (B) Choi, Jiang & Zhang, RAPS 2025 (doi:10.1093/rapstu/raaf005).
- **A, forward (12):**
  - Cakici & Zaremba, JBF 2026 (local vs global data).
  - Chen, Hanauer & Kalsbach, Econ. Letters 2025 (global vs regional, depends on model complexity).
  - "Are There Fences in the Global Factor Zoo?" (SSRN 2024).
  - "Breaking New Ground on Local, Regional, or Global Asset Pricing" (SSRN 2024).
  - "Portfolio Optimization via Transfer Learning" (SSRN 2026).
  - Foreign Signal Radar (FAJ 2026).
  - None uses IRM, group-DRO or TTA.
- **A, backward (42):** finance classics (Hou–Karolyi–Kho, Fama–French international, Rapach–Strauss–Zhou "role of the US"), multitask learning, hierarchical models and random features. There is no domain-generalisation ML literature.
- **B, forward (31):** the same pooled-vs-local finance cluster, plus "What drives stock returns across countries?" (IRFA 2024) and international corporate-bond ML (JFM 2025). Nothing closer.
- **Causal-DFM (KDD'26), backward:** IRM, RSAP-DFM (IJCAI'24) and causal-diffusion OOD. Its environments are time regimes, not countries. It has 0 forward citations.

## Closest prior work
1. [How Global is Predictability? The Power of Financial Transfer Learning](https://doi.org/10.2139/ssrn.4620157) (SSRN 2023; presented at EFA 2025; Hellum, Pedersen, Rønn-Nielsen). One global model predicts each country's returns better than local models, *even when trained without that country's data*. Their generalised elastic net (GENet) splits global and local components and finds the model is about 94% global. **Difference:** this already establishes the out-of-country generalisation result and a global/local decomposition. It uses no invariance penalty, group-DRO or test-time adaptation, and no worst-country objective.
2. [Alpha Go Everywhere: Machine Learning and International Stock Returns](https://doi.org/10.1093/rapstu/raaf005) (Review of Asset Pricing Studies, 2025; Choi, Jiang, Zhang). Market-specific NN training beats a US-trained global model, and US-derived characteristics add predictability. **Difference:** this compares pooling vs local training with standard ERM. It has no robustness objective and treats no countries as environments.
3. [Model complexity and the performance of global versus regional models](https://doi.org/10.1016/j.econlet.2025.112641) (Economics Letters, 2025; Chen, Hanauer, Kalsbach). On 24 developed markets, global models beat regional ones once the algorithm is complex enough. **Difference:** an ERM pooling comparison only.
4. [The more, the better? Predicting stock returns with local and global data](https://doi.org/10.1016/j.jbankfin.2026.107658) (Journal of Banking & Finance, 2026; Cakici, Zaremba). It is part of the same local-vs-global data question. **Difference:** ERM. I did not read the full abstract, which was not available via OpenAlex.
5. [InvariantStock: Learning Invariant Features for Mastering the Shifting Market](https://arxiv.org/abs/2409.00671) (arXiv 2024; Cao et al.) and [Causal-DFM](https://doi.org/10.1145/3770855.3818050) (KDD 2026). Both learn invariant return predictors, with environments defined by time or regime. **Difference:** they use calendar or regime environments within one market, never countries.

## Delta statement
Nobody has treated countries as labelled environments for invariance, worst-group (group-DRO) or test-time-adaptation objectives, or reported worst-country and emerging-market performance against the GENet / pooled-global baselines. The *finance* question, whether predictability transfers across countries, is already answered: mostly yes, the model is about 94% global.

## Verdict: INCREMENTAL
The out-of-country generalisation test is already done by Hellum et al. (EFA 2025) and the RAPS / Econ. Letters / JBF cluster. They find a largely global function, which limits the upside of invariance methods. What remains is a method transfer (IRM, group-DRO or TTA with country environments) that no one has published. That is medium novelty and plausible at KDD or ECML-PKDD, but reviewers will ask why invariance should help when the pooled model is already about 94% global.

**Sharper version (medium; could reach NOVEL with a strong result):** "A leave-one-country-out domain-generalisation benchmark on JKP's ~93 countries that targets *worst-country and emerging/frontier-market* risk, comparing ERM-global, GENet-style global+local, group-DRO, IRM/V-REx and TTA. It would include diagnostics of which characteristics are invariant vs local, and test-time adaptation for markets with short histories." Extra queries #12 and #14 returned nothing on worst-group or DG benchmarks for international equities.

## Feasibility
- **Data:**
  - JKP Global Factor Data: country × factor portfolio returns for 153 factors in 93 countries ([ReplicationCrisis repo](https://github.com/bkelly-lab/ReplicationCrisis); [tidyfinance `download_data_jkp`](https://rdrr.io/cran/tidyfinance/man/download_data_jkp.html)). This data is free.
  - Stock-level international characteristics, which give the strongest version, come via WRDS **[WRDS]**.
  - Without WRDS, the "assets" are country-factor portfolios. That is weaker: much smaller cross-sections per country, and harder to compare with the stock-level papers above.
- **Compute:** one consumer GPU is enough.
- **Effort:** about 5–7 person-months.
- **Skills gap:** domain-generalisation methods (IRM/DRO are easy to implement with libraries such as DomainBed-style code), international data cleaning (currency, coverage) and finance evaluation. Moderate.
- **Feasibility score: 3/5** (drops to 2/5 if stock-level data is insisted on without WRDS).

## Venue fit
- KDD or ECML-PKDD (applied data science / domain-generalisation application).
- ICDM.
- ICAIF as a safer option.
- An A* ML venue would need a new DG insight, for example environments that are heterogeneous in sample size and time span.
