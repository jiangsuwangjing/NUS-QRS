# EDGAR-SCG: A Point-in-Time US Customer–Supplier Graph from SEC Filings, with Temporal Link-Prediction, M&A and Spillover Benchmarks

**One-line pitch:** Release the first open, filing-date-stamped, full-universe US customer–supplier edge list (2001–2025) built only from EDGAR, with audited entity resolution, and use it to define three leakage-safe benchmark tasks: temporal link prediction, acquirer–target prediction and point-in-time return spillover.

**Area(s):** industry/firm analysis (primary); NLP/LLM alternative data (extraction and entity resolution).
**Contribution type:** (d) dataset/benchmark (primary), with a small (f) evaluation-pitfall component (how much random negatives and non-PIT features inflate metrics).

**Target venues + 2027 deadlines:**
- **CIKM 2027 Resource track.** 2026 dates: abstract 30 May 2026, paper 6 Jun 2026 (official CIKM 2026 page, checked 2026-12-12). 2027 TBA, expect ~late May/early June 2027. **Primary target.**
- **ACM ICAIF 2027.** 2026 paper deadline was 9 Aug 2026 after a one-week extension (organiser notice found via WebSearch; the official icaif2026.org page was not opened). 2027 TBA, expect ~early August 2027. **Fallback target, and the best fit for the spillover angle.**
- **KDD 2028 Datasets & Benchmarks, Cycle 1.** KDD 2027 D&B Cycle 2 is verified on kdd2027.kdd.org as abstract 18 Jan 2027 and paper 25 Jan 2027. That is too early for this project. The KDD 2027 Cycle 1 deadline was late July 2026, so KDD 2028 Cycle 1 is TBA, expect ~late July 2027.
- **NeurIPS 2027 Evaluations & Datasets track.** 2026 dates were abstract 4 May 2026 and full paper ~6 May 2026 (neurips.cc/Conferences/2026/Dates). 2027 TBA, expect ~early May 2027. This is a stretch target, since the M1–M4 schedule leaves little slack.

## Problem & motivation

**Finance.** Customer–supplier links are one of the best-documented channels of slow information diffusion. Cohen & Frazzini (2008) showed that customer returns predict supplier returns. Menzly & Ozbas (2010) found similar cross-predictability along industry supply chains. Harford, Schonlau & Stanfield (2019) showed that trade links predict mergers.

Almost all of this evidence rests on two sources:
- the Compustat Segments customer file [WRDS];
- commercial products (FactSet Revere, S&P Business Relationships), which are paid and not reproducible.

Researchers without WRDS cannot replicate the economic-links literature. Even WRDS users get a file with known problems:
- customer names are free text;
- unnamed customers ("Customer A", "a large retailer") are dropped;
- links disclosed in 10-Qs and 8-Ks are missing;
- the dating is by fiscal year, not by when the market could have read the filing.

**ML.** Finance graph-learning papers (relational stock ranking, HATS, GNN spillover models) treat the firm graph as a fixed input, often a single snapshot built with hindsight. Temporal graph learning has mature benchmarks (TGB, and the EdgeBank evaluation critique), but no financial-relations dataset with real event timestamps and an economic downstream task. A dated customer–supplier graph gives three things:
1. a natural temporal link-prediction problem, since edges are born and die at 10-K filing dates;
2. a hard, label-scarce pair-prediction problem (M&A);
3. a downstream economic test of whether better graphs produce better point-in-time spillover portfolios.

## Gap in the literature

The closest works and what each lacks:

- **Yang & Zhang, [2607.15640](https://arxiv.org/abs/2607.15640).** A multi-agent LLM reads 10-K/20-F filings and outputs a PIT, evidence-grounded, typed firm network, including resolution of anonymised counterparties.
  - Covers one snapshot of 42 Nasdaq-100 firms (149 edges), with no release.
  - Their follow-up [2608.09089](https://arxiv.org/abs/2608.09089) extends the same pipeline to 24 tech firms over 2014–2025 and decomposes rewiring into edge birth, death and drift. This shows the group is moving toward a panel, which is the main scoop risk.
- **Köse et al., [2605.15842](https://arxiv.org/abs/2605.15842).** Reconstructs a temporal multi-relational semiconductor network from 170M web pages.
  - Web text, not regulatory filings; one industry; ORBIS universe.
  - No link-prediction or return benchmark.
- **Xiang et al., [2508.12044](https://arxiv.org/abs/2508.12044).** Dynamic supply-chain link prediction on an 88k-firm graph, so the *task* exists.
  - The data are not EDGAR and not public.
- **Sun et al., [2510.09735](https://arxiv.org/abs/2510.09735).** Trained on proprietary FactSet supply chains.
- **Chung & Tanaka-Ishii, [ICAIF'23](https://doi.org/10.1145/3604237.3626862)** (abstract read today).
  - Builds "economic links" as *embedding-similarity* links from annual-report sections and earnings calls, on PIT S&P 500 constituents (2010–2022).
  - These are not explicit customer–supplier relations, and no graph is released.
- **Yang, TDIN, [2404.07298](https://arxiv.org/abs/2404.07298).** Already models acquirer–target choice on a dynamic TNIC + 10-K-text network.
  - Labels come from SDC [WRDS/LSEG].
  - No public benchmark or time-respecting negative-sampling protocol.
- **Other open alternatives.**
  - FinReflectKG ([2508.17906](https://arxiv.org/abs/2508.17906)) is an open 10-K KG for the latest S&P 100 only.
  - CompanyKG ([2306.10649](https://arxiv.org/abs/2306.10649)) is static and has no supply-chain edges.
  - Web searches on 2026-12-12 found only commercial extractors: an Apify actor with ~10k links across ~1.6k firms, and S&P Business Relationships.

**What is missing:** a public, multi-decade, full-universe, filing-timestamped EDGAR customer–supplier edge list. It should come with:
- measured extraction and entity-resolution quality;
- leakage-safe benchmark splits;
- the downstream economic tasks (M&A, spillover) evaluated under one PIT protocol.

## Proposed approach

**1. Corpus and timestamps.**
- Enumerate all 10-K, 10-K405, 10-KSB, 10-Q and 8-K filings from the EDGAR `full-index/form.idx` files (1993–2025; checked for 1994 Q1 and 2024 Q1).
- The edge timestamp is the EDGAR **acceptance date** of the filing, not the fiscal year end.
- Core panel: 2001–2025. EDGAR full-text search starts in 2001, which makes candidate discovery and spot audits cheap. A 1994–2000 extension is optional.

**2. Candidate passage retrieval.**
- Use high-recall regex/keyword filters: "accounted for X% of (net) sales/revenue", "largest customer", "major customer", "Customer A", "sole supplier", "concentration of credit risk".
- Apply them to Item 1, Item 1A, Item 7 and the revenue-concentration footnote (Reg S-K Item 101 / ASC 280-10-50-42).
- Pilot on 2026-12-12 using EDGAR FTS:
  - 52 FY2024 10-Ks contain "Walmart" + "of our net sales";
  - 862 FY2024 10-Ks contain "Customer A" + "10%".
  - So anonymised customers are common, not a corner case.

**3. Structured extraction.**
- A quantized 7–8B open LLM with a JSON schema extracts a tuple per edge: {counterparty string, direction (customer/supplier), share of revenue if stated, segment, verbatim evidence span, named/anonymised flag}.
- Every edge keeps its evidence span, following the span-grounding idea of 2607.15640.
- A 500-passage gold set (dual-annotated by the researcher and one helper, with Cohen's κ reported) measures precision and recall per era (pre-2005, 2005–2014, 2015+).

**4. Entity resolution (the core technical work).**
- Map counterparty strings to CIKs using:
  - the SEC `company_tickers.json` file;
  - `data.sec.gov/submissions` former names;
  - Exhibit 21 subsidiary lists, to map subsidiaries to parents;
  - character n-gram + embedding retrieval, followed by an LLM verifier that sees both firms' SIC code and filing year.
- Non-SEC counterparties (private, foreign, government such as "U.S. Department of Defense") become typed external nodes, not dropped edges.
- **Anonymised customers.** A "Customer A" edge is kept as a node-to-unknown edge. A separate *de-anonymisation* task links it to candidate CIKs using revenue-share arithmetic: supplier revenue × share ≈ customer's cost of goods, checked against SEC Financial Statement Data Sets (2009+). Only matches above a calibrated confidence threshold are released, and they are flagged as inferred.

**5. Edge lifetimes.**
- An edge (i→j) is *born* at the first filing that discloses it.
- It is *alive* while consecutive annual filings keep disclosing it.
- It *dies* at the first 10-K of supplier i that omits it.
- Death is censored if i stops filing.
- We release events, not snapshots: (src, dst, type, t_filing, share, evidence_id).

**6. Benchmark tasks.**
- **T1: temporal link prediction**, in TGB format.
  - Chronological 70/15/15 split by filing date.
  - Negatives: random, *historical* (previously seen but currently dead edges) and *inductive*, following the EdgeBank critique of Poursafaei et al. ([2207.10128](https://arxiv.org/abs/2207.10128)).
  - Metric: MRR against 100 sampled negatives, plus Hits@10.
  - Sub-tasks: (a) edge birth; (b) edge death within 12 months.
- **T2: acquirer–target pair prediction** (from the `ma-temporal-link-prediction` screening).
  - Labels: deals announced in 8-K Item 1.01/2.01, DEFM14A, SC TO-T and S-4 filings, with target and acquirer resolved to CIKs.
  - A 300-deal sample is hand-validated against press releases.
  - Candidate pairs per quarter: all public firms within TNIC/SIC neighbourhoods plus supply-chain neighbours.
  - Metrics: Hits@k and AUPRC.
  - Because the target node disappears, this is evaluated as a ranking task each quarter, not with memory-based repeated-edge machinery.
- **T3: PIT spillover.** At each month-end, use only edges whose filing date precedes the formation date. Form Cohen–Frazzini customer-momentum portfolios on EDGAR-SCG edges versus (a) SIC industry momentum, (b) TNIC peers and (c) a random-rewired graph with the same degrees. Report gross and net returns, with turnover-based costs.

**7. Evaluation-pitfall study.** On T1 and T2, measure the metric inflation from:
- random negatives versus historical negatives;
- full-sample (non-PIT) snapshot graphs versus PIT graphs;
- full-sample LLM embeddings versus PIT features.

## Why this should work

- **Disclosure is mandated.** Reg S-K requires disclosure of customers above 10% of consolidated revenue, so the signal exists for every SEC filer. Cohen & Frazzini built their graph from the same disclosures, as harvested by Compustat.
- **Extraction is easy; resolution is the hard part.** The pilot FTS counts show hundreds of relevant 10-Ks per year. LLM span extraction on short, formulaic sentences is a solved-enough problem, as 2607.15640 and 2410.13051 show. Entity resolution is hard but bounded: most named major customers are large, well-known firms (Walmart, Apple, DoD, Home Depot), and a long tail of rare names can be released with confidence scores.
- **Temporal structure suits TGB.** Edges are sparse and persistent, and births and deaths happen at fixed points in an annual cycle. This is the regime where EdgeBank-style memorisation is a strong baseline. The benchmark is informative either way: if learned models cannot beat EdgeBank, that is itself a useful finding.
- **The economic channel is established.** Customer-momentum is a published effect. Even a null result after 2008 (post-publication decay) is a credible contribution if the graph is validated.

## Novelty delta

| Work | Source text | Universe / years | Timestamping | Unnamed customers | Public release | Benchmark tasks |
|---|---|---|---|---|---|---|
| Cohen & Frazzini 2008 (JF) | Compustat Segments [WRDS] | US, 1980–2004 | fiscal year | dropped | no (licensed) | spillover only |
| Yang & Zhang 2607.15640 / 2608.09089 | 10-K/20-F, LLM agents | 42 firms (snapshot); 24 firms 2014–25 | filing-based | resolved (snapshot) | no | none / crash-risk signal |
| Köse et al. 2605.15842 | Common Crawl web text | semiconductors, ~1.3k firms | web-crawl time | n/a | not stated | none |
| Xiang et al. 2508.12044 | non-EDGAR panel | 88k firms, 17 periods | period | n/a | no | link prediction only |
| Yang 2404.07298 (TDIN) | TNIC + 10-K text; SDC labels | US 1997–2020 | annual | n/a | code only (data needs SDC) | M&A only |
| **EDGAR-SCG (this)** | **10-K/10-Q/8-K, all EDGAR filers** | **US, 2001–2025 (opt. 1994–)** | **filing acceptance date** | **kept, with inferred-identity task** | **yes (CC-BY, public-domain source)** | **T1 link pred. + T2 M&A + T3 spillover + pitfall study** |

## Data

All links were checked on 2026-12-12 with `curl -sIL` and a generic User-Agent (`research-bot contact@example.com`), as the SEC fair-access policy requires.

| Dataset | Use | Link | Licence / cost | Link check |
|---|---|---|---|---|
| EDGAR full-index (form.idx, quarterly, 1993–) | filing enumeration and timestamps; M&A form types | https://www.sec.gov/Archives/edgar/full-index/ (e.g. `/2024/QTR1/form.idx`) | US public domain; free; ≤10 req/s | OK (200; 1994Q1 has 1,322 10-K rows, 2024Q1 has 4,980) |
| EDGAR Archives (raw filings) | 10-K/10-Q/8-K text | https://www.sec.gov/Archives/edgar/data/ | public domain; free | OK (200) |
| EDGAR full-text search (2001–) | candidate discovery, audits | https://efts.sec.gov/LATEST/search-index?q=... (UI: https://www.sec.gov/edgar/search/) | free | OK (200; JSON hits returned) |
| SEC submissions API | CIK names, former names, SIC | https://data.sec.gov/submissions/CIK##########.json | free | OK (200) |
| SEC company_tickers.json | ticker–CIK map | https://www.sec.gov/files/company_tickers.json | free | OK (200) |
| SEC Financial Statement Data Sets (2009–) | revenue/COGS for share arithmetic and de-anonymisation | https://www.sec.gov/dera/data/financial-statement-data-sets | free | OK (200) |
| EDGAR-CORPUS (10-K items, 1993–2020) | pre-split Item 1/1A/7 text (shortcut) | https://huggingface.co/datasets/eloukas/edgar-corpus | Apache-2.0 | OK (200) |
| Hoberg–Phillips TNIC/FIC | candidate-pair set and baseline for T2/T3 | https://hobergphillips.tuck.dartmouth.edu/ (tnic_basedata.html) | free; cite authors; keyed by gvkey (see risks) | OK (200) |
| Stooq bulk daily prices | returns for T3 | https://stooq.com/db/h/ | free; survivorship-biased | OK (200; page only, bulk download not tested) |
| TGB library | T1 loaders/evaluator | https://github.com/shenyangHuang/TGB | MIT | OK (200) |
| CRSP daily returns incl. delistings | survivorship-free T3 | via WRDS | **[WRDS]** | not checked (licensed) |
| Compustat Segments customer file | coverage/bias comparison | via WRDS | **[WRDS], optional** | not checked (licensed) |

**Data adjustments.**
- **No WRDS.** T3 runs on Stooq prices. It is survivorship-biased because delisted tickers are often missing. Mitigation: restrict T3 to 2010–2025 and report the bias as a limitation. If [WRDS] is confirmed, rerun on CRSP.
- **Without Compustat Segments**, coverage is validated against (i) the 500-passage hand-labelled gold set and (ii) the published edge counts and summary statistics in Cohen & Frazzini (2008).
- **TNIC is keyed by gvkey.** Without WRDS, a gvkey→CIK link is not freely available [unverified whether Hoberg–Phillips ship a CIK crosswalk]. The fallback is SIC-based plus 10-K-embedding PIT peers built from our own corpus.

## Experiments & evaluation

**Extraction and entity-resolution quality.**
- Precision, recall and F1 of edges on the gold set, by era and sector.
- Entity-resolution accuracy@1 for named counterparties.
- Calibration (ECE) of de-anonymisation confidence.
- Agreement between two extractor LLMs of different families on a 5k-passage sample.

**T1 baselines** (TGB evaluator):
- EdgeBank (∞ and time-window variants);
- persistence ("alive last year");
- preferential attachment and common neighbours;
- JODIE/DyRep/TGN, GraphMixer and DyGFormer via DyGLib/TGB;
- a text-feature baseline (PIT 10-K embeddings + logistic regression).

Reporting:
- Metrics: MRR, Hits@10; random vs historical vs inductive negatives.
- 5 seeds, with mean ± sd.
- Paired bootstrap over test events for model comparisons.

**T2 baselines:**
- a Hoberg–Phillips-style logit on pair similarity;
- a TDIN re-implementation on public labels, using their released code with our labels;
- GBDT on pair features;
- TGN with the target as the destination node.

Metrics are Hits@{10,50} per quarter and AUPRC. Ablations remove supply-chain edges, to test whether trade links add to similarity, as Harford et al. suggest.

**T3:**
- Monthly long–short portfolios: equal- and value-weighted.
- Newey–West t-stats; alphas against FF5 + momentum, using Ken French data (free).
- Costs: a 10–30 bps one-way sensitivity grid, plus turnover.
- Splits: 2001–2008 (overlaps the Cohen–Frazzini sample), 2009–2016, 2017–2025.

**Leakage safeguards.**
- Every edge, feature and label is stamped with the EDGAR acceptance datetime. No information with a later timestamp enters any training or formation step.
- LLM extraction is a reading task on the provided text. We test for parametric-knowledge leakage by masking firm names in a 1k-passage subset and comparing outputs.
- The de-anonymisation task uses only financial data filed before the edge timestamp.
- Splits are chronological; hyperparameters are tuned on validation only; the test split is touched once.

## Expected results & what would count as failure

**Expected:**
- Edge precision ≥0.9 and recall ≥0.8 on the gold set.
- Roughly 3–6k new edges per year, with ~25–40% to anonymised or non-SEC counterparties (pilot counts suggest anonymisation is frequent).
- On T1, EdgeBank and persistence are hard to beat on historical negatives. Learned models gain mainly on birth prediction.
- On T2, supply-chain edges add a small lift over TNIC similarity.
- On T3, customer momentum is positive pre-2009 and weaker after, and EDGAR edges beat SIC peers.

**Failure:**
- (a) Entity-resolution accuracy below ~0.8 for named counterparties, so the graph is too noisy to release.
- (b) Fewer than ~1k resolvable SEC-to-SEC edges per year, so the graph is too sparse for T1.
- (c) A comparable open EDGAR panel appears before submission. Then pivot to the evaluation-pitfall study and the de-anonymisation task.

A null T3 result is *not* a failure if T1 and the release are solid.

## Risks & mitigations

| Risk | Likelihood | Mitigation |
|---|---|---|
| Scoop by Yang & Zhang (already panelising, 2608.09089) or a commercial-data paper | medium | Move fast to an arXiv + GitHub release of a v0 (2015–2025) by ~M4. Differentiate on full universe, 10-Q/8-K edges, anonymised-customer task and benchmark tasks. |
| Reviewer: "this is Compustat Segments re-derived" | high | Quantify what is new: anonymised edges, 10-Q/8-K-only edges, external/government nodes and exact timestamps. Run the [WRDS] comparison if access appears; otherwise compare with published Cohen–Frazzini statistics. |
| Entity-resolution long tail (subsidiaries, renamed firms) | high | Use Exhibit 21 and former-name tables. Release confidence scores, and include only edges above threshold in the benchmark. |
| Pre-2001 HTML/text formatting noise | medium | Core panel is 2001+; older years are optional. |
| Survivorship-biased free prices | high w/o WRDS | Use 2010+ for T3; state the bias; CRSP rerun if [WRDS]. |
| SEC rate limits | low | ≤10 req/s, generic UA, bulk feeds; the full corpus is ~200 GB raw, so filter by form type first. |
| M&A labels noisy (announced vs completed, private targets) | medium | Restrict to public-target deals with both CIKs; hand-validate 300. |

## Compute & timeline

**Compute.**
- The regex prefilter cuts ~25 years × ~(8k 10-K + 24k 10-Q + 8-Ks) filings to ~1–3% of passages.
- A 4-bit 7–8B model on one consumer GPU handles ~10–30 passages/s with vLLM, so roughly 1–2 GPU-weeks in total.
- Entity-resolution embeddings and TGB baselines need hours to days.
- Storage: ~200–400 GB for filtered raw text.

| Month | Milestone |
|---|---|
| M1 (Jan 2027) | EDGAR crawler + form.idx index; regex prefilter; 500-passage gold annotation protocol; read TGB/EdgeBank papers |
| M2 (Feb) | LLM extraction v1 on 2015–2025; gold-set evaluation; first entity resolution with name tables |
| M3 (Mar) | Entity resolution v2 (Exhibit 21, former names, LLM verifier); edge lifetimes; **first result: T1 with EdgeBank/persistence/TGN on 2015–2025** |
| M4 (Apr) | Extend to 2001–2014; anonymised-customer inference; arXiv + GitHub v0 release (scoop defence) |
| M5 (May) | T3 spillover with costs; pitfall study on T1; **CIKM 2027 resource submission (expect ~late May/June)** |
| M6 (Jun) | M&A labels from form types + validation; T2 baselines incl. TDIN code |
| M7 (Jul) | Full benchmark paper (T1–T3); **KDD 2028 D&B Cycle 1 (expect ~late Jul) or ICAIF 2027 (expect ~Aug)** |
| M8–M9 (Aug–Sep) | Revisions; datasheet; Zenodo DOI; optional [WRDS] Segments comparison |

## Skills to learn + reading list

Skills:
- EDGAR bulk access and filing structure;
- entity resolution (blocking, matching, LLM verification);
- temporal graph learning evaluation (TGB, EdgeBank, negative sampling);
- portfolio sorts with Newey–West inference and costs;
- writing a datasheet for datasets.

Reading order:
1. Cohen & Frazzini, *Economic Links and Predictable Returns*, JF 2008. The economic question and the WRDS baseline.
2. Yang & Zhang, [2607.15640](https://arxiv.org/abs/2607.15640), then [2608.09089](https://arxiv.org/abs/2608.09089). Extraction design and the competitor.
3. Loukas et al., EDGAR-CORPUS, [2109.14394](https://arxiv.org/abs/2109.14394). Corpus handling.
4. Rossi et al., TGN, [2006.10637](https://arxiv.org/abs/2006.10637).
5. Poursafaei et al., *Towards Better Evaluation for Dynamic Link Prediction*, [2207.10128](https://arxiv.org/abs/2207.10128). EdgeBank and negative sampling.
6. Huang et al., *Temporal Graph Benchmark*, NeurIPS 2023 D&B, [doi:10.52202/075280-0099](https://doi.org/10.52202/075280-0099) (arXiv 2307.01026).
7. Köse et al., [2605.15842](https://arxiv.org/abs/2605.15842). Temporal network reconstruction and validation against commercial data.
8. Yang, TDIN, [2404.07298](https://arxiv.org/abs/2404.07298), and Hoberg & Phillips, RFS 2010. Inputs for T2.
9. Harford, Schonlau & Stanfield, Mgmt Sci 2019. Why supply links matter for M&A.
10. DeXposure, [2511.22314](https://arxiv.org/abs/2511.22314). The format of an accepted finance-graph dataset paper.

## Scores

| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 3 | No open EDGAR panel or benchmark exists (re-checked today), but extraction, temporal supply-chain link prediction and customer momentum each exist. Novelty is in the resource and the PIT protocol. |
| Significance (×1) | 4 | It would unlock non-WRDS replication of the economic-links literature and give TGB a finance dataset with real timestamps and an economic task. Such resources get cited. |
| Feasibility (×1.5) | 4 | All core data are free and links were verified. Compute fits one GPU. Entity resolution is labour-heavy but bounded. T3 is weaker without CRSP. |
| Venue fit (×1) | 4 | Natural for CIKM resource, KDD D&B and ICAIF. NeurIPS E&D is a stretch. |
| Risk (×1, higher = lower) | 3 | Real scoop risk from 2608.09089's group, and the "Compustat re-derived" critique. A null T3 is survivable. |
| Time to first result (×1) | 3 | First T1 numbers by ~M3. Building the pipeline comes first. |
| **Weighted total** | **26.0 / 37.5** | 3×2 + 4 + 4×1.5 + 4 + 3 + 3 |
