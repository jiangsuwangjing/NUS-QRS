# ma-temporal-link-prediction — Novelty screening

**Idea:** Predict M&A targets and acquirer–target pairs as temporal link prediction on firm graphs built from EDGAR (TNIC/ETNIC similarity plus 10-K text, and possibly supply-chain edges), with deal labels taken from EDGAR merger filings (8-K Items 1.01/2.01, DEFM14A, SC TO-T, S-4) (gap GM-I3). *Clarification:* there are two possible contributions: (i) a public benchmark that needs no SDC/WRDS, and (ii) a temporal-graph model.

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API (sort=**submittedDate**) | `(all:"mergers and acquisitions" OR all:merger OR all:"acquisition target" OR all:takeover OR all:acquirer) AND (all:"link prediction" OR all:graph OR all:"knowledge graph" OR all:"neural network")` | 3,370 | 0 in the newest 30 (astrophysics "mergers" noise), so the query was re-scoped in #3 |
| 2 | OpenAlex (from 2022) | `acquirer target pair prediction machine learning mergers acquisitions link prediction` | 1,324 | 5: EJOR 2024 bank mergers (text), PLoS ONE 2023 economic complexity, Cogent 2025 transformer M&A target (energy), SSRN 2026 Asia target ML, Financial Review 2026 labour-similarity and M&A |
| 3 | arXiv API | `(all:"mergers and acquisitions" OR all:"M&A" OR all:"takeover target" OR all:"acquisition prediction") AND (cat:cs.LG OR cat:cs.CL OR cat:cs.SI OR cat:q-fin.* OR cat:stat.ML OR cat:cs.AI)` | 7,170 | 5: **2404.07298 (TDIN, temporal dynamic industry networks)**, 2104.01757 (GraphSAGE M&A), 2404.07179 (patent similarity), 2608.17223 (EMNLP'26 temporal-leakage audit with an M&A signal), 2110.09315 |
| 4 | WebSearch-ACM / OpenReview | `site:dl.acm.org OR site:openreview.net company acquisition prediction graph neural network Crunchbase acquirer target link prediction` | 10 | 4: **Li, Shou, Treleaven & Wang, "Graph Neural Network for M&A Prediction" (ICAIF'21)** (fetched); VTT "Pairwise acquisition prediction with SHAP" [unverified]; 2402.03910 (acquisition network, EPJ Data Sci 2024); a USPTO patent on ML for prospective acquisitions |
| 5 | OpenAlex (from **2025-06-01**) | `merger acquisition prediction graph neural network temporal knowledge graph` | 461 | 1 weak: "Heterogeneous GraphSAGE … hidden debt risk in M&A" (ICDEIS 2026). Nothing on pair prediction. |
| 6 | OpenAlex | `Modeling contagious merger and acquisition via point processes with a profile regression prior` (IJCAI 2016, found via 2404.07298 refs) | 44 | Not indexed as its own record. The reference appears only in 2404.07298's bibliography [unverified]. |
| 7 | OpenAlex | `Graph neural network for merger and acquisition prediction` | 1,995 | 1: "Leveraging Social Networks for M&A Forecasting" (LNCS 2023). The ICAIF'21 paper is not indexed, so it was confirmed by fetching the UCL accepted manuscript. |
| 8 | arXiv API (sort=**submittedDate**), sharper version | `(all:"merger agreement" OR all:DEFM14A OR all:"tender offer" OR all:"8-K") AND (all:dataset OR all:benchmark OR all:prediction)` | 92 | 1: **2607.08346** (grounded 8-K event extraction, a possible label source). No EDGAR-derived M&A prediction benchmark found. |
| 9 | Semantic Scholar | — | — | Not used; it returned HTTP 429 earlier in this batch. |

## Citation traversal
- **Yang 2404.07298 (TDIN).**
  - **Backward (19 refs):**
    - Hoberg & Phillips (RFS 2010), text-based product-market synergies predicting merger pairs.
    - Harford, Schonlau & Stanfield (Mgmt Sci 2019), trade links and mergers.
    - DyRep (ICLR'19); RMTPP (KDD'16); an IJCAI'16 point-process M&A contagion model.
    - Classic takeover-likelihood logit papers.
  - **Forward (4 citers):** all low-tier: federated learning for M&A synergy; a JOEUC case study; LightGBM+SMOTE completion; an LNNS attention model. **Nothing closer, and no follow-up at an A/A* venue.**
- **Katsafados et al. (EJOR 2024), bank-merger text ML.**
  - **Backward (110 refs):** the takeover-prediction canon (Palepu-style logits; JBF 2003 binary choice; EJOR 1997 rough sets; narrative disclosures EJOR 2009). No graph or pair work.
  - **Forward (~56):** mostly distress and credit ML. The only M&A item is "Fine-tuning transformer models for M&A target prediction in the U.S. energy sector" (Cogent 2025), a single-node target model. Nothing closer.

## Closest prior work
1. [A Deep Learning Method for Predicting Mergers and Acquisitions: Temporal Dynamic Industry Networks](https://arxiv.org/abs/2404.07298) (arXiv preprint, 2024; code released), by Dayu Yang. It models *when* an acquirer bids (temporal point process) and *which* target it picks (GNN choice module). The graph is a dynamic TNIC network with 10-K Item 1 text embeddings and peer effects, over 1997–2020. **Difference:** labels come from SDC Platinum and financials from Compustat (both [WRDS]/proprietary). There is no standardized link-prediction protocol or public benchmark. **This is essentially the proposed method, so the modelling idea is taken.**
2. [Graph Neural Network for Merger and Acquisition Prediction](https://discovery.ucl.ac.uk/10151274/2/Treleaven_Graph%20neural%20network%20for%20merger%20and%20acquisition%20prediction_AAM.pdf) (ACM ICAIF, 2021; confirmed from the fetched accepted manuscript), by Li, Shou, Treleaven & Wang. A GNN on a CrunchBase/TechCrunch heterogeneous graph predicts which companies get acquired. **Difference:** node classification (target only, not pairs), apparently with a random 5-fold split, on startup data rather than public firms.
3. [Product Market Synergies and Competition in Mergers and Acquisitions: A Text-Based Analysis](https://doi.org/10.1093/rfs/hhq053) (Review of Financial Studies, 2010), by Hoberg & Phillips. 10-K product-similarity pairs predict which firms merge and the outcomes. **Difference:** econometric pair model, not ML. It is the strong pair-level baseline any graph model must beat.
4. [Machine learning in bank merger prediction: A text-based approach](https://doi.org/10.1016/j.ejor.2023.07.039) (EJOR, 2024), by Katsafados et al. Text plus financials ML for bank targets. **Difference:** single-node targets in one industry, with no graph.
5. [Predicting Mergers and Acquisitions using Graph-based Deep Learning](https://arxiv.org/abs/2104.01757) (arXiv preprint, 2021), by Venuti. GraphSAGE on an enterprise-company graph. **Difference:** small, static, accuracy metric.

Also relevant:
- [Harford, Schonlau & Stanfield, "Trade Relationships, Indirect Economic Links, and Mergers"](https://doi.org/10.1287/mnsc.2017.2938) (Mgmt Sci 2019): supply-chain links predict mergers, which bears on an EDGAR supply-chain-graph extension.
- [Albora et al. 2404.07179](https://arxiv.org/abs/2404.07179): patent-similarity M&A forecasting.
- [Dolphin et al. 2607.08346](https://arxiv.org/abs/2607.08346): 8-K event extraction, a possible public label source.

## Delta statement
TDIN (2404.07298) already frames acquirer–target choice on a temporal TNIC+text graph. The only uncovered pieces are (a) a **public, SDC-free label set** from EDGAR merger filings with PIT features, and (b) a **standardized temporal link-prediction evaluation**: TGB-style splits, historical/inductive negative sampling and EdgeBank-type baselines. Neither has been released.

## Verdict: INCREMENTAL (low; method close to TAKEN)
The "M&A as temporal graph prediction on TNIC + 10-K text" model is TAKEN by Yang 2404.07298. Pair-level prediction from text similarity has been established since Hoberg & Phillips (2010), and GNN M&A prediction appeared at ICAIF'21. A new model would be judged against TDIN and would need SDC to compare like-for-like. There is a further conceptual issue: M&A edges are one-shot and the target node disappears, so standard temporal-link-prediction machinery (memory, EdgeBank, repeated edges) fits poorly. Reviewers at KDD/ICDM will notice.

**Sharper version (medium at best):** *"EDGAR-MA: a public PIT acquirer–target benchmark (labels from SC TO-T/DEFM14A/S-4/8-K 1.01, validated on a sample against press releases). It shows that random negative sampling and non-PIT similarity features (e.g. full-sample LLM embeddings) inflate M&A pair-prediction metrics, using TDIN, Hoberg–Phillips and TGB baselines under a time-respecting protocol."* Extra query #8 found no EDGAR-derived M&A benchmark. It would be better folded into `edgar-supply-chain-graph` as a second downstream task than run as a standalone paper.

## Feasibility
*Link check:* the sandbox proxy blocks sec.gov [URLs not fetched]. TDIN's GitHub code is listed in the arXiv comment (not fetched).
- **Data:**
  - [EDGAR full-text search and form-type indices](https://www.sec.gov/edgar/search/) [URL not fetched]: SC TO-T, DEFM14A, S-4 and 8-K are free, but linking target to acquirer CIK needs parsing and entity resolution.
  - [Hoberg–Phillips TNIC/ETNIC](https://hobergphillips.tuck.dartmouth.edu/): free, keyed to gvkey.
  - SDC Platinum is the gold-standard label set [WRDS/LSEG, paywalled]; it is needed to validate public labels and to compare with TDIN.
  - Compustat financials [WRDS] could be replaced by SEC Financial Statement Data Sets from 2009 onward.
- **Compute:** light; temporal GNN baselines fit on one GPU.
- **Effort:** about 5–6 person-months, mostly label construction, deal-outcome cleaning and acquirer–target resolution.
- **Skills gap:**
  - Corporate-finance M&A conventions (announced vs completed deals, public vs private targets).
  - Temporal graph learning evaluation (TGB negative-sampling pitfalls).
  - Extreme class imbalance, evaluated with Hits@k and AUPRC.
- **Feasibility score: 3/5.** Labels are laborious, and a credible comparison with prior work needs [WRDS] SDC.

## Venue fit
- **ICAIF:** the most plausible venue for a public M&A benchmark.
- **KDD Applied Data Science or CIKM resource track:** fit only if the benchmark is large and carefully validated.
- **ICDM:** possible for a short paper on the evaluation-pitfall angle.
- Standalone A* (NeurIPS/ICML) is unlikely given TDIN.
