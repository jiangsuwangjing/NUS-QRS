# Related work — pit-twin-firm-similarity

Every entry was checked on 2026-12-12 for title, authors, year and venue. Checks used `lit.py verify` (arXiv API or Crossref). When the arXiv API returned HTTP 429 because parallel agents were hitting it, the arXiv abstract page (`arxiv.org/abs/<id>`, `citation_*` meta tags) was fetched instead. That covers 2502.21206, 2611.06808, 2611.21554, 2611.14325, 2609.30316, 2604.19476, 2612.05165, 2608.29669, 2509.01110, 2403.12958, 2512.23847, 2601.13770, 2607.18867, 2306.10649 and 2611.19849. The venue comes from the Crossref container or the arXiv comment, and is "arXiv preprint" when neither gives one. Every paper cited in `proposal.md` appears below.

## A. Closest work: look-ahead or PIT encoders applied to firm identity and peers
1. [The Information Content of News Embeddings](https://arxiv.org/abs/2611.33458) (arXiv preprint, 2026; also [SSRN 7751285](https://doi.org/10.2139/ssrn.7751285)). Chun He.
   - **What it does:** builds news-headline embeddings with RoBERTa, Llama-2 and ChronoGPT-1999 and splits them into event-category, firm-identity and idiosyncratic parts. It forms top-10 embedding peers and compares their characteristics with SIC-3/NAICS-4/GICS-6 peers (Table 5; mixed: better on OI/Assets, worse on ΔSales and betas for RoBERTa), and reports a firm-identity P/B R² row per encoder (Table 9). Llama-2's historical-level (mainly firm-identity) return-predictability advantage over RoBERTa largely disappears from 2021, before its September 2022 pretraining cutoff (corrected in Phase 7 from "a P/B peer-network row" after re-reading Tables 5 and 9). It also says "Comparisons across encoders alone cannot distinguish these effects" (full text checked today).
   - **Relation:** the known threat and the closest paper. It uses news rather than 10-Ks and compares across architectures. It has no vintage grid, no TNIC benchmark and no future-peer diagnostic.
2. [Who Are a Firm's Economic Peers? Mapping a Latent Information Field with Language Models](https://arxiv.org/abs/2608.29669) (arXiv preprint, 2026; v3 Nov 2026). Gawronsky & Huang. **New today.**
   - **What it does:** builds Wasserstein-barycentric peer weights from 2018–2022 news embeddings for 100 large-cap firms. Its main encoder is Qwen3-Embedding-8B, and the peer weights feed a spatial factor model. §6.7 and App. D.4 re-run the map with "all eight published ChronoBERT checkpoints with reported 2017–2024 training cutoffs". The authors find a "non-monotone" staircase and state that these comparisons "do not identify a causal leakage effect".
   - **Relation:** the first paper found that runs ChronoBERT vintages through a *peer* construction. It does so only as a robustness check: 100 firms, news text, one evaluation window, and no vintage × year identification. It narrows the "nobody has put PIT vintages on peers" claim but leaves the hindsight-decomposition delta intact.
3. [Reading or Remembering? Measuring Temporal Contamination in Language Models](https://arxiv.org/abs/2611.21554) (arXiv preprint, 2026). Arunkumar V, Gangadharan G. R. & S. Senthilkumar.
   - **What it does:** compares modern open models with chronologically consistent models and builds a "checkpoint ladder" for FOMC-text GDP/CPI nowcasts. The ladder's intervals "all include zero", so premia are below detectability at macro sample sizes.
   - **Relation:** the checkpoint-ladder idea already exists. Our cross-sectional target (≈5k firms per year) is the power fix, and this paper's null is the warning behind our MDE and TOST design.
4. [Chronologically Consistent Large Language Models](https://arxiv.org/abs/2502.21206) (arXiv 2025; [Journal of Financial Economics 2026](https://doi.org/10.1016/j.jfineco.2026.104374)). He, Lv, Manela & Wu.
   - **What it does:** releases ChronoBERT/ChronoGPT yearly vintages. A real-time chain vs the 2024 model shows a "modest" look-ahead premium in news-to-return prediction.
   - **Relation:** supplies Family A and B encoders and the twin idea. It runs no similarity task.
5. [The Inefficient Pricing of News](https://doi.org/10.3386/w35093) (NBER WP w35093, 2026). Didisheim, Kelly, Pourmohammadi & Tian.
   - **What it does:** cited by He as comparing ChronoGPT trained with and without later text, with near-identical performance. Only the metadata was verified; the details come second-hand from He.
   - **Relation:** the vintage-twin method applied to news→returns.
6. [Scaling Point-in-Time Language Models: Enabling Economic Evaluation of Embeddings](https://arxiv.org/abs/2607.11889) (arXiv preprint, 2026; [NBER w35247](https://doi.org/10.3386/w35247)). Kelly, Malamud, Schwab & Xu.
   - **What it does:** PIT LM checkpoints (2013–2024). PIT embedding portfolios come close to full-sample ones in a spanning test.
   - **Relation:** another twin source. Its checkpoints were not found on HF; it runs no peer task.
7. [Can generative AI help identify peer firms?](https://doi.org/10.1007/s11142-025-09892-6) (Review of Accounting Studies, 2025). Cao, Chen, Tucker & Wan.
   - **What it does:** a chat LLM names peer firms and is compared with standard schemes, using as-of prompting.
   - **Relation:** the prompting-based "PIT" our design argues is insufficient.

## B. Point-in-time / chronologically consistent encoders (no peer task)
8. [DatedGPT: Preventing Lookahead Bias in Large Language Models with Time-Aware Pretraining](https://arxiv.org/abs/2603.11838) (arXiv preprint, 2026). Yan, Tang, Gao, Jiang & Lu.
   - **What it does:** 12 annual PIT checkpoints (2013–2024).
   - **Relation:** our DatedGPT replication (from-scratch vintages).
9. [NoLBERT: A No Lookahead(back) Foundational Language Model](https://arxiv.org/abs/2509.01110) (NeurIPS 2025 Workshop on Generative AI in Finance, per the arXiv journal_ref; 2025). Kakhbod & Li.
   - **What it does:** an encoder pretrained only on 1976–1995 text to avoid both look-ahead and "look-back" bias; its application fine-tunes it contrastively on patent text for firm innovation centrality (abstract and contents checked in the arXiv HTML, Phase 7).
   - **Relation:** a single-vintage PIT encoder and a possible extra baseline. It has no vintage grid.
10. [NoLBERT-Calls: Reading Earnings Calls Without Hindsight](https://arxiv.org/abs/2611.19849) (arXiv preprint, 2026). Foley, Hartadi, Prakash, Suwanphibun & Vatsal.
    - **What it does:** a PIT encoder for earnings calls, found today by arXiv search; only the abstract-page metadata was read.
    - **Relation:** the PIT-encoder line keeps growing, but on calls and returns, not peers.
11. [Point-in-Time Encoders for Earnings Calls](https://arxiv.org/abs/2611.14325) (IEEE BigData 2026 LLM-for-Finance workshop). Brini.
    - **What it does:** trains chained and from-scratch earnings-call encoder vintages (2010–2024; Capital IQ transcripts on WRDS) and also fine-tunes ChronoBERT vintages contrastively. It defines a "look-ahead premium", the change in a score when a later vintage replaces the one available at the time. It measures this premium on within-call retrieval, which is an embedding-similarity task, and on a forecast built from "the 50 most similar earlier calls of other firms". A replay control (equal tokens of already-read text) attributes the chained retrieval gain to later text. The premia are small: about +0.009 recall@1 for the chained 2024 vintage and +0.0065 for ChronoBERT with fine-tuning; there is none for from-scratch vintages or for return forecasts. (§III–VII read in full text via `lit.py text`, 2026-12-13.)
    - **Relation:** *corrected 2026-12-13.* The earlier entry said "no similarity task", which was wrong. This is the closest ML paper: it already separates later text from longer training for an encoder-similarity task. It has no firm-peer sets, no 10-K text, no peer-quality criteria, no event-level localisation, no modern non-PIT embedder and no masking comparison. Our staggered event design replaces the replay control, which released ChronoBERT checkpoints cannot support.
12. [PALM: Point-in-Time Adaptation for Financial Language Models](https://arxiv.org/abs/2609.30316) (ICAIF 2026 workshop). Lee et al.
    - **What it does:** PIT adaptation of financial LMs.
    - **Relation:** evidence of ICAIF venue fit; it has no peer task.

## C. Measuring look-ahead / memorisation in finance LMs
13. [Lookahead Bias in Large Language Models: Measurement and Mitigation](https://arxiv.org/abs/2612.05165) (arXiv preprint, 2026). Engelberg, He, Lv, Manela, Mullins, Vulicevic & Wu.
    - **What it does:** reviews entity neutering vs chronologically consistent models, and where look-ahead should be largest.
    - **Relation:** motivates our entity-neutering ablation and the heterogeneity predictions.
14. [Entity Neutering](https://doi.org/10.2139/ssrn.5182756) (SSRN, 2025). Engelberg, Manela, Mullins & Vulicevic.
    - **What it does:** masks entity identity so the LLM cannot recall outcomes.
    - **Relation:** the masking baseline (E1, E3).
15. [Look-Ahead Bias and Point-in-Time Modeling in LLM-Based Financial Forecasting: A Survey](https://arxiv.org/abs/2612.13003) (arXiv preprint, 2026). Wu & Yang.
    - **What it does:** a survey of look-ahead in finance LLMs. It notes that "as-of" instructions "do not reliably prevent the use of future knowledge" (checked in full text).
    - **Relation:** the framing and open questions.
16. [LLMs Don't Know What They Know: Benchmarking Temporal Self-Knowledge for Financial Backtesting](https://arxiv.org/abs/2611.06808) (arXiv preprint, 2026). Qian et al.
    - **What it does:** FinDendro, 2,226 dated facts. A declared date removes claims of prior knowledge "while leaving accuracy unchanged".
    - **Relation:** evidence that prompting cannot make a non-PIT model PIT.
17. [Lookahead Bias in Pretrained Language Models](https://doi.org/10.2139/ssrn.4754678) (SSRN, 2024). Sarkar & Vafa.
    - **What it does:** an early statement of look-ahead bias from pretraining. It proposes testing on unforeseeable events.
    - **Relation:** our future-event (M&A, SIC change) diagnostics follow this logic.
18. [Assessing Look-Ahead Bias in Stock Return Predictions Generated by GPT Sentiment Analysis](https://doi.org/10.3905/jfds.2023.1.143) (Journal of Financial Data Science, 2023). Glasserman & Lin.
    - **What it does:** anonymisation reduces look-ahead in GPT sentiment.
    - **Relation:** an early anonymisation evidence point.
19. [Caution Ahead: Numerical Reasoning and Look-Ahead Bias in AI Models](https://doi.org/10.1111/1475-679x.70058) (Journal of Accounting Research, 2026). Levy.
    - **What it does:** look-ahead in LLM numerical reasoning.
    - **Relation:** part of the generation-side look-ahead literature. Ours is representation-side.
20. [Detecting Lookahead Bias in LLM Forecasts](https://arxiv.org/abs/2512.23847) (arXiv preprint, 2025). Gao, Jiang & Yan.
    - **What it does:** a token-probability test for memorised outcomes in forecasts.
    - **Relation:** generation-side detection, not applicable to embeddings.
21. [Look-Ahead-Bench: a Standardized Benchmark of Look-ahead Bias in Point-in-Time LLMs for Finance](https://arxiv.org/abs/2601.13770) (arXiv preprint, 2026). Benhenda.
    - **What it does:** alpha-decay benchmark of standard vs PIT LLMs.
    - **Relation:** trading-side benchmark with no similarity task.
22. [HindsightBench: A Black-Box Behavioral Audit Protocol for Parametric Hindsight in Time-Indexed LLM Decision Tasks](https://arxiv.org/abs/2607.18867) (arXiv preprint, 2026). Jia.
    - **What it does:** black-box hindsight audits for LLM decisions. Only the title and metadata were read.
    - **Relation:** behavioural audit; it does not use embeddings.
23. [Dated Data: Tracing Knowledge Cutoffs in Large Language Models](https://arxiv.org/abs/2403.12958) (arXiv preprint, 2024). Cheng et al.
    - **What it does:** effective knowledge cutoffs differ from reported ones.
    - **Relation:** supports the explicit cutoff-vs-filing-date handling in our design.
24. [Look-Ahead Bias in Large Language Models: Evidence from Venture Capital Valuations](https://doi.org/10.2139/ssrn.7774249) (SSRN, 2026). Gurav.
    - **What it does:** look-ahead in LLM VC valuations.
    - **Relation:** valuation look-ahead, not firm similarity.

## D. Industry classification and firm similarity
25. [What's My Line? A Comparison of Industry Classification Schemes for Capital Market Research](https://doi.org/10.1046/j.1475-679X.2003.00122.x) (Journal of Accounting Research, 2003). Bhojraj, Lee & Oler.
    - **What it does:** compares GICS, SIC, NAICS and Fama–French on comovement and valuation multiples.
    - **Relation:** our evaluation protocol.
26. [Text-Based Network Industries and Endogenous Product Differentiation](https://doi.org/10.1086/688176) (Journal of Political Economy, 2016). Hoberg & Phillips.
    - **What it does:** TNIC, built from 10-K product descriptions.
    - **Relation:** the main baseline we replicate.
27. [Product Market Synergies and Competition in Mergers and Acquisitions: A Text-Based Analysis](https://doi.org/10.1093/rfs/hhq053) (Review of Financial Studies, 2010). Hoberg & Phillips.
    - **What it does:** 10-K text similarity predicts mergers.
    - **Relation:** motivates the M&A-counterparty hindsight diagnostic.
28. [Using Representation Learning and Website Text to Identify Competitor Networks](https://doi.org/10.1287/mnsc.2024.06516) (Management Science, 2026). Hoberg, Knoblock, Phillips, Pujara, Qiu & Raschid.
    - **What it does:** WTNIC, website-text embeddings for competitor networks.
    - **Relation:** representation learning for peers, with no hindsight analysis.
29. [Company Similarity using Large Language Models](https://arxiv.org/abs/2308.08031) (arXiv preprint, 2023). Vamvourellis et al.
    - **What it does:** LLM embeddings of SEC business descriptions reproduce GICS and find peers.
    - **Relation:** the typical non-PIT "LLM peers" result (E1).
30. [Interpretable Company Similarity with Sparse Autoencoders](https://arxiv.org/abs/2412.02605) (arXiv 2024; ACL 2025 Industry Track, [doi:10.18653/v1/2025.acl-industry.73](https://doi.org/10.18653/v1/2025.acl-industry.73), Crossref-verified in Phase 7). Molinari et al.
    - **What it does:** SAE features of LLM embeddings for company similarity, evaluated on return correlation and pairs.
    - **Relation:** a non-PIT similarity design to haircut.
31. [Is All the Information in the Price? LLM Embeddings versus the EMH in Stock Clustering](https://arxiv.org/abs/2509.01590) (arXiv preprint, 2025). Wang, Johnson, Hybinette & Balch.
    - **What it does:** news-headline LLM-embedding clusters vs GICS vs return-correlation clusters on the S&P 500, 2022–2024. Price-based clusters win (RMSE 15.9% below GICS and 14.7% below LLM embeddings). Its backtest is restricted to after the embedder's September 2021 cutoff (abstract and Limitations checked in Phase 7).
    - **Relation:** the post-cutoff-only fix, which our grid generalises.
32. [Cross-Stock Predictability via LLM-Augmented Semantic Networks](https://arxiv.org/abs/2604.19476) (arXiv preprint, 2026). Huang, Fan, Hu & Ye.
    - **What it does:** a 10-K embedding top-K peer graph refined by LLM relation labels, used for cross-stock predictability.
    - **Relation:** a non-PIT 10-K peer graph whose spillover gains E5 would re-test.
33. [Revisiting industry effects: The assignment of firms to industries](https://doi.org/10.1002/smj.70106) (Strategic Management Journal, 2026). Eshraghi & Vanneste.
    - **What it does:** an embedding-based industry scheme from annual reports. SIC understates industry effects.
    - **Relation:** another non-PIT embedding scheme.
34. [CompanyKG: A Large-Scale Heterogeneous Graph for Company Similarity Quantification](https://arxiv.org/abs/2306.10649) (arXiv 2023; IEEE Transactions on Big Data per arXiv comment). Cao et al.
    - **What it does:** a company-similarity KG and benchmark built from a snapshot.
    - **Relation:** a similarity benchmark with no PIT dimension.
35. [Information Games: Strategic Crowding and Firm Repositioning in Language-Model Space](https://doi.org/10.2139/ssrn.7692545) (SSRN, 2026). Gawronsky & Huang.
    - **What it does:** the only forward citer of 2608.29669. Only the title was read.
    - **Relation:** the same authors are extending LM-space peer work. Watch for scoop.

## E. Also cited in the novelty search log (verified today)
36. [LLM Latent Edge Measurement: Point-in-Time Economic Graphs for Quantitative Investing from Corporate Disclosures](https://arxiv.org/abs/2607.15640) (arXiv preprint, 2026). Yang & Zhang.
    - **What it does:** builds PIT supplier and customer edges from disclosures and separates a PIT "filing channel" from a look-ahead "knowledge channel".
    - **Relation:** the closest *conceptual* split (filing vs knowledge), but for supply-chain edges, using one LLM and no vintage grid. It should be cited in the paper's related work.
37. [Temporal Leakage in Financial News NLP: A Multi-Architecture Audit with a Regime-Specific M&A Signal](https://arxiv.org/abs/2608.17223) (EMNLP 2026). Xue et al.
    - **What it does:** audits temporal leakage across architectures for news NLP, including an M&A signal.
    - **Relation:** shows EMNLP accepts temporal-leakage audits in finance, which fits our venue plan. Its task is news classification, not similarity.
38. [Reading the News Without Hindsight: NoLBERT Topics and the Cross-Section of Stock Returns](https://arxiv.org/abs/2610.22745) (arXiv preprint, 2026). Foley et al.
    - **What it does:** PIT NoLBERT topics for returns.
    - **Relation:** returns, not peers.
39. [What Makes a Peer? Valuation-Anchored Similarity in Private Markets](https://arxiv.org/abs/2608.12594) (arXiv preprint, 2026). Frank et al.
    - **What it does:** valuation-anchored peer similarity.
    - **Relation:** a non-PIT peer-learning method that uses a valuation criterion.
40. [MONETA: Multimodal Industry Classification through Geographic Information with Multi Agent Systems](https://arxiv.org/abs/2604.07956) (ACL 2026). Yüksel et al.
    - **What it does:** multi-agent industry classification.
    - **Relation:** non-PIT.
41. [Contrastive Learning of Asset Embeddings from Financial Time Series](https://arxiv.org/abs/2407.18645) (arXiv preprint, 2024). Dolphin, Smyth & Dong.
    - **What it does:** return-based asset embeddings.
    - **Relation:** a return-based similarity alternative.
42. [Chronologic: Measuring Language Models' Ability to Represent the Past](https://arxiv.org/abs/2609.23178) (arXiv preprint, 2026). Underwood et al.
    - **What it does:** temporal representation in general LMs.
    - **Relation:** general ML context.
43. [Do Language Models Know Who Fails? Look-Ahead Bias in LLM Credit-Risk Assessment](https://doi.org/10.2139/ssrn.7429342) (SSRN, 2026). Fang, Hu, Tang, Wallis & Yang.
    - **What it does:** look-ahead in LLM credit-risk assessment.
    - **Relation:** another task-specific look-ahead study, not on similarity.

## F. Added in the author revision (2026-12-13)
Both entries were verified on 2026-12-13 with `lit.py verify` (Crossref for the DOI, the arXiv API for the arXiv id).

44. [Global Business Networks](https://doi.org/10.1016/j.jfineco.2025.104007) (Journal of Financial Economics, 2025). Breitung & Müller.
    - **What it does:** uses GPT-3 to generate historical business descriptions for more than 63,000 global firms, then embeds them with OpenAI models to build time-varying business networks. The networks are used for lead–lag return effects and for predicting M&A targets. The authors argue that masking firm-specific details mitigates look-ahead bias from embedders with a recent cutoff. (Abstract read via the OpenAlex API, 2026-12-13; full text not read.)
    - **Relation:** the main finance precedent for LLM business-description peer networks, and the source of the "masking fixes look-ahead" prior. The revised proposal adds their masking as a baseline on the modern embedder, and tests it with the pre- vs post-cutoff M&A-counterparty and future-peer diagnostics (bridging test, B_mask). It was missing from the deep dive even though He 2611.33458 cites it.
45. [Scaling Past Memorization](https://arxiv.org/abs/2612.03106) (arXiv preprint, 2026). Levy & Merchant.
    - **What it does:** a controlled experiment and an observational study of more than 160 checkpoints. Scaling training data for a fixed model capacity attenuates memorisation, but only slowly, so "content or themes that appear repeatedly—such as macro trends, major events, or headline financial results—are very likely to be memorized" (abstract read via `lit.py text`, 2026-12-13).
    - **Relation:** the prior on effect size. For ChronoBERT (149M parameters, ~2.6B new tokens per yearly vintage), firm-specific hindsight should be small for obscure firms, but not for widely reported events such as large mergers. This motivates the event-level tests, the positive control and the bridging test on a modern embedder.

## G. Added in Phase 7 verification (2026-12-13)
Both verified on 2026-12-13 with `lit.py verify` (arXiv API; Crossref for the SSRN DOI); abstracts and the cited passages read in the arXiv HTML.

46. [Financial Versus Industry Comparables: Evidence from Deep Learning and AI](https://arxiv.org/abs/2612.05014) (arXiv preprint, 2026). Jiang, Johnson & O'Cofaigh.
    - **What it does:** Forma-Comps, a transformer on quarterly histories of 78 financial-statement items, picks valuation comps that explain 62–81% of log multiples, against 15–33% for industry and text-based TNIC/ETNIC comps. Frontier LLMs asked to pick comps for 2025 (deliberately look-ahead-advantaged) reach only 25–29%, and the same LLMs name 82–87% of firms from anonymised statements.
    - **Relation:** two consequences. (i) On a valuation criterion, text-based peers (TNIC, LLMs) are weak; our valuation criterion must be read against that ceiling, and the proposal no longer says LLM peers simply "beat" classifications. (ii) Anonymisation does not stop firm identification, which is a reason to test Breitung–Müller masking (B_mask) rather than assume it works. It does not measure hindsight in embeddings and has no vintages, so it is not a threat.
47. [Does Training on Future Data Pay? Look-Ahead Bias in Forecasting with Pretrained Models](https://arxiv.org/abs/2609.20554) (arXiv preprint, 2026; also [SSRN 7486919](https://doi.org/10.2139/ssrn.7486919)). Chen, Chen, Chen, Huang & Zhang.
    - **What it does:** five sets of financial time-series foundation models, each with independently trained annual vintages. "Rolling" comparisons vary the vintage for a fixed forecast; "fixed-vintage" comparisons move target windows across a vintage's cutoff; an origin-crossing update is compared with an equally long pre-origin update. Post-origin vintages mostly *lower* accuracy for U.S.-trained models.
    - **Relation:** another vintage-comparison design (numerical series, not text or peers), with a training-length control close to Brini's replay. It adds to the "vintage premia are small or negative" prior and erodes the novelty of our secondary vintage × year grid, not of the event-level design.
