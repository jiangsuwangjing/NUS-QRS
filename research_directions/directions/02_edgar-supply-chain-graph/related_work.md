# Related work: EDGAR-SCG

Every entry was verified on 2026-12-12 with `lit.py verify` (arXiv or Crossref) or with Crossref/OpenAlex metadata fetched the same day. ★ marks the closest papers from screening.

## A. LLM / NLP extraction of firm relations and supply chains

1. ★ [LLM Latent Edge Measurement: Point-in-Time Economic Graphs for Quantitative Investing from Corporate Disclosures](https://arxiv.org/abs/2607.15640) (arXiv preprint, 2026), by Yang & Zhang.
   - What it does: multi-agent LLM extraction of directed, typed, span-grounded PIT edges from 10-K/20-F filings, with resolution of anonymised customers; one snapshot of 42 Nasdaq-100 firms (149 edges).
   - Relation: defines the extraction design we adopt (span evidence, PIT filing channel). We scale it to the full universe over 25 years and add benchmark tasks.
2. ★ [Extreme Value Alpha and Crash Risk: Separating Structural Tails from Lottery Tails with LLM-Extracted Disclosure Networks](https://arxiv.org/abs/2608.09089) (arXiv preprint, 2026), by Zhang & Yang.
   - What it does: the same pipeline on 24 tech firms over 2014–2025; edge birth/death/drift used as a crash-risk signal.
   - Relation: **new threat found today.** It shows the group panelising, but at small scale, unreleased and with no benchmark.
3. ★ [Reconstructing temporal multi-relational firm networks at scale using large language models. The case of the semiconductor industry](https://arxiv.org/abs/2605.15842) (arXiv preprint, 2026), by Köse et al.
   - What it does: LLM relation extraction over 170M web pages yields a temporal semiconductor network, validated against commercial S&P data.
   - Relation: the closest "temporal network via LLM" resource, but it uses web text, covers one industry and has no benchmark. Its validation-against-commercial-data design is a template for our coverage study.
4. [Snippet-Driven Supply Chain Discovery with LLMs: Scaling Visibility in China](https://arxiv.org/abs/2605.27845) (arXiv preprint, 2026), by Fukada & Mizuno.
   - What it does: web search snippets used as an evidence layer for LLM supply-chain KG construction in China.
   - Relation: a different market and source. It confirms that regulatory disclosure is the standard source that web methods try to extend.
5. [Supply Chain Network Extraction and Entity Classification Leveraging Large Language Models](https://doi.org/10.1109/bigdata62323.2024.10826017) (IEEE BigData, 2024; arXiv 2410.13051), by Liu & Meidani.
   - What it does: LLM extraction of supply-chain graphs from public text in the civil-engineering sector.
   - Relation: extraction feasibility evidence; single sector, no timestamps.
6. [Supply chain mapping through retrieval-augmented generation: applications to the electronics industry](https://doi.org/10.1080/01605682.2025.2608868) (J. Operational Research Society, 2026), by Jackson et al.
   - What it does: RAG over 10-Ks and earnings calls for three contract manufacturers (4,644 nodes).
   - Relation: the closest use of 10-Ks for supply-chain mapping. Tiny scope and no temporal dimension.
7. [InterCorpRel-LLM: Enhancing Financial Relational Understanding with Graph-Language Models](https://arxiv.org/abs/2510.09735) (arXiv preprint, 2025), by Sun et al.
   - What it does: GNN+LLM supply-relation prediction trained on FactSet.
   - Relation: shows the demand for supply-relation labels. EDGAR-SCG offers a public substitute.
8. [FinReflectKG: Agentic Construction and Evaluation of Financial Knowledge Graphs](https://arxiv.org/abs/2508.17906) (ACM ICAIF, 2025, [doi](https://doi.org/10.1145/3768292.3770363)), by Arun et al.
   - What it does: an open KG from the latest S&P 100 10-Ks.
   - Relation: open, but a single year, a small universe, and not focused on supply chains.
9. [CompanyKG: A Large-Scale Heterogeneous Graph for Company Similarity Quantification](https://arxiv.org/abs/2306.10649) (arXiv preprint, 2023; arXiv comment says IEEE Trans. Big Data), by Cao et al.
   - What it does: a static company-similarity graph with benchmark tasks.
   - Relation: a format precedent for a released firm graph with tasks. It is static and has no customer–supplier edges.
10. [EDGAR-CORPUS: Billions of Tokens Make The World Go Round](https://arxiv.org/abs/2109.14394) (ECONLP @ EMNLP, 2021), by Loukas et al.
    - What it does: 10-K sections from 1993–2020 on Hugging Face.
    - Relation: a ready corpus for the 10-K part of our pipeline.
11. [Grounded Event Extraction from SEC 8-K Filings with a Fine-Grained Taxonomy](https://arxiv.org/abs/2607.08346) (arXiv preprint, 2026), by Dolphin et al.
    - What it does: grounded 8-K event extraction.
    - Relation: a possible helper for M&A labels (T2) and for 8-K-disclosed customer events.

## B. Economic links and return predictability (finance)

12. ★ [Economic Links and Predictable Returns](https://doi.org/10.1111/j.1540-6261.2008.01379.x) (Journal of Finance, 2008), by Cohen & Frazzini.
    - What it does: customer returns predict supplier returns, using the Compustat Segments customer file.
    - Relation: the T3 replication target and the WRDS baseline the resource has to be compared against.
13. [Market Segmentation and Cross-predictability of Returns](https://doi.org/10.1111/j.1540-6261.2010.01578.x) (Journal of Finance, 2010), by Menzly & Ozbas.
    - What it does: supplier/customer industry cross-predictability.
    - Relation: an industry-level T3 baseline.
14. ★ [Modeling Momentum Spillover with Economic Links Discovered from Financial Documents](https://doi.org/10.1145/3604237.3626862) (ACM ICAIF, 2023), by Chung & Tanaka-Ishii.
    - What it does (abstract read today): embedding-similarity links from annual reports and earnings calls feed a GAT for momentum spillover on PIT S&P 500 constituents.
    - Relation: a similarity graph, not explicit customer–supplier edges. It serves as a T3 baseline.
15. [Cross-Stock Predictability via LLM-Augmented Semantic Networks](https://arxiv.org/abs/2604.19476) (arXiv preprint, 2026), by Huang et al.
    - What it does: LLM-built semantic networks for cross-stock predictability.
    - Relation: its limitations explicitly mention missing supply-chain databases, which motivates the release.
16. [Text-Based Network Industries and Endogenous Product Differentiation](https://doi.org/10.1086/688176) (Journal of Political Economy, 2016), by Hoberg & Phillips.
    - What it does: TNIC 10-K product-similarity peers.
    - Relation: a peer baseline for T2/T3 and a source of candidate pairs.

## C. Temporal graph learning and benchmarks

17. [Temporal Graph Networks for Deep Learning on Dynamic Graphs](https://arxiv.org/abs/2006.10637) (arXiv preprint, 2020), by Rossi et al.
    - What it does: the memory-based TGN.
    - Relation: the main learned baseline for T1/T2.
18. [Towards Better Evaluation for Dynamic Link Prediction](https://arxiv.org/abs/2207.10128) (arXiv preprint, 2022), by Poursafaei et al.
    - What it does: EdgeBank, plus historical and inductive negative sampling.
    - Relation: defines our T1 negative-sampling protocol and the pitfall study.
19. [Temporal Graph Benchmark for Machine Learning on Temporal Graphs](https://doi.org/10.52202/075280-0099) (NeurIPS Datasets & Benchmarks, 2023; arXiv 2307.01026), by Huang et al.
    - What it does: TGB datasets and a standardised evaluator.
    - Relation: EDGAR-SCG T1 will ship in TGB format.
20. ★ [Graph Neural Poisson Models for Supply Chain Relationship Forecasting](https://arxiv.org/abs/2508.12044) (arXiv preprint, 2025), by Xiang et al.
    - What it does: dynamic supply-chain link prediction on 88k firms.
    - Relation: shows the task exists. Its data are not public or PIT, and it is a baseline model for T1.
21. [DeXposure: A Dataset and Benchmarks for Inter-protocol Credit Exposure in Decentralized Financial Networks](https://arxiv.org/abs/2511.22314) (arXiv preprint, 2025), by Wu et al.
    - What it does: a temporal financial-network dataset paper with benchmark tasks.
    - Relation: a format analogue for a finance temporal-graph resource.
22. [Reconstructing firm-level production networks through cross-country transfer learning](https://arxiv.org/abs/2612.01820) (arXiv preprint, 2026), by ter Horst et al.
    - What it does: ML reconstruction of firm production networks across countries, with VAT data as ground truth.
    - Relation: shows the value of ground-truth firm networks. EDGAR-SCG could serve as a US partial ground truth.

## D. M&A prediction (second benchmark task, T2)

23. ★ [A Deep Learning Method for Predicting Mergers and Acquisitions: Temporal Dynamic Industry Networks](https://arxiv.org/abs/2404.07298) (arXiv preprint, 2024), by Yang.
    - What it does: point-process acquirer timing plus a GNN choice of target on dynamic TNIC with 10-K text; SDC labels.
    - Relation: the main T2 baseline. We re-run its released code on public EDGAR labels.
24. [Product Market Synergies and Competition in Mergers and Acquisitions: A Text-Based Analysis](https://doi.org/10.1093/rfs/hhq053) (Review of Financial Studies, 2010), by Hoberg & Phillips.
    - What it does: 10-K similarity predicts merger pairs.
    - Relation: the econometric pair baseline for T2.
25. [Trade Relationships, Indirect Economic Links, and Mergers](https://doi.org/10.1287/mnsc.2017.2938) (Management Science, 2019), by Harford, Schonlau & Stanfield.
    - What it does: supply-chain links predict mergers.
    - Relation: the economic rationale for adding supply-chain edges to T2.

## E. Data quality and production-network context

26. [Using supply chain databases in academic research: A methodological critique](https://doi.org/10.1111/jscm.12294) (Journal of Supply Chain Management, 2022), by Culot et al.
    - What it does: documents coverage and bias problems in commercial supply-chain databases.
    - Relation: motivates the audited, open alternative and the coverage-bias analysis.
27. [Firm-level production networks: What do we (really) know?](https://doi.org/10.1016/j.jedc.2026.105313) (J. Economic Dynamics and Control, 2026), by Bacilieri et al.
    - What it does: surveys firm-network data sources and their limits.
    - Relation: places EDGAR-SCG among the known data sources, as a public, US, listed-firm, disclosure-thresholded source.
28. [Extracting supply chain maps from news articles using deep neural networks](https://doi.org/10.1080/00207543.2020.1720925) (Int. J. Production Research, 2020), by Wichmann et al.
    - What it does: pre-LLM NLP supply-chain extraction from news.
    - Relation: an earlier extraction baseline.

## F. Added after Phase 5 review (verified 2026-12-13 with `lit.py verify`)

29. ★ [Proprietary Costs and the Disclosure of Information About Customers](https://doi.org/10.1111/j.1475-679x.2012.00441.x) (Journal of Accounting Research, 2012), by Ellis, Fee & Thomas.
    - What it does: hand-collects 10-K major-customer disclosures and shows that proprietary costs explain why firms withhold customer identities.
    - Relation: anonymised customers are a known phenomenon. Our claim is narrowed to scale, open release and a *labelled* de-anonymisation task.
30. ★ [Sylvester: A Benchmark and Empirical Study of Lifecycle-Aware Entity Resolution on Open Financial Data](https://doi.org/10.1145/3858063.3858732) (ACM ICAIF, 2026), by Li.
    - What it does: an open ER benchmark over GLEIF + SEC EDGAR + Wikidata with renames and successors. End-to-end Hits@1 is only 21–39%.
    - Relation: direct evidence that PIT entity resolution is hard. We use it as an ER comparison and motivation for the survivor/non-survivor audit.
31. [Learning production functions for supply chains with graph neural networks](https://arxiv.org/abs/2407.18772) (arXiv preprint, 2024; arXiv comment says AAAI 2025 AI for Social Impact), by Chang et al.
    - What it does: temporal GNN forecasting of supply-chain transactions on real data, plus the open SupplySim simulator.
    - Relation: temporal supply-chain link prediction already exists as a task. Our novelty is open, EDGAR-sourced, firm-level PIT data.
32. [SupplyGraph: A Benchmark Dataset for Supply Chain Planning using Graph Neural Networks](https://arxiv.org/abs/2401.15299) (arXiv preprint, 2024; AAAI 2024 workshop), by Wasi, Islam & Akib.
    - What it does: an FMCG company's internal planning graph released as a GNN benchmark.
    - Relation: an open supply-chain benchmark, but product/plant level, one firm, not inter-firm.
33. [A Training-Free, Alignment-Free Approach to Corporate Intelligence: Application to SEC Filings](https://arxiv.org/abs/2609.11620) (arXiv preprint, 2026), by Delpech.
    - What it does: hashing embeddings over 10-K/10-Q/8-K text for firm similarity.
    - Relation: SEC-text firm similarity, no explicit edges. A possible similarity-graph baseline.
34. [Improving the Completeness and Comparability of Segment Disclosures: A Large Language Model Approach](https://arxiv.org/abs/2605.23924) (arXiv preprint, 2026), by Liu, Cheng & Lai.
    - What it does: LLM extraction of business and geographic segment data from filings.
    - Relation: the same "LLM repairs Compustat Segments" idea, applied to segments, not customers. Not a threat; supports the motivation.
Note on #18 (Poursafaei et al.): the reviewer points out that T1 must go beyond its EdgeBank finding, so we add a share-trend baseline and reason-coded deaths.

**Commercial product (not a paper):** S&P Global Market Intelligence / RedGraphs, *Business Relationships Analytics* ([redgraphs.com](https://redgraphs.com), product page confirmed 2026-12-13). The vendor states filing-sourced supplier–customer edges from 2005 with as-of stamping. Our novelty claim is restricted to the first *open* PIT graph.
