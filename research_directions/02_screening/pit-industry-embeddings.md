# pit-industry-embeddings — Novelty screening

**Idea:** Build firm embeddings and industry classifications with chronologically consistent (point-in-time) encoders, such as ChronoBERT or the Kelly et al. PIT checkpoints applied to 10-K Item 1. Evaluate them on economic criteria (return and earnings comovement, peer-multiple valuation accuracy, stability and turnover over time) against GICS, SIC, TNIC and ETNIC (gap GM-I2). *Clarification:* the claimed novelty is the **PIT encoder** combined with an **economic-criteria benchmark** that includes **stability**. Embedding-based industries in themselves are not new.

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API (sort=**submittedDate**) | `(all:"industry classification" OR all:"peer firms" OR all:"company similarity" OR all:"firm similarity") AND (all:embedding OR all:"language model" OR all:LLM OR all:"text-based")` | 26 | 7: 2608.12594 (valuation-anchored peers, BlackRock), 2607.15640, MONETA 2604.07956, 2509.01590, 2412.02605, 2407.18645, 2308.08031 |
| 2 | arXiv API | `(all:"look-ahead" OR all:"point-in-time" OR all:"chronologically consistent" OR all:"temporal leakage") AND (all:industry OR all:peer OR all:similarity OR all:clustering) AND (all:embedding OR all:"language model")` | 32 | 0 (noise; 2610.37631 is about PIT pretraining dynamics only) |
| 3 | OpenAlex (from 2024) | `industry classification large language model embeddings return comovement GICS SIC comparison` | 8 | 3: Eshraghi & Vanneste (SMJ 2026); **Henao, behavioral equity-peer retrieval (ICAIF 2026)**; "Comparative Analysis of NLP-Based Models for Company Classification" (Information 2024) |
| 4 | WebSearch-SSRN | `site:papers.ssrn.com industry classification LLM embeddings "look-ahead" OR "point-in-time" OR "chronologically consistent" peer firms comovement TNIC` | 10 | 2: **Hoberg–Phillips ETNIC readme** (yearly doc2vec, which it states "does not have any look ahead bias"), 2308.08031 |
| 5 | WebSearch (Google) | `"When Text Complements the Return Path" equity peer retrieval ICAIF 2026` | 19 | 1: 2608.12594 (RePEc). The abstract of the ICAIF paper itself was not retrieved. |
| 6 | OpenAlex (from **2025-06-01**) | `data-driven industry classification firm embeddings 10-K business description clustering stability over time` | 5,040 | 2: SMJ 2026 (UCL version); LLM–NACE divergence (IPM 2026) |
| 7 | arXiv API | `(all:industry OR all:sector OR all:peers) AND (all:embeddings OR all:"sentence transformer" OR all:"text similarity") AND (all:comovement OR all:"pairs trading" OR all:"return correlation" OR all:"valuation multiples")` | 2 | 2: 2509.01590, 2308.08031 |
| 8 | WebSearch-ACL | `site:aclanthology.org industry classification company embeddings 10-K business description GICS SIC evaluation` | 10 | 3: FinNLP 2020 papers (2020.finnlp-1.4/-1.5), Springer 2023 chapter, NAACL'24 industry track (prompt-tuned sector allocation) |
| 9 | OpenAlex | `What is my line? A comparison of industry classification schemes for capital market research` | 3 | 1: **Colas & Brousseau, "Industry classification misfits" (RAST 2025)** |
| 10 | OpenAlex (from **2025-06-01**) | `dynamic industry classification text embeddings time-varying industries stock returns` | 4,840 | 1 (tangential: ECGI 2026, industry reclassifications and governance) |
| 11 | OpenAlex (from 2025), sharper version | `look-ahead bias language model embeddings firm similarity peer identification industry` | 1,420 | 2: 2612.05014 (financial vs industry comparables), 2612.05165 (look-ahead measurement). No paper measures look-ahead in firm similarity. |
| 12 | OpenAlex `cites` + grep | All 126 forward citations of ChronoBERT (2502.21206), grepped for industry, peer, similarity, classification and comparable | 126 | **0**. Nobody has used a PIT LM for industry classification or peer identification. |
| 13 | WebSearch (Google) | `"A Novel Document Embedding Approach to Industry Classification" Zhao Fang He Sheng` | 10 | 1: an HKU seminar page, "A Deep Learning Approach to Industry Classification" (probably the same project). The abstract was not read. |

## Citation traversal
- **Cao, Chen, Tucker & Wan (RAST 2025), the LLM peer-firm paper.**
  - **Backward:**
    - Peer-selection canon: Bhojraj–Lee–Oler 2003, "Who is my peer?" (JAR 2002), search-based peers (JFE 2015), TNIC (JPE 2016).
    - **Zhao, Fang, He & Sheng, "A Novel Document Embedding Approach to Industry Classification" (SSRN 2025)**: embedding-based industry classification from IS/MIS researchers. The abstract was not retrieved, so its evaluation design is [unverified].
    - SSRN 2020, "Exploring ML Techniques for Text-Based Industry Classification".
  - **Forward (28):**
    - The look-ahead survey 2612.13003, which notes that Cao et al. *prompt* the LLM to use only year-t information and that "such instructions do not reliably prevent the use of future knowledge". This is direct support for the PIT angle.
    - ICAIF 2026, "No Universal Comparable: Adaptive Peer Selection for Private-Company Valuation".
    - Nothing builds PIT-encoder industries.
- **Molinari et al. 2412.02605 (SAE company similarity).**
  - **Backward:** Bhojraj-type finance refs; "Know your industry: static GICS" (Accounting & Finance 2017); prompt-tuned sector allocation (NAACL'24); pairs-trading literature. Nothing PIT.
  - **Forward (7):** an SAE toolkit (ICML'26), a "longitudinal organisation semantic identity" framework (2609.29584, social science), and others. Nothing closer.
- **Wang et al. 2509.01590:**
  - **Backward (10 refs):** Bhojraj et al. 2003; ICAIF'23 correlation-matrix clustering.
  - **Forward (3):** ICAIF 2026 Henao paper (behavioral equity-peer retrieval combining text and returns).

## Closest prior work
1. [Hoberg–Phillips ETNIC (embedding-based TNIC), data-library readme](https://hobergphillips.tuck.dartmouth.edu/idata/Readme_Etnic_PreliminaryPeriod.txt) (fetched page; the methodology is in [Hoberg & Phillips, JPE 2016](https://doi.org/10.1086/688176) and [Hoberg et al., Mgmt Sci 2026](https://doi.org/10.1287/mnsc.2024.06516)). Yearly doc2vec models are trained only on that year's Item 1 texts. The readme states that it "does not have any look ahead bias" and contrasts this with "ex-post trained" BERT/GPT. **Difference:** the encoder is a shallow doc2vec, not a transformer. *The core "PIT embedding industries" claim is therefore already met by the main baseline.*
2. [Can generative AI help identify peer firms?](https://doi.org/10.1007/s11142-025-09892-6) (Review of Accounting Studies, 2025), by Cao, Chen, Tucker & Wan. The LLM (Bard) identifies historical peer firms, prompted to use only information from the target year, and is compared with established peer schemes. **Difference:** prompt-based "PIT", which the 2026 look-ahead survey flags as unreliable. No PIT encoder and no stability criterion.
3. [Interpretable Company Similarity with Sparse Autoencoders](https://arxiv.org/abs/2412.02605) (arXiv preprint, 2024), by Molinari et al. SAE features of LLM activations on filings give company similarity that beats SIC on return-correlation clustering and pairs trading. **Difference:** non-PIT LLM, so the gains could be partly look-ahead.
4. [Is All the Information in the Price? LLM Embeddings versus the EMH in Stock Clustering](https://arxiv.org/abs/2509.01590) (arXiv preprint, 2025), by Wang et al. LLM-embedding clusters are compared with return-based clusters. **Difference:** the backtest is restricted to post-2022 because of the embedding cutoff, which is exactly the problem PIT encoders solve.
5. [Revisiting industry effects: The assignment of firms to industries](https://doi.org/10.1002/smj.70106) (Strategic Management Journal, 2026), by Eshraghi & Vanneste. An embedding-based industry scheme from annual reports, compared with SIC on variance-decomposition criteria. **Difference:** no PIT treatment, and no return, valuation or stability benchmark.

Also relevant:
- [Bhojraj, Lee & Oler, "What's My Line?"](https://doi.org/10.1046/j.1475-679x.2003.00122.x) (JAR 2003): the canonical economic-criteria comparison protocol (comovement, valuation multiples, R&D and growth), so the "economic criteria" part is not new either.
- [Colas & Brousseau, "Industry classification misfits"](https://doi.org/10.1007/s11142-025-09886-4) (RAST 2025).
- [Zhao, Fang, He & Sheng, SSRN 2025](https://doi.org/10.2139/ssrn.5158103) [abstract unread].
- [Henao, ICAIF 2026](https://doi.org/10.1145/3858063.3858838) [abstract unread].
- [Jiang, Johnson & O'Cofaigh 2612.05014](https://arxiv.org/abs/2612.05014): financial comparables beat industry comparables.

## Delta statement
Nothing found uses a *transformer* PIT encoder (ChronoBERT or the Kelly et al. PIT LMs) for industry or peer construction. Nothing **quantifies how much of the reported LLM-embedding advantage over TNIC/SIC is look-ahead** by comparing paired PIT and non-PIT encoders under one Bhojraj-style economic benchmark extended with temporal-stability metrics.

## Verdict: INCREMENTAL (medium-low)
The building blocks are all taken:
- PIT embedding industries (ETNIC is explicitly PIT).
- LLM peer identification with historical prompting (Cao et al., RAST 2025).
- LLM-embedding similarity evaluated on comovement and pairs trading (2412.02605, 2308.08031, 2509.01590).
- Economic-criteria comparison of classification schemes (Bhojraj et al. 2003; Colas & Brousseau 2025).

Swapping doc2vec for ChronoBERT and re-running Bhojraj criteria is a modest delta that a KDD/ACL reviewer will call "an engineering update of ETNIC".

**Sharper version (could reach NOVEL, medium):** *"How much of LLM firm-similarity is hindsight? A paired PIT-vs-non-PIT encoder study (same architecture and data, different cutoff) that measures the look-ahead premium in peer selection, comovement and peer-multiple valuation. It also introduces a leakage-free contrastive encoder trained only on past comovement, which is benchmarked against ETNIC/TNIC/SIC and Cao et al.-style prompted LLM peers."* Queries #2, #11 and #12 found no work measuring look-ahead in firm-similarity or industry tasks. It also links to the active 2026 look-ahead literature (2612.05165, 2612.13003), which raises citation potential.

## Feasibility
*Link check:* the ETNIC readme was fetched in this run. The other hosts (sec.gov, huggingface.co) are blocked by the sandbox proxy [URLs not fetched].
- **Data:**
  - [Hoberg–Phillips Data Library](https://hobergphillips.tuck.dartmouth.edu/) (TNIC/ETNIC, free; keyed to Compustat gvkey, so mapping to CIK/ticker is extra work).
  - [EDGAR-CORPUS](https://huggingface.co/datasets/eloukas/edgar-corpus) (10-K Item 1, 1993–2020) [URL not fetched] and EDGAR for 2021 onward.
  - SIC from EDGAR headers.
  - [ChronoBERT checkpoints](https://huggingface.co/manelalab) [URL not fetched; paper verified as 2502.21206].
  - Kelly et al. PIT LMs, whose paper says the full pipeline is released (2607.11889).
  - Returns from free sources. CRSP/Compustat for valuation multiples and clean returns [WRDS]; the SEC Financial Statement Data Sets can replace Compustat multiples from 2009 onward.
  - GICS history is not public.
- **Compute:** encoding about 150k Item-1 sections with BERT-size and 1–4B PIT models, plus contrastive fine-tuning, fits one consumer GPU.
- **Effort:** about 4–5 person-months.
- **Skills gap:**
  - Asset-pricing evaluation (comovement R², peer-multiple valuation error à la Bhojraj et al.).
  - Contrastive representation learning.
  - Careful identifier linking (gvkey ↔ CIK).
- **Feasibility score: 4/5** (3/5 if valuation multiples need [WRDS]).

## Venue fit
- **ACL/EMNLP (Findings or main):** the sharper version is mainly a temporal-validity and look-ahead study of LM representations, which suits these venues best.
- **CIKM or KDD (Applied Data Science):** fit if the benchmark is released.
- **ACM ICAIF:** the safest fit.
- The plain version (PIT encoder versus TNIC on Bhojraj criteria) is likely ICAIF-level only.
