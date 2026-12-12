# Industry and firm analysis, plus macro — Landscape (Phase 1)

Date of search: 2026-12-12. Frontier = 2024–2026 work.

**How far the checks went:** every paper cited below was confirmed with `lit.py verify`, which gives the real title, authors, date and venue comment from arXiv or Crossref. Abstracts and limitation passages were read with `lit.py text` for arXiv papers, and with OpenAlex abstracts for the four journal papers (Campbell et al. MS 2026; Hoberg et al. MS 2026; Eshraghi & Vanneste SMJ 2026; van Binsbergen et al. RFS). One WebFetch was used, for the Hoberg-Phillips Data Library page. The official data URLs (SEC, FRED, ALFRED) were not fetched in this run, and their access notes come from general knowledge, marked [URL not fetched]. Where the venue is "arXiv preprint", no peer-reviewed version was found. Venues taken from arXiv comments are given as stated, for example "accepted at ACL 2026".

## Scope
- **Firm knowledge graphs and supply chains:** customer–supplier links, competitor and peer networks, momentum and return spillovers along economic links, GNNs and temporal KGs for cross-stock prediction, and LLM extraction of relations from filings.
- **Industry classification from text and embeddings:** Hoberg-Phillips TNIC and its embedding and website variants, LLM and embedding-based classification, comparison with GICS, SIC and NAICS/NACE, and firm similarity and comparables.
- **Competition and product markets; M&A prediction.**
- **Earnings:** earnings prediction, earnings surprise, analyst forecasts versus ML, and complete financial-statement forecasting.
- **Corporate finance and capital allocation with ML.** This area was thin; see the Data section.
- **Macro nowcasting and forecasting with ML and LLMs:** GDP and inflation, mixed-frequency and ragged-edge data, text-based nowcasting, and real-time vintages.
- **Cross-cutting:** look-ahead bias and point-in-time (PIT) language models. These apply to every LLM-on-filings task above.
- **Public data:** SEC EDGAR, XBRL, FRED/ALFRED and the Hoberg-Phillips library.

Out of scope here (other areas cover them): generic stock-return prediction with no firm-relation or fundamentals angle, credit and default risk, and microstructure.

## Query log
| # | source | query | notable hits |
|---|---|---|---|
| 1 | arXiv API | `all:"supply chain" AND (all:"graph neural" OR all:"knowledge graph") AND (cat:q-fin.* OR all:stock)` | Only 4 hits: 2303.09406 (GC-LSTM supply chain); 2606.29290 (withdrawn); 2510.09407. The niche is thin on arXiv. |
| 2 | arXiv API | `(all:"industry classification") AND (embedding OR "language model" OR LLM)` | 2211.06378; 2308.08031; 2412.02605 (SAE similarity); 2509.01590; 2604.07956 MONETA (ACL'26); 2607.15640; 2510.09735 |
| 3 | arXiv API | `("earnings surprise" OR "earnings prediction" OR "analyst forecast") AND (ML OR LLM)` | 2510.03965 FinCall-Surprise; 2505.14420 SAE-FiRE; 2610.38293 EPSBench; 2610.24268; 2611.14325; 2412.01069 |
| 4 | arXiv API | `nowcasting AND (LLM OR ML OR transformer) AND (GDP OR inflation)` | 2409.08732 NCDENow (CIKM'24); 2608.30110 LiveMacroEval; 2606.22719; 2402.10574; 2506.10546 |
| 5 | OpenAlex | `supply chain network stock return prediction graph neural network` (from 2023) | MDGNN (AAAI'24); ChatGPT-informed GNN (SSRN'23); IJCAI'23 ESG industrial chain; many low-tier outlets |
| 6 | OpenAlex | `text-based network industry classification embeddings firm similarity` | WTNIC (Mgmt Sci 2026); Eshraghi & Vanneste (SMJ 2026); LLM–NACE divergence (IPM 2026); 2309.12075 |
| 7 | arXiv API | `("mergers and acquisitions" OR "takeover prediction") AND (ML OR graph OR LLM)` | Very few relevant hits: 2404.07179 (patent similarity); 2210.07292; 2104.01757. Mostly noise. |
| 8 | arXiv API | `(XBRL OR "financial statement") AND LLM AND (benchmark OR prediction)` | 2608.11327 Forma (ICAIF'26); 2612.05014 Forma-Comps; EDINET-Bench 2506.08762 (ICLR'26); FinTagging 2505.20650; 2407.17866 (withdrawn) |
| 9 | arXiv API | `("look-ahead bias" OR "chronologically consistent" OR "point-in-time") AND LLM` | 2502.21206 ChronoBERT; 2612.05165; 2512.23847 LAP; 2607.11889 (Kelly et al.); 2612.13003 survey; 2601.13770; 2611.18934 audit |
| 10 | arXiv API | `(real-time OR vintage OR mixed-frequency) AND nowcast* AND (neural OR deep learning)` | Mostly weather. 2409.08732 is the only macro ML-venue hit. |
| 11 | OpenAlex | `machine learning earnings forecasts analysts biased expectations` | Campbell et al. (Mgmt Sci 2026); Cao & You (FAJ 2024); Koval et al. (Findings ACL 2023); NBER "Machine Forecast Disagreement" |
| 12 | OpenAlex | `large language model nowcasting inflation GDP` (from 2024) | Cleveland Fed WP; IEEE Access 2024 LLM nowcasting; Computational Economics 2026 review; FEDS 2026 "Bells and Whistles" |
| 13 | WebSearch | `site:dl.acm.org KDD OR CIKM company relation graph stock supply chain knowledge graph` | CompanyKG (KDD'24, via Crossref); 2504.20058; FinReflectKG 2508.17906; 2601.11528 |
| 14 | WebSearch | `Hoberg Phillips text-based network industry classification LLM embeddings replication` | Hoberg-Phillips library (doc2vec/ETNIC page); WTNIC; 2308.08031 |
| 15 | WebFetch | hobergphillips.tuck.dartmouth.edu/tnic_doc2vec.html | ETNIC-3/-2/-All, 1989–2023, free zip downloads, no licence stated |
| 16 | OpenAlex `cites` | Forward citations of Hoberg & Phillips 2016 JPE (2,332 citing works) | 2612.05014; HICSS/AIS competitive-relation discovery; mostly corporate-finance uses of TNIC, few ML methods papers |
| 17 | OpenAlex | `merger acquisition prediction machine learning target` | EJOR 2024 bank mergers (text-based); otherwise low-quality outlets |
| 18 | OpenAlex | `customer supplier momentum spillover return predictability economic links` | 2604.19476 LLM-augmented semantic networks; SSRN 2026 "Is the Cross-asset Spillover Network Real?"; network momentum |
| 19 | arXiv API | `("FRED-MD" OR "macroeconomic forecasting") AND (deep learning OR foundation model OR LLM)` (newest first) | 2606.28670 MACROCAST; 2407.00890; 2512.21031; 2601.07992 Fake Date Tests |
| 20 | arXiv API | `inflation forecast* AND (LLM OR GPT)` | 2506.09516 (LLM CPI); 2606.22719 |
| 21 | WebSearch | `site:aclanthology.org ... earnings call OR 10-K OR industry classification OR supply chain` | ACL 2026 industry-track KPI extraction from earnings calls; FinNLP 2025 workshop papers; 2601.15247 |
| 22 | WebSearch | `site:openreview.net company knowledge graph OR supply chain graph stock prediction` | No OpenReview pages returned. TRACE 2603.12500; 2510.10775. Little ICLR/NeurIPS presence. |
| 23 | arXiv API | `("lead-lag" OR "network momentum" OR "cross-predictability") AND learning AND cat:q-fin.*` | 2506.19856 supervised firm linkages; 2308.12212 and 2308.11294 (network momentum); 2305.06704 |
| 24 | OpenAlex | `machine learning corporate investment capital allocation` | Almost all low-tier or DML-in-China papers. No ML-venue work found. |
| 25 | `lit.py text` | Limitations sections of 15 papers (see next sections) | Quotes below |

Semantic Scholar was not used because of 429 rate limits.

## State of the art 2023–2026
| paper | venue/year | link | contribution |
|---|---|---|---|
| Cao et al., *CompanyKG: A Large-Scale Heterogeneous Graph for Company Similarity Quantification* | KDD 2024 | [doi](https://doi.org/10.1145/3637528.3671515) / [arXiv](https://arxiv.org/abs/2306.10649) | KG of 1.17M companies with 15 relation types and 51.06M edges. Benchmarks similarity prediction, competitor retrieval and ranking. Graph is a snapshot from a private investment platform, not point-in-time. |
| Qian et al., *MDGNN: Multi-Relational Dynamic GNN for Stock Investment Prediction* | AAAI 2024 | [doi](https://doi.org/10.1609/aaai.v38i13.29381) | Multi-relational dynamic graph (industry, shareholding and similar relations) for stock ranking. Typical of the relational-GNN line. |
| Yang & Zhang, *LLM Latent Edge Measurement: Point-in-Time Economic Graphs ... from Corporate Disclosures* | arXiv preprint 2026 | [2607.15640](https://arxiv.org/abs/2607.15640) | LLM agents read filings to measure supplier, customer and other edges. Separates a PIT "filing channel" from a non-PIT "knowledge channel". Small universe (149 edges). |
| Sun et al., *InterCorpRel-LLM: Graph-Language Models for Inter-firm Relations* | arXiv preprint 2025 | [2510.09735](https://arxiv.org/abs/2510.09735) | GNN+LLM for supply-relation prediction and industry classification, trained on proprietary FactSet supply-chain records. |
| Huang et al., *Cross-Stock Predictability via LLM-Augmented Semantic Networks* | arXiv preprint 2026 | [2604.19476](https://arxiv.org/abs/2604.19476) | 10-K embedding similarity proposes candidate edges, and an LLM filters spurious edges using anonymized snippets. Lead-lag portfolio tests. |
| Hoberg, Knoblock, Phillips, Pujara, Qiu, Raschid, *Using Representation Learning and Website Text to Identify Competitor Networks* | Management Science 2026 | [doi](https://doi.org/10.1287/mnsc.2024.06516) | WTNIC: website-text embeddings place public and private firms in one space. Matches or beats curated-data competitor networks. |
| Eshraghi & Vanneste, *Revisiting industry effects: The assignment of firms to industries* | Strategic Management Journal 2026 | [doi](https://doi.org/10.1002/smj.70106) | Embedding-based industry scheme built from annual reports. Industry assignment differs a lot across schemes, and SIC understates industry effects. |
| Yüksel et al., *MONETA: Multimodal Industry Classification ...* | ACL 2026 (per arXiv comment) | [2604.07956](https://arxiv.org/abs/2604.07956) | First multimodal (text plus geospatial) NACE classification benchmark: 1,000 EU firms, training-free MLLM baselines at 62–74%. |
| Molinari et al., *Interpretable Company Similarity with Sparse Autoencoders* | arXiv preprint 2024 | [2412.02605](https://arxiv.org/abs/2412.02605) | SAE features of LLM activations on filings give interpretable company similarity. Beats SIC/embeddings for clustering and pairs trading. |
| Jiang, Johnson, O'Cofaigh, *Financial Versus Industry Comparables: Evidence from Deep Learning and AI* | arXiv preprint 2026 | [2612.05014](https://arxiv.org/abs/2612.05014) | Transformer "Forma-Comps" picks comparables by financial similarity. Out-of-sample R² for valuation multiples rises from below 33% to 69%. Picks same-industry comps only 11% of the time. |
| Johnson et al., *Long-Horizon Forecasting of Complete Financial Statements with Forma* | ICAIF 2026 | [2608.11327](https://arxiv.org/abs/2608.11327) | Sub-1M-parameter tuple-set transformer forecasts 78 line items 1–20 quarters ahead (ProForma-20Q). Beats classical ML, a zero-shot TSFM and frontier LLMs. Data is Compustat via WRDS. |
| Campbell, Ham, Lu, Wood, *Expectations Matter: When (Not) to Use Machine Learning Earnings Forecasts* | Management Science 2026 | [doi](https://doi.org/10.1287/mnsc.2024.05808) | 80% of ML earnings-forecast specifications fail to beat analysts. The winners correct predictable analyst biases. |
| van Binsbergen, Han, Lopez-Lira, *Man versus Machine Learning: The Term Structure of Earnings Expectations and Conditional Biases* | RFS (Crossref date 2022) | [doi](https://doi.org/10.1093/rfs/hhac085) | ML benchmark minus analyst forecast measures conditional bias, which predicts returns. The reference point for ML-vs-analyst work. |
| Sugiura et al., *EDINET-Bench: Evaluating LLMs on Complex Financial Tasks using Japanese Financial Statements* | ICLR 2026 (per arXiv comment) | [2506.08762](https://arxiv.org/abs/2506.08762) | Open benchmark from public filings: fraud detection, earnings forecasting and industry prediction. LLMs only marginally beat logistic regression. Includes a contamination probe (company-name prediction). |
| Yin et al., *EPSBench: Benchmarking LLM Agents for Earnings Forecasting* | arXiv preprint 2026 | [2610.38293](https://arxiv.org/abs/2610.38293) | Agents estimate income-statement drivers, and an accounting calculator turns them into EPS. Nominal 80% intervals cover only 37–70%. |
| Shu et al., *FinCall-Surprise: A Large Scale Multi-modal Benchmark for Earning Surprise Prediction* | arXiv preprint 2025 | [2510.03965](https://arxiv.org/abs/2510.03965) | Multimodal (text, audio, slides) earnings-surprise benchmark. Headline performance is mostly class imbalance. |
| Lim et al., *Bridging Dynamic Factor Models and Neural CDEs for Nowcasting GDP* (NCDENow) | CIKM 2024 | [2409.08732](https://arxiv.org/abs/2409.08732) | DFM factor extraction plus neural CDE for irregular, mixed-frequency GDP nowcasting. A rare macro paper at an ML venue. |
| Carriero, Pettenuzzo, Shekhar, *MACROCAST: A Vintage-Consistent Time Series Foundation Model for Real-Time Macroeconomic Forecasting* | arXiv preprint 2026 | [2606.28670](https://arxiv.org/abs/2606.28670) | TSFM pretrained only on synthetic series, then fine-tuned on simulations from models estimated on ALFRED vintages. Removes both temporal contamination and revision bias. Matches or beats Chronos-2 on FRED-MD in real time. |
| Zhao et al., *Can LLMs Take the Pulse of the Economy? A Real-Time Evaluation of LLM Nowcasts* (LiveMacroEval) | arXiv preprint 2026 | [2608.30110](https://arxiv.org/abs/2608.30110) | Live, contamination-resistant benchmark of LLM-agent nowcasts against Fed and consensus nowcasts, with economics-based scores. |
| He, Lv, Manela, Wu, *Chronologically Consistent Large Language Models* | arXiv preprint 2025 | [2502.21206](https://arxiv.org/abs/2502.21206) | ChronoBERT/ChronoGPT, trained only on text before each cutoff and released on HF. Look-ahead effect in return prediction is "modest" and task-specific. |
| Kelly, Malamud, Schwab, Xu, *Scaling Point-in-Time Language Models* | arXiv preprint 2026 | [2607.11889](https://arxiv.org/abs/2607.11889) | Yearly PIT decoder checkpoints (up to 4B parameters, 1T FineWeb tokens, 2013–2024) that narrow the gap to unrestricted models. |
| Gao, Jiang, Yan, *Detecting Lookahead Bias in LLM Forecasts* | arXiv preprint 2025 | [2512.23847](https://arxiv.org/abs/2512.23847) | "Lookahead Propensity" statistic. Contamination amplifies LLM predictive power, including for capex forecasts from earnings calls. |
| Wu & Yang, *Look-Ahead Bias and Point-in-Time Modeling in LLM-Based Financial Forecasting: A Survey* | arXiv preprint 2026 | [2612.13003](https://arxiv.org/abs/2612.13003) | The first survey of PIT models, mitigation and detection. Lists open questions. |

Also relevant (verified, not in the table):
- **Supply-chain and relational stock models:** supply-chain GC-LSTM [2303.09406](https://arxiv.org/abs/2303.09406); ChatGPT-informed GNN ([SSRN 2023](https://doi.org/10.2139/ssrn.4464002)); temporal-KG Hawkes benchmark [2504.20058](https://arxiv.org/abs/2504.20058); FinReflectKG, an open 10-K KG for the S&P 100 [2508.17906](https://arxiv.org/abs/2508.17906); KG construction at a CIKM 2025 workshop [2601.11528](https://arxiv.org/abs/2601.11528); TRACE [2603.12500](https://arxiv.org/abs/2603.12500); OmniGNN [2510.10775](https://arxiv.org/abs/2510.10775).
- **Network momentum and firm linkages:** network momentum [2308.11294](https://arxiv.org/abs/2308.11294) and [2308.12212](https://arxiv.org/abs/2308.12212); lead-lag detection [2305.06704](https://arxiv.org/abs/2305.06704); supervised firm linkages [2506.19856](https://arxiv.org/abs/2506.19856); Cohen & Frazzini, *Economic Links and Predictable Returns* ([JF 2008](https://doi.org/10.1111/j.1540-6261.2008.01379.x)).
- **Industry classification and firm similarity:** Hoberg & Phillips, *Text-Based Network Industries* ([JPE 2016](https://doi.org/10.1086/688176)); LLM company similarity [2308.08031](https://arxiv.org/abs/2308.08031); LLM embeddings vs. EMH clustering [2509.01590](https://arxiv.org/abs/2509.01590); prompt-tuned industry allocation (NAACL 2024 industry track) [2309.12075](https://arxiv.org/abs/2309.12075); contrastive asset embeddings [2407.18645](https://arxiv.org/abs/2407.18645); LLM–NACE divergence ([IPM 2026](https://doi.org/10.1016/j.ipm.2026.105131)).
- **Earnings and analysts:** Koval et al., earnings surprises from call transcripts ([Findings ACL 2023](https://doi.org/10.18653/v1/2023.findings-acl.520)); Cao & You, *Fundamental Analysis via ML* ([FAJ 2024](https://doi.org/10.1080/0015198x.2024.2313692)); SAE-FiRE [2505.14420](https://arxiv.org/abs/2505.14420); LLMs on 45,964 10-Q MD&A events [2610.24268](https://arxiv.org/abs/2610.24268); GPT as sell-side analyst [2412.01069](https://arxiv.org/abs/2412.01069); PIT encoders for earnings calls [2611.14325](https://arxiv.org/abs/2611.14325).
- **M&A:** bank-merger prediction from text ([EJOR 2024](https://doi.org/10.1016/j.ejor.2023.07.039)); M&A from patent similarity [2404.07179](https://arxiv.org/abs/2404.07179).
- **Macro forecasting and nowcasting:** LLM/TSFM macro forecasting [2407.00890](https://arxiv.org/abs/2407.00890); Bybee et al., *Business News and Business Cycles* ([JF 2024](https://doi.org/10.1111/jofi.13377)); LLM CPI inference from online text [2506.09516](https://arxiv.org/abs/2506.09516); Fake Date Tests [2601.07992](https://arxiv.org/abs/2601.07992); leakage-aware macro factor ranking (ICML 2026 workshop) [2606.22719](https://arxiv.org/abs/2606.22719); Labonne, skewness in real-time data ([IJF 2025](https://doi.org/10.1016/j.ijforecast.2024.05.003)).
- **Look-ahead bias:** lookahead measurement and mitigation [2612.05165](https://arxiv.org/abs/2612.05165); Look-Ahead-Bench [2601.13770](https://arxiv.org/abs/2601.13770); audit of 91 LLM trading papers [2611.18934](https://arxiv.org/abs/2611.18934).

**Reading of the landscape:**
1. Firm-graph work splits in two. ML venues (AAAI, KDD, CIKM) build relational GNNs on graphs whose provenance is not point-in-time. Finance journals (MS, SMJ, JPE) build careful text-based networks but use simple downstream models.
2. Since 2025, LLMs are the main tool for extracting edges and classifying industries, and look-ahead bias has become the central methodological worry.
3. Macro nowcasting at ML venues is sparse (NCDENow is the main one). The 2026 frontier is contamination-free evaluation: MACROCAST, LiveMacroEval and Fake Date Tests.
4. M&A and corporate-finance/capital-allocation ML is nearly absent from A/A* ML venues. Hits were mostly low-tier outlets.

## Open problems stated by authors
- "knowledge-channel evidence inherits the LLM’s training cutoff and is not reconstructible for historical dates: a 2021 backtest cannot use a 2026 model’s priors without look-ahead." — [Yang & Zhang 2026](https://arxiv.org/abs/2607.15640)
- "the current LLM-based classification relies solely on textual disclosures from firms’ 10-K filings, which may omit relevant information such as real-time news, supply-chain databases, or alternative structured data sources." Also: "although anonymization mitigates reliance on memorized firm-specific knowledge, the approach still depends on the quality and completeness of the provided text snippets." — [Huang et al. 2026](https://arxiv.org/abs/2604.19476)
- "Long-horizon evaluation conditions on realized survivors ... absolute skill levels describe only the survivors." Also: "We do not incorporate stock market or analyst data as additional features, and only consider off-the-shelf generalists rather than fine-tuned ones." — [Forma, ICAIF 2026](https://arxiv.org/abs/2608.11327)
- "the live evaluation contains a limited number of release events. This is a structural constraint of contamination-resistant macroeconomic nowcasting rather than a dataset-size choice" — [LiveMacroEval 2026](https://arxiv.org/abs/2608.30110)
- "using TSFMs to construct density forecasts presents additional challenges, and we leave that to further research." Also: "the training set of these models does include information from the pandemic and post-pandemic period" — [Carriero et al. 2024](https://arxiv.org/abs/2407.00890)
- "One avenue would be to assess lookahead bias in other settings." Also: "further work is needed to establish scaling laws ... that account for the unique constraints of temporal data limitations" — [ChronoBERT/ChronoGPT 2025](https://arxiv.org/abs/2502.21206)
- "we highlight open questions on task-specific look-ahead bias, trade-offs under point-in-time constraints, and bias measurement and mitigation in non-point-in-time models" — [Wu & Yang survey 2026](https://arxiv.org/abs/2612.13003)
- "We do not fine tune embedders, SAEs, or LLMs. These could be exciting directions for future work." Also: "Reported Sharpe ratios should be interpreted cautiously as they may be sensitive to the choice of θ, slippage, regime shifts, and finite-sample bias" — [Molinari et al. 2024](https://arxiv.org/abs/2412.02605)
- "Our backtesting analysis is limited to the period beginning January 1, 2022, due to the September 2021 knowledge cutoff of OpenAI’s text-embedding-3-large embeddings" — [Wang et al. 2025](https://arxiv.org/abs/2509.01590)
- "our QCML models are only trained a single time, on data available prior to the test period." Also: "Future research could hypothesize economic mechanisms driving the ability of CVLs to capture firm linkages" — [Samson et al. 2025](https://arxiv.org/abs/2506.19856)
- "even state-of-the-art LLMs struggle in this domain, performing only marginally better than logistic regression in binary classification tasks such as fraud detection and earnings forecasting" — [EDINET-Bench, ICLR 2026](https://arxiv.org/abs/2506.08762)
- "current models still struggle to leverage these signals effectively" (audio and visual modalities in earnings calls) — [FinCall-Surprise 2025](https://arxiv.org/abs/2510.03965)
- "Future work will focus on extending our experiments to incorporate entire corporate networks, such as the entire Information Technology sector or S&P 500." — [OmniGNN 2025](https://arxiv.org/abs/2510.10775). The tested universe was 10 tech stocks.

## Methodological weaknesses observed
- **Look-ahead through LLM pretraining is pervasive and mostly uncontrolled.**
  - An audit of 91 LLM-trading papers found that, among those whose test window was not known to lie after the training cutoff, "98% neither test after the cutoff, nor evaluate live, nor use a chronologically consistent model" ([2611.18934](https://arxiv.org/abs/2611.18934)).
  - LAP tests show "the LLM forecast’s predictive power is amplified on high-LAP firm-date pairs", including capex forecasts from earnings calls, a firm-fundamentals task ([2512.23847](https://arxiv.org/abs/2512.23847)).
  - Firm-graph and industry papers face the same problem: the knowledge channel of [2607.15640](https://arxiv.org/abs/2607.15640), and the backtest of [2509.01590](https://arxiv.org/abs/2509.01590), cut to 14–18 months by the embedding model's cutoff.
- **Anonymization used as a leakage control without testing it.** [2604.19476](https://arxiv.org/abs/2604.19476) and ProForma-20Q ([2608.11327](https://arxiv.org/abs/2608.11327)) rely on anonymizing firms. The withdrawn *Financial Statement Analysis with LLMs* gave "standardized and anonymous" statements to GPT ([2407.17866](https://arxiv.org/abs/2407.17866)); its arXiv comment reads: "A co-author identified inconsistencies in the data and analyses while attempting to replicate past analyses from the working paper." EDINET-Bench does probe company-name recall ([2506.08762](https://arxiv.org/abs/2506.08762)), but no US study tests whether LLMs can re-identify anonymized statements.
- **Graph-construction leakage and snapshot graphs.**
  - CompanyKG is a single snapshot ([2306.10649](https://arxiv.org/abs/2306.10649)).
  - FinReflectKG uses only the latest 10-K year ([2508.17906](https://arxiv.org/abs/2508.17906)).
  - The SAE similarity paper notes "We fit PCA globally across 1996–2020 for consistent eigenvectors" ([2412.02605](https://arxiv.org/abs/2412.02605)). That is a full-sample projection, although an out-of-sample rolling variant appears in its appendix.
  - Relational GNN papers rarely state when each edge became known.
- **Tiny universes and short windows.**
  - OmniGNN: 10 stocks ([2510.10775](https://arxiv.org/abs/2510.10775)).
  - EPSBench: 149 firm-quarters from 86 firms ([2610.38293](https://arxiv.org/abs/2610.38293)).
  - [2607.15640](https://arxiv.org/abs/2607.15640): a network of about 149 edges.
  - The LLM-trading audit: median test window of 12 months ([2611.18934](https://arxiv.org/abs/2611.18934)).
- **Classification metrics instead of economic or calibrated ones; class imbalance.**
  - TRACE reports 55.1% up/down accuracy on the S&P 500 ([2603.12500](https://arxiv.org/abs/2603.12500)).
  - FinCall-Surprise finds that apparent skill "is often an illusion caused by significant class imbalance in the real-world data" ([2510.03965](https://arxiv.org/abs/2510.03965)).
  - Prediction intervals are badly miscalibrated: 37–70% coverage at nominal 80% ([2610.38293](https://arxiv.org/abs/2610.38293)).
- **Missing or weak baselines; specification mining.**
  - "80% of evaluated machine forecasts fail to beat analysts" ([Campbell et al. MS 2026](https://doi.org/10.1287/mnsc.2024.05808)). Earnings-ML papers that beat only weak baselines (random walk, linear) are suspect.
  - Analyst consensus (I/B/E/S) is the right baseline but sits behind WRDS.
  - Only 9% of LLM-trading papers report a multiplicity-adjusted result ([2611.18934](https://arxiv.org/abs/2611.18934)).
- **Ignored costs.** 51% of LLM-trading papers deduct no trading costs ([2611.18934](https://arxiv.org/abs/2611.18934)). Spillover and pairs-trading papers flag slippage only as a caveat ([2412.02605](https://arxiv.org/abs/2412.02605)).
- **Survivorship.** Long-horizon statement forecasts are scored on survivors ([2608.11327](https://arxiv.org/abs/2608.11327)).
- **Revised versus real-time macro data.** MACROCAST states that "Existing TSFMs suffer from data leakage in two forms: temporal contamination ... and revision bias" ([2606.28670](https://arxiv.org/abs/2606.28670)). Most ML nowcasting papers use final-revised FRED series. Fake-date tests question whether in-sample LLM macro accuracy can be trusted ([2601.07992](https://arxiv.org/abs/2601.07992)).
- **Proprietary-data dependence blocks replication.**
  - FactSet supply chains ([2510.09735](https://arxiv.org/abs/2510.09735)).
  - Compustat via WRDS ([2608.11327](https://arxiv.org/abs/2608.11327), [2612.05014](https://arxiv.org/abs/2612.05014)).
  - Cohen & Frazzini-style customer links come from Compustat segment files ([JF 2008](https://doi.org/10.1111/j.1540-6261.2008.01379.x)).
- **Identification of spillovers is rarely addressed.** Learned interaction matrices are treated as economic links. A 2026 SSRN paper is titled *Is the Cross-asset Spillover Network Real? Identification and the Limits of Estimated Interaction Matrices* ([SSRN](https://doi.org/10.2139/ssrn.6957600)); only its title and author were confirmed, the abstract was not retrieved.
- **Industry-scheme dependence goes untested.** Results change with the industry scheme chosen: "industry assignment differs substantially across schemes" ([Eshraghi & Vanneste SMJ 2026](https://doi.org/10.1002/smj.70106)). Yet ML papers use GICS or SIC as fixed ground truth.

## Underused transfers
1. **Temporal link prediction with strict time-split evaluation** (TGN- and TGB-style dynamic-graph benchmarks; no specific paper verified here). Supply-chain and competitor edges appear and disappear, and 10-K major-customer disclosures give dated edge events. Finance GNN papers treat graphs as fixed inputs rather than prediction targets.
2. **Point-in-time representation learning as a general tool.** ChronoBERT/ChronoGPT ([2502.21206](https://arxiv.org/abs/2502.21206)), PIT decoders ([2607.11889](https://arxiv.org/abs/2607.11889)) and PIT call encoders ([2611.14325](https://arxiv.org/abs/2611.14325)) exist, but no one has used them for industry classification, firm similarity or relation extraction. Those are exactly the tasks where look-ahead is flagged ([2607.15640](https://arxiv.org/abs/2607.15640), [2509.01590](https://arxiv.org/abs/2509.01590)).
3. **Privacy and membership-inference attacks used as a leakage audit.** Re-identification of "anonymized" firms from financial-statement numbers is a de-anonymization problem. Methods from privacy ML (linkage attacks, membership inference, canaries) fit directly and are rarely used in finance.
4. **Conformal and distribution-free calibration under drift for fundamentals.** EPSBench intervals undercover badly ([2610.38293](https://arxiv.org/abs/2610.38293)), and Forma uses Gaussian intervals ([2608.11327](https://arxiv.org/abs/2608.11327)). Adaptive or online conformal methods and conformal methods for hierarchical and coherent targets are standard in ML but missing here.
5. **Coherent and hierarchical forecasting with hard constraints.** Accounting identities (assets = liabilities + equity; segments summing to the total) fit forecast reconciliation and constrained decoding. Forma lists accounting identities but enforces them through learning ([2608.11327](https://arxiv.org/abs/2608.11327)).
6. **Synthetic-prior pretraining (prior-fitted networks and simulation-based pretraining) for firm panels.** MACROCAST shows that synthetic pretraining removes contamination in macro ([2606.28670](https://arxiv.org/abs/2606.28670)). The same idea for firm-level fundamentals or cross-firm graphs is untried.
7. **Label-noise and taxonomy-alignment learning for industry codes.** GICS, SIC, NAICS and TNIC disagree ([SMJ 2026](https://doi.org/10.1002/smj.70106), [IPM 2026](https://doi.org/10.1016/j.ipm.2026.105131)). Hierarchical classification with noisy labels, ontology alignment and multi-view clustering are standard in ML but rarely used. Most work picks one scheme as ground truth.
8. **Causal discovery and identification tests for spillover graphs.** Examples: Granger or lead-lag detection with multiple-testing control ([2305.06704](https://arxiv.org/abs/2305.06704)), and placebo or permutation graphs. GNN papers rarely run "shuffled-graph" or "random-graph" ablations.
9. **Neural CDEs and state-space models for ragged-edge, mixed-frequency macro data with vintages.** NCDENow handles irregularity ([2409.08732](https://arxiv.org/abs/2409.08732)), but vintage-aware training like MACROCAST's has not been combined with NCDE or SSM-type models.

## Data and benchmark landscape
**Public and free:**
- **SEC EDGAR full-text filings** (10-K, 10-Q, 8-K, DEF 14A, merger forms such as DEFM14A and SC TO-T) through EDGAR and the EDGAR APIs, https://www.sec.gov/edgar [URL not fetched]. Public-domain US government data. The SEC fair-access policy limits request rates.
  - EDGAR-CORPUS, 10-K sections split by item ([2109.14394](https://arxiv.org/abs/2109.14394), ECONLP workshop at EMNLP 2021), is a ready-made text corpus.
  - Item 1 (business description) is the input for TNIC-style industries.
  - Major-customer disclosures (customers above 10% of revenue) make an edge source for a public customer–supplier graph.
- **XBRL financial data:** SEC "Financial Statement Data Sets" (quarterly bulk files, 2009 onward) and the XBRL "frames"/companyfacts APIs [URL not fetched]. Free and point-in-time by filing date, but tag heterogeneity needs standardisation. FinTagging benchmarks LLM XBRL tagging ([2505.20650](https://arxiv.org/abs/2505.20650)).
- **Hoberg-Phillips Data Library** (fetched): TNIC, FIC, and ETNIC-3/ETNIC-2/ETNIC-All embedding-based pairwise similarity for 1989–2023. Free zip downloads, no licence stated; the authors ask users to cite their papers. TNIC covers CRSP/Compustat firms, so keys are probably gvkey-based (not checked). Linking to EDGAR CIK or tickers without WRDS needs extra work.
- **FRED, FRED-MD/QD and ALFRED vintages** (St. Louis Fed) [URLs not fetched]. Free API. ALFRED provides real-time vintages, as used by MACROCAST ([2606.28670](https://arxiv.org/abs/2606.28670)).
- **Dated Fed text:** Fed communications such as FOMC statements and minutes, and the Beige Book, are public and dated, so they suit PIT text nowcasting [not checked in this run].
- **Released ML benchmarks:**
  - CompanyKG: 1.17M companies, released by its authors ([KDD 2024](https://doi.org/10.1145/3637528.3671515)).
  - FinReflectKG: S&P 100 10-K KG ([2508.17906](https://arxiv.org/abs/2508.17906)).
  - Temporal-KG stock datasets ([2504.20058](https://arxiv.org/abs/2504.20058)).
  - MONETA ([2604.07956](https://arxiv.org/abs/2604.07956)).
  - EDINET-Bench, Japan, public filings with code ([2506.08762](https://arxiv.org/abs/2506.08762)).
  - FinCall-Surprise on GitHub ([2510.03965](https://arxiv.org/abs/2510.03965)).
  - ProForma-20Q: released, but built from Compustat ([2608.11327](https://arxiv.org/abs/2608.11327)).
  - LiveMacroEval: live ([2608.30110](https://arxiv.org/abs/2608.30110)).
- **PIT models:** ChronoBERT/ChronoGPT on HF (huggingface.co/manelalab, per [2502.21206](https://arxiv.org/abs/2502.21206)). Yearly PIT checkpoints from Kelly et al. ([2607.11889](https://arxiv.org/abs/2607.11889)); release status not checked.

**Behind a paywall or WRDS:** Compustat (fundamentals, segment customers), I/B/E/S (analyst consensus, the key earnings baseline), CRSP (returns, delisting), FactSet Revere supply chains and GICS history. Free alternatives exist for prices (e.g. Yahoo/Stooq, with survivorship caveats) and for SIC (EDGAR company headers).

**What's missing:**
1. A public, point-in-time, US customer–supplier and competitor graph with dated edges, built only from EDGAR.
2. A public US analogue of EDINET-Bench and ProForma-20Q built from XBRL, so that results replicate without WRDS.
3. A benchmark that scores industry classifications on economic criteria (return comovement, valuation-multiple dispersion, earnings comovement) with PIT encoders.
4. Labels for M&A targets and deals from public filings.
5. A contamination-controlled, vintage-aware macro text-plus-numbers nowcasting benchmark with enough release events. LiveMacroEval is live but small.
6. Any ML-venue dataset on corporate capital allocation (capex, buybacks, M&A choices).

## Gaps

### G-IF-1: No public, point-in-time supply-chain graph built only from SEC filings
**Gap.** There is no open, point-in-time US customer–supplier (and competitor) graph with dated edges extracted from EDGAR alone, posed as a temporal link-prediction plus return-spillover benchmark.

**Evidence.**
- Existing relation-learning work uses proprietary FactSet supply chains ([2510.09735](https://arxiv.org/abs/2510.09735)) or Compustat segments ([Cohen & Frazzini 2008](https://doi.org/10.1111/j.1540-6261.2008.01379.x)).
- Open KGs are snapshots: CompanyKG ([KDD 2024](https://doi.org/10.1145/3637528.3671515)), and FinReflectKG with only the latest S&P 100 10-Ks ([2508.17906](https://arxiv.org/abs/2508.17906)).
- The closest PIT effort is small (about 149 edges) and its LLM knowledge channel is not PIT ([2607.15640](https://arxiv.org/abs/2607.15640)).
- [2604.19476](https://arxiv.org/abs/2604.19476) lists the missing "supply-chain databases" as a limitation.

**Why A/A\*.** A dataset-plus-benchmark contribution: dated edges, temporal link prediction and a spillover-portfolio task with costs. It fits the KDD/CIKM applied or resource tracks, the NeurIPS Datasets & Benchmarks track, and ICAIF. Released public graphs in finance get cited heavily, as CompanyKG has been.

**Feasibility.** Medium-high.
- EDGAR is free.
- Extracting major-customer mentions works with regex plus a small quantized open LLM (7–8B) on one GPU.
- Entity resolution of customer names to CIKs is the hard part, and is itself publishable.
- Returns can come from free sources, with survivorship caveats documented.

### G-IF-2: Relational stock-prediction GNNs lack placebo-graph and identification tests
**Gap.** No study rigorously checks whether firm-relation graphs add out-of-sample value over strong non-graph baselines once edges are point-in-time, graphs are placebo-tested (shuffled, random or degree-matched) and costs and multiple testing are accounted for.

**Evidence.**
- Relational-GNN papers report accuracy-style metrics on small universes: 10 stocks ([2510.10775](https://arxiv.org/abs/2510.10775)); 55.1% up/down accuracy ([2603.12500](https://arxiv.org/abs/2603.12500)).
- Identification of spillover networks is being questioned ([SSRN 2026](https://doi.org/10.2139/ssrn.6957600)).
- The LLM-trading audit finds that costs and multiplicity are rarely handled ([2611.18934](https://arxiv.org/abs/2611.18934)).
- The economic-links literature gives the null to beat ([Cohen & Frazzini 2008](https://doi.org/10.1111/j.1540-6261.2008.01379.x); network momentum [2308.11294](https://arxiv.org/abs/2308.11294)).

**Why A/A\*.** A careful negative or positive result with a reusable evaluation protocol: a "graph placebo test" plus a PIT edge audit. This kind of work is valued at KDD/CIKM and in NeurIPS D&B-style tracks, and the protocol carries over to any relational time-series model.

**Feasibility.** High. Reuse open graphs (TNIC/ETNIC from the Hoberg-Phillips library, the G-IF-1 graph, or sector graphs) and standard GNNs; GPU needs are modest. The main risk is that a pure negative result is harder to place, so pair it with a fix such as a learned edge-reliability gate.

### G-IF-3: Industry classifications have no chronologically consistent build or economic benchmark
**Gap.** No study builds industry classifications and firm similarity with point-in-time encoders and scores them against GICS/SIC/TNIC on economic criteria, including stability over time.

**Evidence.**
- LLM-embedding industry and similarity work is either limited by the embedding model's cutoff ([2509.01590](https://arxiv.org/abs/2509.01590): backtest from 2022 only) or uses non-PIT models with full-sample projections ([2412.02605](https://arxiv.org/abs/2412.02605); [2308.08031](https://arxiv.org/abs/2308.08031)).
- Schemes disagree substantially ([Eshraghi & Vanneste SMJ 2026](https://doi.org/10.1002/smj.70106); [IPM 2026](https://doi.org/10.1016/j.ipm.2026.105131)).
- Financial similarity beats industry similarity for picking comparables ([2612.05014](https://arxiv.org/abs/2612.05014)).
- PIT LMs exist but have not been applied here ([2502.21206](https://arxiv.org/abs/2502.21206), [2607.11889](https://arxiv.org/abs/2607.11889)). Their authors call for assessing look-ahead "in other settings".

**Why A/A\*.** Two contributions: a benchmark of economic evaluation metrics, and a method, for example contrastive fine-tuning of a PIT encoder on 10-K Item 1 with comovement supervision and taxonomy-noise-aware clustering. It fits KDD/CIKM, ACL/EMNLP (applied NLP with a temporal-validity angle) and ICAIF. The work sits between finance (TNIC) and ML.

**Feasibility.** High.
- ChronoBERT is on HF; EDGAR-CORPUS and EDGAR give the 10-K text.
- The Hoberg-Phillips data are free.
- SIC comes from EDGAR headers. GICS history is not public, so use TNIC/SIC/NAICS as comparators.
- Fine-tuning a BERT-size model is easy on one GPU.

### G-IF-4: No public, calibrated earnings and financial-statement forecasting benchmark
**Gap.** No public benchmark built from SEC XBRL data offers distribution-free calibrated (conformal) earnings and statement forecasts that respect accounting identities and score delisted firms properly rather than only survivors.

**Evidence.**
- The state-of-the-art statement forecaster uses Compustat via WRDS, Gaussian intervals and survivor-conditioned evaluation ([2608.11327](https://arxiv.org/abs/2608.11327)).
- LLM-agent EPS intervals cover 37–70% at nominal 80% ([2610.38293](https://arxiv.org/abs/2610.38293)).
- ML earnings forecasts are fragile to specification choices ([Campbell et al. MS 2026](https://doi.org/10.1287/mnsc.2024.05808)).
- The public-filings analogue exists only for Japan ([EDINET-Bench](https://arxiv.org/abs/2506.08762)).
- The most-cited LLM statement-analysis paper was withdrawn over data inconsistencies ([2407.17866](https://arxiv.org/abs/2407.17866)).

**Why A/A\*.** A benchmark (public, PIT by filing date, replicable) plus methods (adaptive or online conformal under drift, coherent forecasting with identity constraints). It is a strong fit for KDD/CIKM, ICAIF, and NeurIPS D&B or the ICML applied track.

**Feasibility.** Medium-high. The SEC Financial Statement Data Sets are free from 2009 on, and the models are small. The main limitation is that the analyst-consensus baseline (I/B/E/S) needs WRDS. Without it, compare against seasonal random walk, Forma-style and TSFM baselines, and state the omission plainly. Tag standardisation is laborious but routine.

### G-IF-5: Macro nowcasting does not combine point-in-time text with real-time vintages
**Gap.** No nowcasting model or benchmark joins point-in-time text encoders with real-time (ALFRED) data vintages in a ragged-edge, mixed-frequency model, and none evaluates on enough historical release events while staying contamination-free.

**Evidence.**
- MACROCAST removes contamination and revision bias, but for numeric series only ([2606.28670](https://arxiv.org/abs/2606.28670)).
- LiveMacroEval is contamination-free only by being live, and therefore has few release events ([2608.30110](https://arxiv.org/abs/2608.30110)).
- Off-the-shelf LLM and TSFM macro forecasts carry training-period contamination ([2407.00890](https://arxiv.org/abs/2407.00890); [2601.07992](https://arxiv.org/abs/2601.07992)).
- Text-based business-cycle measures exist ([Bybee et al. JF 2024](https://doi.org/10.1111/jofi.13377)).
- NCDE-type models handle irregular sampling ([2409.08732](https://arxiv.org/abs/2409.08732)) but not vintages or PIT text.

**Why A/A\*.** A methods-plus-evaluation paper: PIT text features (ChronoBERT on dated Fed text) feeding a vintage-consistent neural nowcaster with density forecasts. Carriero et al. explicitly leave density forecasts to further research. It fits CIKM and KDD (where NCDENow appeared), the ICML/NeurIPS forecasting workshops, and IJCAI. It also meets the "statistics/methods" diversity need.

**Feasibility.** High. ALFRED and FRED-MD are free; Fed text is free and dated; the models are small. The risk is that gains over DFM baselines may be small, so the contribution should rest partly on the contamination-free evaluation protocol.

### G-IF-6: No one tests whether LLMs re-identify anonymized firms in financial statements
**Gap.** No study measures whether LLMs can re-identify firms from "anonymized" financial statements, filing snippets or graph neighbourhoods. This is the leakage control that LLM fundamental-analysis, peer-network and earnings papers rely on.

**Evidence.**
- Anonymization is used as the main look-ahead defence in [2604.19476](https://arxiv.org/abs/2604.19476), ProForma-20Q ([2608.11327](https://arxiv.org/abs/2608.11327)) and the withdrawn [2407.17866](https://arxiv.org/abs/2407.17866).
- EDINET-Bench probes company-name prediction in Japan only ([2506.08762](https://arxiv.org/abs/2506.08762)).
- LAP shows that memorized outcomes inflate firm-level forecasts ([2512.23847](https://arxiv.org/abs/2512.23847)).
- The look-ahead survey lists "task-specific look-ahead bias" and bias measurement in non-PIT models as open questions ([2612.13003](https://arxiv.org/abs/2612.13003)).

**Why A/A\*.** A sharp, general finding that would likely be cited widely if it shows re-identification rates well above chance. It borrows privacy-attack methodology (see transfer 3) and fits ACL/EMNLP, KDD and ICAIF, with an audit protocol others can adopt.

**Feasibility.** Very high. It needs only EDGAR/XBRL statements, open LLMs (7–8B, quantized) and perhaps API models on small samples, so compute is light. Novelty risk: Phase 3 must screen [2612.05165](https://arxiv.org/abs/2612.05165) and [2601.13770](https://arxiv.org/abs/2601.13770) for overlap.

### G-IF-7: No public benchmark for M&A target and pair prediction
**Gap.** M&A target and pair prediction has no public, point-in-time benchmark and almost no A/A* ML-venue work. Framing it as temporal link prediction on firm-similarity graphs (TNIC/ETNIC plus text) with labels from EDGAR merger filings is unexplored.

**Evidence.**
- Recent ML M&A work is confined to bank mergers in an OR journal ([EJOR 2024](https://doi.org/10.1016/j.ejor.2023.07.039)) and to patent-similarity models ([2404.07179](https://arxiv.org/abs/2404.07179)).
- OpenAlex and arXiv searches return mostly low-tier outlets (Query log #7, #17).
- CompanyKG names M&A as a motivating use case but provides no M&A task ([2306.10649](https://arxiv.org/abs/2306.10649)).

**Why A/A\*.** A new task with a public benchmark: dated deal labels from 8-K, DEFM14A and tender-offer filings; extreme class imbalance; and link-prediction evaluation with temporal splits. It suits KDD/CIKM/ICDM, where link-prediction benchmarks are well received.

**Feasibility.** Medium. Deal labels from EDGAR form types are free but need entity resolution of the target to the acquirer. Positives are rare, so evaluate with ranking metrics (Hits@k, AUPRC). Compute is light.

*Thin areas noted, no gap proposed:* corporate capital allocation with ML had no ML-venue literature in this search (Query log #24). That may be an opportunity, but this phase found no evidence for a specific gap, so it needs a targeted Phase 2 search.
