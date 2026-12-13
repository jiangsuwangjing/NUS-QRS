# Novelty check: edgar-supply-chain-graph (EDGAR-SCG)

Run 2026-12-12 (Phase 4). This builds on `02_screening/edgar-supply-chain-graph.md` (queries 1–12) and `02_screening/ma-temporal-link-prediction.md` (queries M1–M9). Those screening queries are listed first and were not re-run. Queries 13–19 are new today.

## Search log

| # | Date | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|---|
| 1–12 | 2026-12-12 (screening) | arXiv, OpenAlex, WebSearch (SSRN/ACM/GitHub/HF), S2 (429) | see screening note `edgar-supply-chain-graph.md` | — | 2607.15640, 2605.15842, 2508.12044, 2510.09735, ICAIF'23 Chung & Tanaka-Ishii, 2410.13051, JORS 2026 RAG mapping, 2511.22314. No open EDGAR panel found. |
| M1–M9 | 2026-12-12 (screening) | arXiv, OpenAlex, WebSearch (ACM/OpenReview) | see `ma-temporal-link-prediction.md` | — | 2404.07298 (TDIN), ICAIF'21 GNN M&A, Hoberg–Phillips 2010, EJOR 2024, 2607.08346. No EDGAR-derived M&A benchmark found. |
| 13 | 2026-12-12 | arXiv API (sort=submittedDate) | `(all:"supply chain" OR all:customer OR all:supplier) AND (all:10-K OR all:EDGAR OR all:"SEC filings" OR all:"annual report") AND (all:dataset OR all:graph OR all:network)` | — | **Not run:** HTTP 429 three times, because arXiv was rate-limited by parallel subagents. Covered by #14–#16 (OpenAlex indexes arXiv). |
| 14 | 2026-12-12 | OpenAlex (**from 2026-06-12**, last 6 months) | `customer supplier network dataset SEC filings large language model extraction entity resolution` | 27 | 1: 2607.15640 (already known). The rest is noise: supply-chain resilience, Zenodo white papers. |
| 15 | 2026-12-12 | OpenAlex (**from 2026-06-12**) | `temporal link prediction benchmark firm network economic links supply chain dataset` | 1,139 | 2 weak: 2612.01820 (cross-country FPN reconstruction via transfer learning, VAT data, not EDGAR); "Modeling Inter-Firm Dependencies with Temporal Graph Neural Networks for Stock Price Prediction" (Chen & Kawashima, Journal of Economy and Technology 2026, doi:10.1016/j.ject.2026.09.001, verified Phase 7; a model paper, not a dataset). Others are low-tier supply-chain-risk ML. |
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

## Phase 7 citation audit

Run 2026-12-13. arXiv ids: `lit.py verify` for the first 8 (OK); the rest timed out under arXiv rate limits and were **verified via abs page** (citation_title / citation_author / citation_date meta tags). DOIs: Crossref API. URLs: one `curl -sIL` each. Every title, first author and year below matches the claim in the folder unless a fix is given.

| id | status | fix |
|---|---|---|
| 2006.10637 Rossi et al. TGN 2020 | OK (lit.py) | — |
| 2109.14394 Loukas et al. EDGAR-CORPUS 2021 (ECONLP@EMNLP per comment) | OK (lit.py) | — |
| 2207.10128 Poursafaei et al. 2022 | OK (lit.py) | — |
| 2306.10649 Cao et al. CompanyKG | OK (lit.py); arXiv 2023, IEEE TBD per comment | bib year 2024→2023 + note; related_work #9 venue wording |
| 2307.01026 Huang et al. TGB (NeurIPS 2023 D&B) | OK (lit.py) | — |
| 2401.15299 Wasi et al. SupplyGraph 2024 | OK (lit.py) | — |
| 2404.07298 Yang TDIN 2024 | OK (lit.py) | — |
| 2407.18772 Chang et al. 2024 (AAAI 2025 AISI per comment) | OK (lit.py) | review R6 "venue unverified" → confirmed by arXiv comment |
| 2410.13051 Liu & Meidani 2024 (civil engineering) | OK (abs page) | — |
| 2508.12044 Xiang et al. 2025 | OK (abs page) | — |
| 2508.17906 Arun et al. FinReflectKG 2025 | OK (abs page); ICAIF 2025 confirmed by Crossref doi:10.1145/3768292.3770363 | DOI added to related_work #8 and bib note |
| 2510.09735 Sun et al. 2025 | OK (abs page) | — |
| 2511.22314 Wu et al. DeXposure 2025 | OK (abs page) | — |
| 2604.19476 Huang et al. 2026 | OK (abs page) | — |
| 2605.15842 Köse et al. 2026 | OK (abs page) | — |
| 2605.23924 Liu, Cheng, Lai 2026 | OK (abs page; citation_date 2026-04-20) | — |
| 2605.27845 Fukada & Mizuno 2026 | OK (abs page) | — |
| 2607.08346 Dolphin et al. 2026 | OK (abs page) | — |
| 2607.15640 Yang & Zhang 2026 | OK (abs page) | — |
| 2608.03716 Ng et al. 2026 | OK (abs page) | — |
| 2608.09089 Zhang & Yang 2026 | OK (abs page) | — |
| 2609.11620 Delpech 2026 | OK (abs page) | — |
| 2611.39033 Elhambakhsh et al. 2026 | OK (abs page) | — |
| 2612.01820 ter Horst et al. 2026 | OK (abs page) | — |
| 10.1016/j.jedc.2023.104607 Mungo et al. JEDC 2023 | OK (Crossref) | — |
| 10.1016/j.jedc.2026.105313 Bacilieri et al. JEDC 2026 | OK | — |
| 10.1080/00207543.2020.1720925 Wichmann et al. IJPR 2020 | OK | — |
| 10.1080/01605682.2025.2608868 Jackson et al. JORS 2026 | OK | — |
| 10.1086/688176 Hoberg & Phillips JPE 2016 | OK | — |
| 10.1088/2632-072x/ad30bf Mungo et al. JPhys Complexity 2024 | OK | — |
| 10.1093/qje/qjaa044 Carvalho et al. QJE 2020/21 | OK | — |
| 10.1093/rfs/hhq053 Hoberg & Phillips RFS 2010 | OK | — |
| 10.1109/bigdata62323.2024.10826017 Liu & Meidani BigData 2024 | OK | — |
| 10.1111/j.1475-679x.2012.00441.x Ellis, Fee & Thomas JAR 2012 | OK | — |
| 10.1111/j.1540-6261.2008.01379.x Cohen & Frazzini JF 2008 | OK | — |
| 10.1111/j.1540-6261.2010.01578.x Menzly & Ozbas JF 2010 | OK | — |
| 10.1111/jscm.12294 Culot et al. JSCM | OK (Crossref 2022 online; vol 59(1) = 2023 issue, so "2022"/"2023" in the folder are both acceptable) | — |
| 10.1145/3604237.3626862 Chung & Tanaka-Ishii ICAIF 2023 | OK | — |
| 10.1145/3858063.3858732 Li, Sylvester, ICAIF 2026 | OK | — |
| 10.1287/mnsc.2017.2938 Harford et al. MS 2019 | OK | — |
| 10.3982/ecta9623 Acemoglu et al. Econometrica 2012 | OK (title/year; Crossref lists no authors) | — |
| 10.52202/075280-0099 Huang et al. TGB NeurIPS 2023 | OK | — |
| 10.1016/j.ject.2026.09.001 Chen & Kawashima J. Economy & Technology 2026 (novelty row 15, was [details unverified]) | OK (Crossref) | row 15 title/venue corrected, tag removed |
| Fed FEDS Note 2019 (review R8) | not verifiable (no id) | tagged [unverified; not used as evidence] |
| Traversal-only names in this file (TOIS 2019, HATS, REFinD, FinRED, FinDKG, IJPR 2025, ICAIF'21 GNN M&A, EJOR 2024, TU Wien thesis) | listed as OpenAlex reference/citer lists, not cited as evidence | none (TU Wien thesis seen in OpenAlex as doi:10.34726/hss.2026.137842) |
| sec.gov full-index, dera FS data sets, dera FS+Notes, data.sec.gov submissions | 200 | — |
| efts.sec.gov full-text search | HEAD 403, GET with a query 200 | — |
| github.com/shenyangHuang/TGB, hobergphillips.tuck.dartmouth.edu, stooq.com/db/h/, redgraphs.com | 200 | — |

Totals: 44 ids (24 arXiv, 20 DOIs) + 9 URLs checked; 5 fixes (CompanyKG year/venue, FinReflectKG DOI, Chang venue note, row-15 paper, FEDS tag); 0 removed.

## Phase 7 novelty re-check

Window 2026-06-13 → 2026-12-13. The arXiv API returned 429, so queries 1–4 used the arXiv advanced-search listing (abstract field, submitted-date range, newest first).

| # | Source | Query | Hits | Relevant |
|---|---|---|---|---|
| P1 | arXiv listing | abstract: `"supply chain" OR customer OR supplier` AND `"10-K" OR EDGAR OR "SEC filings" OR "annual reports"` | 6 | 2607.15640, 2609.11620 (known); **2606.29290** (Yılkı, 2026-06-28): FinBERT 10-K MD&A embeddings propagated over a supply-chain KG, 255 S&P 500 firms 2011–2025, return predictability. Signal paper; KG source not stated in abstract (no full text); no released graph or benchmark. Not a threat. |
| P2 | arXiv listing | `supply chain` AND `large language model` | 105 | Mostly software-supply-chain security. Nothing on firm-level disclosure graphs. |
| P3 | arXiv listing | `temporal link prediction` AND `firm` | 2 | None relevant. |
| P4 | arXiv listing | `customer` AND `supplier` | 25 | **2607.10932** (Lin Zhang, 2026-07-12): LLM-built dynamic financial KG for cross-entity signal propagation; same group as 2607.15640; evaluated on simulated firms (N=300; Russell-1000-scale simulation); no EDGAR release. 2608.27598 (Nam, SFAS 131 customer disclosures, accounting). 2609.32741 (semiconductor heterogeneous graph, commercial network). 2611.01706 (MarkLines automotive network). None is an open EDGAR PIT graph. |
| P5 | OpenAlex (from 2026-06-13) | `open dataset customer supplier relationships SEC 10-K filings point-in-time graph` | 41 | 2607.15640 (known); 2609.04269 CorpFam (Gupta): public corporate-family ER benchmark from US federal award records; adjacent to our ER audit, not a threat. TU Wien drone-industry KG (known). |

**Verdict: novelty holds (medium, resource contribution). No paper found that releases an open, full-universe, filing-timestamped EDGAR customer–supplier graph or benchmark.** Watch item: the Yang/Zhang group now has three 2026 papers (2607.15640, 2608.09089, 2607.10932) on LLM-extracted disclosure graphs; scoop risk stays moderate-high, as already stated. 2607.10932, 2606.29290 and 2609.04269 are optional additions to related work; they are not cited elsewhere in the folder.

## Phase 7 format check

| # | Criterion | Result | Reason |
|---|---|---|---|
| 1 | Template, ≤2,800 words, Scores | PASS | All 12 template headings present; 2,790 words (`wc -w`); Scores table with weighted total 25.0/37.5. |
| 2 | ≥15 annotated, verified papers incl. closest 3–5 | PASS | 34 annotated entries, all verified in the audit above; ★ marks the closest. |
| 3 | ≥8 queries, ≥3 sources, ≥2 last-6-months, traversal, table, verdict | PASS | 19+ queries over arXiv/OpenAlex/WebSearch/EDGAR FTS; #14–16 and P1–P5 restricted; two-sided traversal on 2607.15640 and 2605.15842; comparison table; verdict. |
| 4 | Data links opened, cost/licence stated, WRDS flagged | PASS | All 9 links re-opened in Phase 7 (200); cost/licence column present; CRSP/Compustat flagged [WRDS]. XBRL tag presence remains [to verify] (content, not link). |
| 5 | Every citation verified; no [unverified] used as evidence | PASS (after fixes) | Only remaining [unverified] item is the FEDS Note in review R8, not used as evidence. |
| 6 | Fresh review + author response to every required change | PASS | review.md has Required changes 1–3 and an Author response covering N1–N5, evaluation 1–8, feasibility items. |
| 7 | First submittable result for 2027 on one consumer GPU | PASS | First T1 result M3 (Mar 2027); CIKM 2027 Resource ~late May; extraction <1 GPU-week on a 4-bit 7–8B model. |
