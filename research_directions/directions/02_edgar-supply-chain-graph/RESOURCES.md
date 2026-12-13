# Resources — EDGAR-SCG: An Open, Point-in-Time US Customer–Supplier Disclosure Graph from SEC Filings, with a Threshold-Aware Temporal Link-Prediction Benchmark

*Direction 02 of 10. A self-contained resource pack for whoever carries out this direction. Generated 2026-12-13 from
every file written for this idea in Phases 1–7 (landscape, screening, deep dive, review, verification).*

**Pitch.** Release the first *open*, filing-date-stamped, full-universe US customer–supplier disclosure graph (core 2010–2025) built only from EDGAR, with a threshold-aware event schema, point-in-time entity resolution audited for survivorship, and a leakage-safe temporal link-prediction benchmark (edge birth and death).

**Start here:** [proposal.md](proposal.md) (plan, method, evaluation, timeline) → [review.md](review.md) (what a hostile
reviewer attacked and how the plan changed) → [related_work.md](related_work.md) (annotated closest work) →
[novelty_check.md](novelty_check.md) (search logs you can re-run, Phase 7 citation audit) → [references.bib](references.bib).

Contents: 1. Reading list · 2. Closest prior work · 3. Datasets · 4. Code repositories · 5. Venues and deadlines ·
6. All papers cited in this direction (51) · 7. More papers found while screening this idea (11) · 8. Wider
context · 9. Tools for keeping the literature current · 10. Open checks before starting

## 1. Reading list and skills (in reading order)

Skills: EDGAR bulk access; PIT entity resolution; temporal-graph evaluation; datasheets.

1. Cohen & Frazzini, *Economic Links and Predictable Returns*, JF 2008.
2. Ellis, Fee & Thomas, *Proprietary Costs and the Disclosure of Information About Customers*, JAR 2012 ([doi](https://doi.org/10.1111/j.1475-679x.2012.00441.x)). Why identities are withheld.
3. Yang & Zhang, [2607.15640](https://arxiv.org/abs/2607.15640), then [2608.09089](https://arxiv.org/abs/2608.09089).
4. Li, *Sylvester* (ICAIF 2026, [doi](https://doi.org/10.1145/3858063.3858732)). Lifecycle-aware ER.
5. Poursafaei et al., [2207.10128](https://arxiv.org/abs/2207.10128). EdgeBank and negatives.
6. Huang et al., TGB, NeurIPS 2023 D&B ([doi](https://doi.org/10.52202/075280-0099)).
7. Chang et al., [2407.18772](https://arxiv.org/abs/2407.18772). Supply-chain temporal link prediction.
8. DeXposure, [2511.22314](https://arxiv.org/abs/2511.22314). The shape of an accepted finance-graph dataset paper.

## 2. Closest prior work (novelty delta)

These are the papers a reviewer will compare you against. Re-check them for new versions before submitting.

| Work | Source | Universe / years | Timestamp | Unnamed customers | Open? | Benchmark |
|---|---|---|---|---|---|---|
| Cohen & Frazzini 2008 | Compustat Segments [WRDS] | US 1980–2004 | fiscal year | dropped | no | spillover |
| Ellis, Fee & Thomas 2012 | hand-collected 10-Ks | US sample | fiscal year | studied (why withheld) | no | none |
| S&P BRA / RedGraphs (product) | 10-K/10-Q/8-K + other | ~1.6M rel., 2005– (vendor) | as-of stamped (vendor) | not stated | **no (paid)** | none |
| Yang & Zhang 2607.15640 / 2608.09089 | 10-K/20-F, LLM agents | 42 firms; 24 firms 2014–25 | filing-based | resolved (snapshot) | no | none / crash risk |
| Xiang 2508.12044; Chang 2407.18772 | non-EDGAR transactions | 88k firms; product-level | period | n/a | no / simulator only | link prediction |
| Sylvester (ICAIF 2026) | GLEIF+EDGAR+Wikidata | entity lifecycle | dated | n/a | yes | ER only |
| **EDGAR-SCG (this)** | **10-K (+10-Q/8-K if pilot pays off)** | **all filers, 2010–2025 (v2: 2001–)** | **acceptance datetime** | **kept; labelled de-anonymisation** | **yes (CC-BY)** | **T1 birth/death, threshold-aware; PIT ER audit; pitfall study** |

## 3. Datasets

Copied from the proposal. "Link checked" notes come from alex's machine (2026-12-12/13); the cloud sandbox could not
open data hosts.

Links checked 2026-12-12 and re-checked by the reviewer 2026-12-13 (all 200). Bulk crawling will use a **real contact User-Agent**, as SEC fair-access requires (not the placeholder used for link checks), at ≤10 req/s.

| Dataset | Use | Link | Licence / cost |
|---|---|---|---|
| EDGAR full-index + Archives | enumeration, text, timestamps | https://www.sec.gov/Archives/edgar/full-index/ | public domain, free |
| EDGAR full-text search (2001–) | discovery, audits | https://efts.sec.gov/LATEST/search-index?q=... | free |
| SEC submissions API | dated `formerNames`, SIC (PIT name table) | https://data.sec.gov/submissions/CIK##########.json | free |
| SEC Financial Statement Data Sets (2009–) | revenue/costs for the upper-bound filter | https://www.sec.gov/dera/data/financial-statement-data-sets | free |
| SEC Financial Statement **and Notes** Data Sets (monthly) | XBRL `ConcentrationRiskPercentage` with customer members, as a validation set [to verify] | https://www.sec.gov/dera/data/financial-statement-and-notes-data-set | free |
| TGB library | T1 loaders/evaluator | https://github.com/shenyangHuang/TGB | MIT |
| Stooq daily prices | T3 sanity check only | https://stooq.com/db/h/ | free; ticker-keyed; lacks most delisted firms |
| CRSP / Compustat Segments | full T3; coverage comparison | via WRDS | **[WRDS]**, optional |
| Hoberg–Phillips TNIC | follow-up T2 only | https://hobergphillips.tuck.dartmouth.edu/ | free; gvkey-keyed, no CIK crosswalk (reviewer-checked) |

**Without WRDS:** validate coverage with the whole-filing gold set, XBRL facts (if present) and published Cohen–Frazzini statistics. T3 stays a sanity check: EDGAR has no free historical CIK→ticker map.

## 4. Code repositories

- https://github.com/shenyangHuang/TGB — mentioned in proposal.md

## 5. Venues and deadlines

**Target venues + 2027 deadlines:**
- **CIKM 2027 Resource track. Primary target.** 2026 dates: abstract 30 May 2026, paper 6 Jun 2026 (official CIKM 2026 page, checked 2026-12-12). 2027 TBA, expect ~late May/early June 2027. Scope: resource + quality audit + T1.
- **ACM ICAIF 2027. Follow-up paper** (M&A task T2 and full spillover T3). The 2026 deadline was 9 Aug 2026 after an extension (organiser notice via WebSearch). 2027 TBA, expect ~early August 2027.
- **KDD 2028 Datasets & Benchmarks, Cycle 1. Alternative for the follow-up.** KDD 2027 D&B Cycle 2 (abstract 18 Jan 2027, verified on kdd2027.kdd.org) is too early. KDD 2028 Cycle 1 is TBA, expect ~late July 2027.
- NeurIPS E&D (May 2027) is dropped as too early.

## 6. All papers cited in this direction

Every arXiv id and DOI that appears in this folder. Titles come from the arXiv API and OpenAlex (2026-12-13); all
were checked with `lit.py verify` in Phase 7. "Cited in" names the file(s) to open for the annotation.

| Title | First author | Year | Link | Cited in |
|---|---|---|---|---|
| Reconstructing firm-level production networks through cross-country transfer learning | Horst et al. | 2026 | [arXiv:2612.01820](https://arxiv.org/abs/2612.01820) | novelty_check, references, related_work |
| Neuro-Symbolic Reasoning for Electronics Supply Chain Knowledge Graphs | Elhambakhsh et al. | 2026 | [arXiv:2611.39033](https://arxiv.org/abs/2611.39033) | novelty_check, references |
| Agent-Based Disruption Simulation on an Edge-Level Product-Annotated Supply Network of the Automotive Industry | Rolf et al. | 2026 | [arXiv:2611.01706](https://arxiv.org/abs/2611.01706) | novelty_check |
| Predicting the Financial Impact of Supply Chain Risk for Major AI-Related Semiconductor Firms: A Heterogeneous Graph Patch Transformer Approach | Hur et al. | 2026 | [arXiv:2609.32741](https://arxiv.org/abs/2609.32741) | novelty_check |
| A Training-Free, Alignment-Free Approach to Corporate Intelligence: Application to SEC Filings | Delpech | 2026 | [arXiv:2609.11620](https://arxiv.org/abs/2609.11620) | novelty_check, proposal, references, related_work, review |
| Corporate-Family Resolution Is Not a String-Matching Problem: A Public Benchmark Stratified by Name Visibility | Gupta | 2026 | [arXiv:2609.04269](https://arxiv.org/abs/2609.04269) | novelty_check |
| Do Customer Disclosures Affect Suppliers' Internal Capital Allocation Decisions? | Nam | 2026 | [arXiv:2608.27598](https://arxiv.org/abs/2608.27598) | novelty_check |
| Extreme Value Alpha and Crash Risk: Separating Structural Tails from Lottery Tails with LLM-Extracted Disclosure Networks | Zhang et al. | 2026 | [arXiv:2608.09089](https://arxiv.org/abs/2608.09089) | novelty_check, proposal, references, related_work, review |
| Synthetic supply networks | Ng et al. | 2026 | [arXiv:2608.03716](https://arxiv.org/abs/2608.03716) | novelty_check, references |
| LLM Latent Edge Measurement: Point-in-Time Economic Graphs for Quantitative Investing from Corporate Disclosures | Yang et al. | 2026 | [arXiv:2607.15640](https://arxiv.org/abs/2607.15640) | novelty_check, proposal, references, related_work, review |
| LLM-Enhanced Dynamic Financial Knowledge Graphs for Cross-Entity Signal Propagation and alpha discovery | Zhang | 2026 | [arXiv:2607.10932](https://arxiv.org/abs/2607.10932) | novelty_check |
| Grounded Event Extraction from SEC 8-K Filings with a Fine-Grained Taxonomy | Dolphin et al. | 2026 | [arXiv:2607.08346](https://arxiv.org/abs/2607.08346) | novelty_check, references, related_work |
| Supply Chain Propagation of Textual Signals: LLM Embeddings and Cross-Sectional Return Predictability | Yılkı | 2026 | [arXiv:2606.29290](https://arxiv.org/abs/2606.29290) | novelty_check |
| Snippet-Driven Supply Chain Discovery with LLMs: Scaling Visibility in China | Fukada et al. | 2026 | [arXiv:2605.27845](https://arxiv.org/abs/2605.27845) | novelty_check, references, related_work, review |
| Improving the Completeness and Comparability of Segment Disclosures: A Large Language Model Approach | Liu et al. | 2026 | [arXiv:2605.23924](https://arxiv.org/abs/2605.23924) | novelty_check, proposal, references, related_work, review |
| Reconstructing temporal multi-relational firm networks at scale using large language models. The case of the semiconductor industry | Köse et al. | 2026 | [arXiv:2605.15842](https://arxiv.org/abs/2605.15842) | novelty_check, proposal, references, related_work, review |
| Cross-Stock Predictability via LLM-Augmented Semantic Networks | Huang et al. | 2026 | [arXiv:2604.19476](https://arxiv.org/abs/2604.19476) | novelty_check, references, related_work, review |
| Extracting a Temporal Supply Chain Knowledge Graph from a Large-Scale News Corpus: Evidence from Ukraine’s Drone Industry | Heß | 2026 | [doi:10.34726/hss.2026.137842](https://doi.org/10.34726/hss.2026.137842) — reposiTUm (TU Wien) | novelty_check |
| Sylvester: A Benchmark and Empirical Study of Lifecycle-Aware Entity Resolution on Open Financial Data | Li | 2026 | [doi:10.1145/3858063.3858732](https://doi.org/10.1145/3858063.3858732) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, proposal, references, related_work, review |
| Supply chain mapping through retrieval-augmented generation: applications to the electronics industry | Jackson et al. | 2026 | [doi:10.1080/01605682.2025.2608868](https://doi.org/10.1080/01605682.2025.2608868) — Journal of the Operational Research Society | novelty_check, references, related_work |
| Firm-level production networks: What do we (really) know? | Bacilieri et al. | 2026 | [doi:10.1016/j.jedc.2026.105313](https://doi.org/10.1016/j.jedc.2026.105313) — Journal of Economic Dynamics and Control | novelty_check, references, related_work |
| Modeling Inter-Firm Dependencies with Temporal Graph Neural Networks for Stock Price Prediction | Chen et al. | 2026 | [doi:10.1016/j.ject.2026.09.001](https://doi.org/10.1016/j.ject.2026.09.001) — Journal of Economy and Technology | novelty_check |
| DeXposure: A Dataset and Benchmarks for Inter-protocol Credit Exposure in Decentralized Financial Networks | Wu et al. | 2025 | [arXiv:2511.22314](https://arxiv.org/abs/2511.22314) | novelty_check, proposal, references, related_work |
| InterCorpRel-LLM: Enhancing Financial Relational Understanding with Graph-Language Models | Sun et al. | 2025 | [arXiv:2510.09735](https://arxiv.org/abs/2510.09735) | novelty_check, references, related_work, review |
| FinReflectKG: Agentic Construction and Evaluation of Financial Knowledge Graphs | Arun et al. | 2025 | [arXiv:2508.17906](https://arxiv.org/abs/2508.17906) | novelty_check, proposal, references, related_work |
| Graph Neural Poisson Models for Supply Chain Relationship Forecasting | Xiang et al. | 2025 | [arXiv:2508.12044](https://arxiv.org/abs/2508.12044) | novelty_check, proposal, references, related_work, review |
| FinReflectKG: Agentic Construction and Evaluation of Financial Knowledge Graphs | Arun et al. | 2025 | [doi:10.1145/3768292.3770363](https://doi.org/10.1145/3768292.3770363) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, references, related_work |
| Supply Chain Network Extraction and Entity Classification Leveraging Large Language Models | Liu et al. | 2024 | [arXiv:2410.13051](https://arxiv.org/abs/2410.13051) | novelty_check, references, related_work |
| Learning production functions for supply chains with graph neural networks | Chang et al. | 2024 | [arXiv:2407.18772](https://arxiv.org/abs/2407.18772) | novelty_check, proposal, references, related_work, review |
| A Deep Learning Method for Predicting Mergers and Acquisitions: Temporal Dynamic Industry Networks | Yang | 2024 | [arXiv:2404.07298](https://arxiv.org/abs/2404.07298) | novelty_check, references, related_work |
| SupplyGraph: A Benchmark Dataset for Supply Chain Planning using Graph Neural Networks | Wasi et al. | 2024 | [arXiv:2401.15299](https://arxiv.org/abs/2401.15299) | novelty_check, proposal, references, related_work, review |
| Supply Chain Network Extraction and Entity Classification Leveraging Large Language Models | Liu et al. | 2024 | [doi:10.1109/bigdata62323.2024.10826017](https://doi.org/10.1109/bigdata62323.2024.10826017) — IEEE International Conference on Big Data (BigData) | novelty_check, references, related_work |
| Reconstructing supply networks | Mungo et al. | 2024 | [doi:10.1088/2632-072x/ad30bf](https://doi.org/10.1088/2632-072x/ad30bf) — Journal of Physics Complexity | novelty_check, references |
| Temporal Graph Benchmark for Machine Learning on Temporal Graphs | Huang et al. | 2023 | [arXiv:2307.01026](https://arxiv.org/abs/2307.01026) | novelty_check, related_work |
| CompanyKG: A Large-Scale Heterogeneous Graph for Company Similarity Quantification | Cao et al. | 2023 | [arXiv:2306.10649](https://arxiv.org/abs/2306.10649) | novelty_check, proposal, references, related_work |
| Temporal Graph Benchmark for Machine Learning on Temporal Graphs | Huang et al. | 2023 | [doi:10.52202/075280-0099](https://doi.org/10.52202/075280-0099) — neural information processing systems | novelty_check, proposal, references, related_work |
| Modeling Momentum Spillover with Economic Links Discovered from Financial Documents | Chung et al. | 2023 | [doi:10.1145/3604237.3626862](https://doi.org/10.1145/3604237.3626862) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, proposal, references, related_work |
| Reconstructing production networks using machine learning | Mungo et al. | 2023 | [doi:10.1016/j.jedc.2023.104607](https://doi.org/10.1016/j.jedc.2023.104607) — Journal of Economic Dynamics and Control | novelty_check, references |
| Towards Better Evaluation for Dynamic Link Prediction | Poursafaei et al. | 2022 | [arXiv:2207.10128](https://arxiv.org/abs/2207.10128) | novelty_check, proposal, references, related_work, review |
| Using supply chain databases in academic research: A methodological critique | Culot et al. | 2022 | [doi:10.1111/jscm.12294](https://doi.org/10.1111/jscm.12294) — Journal of Supply Chain Management | novelty_check, references, related_work |
| EDGAR-CORPUS: Billions of Tokens Make The World Go Round | Loukas et al. | 2021 | [arXiv:2109.14394](https://arxiv.org/abs/2109.14394) | novelty_check, references, related_work |
| Temporal Graph Networks for Deep Learning on Dynamic Graphs | Rossi et al. | 2020 | [arXiv:2006.10637](https://arxiv.org/abs/2006.10637) | novelty_check, references, related_work |
| Supply Chain Disruptions: Evidence from the Great East Japan Earthquake* | Carvalho et al. | 2020 | [doi:10.1093/qje/qjaa044](https://doi.org/10.1093/qje/qjaa044) — The Quarterly Journal of Economics | novelty_check, references |
| Extracting supply chain maps from news articles using deep neural networks | Wichmann et al. | 2020 | [doi:10.1080/00207543.2020.1720925](https://doi.org/10.1080/00207543.2020.1720925) — International Journal of Production Research | novelty_check, references, related_work |
| Trade Relationships, Indirect Economic Links, and Mergers | Harford et al. | 2018 | [doi:10.1287/mnsc.2017.2938](https://doi.org/10.1287/mnsc.2017.2938) — Management Science | novelty_check, references, related_work |
| Text-Based Network Industries and Endogenous Product Differentiation | Hoberg et al. | 2016 | [doi:10.1086/688176](https://doi.org/10.1086/688176) — Journal of Political Economy | novelty_check, references, related_work |
| The Network Origins of Aggregate Fluctuations | Acemoğlu et al. | 2012 | [doi:10.3982/ecta9623](https://doi.org/10.3982/ecta9623) — Econometrica | novelty_check, references |
| Proprietary Costs and the Disclosure of Information About Customers | Ellis et al. | 2012 | [doi:10.1111/j.1475-679x.2012.00441.x](https://doi.org/10.1111/j.1475-679x.2012.00441.x) — Journal of Accounting Research | novelty_check, proposal, references, related_work, review |
| Market Segmentation and Cross‐predictability of Returns | Menzly et al. | 2010 | [doi:10.1111/j.1540-6261.2010.01578.x](https://doi.org/10.1111/j.1540-6261.2010.01578.x) — The Journal of Finance | novelty_check, references, related_work |
| Product Market Synergies and Competition in Mergers and Acquisitions: A Text-Based Analysis | Hoberg et al. | 2010 | [doi:10.1093/rfs/hhq053](https://doi.org/10.1093/rfs/hhq053) — Review of Financial Studies | novelty_check, references, related_work |
| Economic Links and Predictable Returns | Cohen et al. | 2008 | [doi:10.1111/j.1540-6261.2008.01379.x](https://doi.org/10.1111/j.1540-6261.2008.01379.x) — The Journal of Finance | novelty_check, references, related_work |

## 7. More papers found while screening this idea

Papers that appear in the screening notes for this idea ([edgar-supply-chain-graph](../../02_screening/edgar-supply-chain-graph.md), [ma-temporal-link-prediction](../../02_screening/ma-temporal-link-prediction.md)) but not in the final folder. They include the
papers that killed earlier versions of the idea, and adjacent work. Use them for related-work sections and for
avoiding ideas that are already taken.

| Title | First author | Year | Link | Screening note |
|---|---|---|---|---|
| LACRM: LLM-Guided Mining of Directed Advertiser Competition Relationships in E-Commerce Advertising | Shi et al. | 2026 | [arXiv:2610.13959](https://arxiv.org/abs/2610.13959) | edgar-supply-chain-graph |
| FirmCORe: A Benchmark for Structured Reasoning about Inter-Firm Collaboration Opportunities | Du et al. | 2026 | [arXiv:2609.17128](https://arxiv.org/abs/2609.17128) | edgar-supply-chain-graph |
| Temporal Leakage in Financial News NLP: A Multi-Architecture Audit with a Regime-Specific M&A Signal | Xue et al. | 2026 | [arXiv:2608.17223](https://arxiv.org/abs/2608.17223) | ma-temporal-link-prediction |
| TRACE: Temporal Rule-Anchored Chain-of-Evidence on Knowledge Graphs for Interpretable Stock Movement Prediction | Ding et al. | 2026 | [arXiv:2603.12500](https://arxiv.org/abs/2603.12500) | edgar-supply-chain-graph |
| Enhancing Supply Chain Transparency in Emerging Economies Using Online Contents and LLMs | Jin et al. | 2024 | [arXiv:2412.16922](https://arxiv.org/abs/2412.16922) | edgar-supply-chain-graph |
| Machine learning-based similarity measure to forecast M&A from patent data | Albora et al. | 2024 | [arXiv:2404.07179](https://arxiv.org/abs/2404.07179) | ma-temporal-link-prediction |
| Understanding Trends, Patterns, and Dynamics in Global Company Acquisitions: A Network Perspective | Kalhor et al. | 2024 | [arXiv:2402.03910](https://arxiv.org/abs/2402.03910) | ma-temporal-link-prediction |
| Exploiting Supply Chain Interdependencies for Stock Return Prediction: A Full-State Graph Convolutional LSTM | Liu | 2023 | [arXiv:2303.09406](https://arxiv.org/abs/2303.09406) | edgar-supply-chain-graph |
| Machine learning in bank merger prediction: A text-based approach | Katsafados et al. | 2023 | [doi:10.1016/j.ejor.2023.07.039](https://doi.org/10.1016/j.ejor.2023.07.039) — European Journal of Operational Research | ma-temporal-link-prediction |
| Predicting Status of Pre and Post M&A Deals Using Machine Learning and Deep Learning Techniques | Karatas et al. | 2021 | [arXiv:2110.09315](https://arxiv.org/abs/2110.09315) | ma-temporal-link-prediction |
| Predicting Mergers and Acquisitions using Graph-based Deep Learning | Venuti | 2021 | [arXiv:2104.01757](https://arxiv.org/abs/2104.01757) | ma-temporal-link-prediction |

## 8. Wider context

- Area landscapes (state of the art 2023–26, open problems quoted from papers, weaknesses, public data, gaps): [industry_firm](../../00_landscape/industry_firm.md), [nlp_llm_altdata](../../00_landscape/nlp_llm_altdata.md).
- Ideas near this one that were killed, with the killing papers: [02_screening/rejected.md](../../02_screening/rejected.md).
- How the whole search was run: [METHOD.md](../../METHOD.md); ranking: [03_selection/scores.md](../../03_selection/scores.md).

## 9. Tools for keeping the literature current

From the repo root: `python3 -I research_directions/tools/lit.py <cmd>` (no arguments prints help). It needs network
access to export.arxiv.org, api.openalex.org and api.crossref.org.
- `arxiv '<query>' sort=submittedDate max=20` for new arXiv papers on the core terms.
- `cites <arXiv id or DOI> n=25` for new papers citing the closest prior work (section 2); run monthly.
- `verify <id> ...` before adding any citation.
- The exact queries used so far are in the search-log tables of [novelty_check.md](novelty_check.md); re-run them in
  the month before submission.

## 10. Open checks before starting

Extraction recall on the 500-passage gold set by March 2027 decides CIKM vs KDD 2028 D&B; optional Compustat Segments coverage check needs WRDS.
