# pit-twin-firm-similarity — Re-screening (sharpened from pit-industry-embeddings)

**Sharpened idea:** Use paired "vintage twin" text encoders to measure how much of the reported LLM advantage over TNIC/GICS/SIC in firm similarity is hindsight. The twins share architecture and training recipe; one is point-in-time (cutoff ≤ year t) and the other is non-PIT (final vintage). The advantage is measured for peer identification and industry classification from 10-K business descriptions. Three criteria are used: peer selection, return comovement, and peer-multiple valuation.

## Search log
All queries are new and target the delta: look-ahead or hindsight specifically in firm similarity, peer and industry tasks. The first screening's searches are not repeated.

| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API (relevance) | `(all:"look-ahead bias" OR all:"lookahead bias" OR all:hindsight OR all:"knowledge cutoff" OR all:"training cutoff") AND (all:embedding OR all:"language model" OR all:LLM) AND (all:firm OR all:company OR all:peer OR all:industry OR all:stock)` | 42 | 4 on look-ahead methodology: 2612.05165, 2512.23847, 2502.21206, 2610.22745. **None on firm similarity.** |
| 2 | arXiv API (**sort=submittedDate**) | `(all:"look-ahead" OR all:"point-in-time" OR all:"chronologically consistent" OR all:"time-aware" OR all:"temporal leakage" OR all:contamination) AND (all:"language model" OR all:LLM) AND (cat:q-fin.* OR all:finance OR all:financial)` | 100 (top 40 read) | 6: 2612.13003 (survey), 2612.05165, **2611.33458 (news embeddings, peers vs industry codes, look-ahead around cutoffs)**, 2611.14325 (PIT encoders for earnings calls), 2609.30316 (PALM), 2608.17223 (temporal leakage in news NLP) |
| 3 | OpenAlex (from **2025-06-01**) | `look-ahead bias language model firm similarity peer firms industry classification embeddings pretraining cutoff` | 23 | 3: 2612.05165; SSRN 7751285 (the SSRN copy of 2611.33458); 2612.05014 (already known) |
| 4 | OpenAlex (from 2024) | `chronologically consistent language model peer firms comparable companies valuation` | 401 | 0 new. The ICAIF'26 "No Universal Comparable" paper was already known. |
| 5 | arXiv API | `(all:"pretraining cutoff" OR all:"training cutoff" OR all:"knowledge cutoff" OR all:memorization OR all:"look-ahead") AND (all:"company similarity" OR all:"firm similarity" OR all:"peer firms" OR all:"industry classification" OR all:"comparable companies" OR all:"business description")` | **0** | — |
| 6 | WebSearch-SSRN | `site:papers.ssrn.com look-ahead bias LLM embeddings peer firms OR "firm similarity" OR "industry classification" pretraining cutoff hindsight` | 10 | 1: 2611.33458. The look-ahead *detection* papers (2512.23847) and 2602.12490 (text CoVaR) are tangential. |
| 7 | WebSearch (Google) | `"chronologically consistent" OR "point-in-time" language model "peer firms" OR "competitor" OR "product market" embeddings 10-K look-ahead 2026` | 10 | 2: Kelly et al. PIT LMs (NBER w35247 = 2607.11889) and NoLBERT 2509.01110. 2604.19476 (LLM semantic networks, non-PIT) and 2308.08031 were already known. |
| 8 | OpenAlex (from 2025) | `Sarkar economic representations language model firms valuation` | 129 | 1: Gurav, "Look-Ahead Bias in LLMs: Evidence from Venture Capital Valuations" (SSRN 7774249, 2026). It measures look-ahead in valuation, not in firm similarity. |
| 9 | arXiv API (sort=submittedDate) | `(all:"Hoberg" OR all:TNIC OR all:"text-based network industry" OR all:"product similarity") AND (all:BERT OR all:LLM OR all:transformer OR all:embedding)` | 46 | 0 (noise) |

## Citation traversal
- **Chun He, 2611.33458 (closest).**
  - **Backward (43 refs):**
    - Hoberg & Phillips (RFS 2010), the product-similarity peers.
    - The look-ahead cluster: Glasserman & Lin 2023; "Dated Data" 2403.12958; "Caution Ahead" (JAR 2026); Gao, Jiang & Yan 2512.23847; Entity Neutering (SSRN 2025).
    - Didisheim, Kelly, Pourmohammadi & Tian, *The Inefficient Pricing of News* (NBER w35093, 2026; "DKPT"). He describes it as comparing **ChronoGPT trained with and without later text**, i.e. the vintage-twin design applied to news→returns. I took this from He's text and did not read DKPT myself.
    - Kelly et al. PIT LMs; ChronoBERT (JFE 2026); Gabaix et al., *Asset Embeddings* (NBER w33651); Sarkar, *Economic Representations* (SSRN 2026); Breitung & Müller, *Global Business Networks* (JFE 2025).
    - None of these references applies twins to firm similarity.
  - **Forward:** 0 (posted 24 Nov 2026).
- **Kelly, Malamud, Schwab & Xu, 2607.11889 (the PIT LM vintages a twin design would use).**
  - **Backward (76):** mostly LM training and evaluation references, plus finance text classics (Tetlock; Lopez-Lira & Tang; Business News and Business Cycles). No peer or industry work.
  - **Forward (7):** 2611.14325 (PIT encoders, earnings calls), PALM 2609.30316, an ICAIF'26 earnings-call "availability contract" paper, the 10-K-release return-impact paper (SSRN 7441259), LatentDemandBench (FinNLP'26), and "Factor Zoo Meets the News Library". **None on peers, industries or similarity.**
- **Engelberg et al. 2612.05165:** forward 0.
- **From the first screening:** all 126 ChronoBERT citers had 0 peer or industry hits.

## Closest prior work
1. **[The Information Content of News Embeddings](https://arxiv.org/abs/2611.33458)** (arXiv preprint, 2026; also SSRN 7751285), by Chun He.
   - **What it does:** builds news-headline embeddings (RoBERTa, Llama-2, ChronoGPT-1999) and splits them into firm identity and news-category mix. It forms top-10 embedding peers, à la Hoberg–Phillips, and compares them with SIC-3/NAICS-4/GICS-6 on operating characteristics, betas and P/B. Its look-ahead section finds that **Llama-2's firm-identity advantage over RoBERTa largely disappears by its pretraining cutoff**, and a calibration attributes this to pretraining memory.
   - **How the sharpened idea differs:** He's look-ahead analysis targets *return predictability*, and the peer table is secondary. It works on news rather than 10-K business descriptions, and compares *different architectures* (RoBERTa / Llama-2 / ChronoGPT-1999) and pre- vs post-cutoff windows, not same-architecture vintage twins. It has no TNIC, comovement or pairs benchmark. **This is a partial pre-emption: it already suggests that LLM firm-identity information is inflated by memory.**
2. **[Scaling Point-in-Time Language Models: Enabling Economic Evaluation of Embeddings](https://arxiv.org/abs/2607.11889)** (arXiv preprint, 2026; NBER w35247), by Kelly, Malamud, Schwab & Xu.
   - **What it does:** releases PIT LM vintages and evaluates embeddings economically with a spanning test.
   - **How the sharpened idea differs:** it supplies the twins but runs no firm-similarity, peer or industry task.
3. **[The Inefficient Pricing of News](https://doi.org/10.3386/w35093)** (NBER WP, 2026), by Didisheim, Kelly, Pourmohammadi & Tian.
   - **What it does:** according to 2611.33458, it compares ChronoGPT trained with and without later text and finds nearly identical return performance. [The details are as reported by He; I did not read the abstract.]
   - **How the sharpened idea differs:** **the twin methodology already exists**, but it was applied to news→returns, not to firm similarity.
4. **[Lookahead Bias in Large Language Models: Measurement and Mitigation](https://arxiv.org/abs/2612.05165)** (arXiv preprint, 2026), by Engelberg, He, Lv, Manela, Mullins, Vulicevic & Wu.
   - **What it does:** a review and guide covering entity neutering vs chronologically consistent models, and where look-ahead is likely largest (cross-section, horizon, model size).
   - **How the sharpened idea differs:** it contains no firm-similarity measurement.
5. **[Can generative AI help identify peer firms?](https://doi.org/10.1007/s11142-025-09892-6)** (Review of Accounting Studies, 2025), by Cao, Chen, Tucker & Wan.
   - **What it does:** identifies peers with an LLM that is *prompted* to be point-in-time.
   - **How the sharpened idea differs:** the twin design would measure the hindsight that such prompting cannot remove.

Also relevant:
- [2412.02605](https://arxiv.org/abs/2412.02605) (Molinari et al., SAE company similarity, non-PIT).
- [Gurav, SSRN 7774249](https://doi.org/10.2139/ssrn.7774249): look-ahead in VC valuations.
- [ChronoBERT/ChronoGPT, 2502.21206](https://arxiv.org/abs/2502.21206).

## Delta statement
No paper decomposes the "LLM beats TNIC/SIC/GICS" result for **10-K-based firm similarity** into representational gain versus hindsight premium using **same-architecture vintage twins** (PIT cutoff ≤ t vs final vintage), scored on Bhojraj-style criteria (peer comovement R², peer-multiple valuation error, pairs/peer-return tests) against TNIC/ETNIC. A distinctive diagnostic would be **"future-peer leakage"**: does the non-PIT twin place firm *i* in year *t* closer to its *future* (t+k) TNIC peers or acquirers than the PIT twin does?

## Verdict: NOVEL (novelty: medium)
No paper measures hindsight in firm-similarity or industry tasks. Queries #1, #3, #5 and #9 found nothing, and neither did the forward citations of Kelly et al. and ChronoBERT.

Skeptically, though:
- The **twin method is established** (DKPT; He et al.).
- Chun He (Nov 2026) already shows memory inflating LLM *firm-identity* signal in news embeddings, which includes a peer table.
- The paper is therefore "a known ablation applied to a new, well-motivated task". It is not a new method.

There is also a real risk of a near-null result, because ChronoBERT-size twins memorise little. To show a premium, the design should include larger twins (ChronoGPT-1.5B, Kelly PIT LMs), and possibly a large non-PIT model as a non-twin upper bound. A null result ("LLM peers are mostly not hindsight") is still publishable at ICAIF.

## Feasibility
*Link check:* none of these hosts was opened in this run. The sandbox proxy blocks several of them. The first screening fetched the Hoberg–Phillips readme.

- **Data:**
  - [EDGAR-CORPUS](https://huggingface.co/datasets/eloukas/edgar-corpus): 10-K Item 1, 1993–2020; EDGAR for later years [not opened].
  - [Hoberg–Phillips Data Library](https://hobergphillips.tuck.dartmouth.edu/): TNIC/ETNIC, free, keyed by gvkey; mapping to CIK takes extra work [not opened in this run].
  - [ChronoBERT/ChronoGPT vintages](https://huggingface.co/manelalab), 1999–2024 [not opened].
  - Kelly et al. PIT LM vintages: the paper says they are released; the repository is not verified.
  - SIC from EDGAR headers.
  - Valuation multiples from the [SEC Financial Statement Data Sets](https://www.sec.gov/dera/data/financial-statement-data-sets), 2009 onward [not opened; sec.gov is blocked by the proxy].
  - Clean returns and pre-2009 multiples need CRSP/Compustat **[WRDS]**.
  - GICS history is not public, so compare against SIC/NAICS/TNIC instead.
- **Compute:** only two encodings per doc-year are needed (PIT vintage and final vintage). About 150–200k documents × 2 with a 149M encoder takes hours on one consumer GPU. A 1.5B ChronoGPT in fp16 takes a few GPU-days. No training is needed beyond optional contrastive probing.
- **Effort:** about 4 person-months.
  - Identifier linking (CIK↔gvkey↔ticker) and Item-1 extraction: about 1 month.
  - Encodings and similarity networks: 0.5 month.
  - Bhojraj-style evaluation, future-peer-leakage test and write-up: about 2.5 months.
- **Skills gap:**
  - Asset-pricing evaluation: comovement R², Bhojraj valuation error, Fama–MacBeth.
  - Careful PIT data hygiene.
  - Nothing beyond the CS/LLM background otherwise.
- **Score: 4/5** (3/5 if valuation multiples before 2009 require [WRDS]).

## Venue fit
- **ACM ICAIF:** the best fit, since the look-ahead literature is active there.
- **ACL/EMNLP Findings:** also a good fit, framed as temporal validity and memorisation in LM *representations* (not just generations).
- **CIKM (applied/short):** possible if the twin-encoder firm-similarity benchmark is released.
- **KDD ADS:** less natural.
