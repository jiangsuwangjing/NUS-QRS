# Novelty check: edgar-supply-chain-graph (EDGAR-SCG)

Run 2026-12-12 (Phase 4). This builds on `02_screening/edgar-supply-chain-graph.md` (queries 1–12) and `02_screening/ma-temporal-link-prediction.md` (queries M1–M9). Those screening queries are listed first and were not re-run. Queries 13–19 are new today.

## Search log

| # | Date | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|---|
| 1–12 | 2026-12-12 (screening) | arXiv, OpenAlex, WebSearch (SSRN/ACM/GitHub/HF), S2 (429) | see screening note `edgar-supply-chain-graph.md` | — | 2607.15640, 2605.15842, 2508.12044, 2510.09735, ICAIF'23 Chung & Tanaka-Ishii, 2410.13051, JORS 2026 RAG mapping, 2511.22314. No open EDGAR panel found. |
| M1–M9 | 2026-12-12 (screening) | arXiv, OpenAlex, WebSearch (ACM/OpenReview) | see `ma-temporal-link-prediction.md` | — | 2404.07298 (TDIN), ICAIF'21 GNN M&A, Hoberg–Phillips 2010, EJOR 2024, 2607.08346. No EDGAR-derived M&A benchmark found. |
| 13 | 2026-12-12 | arXiv API (sort=submittedDate) | `(all:"supply chain" OR all:customer OR all:supplier) AND (all:10-K OR all:EDGAR OR all:"SEC filings" OR all:"annual report") AND (all:dataset OR all:graph OR all:network)` | — | **Not run:** HTTP 429 three times, because arXiv was rate-limited by parallel subagents. Covered by #14–#16 (OpenAlex indexes arXiv). |
| 14 | 2026-12-12 | OpenAlex (**from 2026-06-12**, last 6 months) | `customer supplier network dataset SEC filings large language model extraction entity resolution` | 27 | 1: 2607.15640 (already known). The rest is noise: supply-chain resilience, Zenodo white papers. |
| 15 | 2026-12-12 | OpenAlex (**from 2026-06-12**) | `temporal link prediction benchmark firm network economic links supply chain dataset` | 1,139 | 2 weak: 2612.01820 (cross-country FPN reconstruction via transfer learning, VAT data, not EDGAR); "Modeling Inter-Firm Dependencies with Temporal GNNs for Stock Price Prediction" (J. Econ. & Tech. 2026, a model paper, not a dataset) [details unverified]. Others are low-tier supply-chain-risk ML. |
| 16 | 2026-12-12 | OpenAlex (**from 2026-10-01**, covers ICAIF 2026 proceedings) | `supply chain economic links stock return graph customer supplier` (a first variant with "ICAIF 2026" returned 0) | 163 | 0 relevant. |
| 17 | 2026-12-12 | WebSearch (Google-style) | `open dataset customer supplier relationships extracted from 10-K filings EDGAR 2026 GitHub OR Hugging Face` | 10 | 0 academic. Commercial only: the Apify "SEC Supply Chain" actor (~10k links, ~1.6k firms, hosted scraper, not a dataset); S&P Business Relationships (paid); IQ banker (AWS Marketplace, paid); PUDL SEC 10-K (Exhibit 21 subsidiaries, not customers; no longer updated). |
| 18 | 2026-12-12 | WebSearch | `"major customer" OR "customer concentration" 10-K large language model extraction supply chain network dataset 2026 arXiv` | 10 | 2605.15842, 2605.27845 (snippet-driven SCKG for China), JORS 2026 RAG mapping (3 electronics firms, 4,644 nodes). Nothing at EDGAR full-universe scale. |
| 19 | 2026-12-12 | WebSearch (ACM/ICAIF) | `ICAIF 2026 paper supply chain graph SEC filings LLM customer supplier point-in-time` | 10 | No ICAIF 2026 paper matching. Same items as #18 plus 2510.09735 and 2604.19476. |
| 20 | 2026-12-12 | OpenAlex abstract fetch | Chung & Tanaka-Ishii, doi:10.1145/3604237.3626862 | 1 | **Resolves the screening's open item.** Their "economic links" are *contextual-embedding similarity* links from annual-report sections and earnings calls, on PIT S&P 500 constituents (2010–2022), fed into a GAT for momentum spillover. They are not explicit customer–supplier relations and are not released. Not a threat. |
| 21 | 2026-12-12 | EDGAR FTS (pilot, data feasibility) | `"Walmart" "of our net sales"` (10-K, 2024); `"Customer A" "10%"` (10-K, 2024); `"largest customer"` per year 2001–2025 | 52; 862; 305–669 per year | Confirms the edge source is dense and that anonymised customers are frequent. |

Sources: arXiv API, OpenAlex (5 queries plus abstract fetches), WebSearch (3), EDGAR FTS. That is 4 sources, with 7 new queries today (#14–#20, #13 failed), of which 3 are restricted to the last 6 months (#14, #15, #16).

## Forward/backward traversal on the 2 closest papers

**1. Yang & Zhang, *LLM Latent Edge Measurement*, arXiv 2607.15640 (2026-07-17).**
- **Backward (26 refs, OpenAlex).**
  - Finance canon: Cohen & Frazzini 2008; Menzly & Ozbas 2010; co-search peers; shared analysts; Hoberg–Phillips TNIC (JPE 2016) and M&A (RFS 2010).
  - Stock-graph ML: Temporal Relational Ranking (TOIS 2019); HATS; CIKM'18 corporation-relation GCN.
  - Relation-extraction datasets: REFinD, FinRED, GPT-FinRE.
  - KGs: FinDKG, FinReflectKG.
  - Supply-chain mapping: IJPR 2025, JORS 2026, IEEE BigData'24 (2410.13051).
  - A supply-chain-database critique: JSCM 2023.
  - Network statistics: SBM; network cross-validation.
  - **None builds a multi-year, full-universe EDGAR edge list.**
- **Forward (1 citer).** 2608.09089 (Zhang & Yang, 2026-08-10), *Extreme Value Alpha and Crash Risk ... with LLM-Extracted Disclosure Networks*. The same pipeline is run over **24 technology firms, 2014–2025**, with edge birth/death/drift used as a crash-risk signal.
  - **New finding:** the authors are panelising their graph. It is still tiny and unreleased, and it is a signal paper, not a resource. It is the most likely route to a scoop, so the scoop risk is raised from "moderate" to "moderate-high" for a 2027 timeline.

**2. Köse et al., *Reconstructing temporal multi-relational firm networks at scale using LLMs (semiconductors)*, arXiv 2605.15842 (2026-05-15).**
- **Backward (37 refs).**
  - Production-network economics: *The Network Origins of Aggregate Fluctuations* (Econometrica 2012); Carvalho et al. QJE 2020; Bacilieri et al. JEDC 2026, "Firm-level production networks: what do we (really) know?".
  - Network-reconstruction literature: Mungo et al. JEDC 2023; Mungo et al. J. Phys. Complexity 2024.
  - Supply-chain mapping from text: Wichmann et al. IJPR 2020, "Extracting supply chain maps from news articles"; IJPR 2025; JORS 2026.
  - No EDGAR-based panel.
- **Forward (4 citers).**
  - 2612.01820: cross-country FPN reconstruction via transfer learning, trained on Ecuador VAT data. Different data and question.
  - 2611.39033: neuro-symbolic electronics-parts temporal KG. Different domain.
  - A TU Wien thesis: temporal supply-chain KG from news, Ukrainian drone industry.
  - 2608.03716: synthetic supply networks.
  - **Nothing closer.**

## Closest 3–5 papers vs this work

| Dimension | 2607.15640 + 2608.09089 (Yang & Zhang) | 2605.15842 (Köse et al.) | 2508.12044 (Xiang et al.) | 2404.07298 (TDIN) | **EDGAR-SCG** |
|---|---|---|---|---|---|
| Source | 10-K/20-F (LLM agents) | Common Crawl web text | non-public firm panel | TNIC + 10-K text, SDC labels | 10-K/10-Q/8-K, all filers |
| Scale | 42 firms (snapshot); 24 firms 2014–25 | ~1.3k semiconductor firms | 88k firms, 17 periods | US public firms 1997–2020 | full US EDGAR universe, 2001–2025 |
| PIT timestamps | filing-based | crawl time | period | annual | EDGAR acceptance datetime |
| Anonymised customers | resolved in snapshot | n/a | n/a | n/a | kept + inferred-identity task with calibrated confidence |
| Public release | no | not stated | no | code only | full edge list + evidence spans + splits |
| Benchmark tasks | none (signal paper) | none | link prediction (single, non-PIT text) | M&A (SDC) | T1 temporal LP (TGB protocol), T2 M&A (public labels), T3 PIT spillover + pitfall study |

## Verdict

**NOVEL: novelty medium (resource/benchmark contribution).**

Re-checked today with 7 new queries (3 restricted to the last 6 months) and two-sided traversal. There is still no public, full-universe, filing-timestamped EDGAR customer–supplier graph and no benchmark built on one. The only commercial equivalents are paid, or are hosted scrapers without timestamps.

No *method* component is new:
- LLM span extraction: 2607.15640, 2410.13051;
- temporal supply-chain link prediction: 2508.12044;
- customer momentum: Cohen & Frazzini;
- M&A pair modelling: TDIN.

The paper has to stand as a resource with measured quality and leakage-safe tasks.

**New threat:** 2608.09089 (Zhang & Yang, Aug 2026) shows the closest group extending its pipeline over time (24 firms, 2014–2025). Mitigation: release a v0 early (~M4) and differentiate on universe, 10-Q/8-K edges, anonymised-customer inference and the benchmark suite.
