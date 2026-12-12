# edgar-supply-chain-graph — Novelty screening

**Idea:** Build a point-in-time US customer–supplier graph from 10-K major-customer disclosures (Regulation S-K "customers above 10% of revenue", plus named counterparties elsewhere in 10-K/10-Q/8-K) using LLM extraction and entity resolution to CIKs. Then pose it as (a) a temporal link-prediction benchmark with strict time splits and (b) a return-spillover benchmark (gap GM-I1). *Clarification:* the contribution is mainly a **resource plus benchmark**: dated edges for the full EDGAR universe across about 25 years. A new extraction method is not the point. The WRDS analogue is the Compustat Segments customer file used by Cohen & Frazzini (2008).

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(all:"supply chain" OR all:"customer-supplier" OR all:"supplier-customer") AND (all:10-K OR all:"SEC filings" OR all:EDGAR OR all:"annual reports") AND (all:LLM OR all:"language model" OR all:extraction)` | 3 | 1: 2606.29290 (withdrawn; LLM embeddings propagated along supply chains). 2609.11620 is tangential. |
| 2 | OpenAlex (from 2023) | `customer supplier relationships extracted from 10-K major customer disclosures large language model` | 4,698 | 0 ML papers. Corporate-finance uses of customer disclosures only (e.g. SSRN 7149643). |
| 3 | arXiv API (sort=**submittedDate**) | `(all:"supply chain" OR all:supplier OR all:"economic links") AND (all:"link prediction" OR all:"temporal graph" OR all:"knowledge graph") AND (all:firm OR all:company OR all:stock)` | 18 | 5: 2607.10932 (LLM dynamic KG, simulation only), 2605.27845 (LLM supply-chain discovery, China, CIFEr'26), 2508.12044 (dynamic supply-chain link prediction), 2412.16922, 2303.09406 |
| 4 | WebSearch-SSRN | `site:papers.ssrn.com supply chain network 10-K major customer disclosure textual extraction machine learning open dataset` | 10 | 4: 2410.13051 (LLM supply-chain extraction, IEEE BigData'24), RAG supply-chain mapping (JORS 2026), Wu, text-based supply-chain risk (Mgmt Sci 2024), and a commercial Apify scraper that pulls "suppliers, customers & dependencies from 10-K" (not academic) |
| 5 | OpenAlex (from **2025-06-01**) | `supply chain network constructed from SEC filings natural language processing customer supplier links stock return` | 73 | 2: 2607.10932, TRACE 2603.12500 |
| 6 | WebSearch-ACM | `site:dl.acm.org temporal link prediction supply chain network firms customer supplier dataset benchmark` | 10 | 3: **2605.15842** (temporal multi-relational firm networks with LLMs, Common Crawl), 2407.18772 (production-function GNN with temporal link prediction, AAAI'25), SupplyGraph 2401.15299 |
| 7 | WebSearch (Google) | `Chung Tanaka-Ishii "Modeling Momentum Spillover with Economic Links Discovered from Financial Documents" 10-K` | 10 | 1: 2604.19476. The abstract was not retrievable (an AMiner page fetch returned only metadata). |
| 8 | arXiv API | `(all:"customer concentration" OR all:"major customers" OR all:"principal customers" OR all:"economic links") AND (all:text OR all:LLM OR all:NLP OR all:graph)` | 3 | 1: 2607.15640 |
| 9 | WebSearch (GitHub/HF) | `github OR huggingface dataset customer supplier relationships extracted from SEC 10-K filings "10% of revenue" EDGAR open source` | 10 | 1 (commercial Apify actor; S&P "Business Relationships" is paid). **No open academic dataset found.** |
| 10 | OpenAlex (from 2024) | `open supply chain graph SEC EDGAR 10-K customers named entity resolution dataset release` | 27 | 1: 2607.15640 |
| 11 | arXiv API (sort=**submittedDate**) | `(all:"temporal graph benchmark" OR all:"temporal link prediction" OR all:"dynamic link prediction") AND (all:firm OR all:company OR all:financial OR all:"supply chain")` | 9 | 2: 2508.12044; DeXposure 2511.22314 (DeFi credit-exposure temporal graph benchmark, a format analogue) |
| 12 | Semantic Scholar | `customer supplier network extracted from 10-K filings link prediction` | — | HTTP 429 (rate-limited), so no results. Skipped. |

## Citation traversal
- **Yang & Zhang 2026 (2607.15640): backward (26 refs).**
  - Finance canon: Cohen & Frazzini 2008; Menzly & Ozbas 2010; shared-analyst and co-search peers.
  - Finance relation-extraction datasets: REFinD (SIGIR'23), FinRED (WWW'22), GPT-FinRE (FinNLP'23).
  - KG work: FinDKG (ICAIF'24), FinReflectKG (ICAIF'25), Liu & Meidani (IEEE BigData'24), Chung & Tanaka-Ishii (ICAIF'23).
  - Supply-chain mapping in operations research: IJPR 2025 (AlMahri, Xu & Brintrup), JORS 2026 RAG mapping.
  - A critique of supply-chain databases: J. Supply Chain Mgmt 2023.
  - None of these builds a multi-year, full-universe EDGAR graph.
- **Yang & Zhang 2026: forward.** 1 citer, 2608.09089 (same group), which uses "LLM-extracted disclosure networks" for crash risk. It is a downstream use and not a dataset. Nothing closer.
- **InterCorpRel-LLM (2510.09735): forward.** 3 citers: FirmCORe 2609.17128 (inter-firm collaboration reasoning benchmark), LACRM 2610.13959 (advertiser competition), and SSRN "Different networks of firms implied by the news". Nothing closer.
- **Chung & Tanaka-Ishii (ICAIF'23): forward.** 6 citers: 2607.15640, CrossAlpha (EMNLP Findings 2026), FinDKG, and three others. Nothing closer.

## Closest prior work
1. [LLM Latent Edge Measurement: Point-in-Time Economic Graphs for Quantitative Investing from Corporate Disclosures](https://arxiv.org/abs/2607.15640) (arXiv preprint, 2026), by Yang & Zhang. A multi-agent LLM reads the latest 10-K/20-F and outputs a directed, typed, PIT network with verbatim evidence. It also resolves unnamed counterparties such as "Customer A". **Difference:** one snapshot of 42 Nasdaq-100 firms (149 edges). Its "knowledge agents" use non-PIT parametric memory. There is no history, no temporal link-prediction task and no spillover test. **This is the most direct precedent, and it fixes the extraction design.**
2. [Reconstructing temporal multi-relational firm networks at scale using large language models. The case of the semiconductor industry](https://arxiv.org/abs/2605.15842) (arXiv preprint, 2026), by Köse et al. LLM relation extraction over Common Crawl yields a *temporal*, multi-relational firm network, validated against an S&P commercial supply-chain dataset. **Difference:** web text rather than regulatory filings, one industry, and an ORBIS-based universe (proprietary). There is no link-prediction or return benchmark.
3. [Graph Neural Poisson Models for Supply Chain Relationship Forecasting](https://arxiv.org/abs/2508.12044) (arXiv preprint, 2025), by Xiang et al. Dynamic link prediction on an 87,969-firm supply-chain graph over 17 periods (AUC about 0.94). **Difference:** the data source is not EDGAR and not PIT text. The *task* of temporal supply-chain link prediction is therefore not new.
4. [InterCorpRel-LLM: Enhancing Financial Relational Understanding with Graph-Language Models](https://arxiv.org/abs/2510.09735) (arXiv preprint, 2025), by Sun et al. GNN+LLM supply-relation prediction and industry classification. **Difference:** trained on proprietary FactSet supply chains, static, with no public release.
5. [Modeling Momentum Spillover with Economic Links Discovered from Financial Documents](https://doi.org/10.1145/3604237.3626862) (ACM ICAIF, 2023), by Chung & Tanaka-Ishii. Economic links are mined from financial documents and used for momentum spillover. **Difference:** [abstract not read; details unverified]. It appears to target spillover rather than a released, dated graph benchmark. *Read before committing.*

Also relevant:
- Cohen & Frazzini, [Economic Links and Predictable Returns](https://doi.org/10.1111/j.1540-6261.2008.01379.x) (JF 2008), the WRDS-based customer graph and the null to beat.
- [FinReflectKG](https://arxiv.org/abs/2508.17906) (ICAIF'25), a KG of only the latest S&P 100 10-Ks.
- [CompanyKG](https://arxiv.org/abs/2306.10649) (IEEE TBD), a static graph.

## Delta statement
None of these papers releases a **multi-decade, full-universe, filing-date-stamped US customer–supplier edge list built only from EDGAR**. None pairs it with a strict time-split temporal link-prediction benchmark and a PIT spillover-portfolio task, or measures the graph's coverage and bias against the Compustat customer-segment file.

## Verdict: NOVEL (medium; novelty rests on the resource, not the method)
LLM extraction of firm relations from 10-Ks (2607.15640), LLM-built temporal firm networks (2605.15842) and temporal supply-chain link prediction (2508.12044) all exist, so no single *method* component is new. What is missing is the public, PIT, full-universe EDGAR graph plus benchmark tasks. That is a legitimate dataset/benchmark contribution: CompanyKG and DeXposure show the format gets accepted. The main reviewer attack will be "this is Compustat Segments re-derived". The answer has to be measured: coverage of unnamed customers, 10-Q/8-K edges and private counterparties, plus exact filing timestamps. The risk is moderate that Yang & Zhang (VinePeak) scale up their 42-firm pipeline first.

**Sharper version:** *"EDGAR-SCG: a 1994–2025 filing-date-stamped customer–supplier graph with audited entity resolution (including LLM resolution of anonymised 'Customer A' mentions), measured against Compustat Segments [WRDS, optional] for coverage bias. It comes with TGB-style temporal link-prediction splits and a PIT Cohen–Frazzini spillover replication with costs."* Queries 9–11 found no open equivalent.

## Feasibility
*Link check:* the sandbox proxy blocks sec.gov and huggingface.co, so these URLs are standard but were not fetched in this run.
- **Data:**
  - [SEC EDGAR full-text and submissions API](https://www.sec.gov/edgar/search/) [URL not fetched]: 10-K Item 1/7 and notes (customer concentration).
  - [EDGAR-CORPUS on HF](https://huggingface.co/datasets/eloukas/edgar-corpus) [URL not fetched]: 10-K sections, 1993–2020.
  - [SEC company_tickers.json](https://www.sec.gov/files/company_tickers.json) [URL not fetched] for CIK mapping.
  - Returns from free sources (Stooq/Yahoo, with survivorship caveats). CRSP would be better [WRDS].
  - Compustat Segments for validation only [WRDS, optional].
- **Compute:** extraction with a regex prefilter plus a quantized 7–8B LLM over roughly 150k 10-Ks fits a single consumer GPU in days to a couple of weeks. TGN/TGB baselines are light.
- **Effort:** about 5–7 person-months. Entity resolution of free-text customer names ("Wal-Mart Stores", "a large retailer") to CIKs, including subsidiaries, is the main time sink.
- **Skills gap:**
  - Large-scale document processing and entity resolution.
  - Temporal graph learning (TGN, DyRep, EdgeBank baselines, TGB evaluation).
  - Event-study and portfolio methodology for the spillover task.
- **Feasibility score: 4/5** (data is free; labour is the bottleneck).

## Venue fit
- **KDD (Datasets and Benchmarks / Applied Data Science track)** or the **CIKM resource track**: these value released graph datasets and benchmarks.
- **NeurIPS Datasets & Benchmarks:** plausible if the temporal link-prediction benchmark is rigorous.
- **ACM ICAIF:** the safest fit, since the spillover angle suits finance-ML reviewers.
- **ACL/EMNLP:** fits only if the entity-resolution and extraction component is the headline.
