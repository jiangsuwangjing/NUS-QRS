# Resources — Hindsight in the Peer Set: Event-Level Tests of Look-Ahead in LLM Firm Similarity with Vintage-Twin Encoders

*Direction 10 of 10. A self-contained resource pack for whoever carries out this direction. Generated 2026-12-13 from
every file written for this idea in Phases 1–7 (landscape, screening, deep dive, review, verification).*

**Pitch.** Encode every 10-K business description (2000–2026) with 26 yearly ChronoBERT vintages and test whether a vintage moves a firm toward its *future* peers, merger partners or new SIC group exactly when its training text first covers that event; staggered event years identify hindsight without an additive capability model. Run before vs after a modern embedder's cutoff, with and without Breitung–Müller masking, the same test measures how much of the LLM-peer advantage is look-ahead; survivorship-free XBRL criteria price it.

**Start here:** [proposal.md](proposal.md) (plan, method, evaluation, timeline) → [review.md](review.md) (what a hostile
reviewer attacked and how the plan changed) → [related_work.md](related_work.md) (annotated closest work) →
[novelty_check.md](novelty_check.md) (search logs you can re-run, Phase 7 citation audit) → [references.bib](references.bib).

Contents: 1. Reading list · 2. Closest prior work · 3. Datasets · 4. Code repositories · 5. Venues and deadlines ·
6. All papers cited in this direction (72) · 7. More papers found while screening this idea (4) · 8. Wider
context · 9. Tools for keeping the literature current · 10. Open checks before starting

## 1. Reading list and skills (in reading order)

Skills: staggered event-study design; cluster bootstrap and TOST; EDGAR/XBRL parsing; light MLM continued pretraining.

Reading, in order: (1) Bhojraj, Lee & Oler (JAR 2003); (2) Hoberg & Phillips (JPE 2016); (3) He, Lv, Manela & Wu, 2502.21206; (4) Brini, 2611.14325; (5) Breitung & Müller (JFE 2025); (6) Chun He, 2611.33458, §4.3, Tables 5 and 9; (7) Levy & Merchant, 2612.03106; (8) Engelberg et al., 2612.05165, and "Entity Neutering" (SSRN 2025); (9) Wu & Yang, 2612.13003.

## 2. Closest prior work (novelty delta)

These are the papers a reviewer will compare you against. Re-check them for new versions before submitting.

| | Text / task | Encoders | Hindsight vs capability | Peer criteria | Event / masking test |
|---|---|---|---|---|---|
| He 2611.33458 | News; returns, peers secondary | RoBERTa, Llama-2, ChronoGPT-1999 | Cross-encoder, pre/post cutoff ("cannot distinguish") | Peer R² vs SIC-3; P/B R² per encoder | No |
| Brini 2611.14325 | Earnings calls; retrieval, 50-NN forecast | Own vintages; ChronoBERT+FT | Later-vintage premium + replay (aggregate) | None | No |
| Breitung–Müller JFE 2025 | Generated descriptions; networks, M&A | OpenAI (non-PIT) | Masking only | Lead–lag, M&A prediction | Masking, no PIT comparison |
| Gawronsky–Huang 2608.29669 | News, 100 firms | Qwen3 + 8 ChronoBERT | Robustness, "not causal" | Factor fit | No |
| **This work** | **10-K Item 1; peers** | **26 ChronoBERT + 12 DatedGPT; modern ± masking** | **Staggered event jumps at d = k; grid with bounds; planted leak** | **XBRL valuation, fundamentals (survivorship-free)** | **Future peers, M&A, SIC; pre/post-cutoff bridge; masking** |

## 3. Datasets

Copied from the proposal. "Link checked" notes come from alex's machine (2026-12-12/13); the cloud sandbox could not
open data hosts.

Links checked 2026-12-12 (`curl -sIL` or HF API) unless stated. Non-[WRDS] sources are free.
- **EDGAR-CORPUS** (Item 1, 1993–2020), [huggingface.co/datasets/eloukas/edgar-corpus](https://huggingface.co/datasets/eloukas/edgar-corpus), Apache-2.0. *OK.*
- **SEC EDGAR full index** (2021–2026 10-Ks, per-filing headers, merger filings), [sec.gov/Archives/edgar/full-index/](https://www.sec.gov/Archives/edgar/full-index/), public domain; needs a declared User-Agent (403 without, review 2026-12-13). *OK.*
- **XBRL companyfacts / Financial Statement Data Sets** (2009+), [sec.gov/dera/data/financial-statement-data-sets](https://www.sec.gov/dera/data/financial-statement-data-sets), `data.sec.gov/api/xbrl/...`. *OK (frames 200).*
- **ChronoBERT** 1999–2024, [huggingface.co/manelalab](https://huggingface.co/manelalab), MIT. *OK (78 repos).* **DatedGPT** 2013–2024, [huggingface.co/datedgpt](https://huggingface.co/datedgpt). *OK (12 base checkpoints); licence not yet read.*
- **Hoberg–Phillips Data Library**, [hobergphillips.tuck.dartmouth.edu](https://hobergphillips.tuck.dartmouth.edu/). *OK;* gvkey-keyed, so **[WRDS]**.
- **Returns:** CRSP **[WRDS]**, robustness only. [Stooq](https://stooq.com/db/h/) page *OK*, but bulk download is not scriptable (review) and survivorship-biased; not used.
- **He's code**, [github.com/rootchunhe/news-embeddings](https://github.com/rootchunhe/news-embeddings). *OK.*

## 4. Code repositories

- https://github.com/rootchunhe/news-embeddings — mentioned in proposal.md

## 5. Venues and deadlines

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027 (main):** 2027 TBA, expect ~early August (2026: August 2, extended to August 9, per a mailing-list announcement).
- **EMNLP 2027 via ARR, only if the representation result is strong:** 2027 TBA, ~late May (2026: May 25; ARR page checked 2026-12-12). ACL 2027 (ARR January 4, 2027) is too early.
- **CIKM 2027 applied/short (alternative):** 2027 TBA (2026: May 23 / June 6).

## 6. All papers cited in this direction

Every arXiv id and DOI that appears in this folder. Titles come from the arXiv API and OpenAlex (2026-12-13); all
were checked with `lit.py verify` in Phase 7. "Cited in" names the file(s) to open for the annotation.

| Title | First author | Year | Link | Cited in |
|---|---|---|---|---|
| Look-Ahead Bias and Point-in-Time Modeling in LLM-Based Financial Forecasting: A Survey | Wu et al. | 2026 | [arXiv:2612.13003](https://arxiv.org/abs/2612.13003) | novelty_check, proposal, references, related_work |
| SWELL: Distilling LLM Judgment of Corporate Disclosure into Persistent Equity Characteristics | Gandouet et al. | 2026 | [arXiv:2612.11667](https://arxiv.org/abs/2612.11667) | novelty_check |
| Lookahead Bias in Large Language Models: Measurement and Mitigation | Engelberg et al. | 2026 | [arXiv:2612.05165](https://arxiv.org/abs/2612.05165) | novelty_check, proposal, references, related_work |
| Financial Versus Industry Comparables: Evidence from Deep Learning and AI | Jiang et al. | 2026 | [arXiv:2612.05014](https://arxiv.org/abs/2612.05014) | novelty_check, proposal, references, related_work |
| Scaling Past Memorization | Levy et al. | 2026 | [arXiv:2612.03106](https://arxiv.org/abs/2612.03106) | novelty_check, proposal, references, related_work, review |
| Valid Inference with AI-Generated Covariates in Clustered Business Panels: Informative Validation, Temporal Contamination and Stabilization | Nejatbakhsh et al. | 2026 | [arXiv:2612.02996](https://arxiv.org/abs/2612.02996) | novelty_check, review |
| Accounting for News | Wang et al. | 2026 | [arXiv:2611.36771](https://arxiv.org/abs/2611.36771) | novelty_check, review |
| The Information Content of News Embeddings | He | 2026 | [arXiv:2611.33458](https://arxiv.org/abs/2611.33458) | novelty_check, proposal, references, related_work, review |
| The Only Edge Was Memorized in Training: LLM Trading Agents Around Earnings and Bad News | Wang | 2026 | [arXiv:2611.22177](https://arxiv.org/abs/2611.22177) | novelty_check |
| Reading or Remembering? Measuring Temporal Contamination in Language Models | V et al. | 2026 | [arXiv:2611.21554](https://arxiv.org/abs/2611.21554) | novelty_check, proposal, references, related_work, review |
| NoLBERT-Calls: Reading Earnings Calls Without Hindsight | Foley et al. | 2026 | [arXiv:2611.19849](https://arxiv.org/abs/2611.19849) | novelty_check, references, related_work |
| LLM Trading Agents Earn Beta, Not Alpha: A Look-Ahead-Free Benchmark | Wang | 2026 | [arXiv:2611.19530](https://arxiv.org/abs/2611.19530) | novelty_check |
| Short Windows, Unmodelled Costs, Unknown Cutoffs: A Pre-Registered Evidence Audit of 91 LLM Trading Papers | Zhang | 2026 | [arXiv:2611.18934](https://arxiv.org/abs/2611.18934) | novelty_check |
| Point-in-Time Encoders for Earnings Calls | Brini | 2026 | [arXiv:2611.14325](https://arxiv.org/abs/2611.14325) | novelty_check, proposal, references, related_work, review |
| BuySideFlow: A Point-in-Time Benchmark for LLM Agents in Investment Research | Bo et al. | 2026 | [arXiv:2611.12966](https://arxiv.org/abs/2611.12966) | novelty_check |
| LLMs Don't Know What They Know: Benchmarking Temporal Self-Knowledge for Financial Backtesting | Qian et al. | 2026 | [arXiv:2611.06808](https://arxiv.org/abs/2611.06808) | novelty_check, proposal, references, related_work |
| Leverage Dynamics in Product-Market Networks | Asimakopoulos et al. | 2026 | [arXiv:2611.02960](https://arxiv.org/abs/2611.02960) | novelty_check, review |
| What Improves During Pretraining? Tracking Knowledge Acquisition with Point-in-Time Models | Su et al. | 2026 | [arXiv:2610.37631](https://arxiv.org/abs/2610.37631) | novelty_check |
| Reading the News Without Hindsight: NoLBERT Topics and the Cross-Section of Stock Returns | Foley et al. | 2026 | [arXiv:2610.22745](https://arxiv.org/abs/2610.22745) | novelty_check, references, related_work |
| SciTBERT: A family of chronologically consistent language models for scientific and technological language processing | Gebhart et al. | 2026 | [arXiv:2610.12207](https://arxiv.org/abs/2610.12207) | novelty_check |
| PALM: Point-in-Time Adaptation for Financial Language Models | Lee et al. | 2026 | [arXiv:2609.30316](https://arxiv.org/abs/2609.30316) | novelty_check, references, related_work |
| Time-Incremental Continued Pretraining of LLMs: Knowledge Updates Without Catastrophic Forgetting | Öncel et al. | 2026 | [arXiv:2609.23916](https://arxiv.org/abs/2609.23916) | novelty_check |
| Chronologic: Measuring Language Models' Ability to Represent the Past | Underwood et al. | 2026 | [arXiv:2609.23178](https://arxiv.org/abs/2609.23178) | novelty_check, references, related_work |
| Does Training on Future Data Pay? Look-Ahead Bias in Forecasting with Pretrained Models | Chen et al. | 2026 | [arXiv:2609.20554](https://arxiv.org/abs/2609.20554) | novelty_check, proposal, references, related_work |
| DisclosureBeta: A Measurement-Channel Theory for Regime-Conditioned Betas from LLM-Read Risk Disclosures | Wong | 2026 | [arXiv:2609.02900](https://arxiv.org/abs/2609.02900) | novelty_check |
| Who Are a Firm's Economic Peers? Mapping a Latent Information Field with Language Models | Gawronsky et al. | 2026 | [arXiv:2608.29669](https://arxiv.org/abs/2608.29669) | novelty_check, proposal, references, related_work, review |
| Temporal Leakage in Financial News NLP: A Multi-Architecture Audit with a Regime-Specific M&A Signal | Xue et al. | 2026 | [arXiv:2608.17223](https://arxiv.org/abs/2608.17223) | novelty_check, references, related_work |
| What Makes a Peer? Valuation-Anchored Similarity in Private Markets | Frank et al. | 2026 | [arXiv:2608.12594](https://arxiv.org/abs/2608.12594) | novelty_check, references, related_work |
| Extreme Value Alpha and Crash Risk: Separating Structural Tails from Lottery Tails with LLM-Extracted Disclosure Networks | Zhang et al. | 2026 | [arXiv:2608.09089](https://arxiv.org/abs/2608.09089) | novelty_check |
| FinRank: An Evidence-Grounded Benchmark for Financial Question Answering and Retrieval over SEC Filings | Mansouri et al. | 2026 | [arXiv:2608.07400](https://arxiv.org/abs/2608.07400) | novelty_check |
| Temporal Leakage in LLM Backtesting: Measurement, Validation, and Adjusted Scores | Zhang et al. | 2026 | [arXiv:2608.02985](https://arxiv.org/abs/2608.02985) | novelty_check |
| Can Language Models Identify Shadow Trading Targets? An NLP Evaluation of SEC Enforcement Theory | Wilson et al. | 2026 | [arXiv:2608.01322](https://arxiv.org/abs/2608.01322) | novelty_check |
| HindsightBench: A Black-Box Behavioral Audit Protocol for Parametric Hindsight in Time-Indexed LLM Decision Tasks | Jia | 2026 | [arXiv:2607.18867](https://arxiv.org/abs/2607.18867) | novelty_check, references, related_work |
| LLM Latent Edge Measurement: Point-in-Time Economic Graphs for Quantitative Investing from Corporate Disclosures | Yang et al. | 2026 | [arXiv:2607.15640](https://arxiv.org/abs/2607.15640) | novelty_check, references, related_work, review |
| Scaling Point-in-Time Language Models: Enabling Economic Evaluation of Embeddings | Kelly et al. | 2026 | [arXiv:2607.11889](https://arxiv.org/abs/2607.11889) | novelty_check, references, related_work, review |
| Global Merger-Arbitrage Forecasting with Language Models | Jajal et al. | 2026 | [arXiv:2607.09921](https://arxiv.org/abs/2607.09921) | novelty_check |
| The Stanford EDGAR Filings Dataset: Reconstructing U.S. Corporate and Financial Disclosures into Layout-Faithful and Token-Efficient Pretraining Data | Bettencourt et al. | 2026 | [arXiv:2606.18192](https://arxiv.org/abs/2606.18192) | novelty_check |
| Cross-Stock Predictability via LLM-Augmented Semantic Networks | Huang et al. | 2026 | [arXiv:2604.19476](https://arxiv.org/abs/2604.19476) | novelty_check, proposal, references, related_work, review |
| MONETA: Multimodal Industry Classification through Geographic Information with Multi Agent Systems | Yüksel et al. | 2026 | [arXiv:2604.07956](https://arxiv.org/abs/2604.07956) | novelty_check, references, related_work |
| DatedGPT: Preventing Lookahead Bias in Large Language Models with Time-Aware Pretraining | Yan et al. | 2026 | [arXiv:2603.11838](https://arxiv.org/abs/2603.11838) | novelty_check, proposal, references, related_work |
| All Leaks Count, Some Count More: Interpretable Temporal Contamination Detection and Mitigation in LLM Backtesting | Zhang et al. | 2026 | [arXiv:2602.17234](https://arxiv.org/abs/2602.17234) | novelty_check, review |
| Look-Ahead-Bench: a Standardized Benchmark of Look-ahead Bias in Point-in-Time LLMs for Finance | Benhenda | 2026 | [arXiv:2601.13770](https://arxiv.org/abs/2601.13770) | novelty_check, references, related_work |
| Scaling Point-in-Time Language Models | Kelly et al. | 2026 | [doi:10.3386/w35247](https://doi.org/10.3386/w35247) — National Bureau of Economic Research | novelty_check, references, related_work |
| The Inefficient Pricing of News | Didisheim et al. | 2026 | [doi:10.3386/w35093](https://doi.org/10.3386/w35093) — National Bureau of Economic Research | novelty_check, references, related_work |
| Look-Ahead Bias in Large Language Models: Evidence from Venture Capital Valuations | Gurav | 2026 | [doi:10.2139/ssrn.7774249](https://doi.org/10.2139/ssrn.7774249) — SSRN Electronic Journal | novelty_check, references, related_work |
| The Information Content of News Embeddings | He | 2026 | [doi:10.2139/ssrn.7751285](https://doi.org/10.2139/ssrn.7751285) — SSRN Electronic Journal | novelty_check, references, related_work |
| Information Games: Strategic Crowding and Firm Repositioning in Language-Model Space | Gawronsky et al. | 2026 | [doi:10.2139/ssrn.7692545](https://doi.org/10.2139/ssrn.7692545) — SSRN Electronic Journal | novelty_check, references, related_work |
| Does Training on Future Data Pay? Look-Ahead Bias in Forecasting with Pretrained Models | Chen et al. | 2026 | [doi:10.2139/ssrn.7486919](https://doi.org/10.2139/ssrn.7486919) — SSRN Electronic Journal | novelty_check, references, related_work |
| Do Language Models Know Who Fails? Look-Ahead Bias in LLM Credit-Risk Assessment | Fang et al. | 2026 | [doi:10.2139/ssrn.7429342](https://doi.org/10.2139/ssrn.7429342) — SSRN Electronic Journal | novelty_check, references, related_work |
| Using Representation Learning and Website Text to Identify Competitor Networks | Hoberg et al. | 2026 | [doi:10.1287/mnsc.2024.06516](https://doi.org/10.1287/mnsc.2024.06516) — Management Science | novelty_check, references, related_work |
| When Text Complements the Return Path: A Strong Baseline for Behavioral Equity-Peer Retrieval | Henao | 2026 | [doi:10.1145/3858063.3858838](https://doi.org/10.1145/3858063.3858838) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, review |
| Caution Ahead: Numerical Reasoning and Look‐Ahead Bias in AI Models | LEVY | 2026 | [doi:10.1111/1475-679x.70058](https://doi.org/10.1111/1475-679x.70058) — Journal of Accounting Research | novelty_check, references, related_work |
| Chronologically consistent large language models | He et al. | 2026 | [doi:10.1016/j.jfineco.2026.104374](https://doi.org/10.1016/j.jfineco.2026.104374) — Journal of Financial Economics | novelty_check, references, related_work |
| Revisiting industry effects: The assignment of firms to industries | Eshraghi et al. | 2026 | [doi:10.1002/smj.70106](https://doi.org/10.1002/smj.70106) — Strategic Management Journal | novelty_check, references, related_work |
| Detecting Lookahead Bias in LLM Forecasts | Gao et al. | 2025 | [arXiv:2512.23847](https://arxiv.org/abs/2512.23847) | novelty_check, references, related_work |
| Is All the Information in the Price? LLM Embeddings versus the EMH in Stock Clustering | Wang et al. | 2025 | [arXiv:2509.01590](https://arxiv.org/abs/2509.01590) | novelty_check, proposal, references, related_work |
| NoLBERT: A No Lookahead(back) Foundational Language Model | Kakhbod et al. | 2025 | [arXiv:2509.01110](https://arxiv.org/abs/2509.01110) | novelty_check, proposal, references, related_work, review |
| Chronologically Consistent Large Language Models | He et al. | 2025 | [arXiv:2502.21206](https://arxiv.org/abs/2502.21206) | novelty_check, proposal, references, related_work, review |
| Entity Neutering | Engelberg et al. | 2025 | [doi:10.2139/ssrn.5182756](https://doi.org/10.2139/ssrn.5182756) — SSRN Electronic Journal | novelty_check, references, related_work |
| Interpretable Company Similarity with Sparse Autoencoders | Molinari et al. | 2025 | [doi:10.18653/v1/2025.acl-industry.73](https://doi.org/10.18653/v1/2025.acl-industry.73) — Proceedings of the conference - Association for Computational Linguistics. Meeting | novelty_check, references, related_work |
| Global Business Networks | Breitung et al. | 2025 | [doi:10.1016/j.jfineco.2025.104007](https://doi.org/10.1016/j.jfineco.2025.104007) — Journal of Financial Economics | novelty_check, references, related_work, review |
| Can generative AI help identify peer firms? | Cao et al. | 2025 | [doi:10.1007/s11142-025-09892-6](https://doi.org/10.1007/s11142-025-09892-6) — Review of Accounting Studies | novelty_check, references, related_work |
| Interpretable Company Similarity with Sparse Autoencoders | Molinari et al. | 2024 | [arXiv:2412.02605](https://arxiv.org/abs/2412.02605) | novelty_check, proposal, references, related_work |
| Contrastive Learning of Asset Embeddings from Financial Time Series | Dolphin et al. | 2024 | [arXiv:2407.18645](https://arxiv.org/abs/2407.18645) | novelty_check, references, related_work |
| Dated Data: Tracing Knowledge Cutoffs in Large Language Models | Cheng et al. | 2024 | [arXiv:2403.12958](https://arxiv.org/abs/2403.12958) | novelty_check, proposal, references, related_work, review |
| Lookahead Bias in Pretrained Language Models | Sarkar et al. | 2024 | [doi:10.2139/ssrn.4754678](https://doi.org/10.2139/ssrn.4754678) — SSRN Electronic Journal | novelty_check, references, related_work |
| Company Similarity using Large Language Models | Vamvourellis et al. | 2023 | [arXiv:2308.08031](https://arxiv.org/abs/2308.08031) | novelty_check, proposal, references, related_work |
| CompanyKG: A Large-Scale Heterogeneous Graph for Company Similarity Quantification | Cao et al. | 2023 | [arXiv:2306.10649](https://arxiv.org/abs/2306.10649) | novelty_check, references, related_work |
| Assessing Look-Ahead Bias in Stock Return Predictions Generated by GPT Sentiment Analysis | Glasserman et al. | 2023 | [doi:10.3905/jfds.2023.1.143](https://doi.org/10.3905/jfds.2023.1.143) — The Journal of Financial Data Science | novelty_check, references, related_work |
| Text-Based Network Industries and Endogenous Product Differentiation | Hoberg et al. | 2016 | [doi:10.1086/688176](https://doi.org/10.1086/688176) — Journal of Political Economy | novelty_check, references, related_work |
| Product Market Synergies and Competition in Mergers and Acquisitions: A Text-Based Analysis | Hoberg et al. | 2010 | [doi:10.1093/rfs/hhq053](https://doi.org/10.1093/rfs/hhq053) — Review of Financial Studies | novelty_check, references, related_work |
| What's My Line? A Comparison of Industry Classification Schemes for Capital Market Research | Bhojraj et al. | 2003 | [doi:10.1046/j.1475-679x.2003.00122.x](https://doi.org/10.1046/j.1475-679x.2003.00122.x) — Journal of Accounting Research | novelty_check, references, related_work |

## 7. More papers found while screening this idea

Papers that appear in the screening notes for this idea ([pit-industry-embeddings](../../02_screening/pit-industry-embeddings.md), [pit-twin-firm-similarity](../../02_screening/pit-twin-firm-similarity.md)) but not in the final folder. They include the
papers that killed earlier versions of the idea, and adjacent work. Use them for related-work sections and for
avoiding ideas that are already taken.

| Title | First author | Year | Link | Screening note |
|---|---|---|---|---|
| A Computational Framework for Modelling Organisation-Level Semantic Identity from Longitudinal Textual Data | Krishna et al. | 2026 | [arXiv:2609.29584](https://arxiv.org/abs/2609.29584) | pit-industry-embeddings |
| Transformer-based CoVaR: Systemic Risk in Textual Information | Chen et al. | 2026 | [arXiv:2602.12490](https://arxiv.org/abs/2602.12490) | pit-twin-firm-similarity |
| A Novel Document Embedding Approach to Industry Classification | Zhao et al. | 2025 | [doi:10.2139/ssrn.5158103](https://doi.org/10.2139/ssrn.5158103) — SSRN Electronic Journal | pit-industry-embeddings |
| Industry classification misfits: identification, consequences and guidance | Colas et al. | 2025 | [doi:10.1007/s11142-025-09886-4](https://doi.org/10.1007/s11142-025-09886-4) — Review of Accounting Studies | pit-industry-embeddings |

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

DatedGPT/ChronoBERT model licences on Hugging Face; coverage of cover-page public float in XBRL; TNIC/ETNIC comparisons need WRDS (optional).
