# Hindsight in the Peer Set: Vintage-Twin Encoders Measure the Look-Ahead Premium in LLM Firm Similarity

**One-line pitch:** Encode every 10-K business description from 2000 to 2025 with all 26 yearly vintages of one point-in-time (PIT) encoder family. Fit a vintage × year panel that separates "the later model is simply better" from "the later model has read the future". Report how much of the LLM-embedding advantage over SIC, TNIC and doc2vec peers is hindsight, which firms and events it comes from, and a free PIT peer dataset.

**Area(s):** Industry and firm analysis (primary); NLP and LLMs, temporal validity (secondary).
**Contribution type:**
- (f) rigorous negative/measurement result: how much of the LLM similarity advantage is look-ahead.
- (d) evaluation protocol plus a released PIT peer dataset.
- (g) cross-disciplinary bridge: Bhojraj-style peer criteria meet LM temporal-validity methods.
- Secondary (e): an identification argument (vintage × year fixed effects with a leak-distance profile), with placebo tests.

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027 (main target).** ICAIF 2026 papers were due August 2, 2026, extended to August 9, 2026 (AoE). The extension date comes from a mailing-list announcement; the official site could not be reached on 2026-12-12. 2027 TBA, expect ~early August 2027. The look-ahead literature is active at ICAIF (PALM, ICAIF'26 workshop).
- **EMNLP 2027 via ARR (stretch, framed as temporal validity of LM *representations*).** The ARR dates page (checked 2026-12-12) lists EMNLP 2026's final ARR submission date as May 25, 2026. 2027 TBA, expect ~late May 2027. ACL 2027's ARR deadline is January 4, 2027 (aclrollingreview.org and 2027.aclweb.org, checked 2026-12-12), which is too early.
- **CIKM 2027, applied or short track (alternative).** CIKM 2026 had full papers due May 23, 2026 and short papers due June 6, 2026. 2027 TBA, expect ~late May / early June 2027.
- **KDD:** the KDD 2027 second cycle (papers due January 25, 2027; official CFP checked 2026-12-12) is too early. KDD 2028 cycle 1 is TBA, expect ~late July 2027, and the fit is weaker.

## Problem & motivation
**Finance.** Peer groups are basic infrastructure:
- industry controls in nearly every corporate-finance regression;
- comparables valuation;
- relative-value and pairs strategies;
- risk-model industry factors.

Since 2023, several papers report that LLM embeddings of filings or news find better peers than SIC/GICS or Hoberg–Phillips TNIC, on return correlation, pairs trading and valuation (2308.08031, 2412.02605, 2509.01590, 2611.33458). Cao et al. (RAST 2025) use a chat LLM to name historical peers.

These models were pretrained on text written *after* the filing years they are tested on. A 2024-trained encoder reading a 2005 10-K may "know" that the firm later pivoted into cloud services, was acquired by a competitor, or ended up in the same index as its eventual rivals. Peers built from such embeddings can look better on later return comovement for reasons that were not available to an investor in 2005.

Prompting the model to use only year-t information does not fix this. The 2026 survey (2612.13003) says such instructions "do not reliably prevent the use of future knowledge", and 2611.06808 shows that "as-of" prompts leave leaked accuracy unchanged.

**ML.** Most look-ahead work studies *generations* or *return forecasts*. Firm similarity is a test of what leaks into *representations* through pretraining, with a structured target: a similarity graph that changes over time. It also has an unusually clean natural experiment. ChronoBERT/ChronoGPT provide 26 yearly checkpoints with the same architecture, trained incrementally on dated text (2502.21206). That makes "model vintage" a treatment that varies independently of "document year".

## Gap in the literature
- **Chun He, *The Information Content of News Embeddings* (arXiv 2611.33458, v2, Dec 2026)** is the known threat. It was read in full text for this deep dive. He:
  - builds embeddings of news *headlines* with RoBERTa-large (cutoff 2019), Llama-2-13B (cutoff Sept 2022) and ChronoGPT-1999;
  - decomposes them into event-category, firm-identity and idiosyncratic parts;
  - forms top-10 "embedding peers" and compares them with SIC-3/NAICS-4/GICS-6 on peer-mean R² of OI/Sales, OI/Assets, ΔSales, market and asset β (Table 5);
  - in Table 9, reports for the three encoders the adjusted R² of log P/B on the firm-identity peer network minus SIC-3 (Llama-2 +4.89 pp, RoBERTa −2.39 pp, ChronoGPT-1999 −11.46 pp over 2004–2025), with a post-cutoff panel for 2023–2025;
  - finds that Llama-2's *return-predictability* advantage in firm identity "largely disappears by its pretraining cutoff", and a calibration attributes more than half of it to pretraining memory.

  **What He does not do:**
  1. **Encoder comparison.** His comparison is *across architectures and corpora*: RoBERTa vs Llama-2 vs a 1999 GPT. Capability and hindsight are therefore confounded, which He states himself: "Comparisons across encoders alone cannot distinguish these effects." He uses no same-architecture vintage chain.
  2. **Focus.** His look-ahead analysis targets *return predictability*. The peer result is a single P/B row per encoder, with no hindsight decomposition of the peer advantage.
  3. **Data.** Input is news headlines (firm *coverage*), not 10-K Item 1 product descriptions, which are the input of TNIC/ETNIC and of most LLM-similarity papers.
  4. **Baselines and diagnostics.** No TNIC/ETNIC benchmark, no next-year return comovement or peer-multiple valuation-error criterion, no peer stability, and no test of whether hindsight shows up as proximity to *future* peers.
- **Vintage twins exist only for news→returns.** ChronoBERT's own paper compares the real-time chain with the 2024 model on news returns and finds a "modest" premium (2502.21206). DKPT (NBER w35093) is cited by He as finding "nearly identical total performance" for ChronoGPT trained with and without later text. Neither looks at similarity.
- **The checkpoint ladder exists in macro.** *Reading or Remembering?* (arXiv 2611.21554, Nov 2026) builds a "checkpoint ladder" from ChronoGPT/DatedGPT checkpoints to measure temporal contamination in FOMC-text GDP/CPI nowcasting. It finds that the ladder's intervals "all include zero" and that look-ahead premia are "smaller than the forecast comparison can detect at macroeconomic sample sizes".
  - So the ladder itself is **not** our contribution. What is new here is a large cross-sectional target (≈5k firms per year, 26×26 vintage-year cells) that gives the ladder statistical power, a two-way FE identification with placebos, and similarity-specific event diagnostics.
  - That paper's power failure is also a warning we design against: event-level tests, TOST and a pre-registered MDE.
- **PIT encoder papers do not touch peers.** Kelly et al. 2607.11889, DatedGPT 2603.11838, PIT earnings-call encoders 2611.14325 and PALM 2609.30316 run no peer, industry or similarity task. A forward-citation check of Kelly et al. and of all 126 ChronoBERT citers found none (screening). *Caveat:* Gawronsky & Huang, *Who Are a Firm's Economic Peers?* (arXiv 2608.29669, v3 Nov 2026), re-run news-based peer maps for 100 firms with 8 ChronoBERT checkpoints (2017–2024), but only as a robustness check; they state they do not identify a causal leakage effect, and they use news, not 10-K text.
- **ETNIC** (Hoberg–Phillips doc2vec, trained year by year) is PIT by construction but shallow. It answers "can PIT embeddings build industries", not "how much of the *LLM* advantage is hindsight".
- **Firm-similarity papers with LLMs are all non-PIT** (2308.08031; 2412.02605; 2509.01590, which restricts its backtest to after the cutoff; 2604.19476). Cao et al. rely on prompting. The one partial exception is the ChronoBERT-checkpoint robustness check in 2608.29669 above, which is PIT but has no hindsight decomposition.

**Missing:** a design that identifies the hindsight premium in 10-K firm similarity separately from capability growth, localises it in leak distance and firm type, and checks whether it makes "LLM beats TNIC" headlines too optimistic.

## Proposed approach
**Units.** Firm *i* has a 10-K for fiscal year *t*, filed on date *f(i,t)*. Let *y(i,t)* be the calendar year of *f*. The text is Item 1 (Business).

**Encoders.**
- **Family A (main):** ChronoBERT vintages *v* ∈ {1999,…,2024}, 149M parameters, 26 checkpoints. Each is trained from *v−1* on year-*v* text.
- **Family B (scale check):** ChronoGPT vintages, about 1.6B parameters, using every 3rd vintage to save compute.
- **Family C (replication):** DatedGPT 2013–2024 (12 checkpoints).
- **Non-twin reference:** one current open embedding model, an upper bound for the usual "LLM peers" result.
- **Baselines:**
  - SIC-3 from EDGAR headers;
  - a TNIC-style word-vector cosine computed by us from the same Item 1 texts;
  - yearly doc2vec (an ETNIC replica);
  - official TNIC/ETNIC as a robustness check if a gvkey↔CIK link is available [WRDS].

**Similarity.**
- Chunk Item 1 to the encoder's context and mean-pool the chunks.
- Centre and whiten within each (*v*, filing-year) cross-section.
- Score pairs by cosine minus the mean of the two firms' median cosines, as He and Hoberg–Phillips do.
- Peers *P_v(i,t)* are either the top-*k* firms (k = 10) or a threshold set to give the same number of pairs as SIC-3. Matching granularity is the Bhojraj–Lee–Oler rule, and it stops coarser schemes from winning trivially.

**Criteria Q(v,t)** are averaged over firms in filing-year *t*. Every outcome is measured strictly after *f(i,t)*.
1. *Return comovement:* R² of daily (or weekly) excess returns of *i* in the 12 months after filing on the equal-weighted return of *P_v(i,t)*.
2. *Peer-multiple valuation:* absolute log error of predicting *i*'s EV/Sales and P/B from peer medians at the first fiscal year end after filing (XBRL, 2009+).
3. *Fundamental comovement:* peer-mean R² for ΔSales and ROA in fiscal year *t+1*, as in He's Table 5.
4. *Stability:* Jaccard overlap of *P_v(i,t)* and *P_v(i,t+1)*, a cost-of-turnover criterion.

**Identification: the vintage × year panel.** Leak distance is *d = v − y(i,t)*, where *d > 0* means the encoder saw text written after the filing. Estimate

  Q(v,t) = α_t + β_v + Σ_{d=1}^{D} h_d · 1[v − t = d] + ε_{v,t},

on the full 26 × 26 grid of (vintage, filing-year) cells. FY2024–2025 filings are filed in 2025–2026, after every vintage, so every vintage has some leak-free cells.
- *β_v* (capability) is identified from cells with *d ≤ 0*.
- *α_t* (how hard year *t* is) is identified from all cells.
- *h_d* is the **hindsight premium at leak distance d**.

**Headline estimands.**
- *Hindsight share* = Σ-weighted *h* at the leak distances typical of a non-PIT backtest (final vintage on 2000–2020 filings), divided by Q(final, t) − Q(TNIC-style, t).
- Its counterpart is the "real-time advantage" Q(t−1 vintage, t) − Q(TNIC-style, t).

**Inference.** Firms appear in every cell, so use a firm-cluster bootstrap that resamples firms and recomputes the whole grid. Driscoll–Kraay errors are a robustness check.

**Validity tests.**
- (i) *Pre-trend placebo:* add fake indicators for *d ∈ {−1,−2,−3}*; they should be zero.
- (ii) *Additivity check:* on *d ≤ 0* cells, test β_v × t interactions. Linear and spline versions bound the bias if additivity fails.
- (iii) *Structural-break control:* ChronoBERT adds Common Crawl in 2013 (2502.21206), a capability jump. Estimate separately within 2000–2012 and within 2013–2024 vintages.

**Mechanism diagnostics.**
- *Future-peer proximity.* For firm *i* at *t*, let *N(i,t,k)* be the firms that become peers at *t+k* under the leak-free encoder on the *t+k* filing but were not peers at *t*. Compute the mean similarity-rank percentile of *N* in *i*'s year-*t* list under vintage *v*. Hindsight predicts that this percentile rises once *v ≥ t+k*, a jump at exactly the right leak distance, beyond the smooth β_v trend.
- Run the same test for **future acquirers or targets**. These are identified from EDGAR merger filings (DEFM14A, SC TO-T, 8-K Item 2.01), which are public.
- Run it for **future SIC changes** from the EDGAR header history.
- *Entity neutering:* re-encode with company names, tickers and top brand names masked, and re-estimate *h_d*. If the premium is mostly name recall, it should shrink. This links to Engelberg et al. 2612.05165.
- *Heterogeneity:* *h_d* by firm size, analyst/news coverage proxy (number of 8-Ks), and age. The look-ahead survey predicts larger leaks for visible firms.

**Deliverable.** **PIT-Peers**, a dataset with leak-free top-50 peer lists and similarity scores per firm-year for 2000–2025 (CIK-keyed, filing-date-stamped), plus the evaluation code.

## Why this should work
- **There is a mechanism.** Item 1 names products, customers and competitors. A later model has seen news connecting those names to later events: pivots, mergers, index membership. He's Llama-2 result is direct evidence that firm-*identity* components carry pretraining memory. The question is size, not existence.
- **The vintage chain is a near-ideal instrument.** Adjacent ChronoBERT vintages differ only by one more year of text. A *jump* in future-peer proximity at exactly *d = k* is hard to explain by capability, which moves smoothly in *v* and does not depend on *t*.
- **Compute is small.** One forward pass per (document, vintage). There is no training.
- **Either outcome is informative.**
  - A large premium means every non-PIT LLM-peer result needs a haircut.
  - A near-zero premium in ChronoBERT/ChronoGPT combined with a large non-twin gap means the advantage comes from capability, and gives practitioners a "PIT is cheap" result.

  ChronoBERT's authors found only a "modest" news-return premium (2502.21206). That is a warning that the effect may be small at 149M parameters. Hence the ChronoGPT and DatedGPT families and the event-level diagnostics, which have power even when average effects are small.

## Novelty delta
| | Task / text | Encoders compared | Separates capability from hindsight? | Peer criteria | Benchmarks | Future-peer / event diagnostic |
|---|---|---|---|---|---|---|
| He 2611.33458 | Return predictability (main); peers secondary; **news headlines** | RoBERTa, Llama-2, ChronoGPT-1999 (different architectures) | No: pre/post-cutoff windows and calibration; says cross-encoder comparisons "cannot distinguish" | Peer-mean R² of fundamentals and β; P/B network vs SIC-3 | SIC-3, NAICS-4, GICS-6 | No |
| ChronoBERT 2502.21206 | News → returns | Real-time chain vs 2024 vintage | Partly (twin comparison, no grid) | None | — | No |
| Kelly et al. 2607.11889 | Embedding portfolios (spanning test) | PIT vs full-sample | Twin-style, returns only | None | — | No |
| Cao et al. RAST 2025 | Peer identification by chat LLM | Prompted "as-of" | No (prompting only) | Peer-selection quality vs standard schemes | Standard peer schemes | No |
| Molinari et al. 2412.02605 / Wang et al. 2509.01590 | Filings/LLM similarity | One non-PIT model | No | Return correlation, pairs | SIC / return clusters | No |
| Reading or Remembering? 2611.21554 | FOMC text → GDP/CPI nowcasts; date-only memory probes | ChronoGPT/DatedGPT checkpoint ladder vs modern open models | Ladder attempted; intervals include zero (low power at macro sample sizes) | None | — | No |
| **This work** | **10-K Item 1 firm similarity** | **26 same-architecture vintages × 26 filing years (+ 2 more families)** | **Yes: vintage × year FE with a leak-distance profile, placebos** | **Return comovement, valuation error, fundamentals, stability** | **SIC-3, TNIC-style, yearly doc2vec, (TNIC/ETNIC [WRDS])** | **Yes: future peers, M&A counterparties, SIC changes; entity neutering** |

## Data
All links were checked 2026-12-12 with `curl -sIL` or the HF API.
- **EDGAR-CORPUS** (10-K sections incl. Item 1, 1993–2020), [huggingface.co/datasets/eloukas/edgar-corpus](https://huggingface.co/datasets/eloukas/edgar-corpus). Licence Apache-2.0; free. *Link checked 2026-12-12: OK.*
- **SEC EDGAR full index** for 2021–2026 10-Ks (Item 1 extraction with our own parser), filing dates and SIC from headers, plus merger filings. [sec.gov/Archives/edgar/full-index/](https://www.sec.gov/Archives/edgar/full-index/). US public domain; free; SEC fair-access rate limits (≤10 req/s, declared User-Agent). *Link checked 2026-12-12: OK.*
- **SEC Financial Statement Data Sets** and **XBRL frames API** (fundamentals for valuation and fundamental comovement, 2009+), [sec.gov/dera/data/financial-statement-data-sets](https://www.sec.gov/dera/data/financial-statement-data-sets) and `data.sec.gov/api/xbrl/frames/...`. Public domain. *Links checked 2026-12-12: OK (frames endpoint returned 200).*
- **SEC company_tickers.json** (current CIK↔ticker), [sec.gov/files/company_tickers.json](https://www.sec.gov/files/company_tickers.json). *Checked 2026-12-12: OK.* It covers current firms only; historical tickers come from 10-K cover pages and the EDGAR submissions API.
- **ChronoBERT / ChronoGPT vintages**, 26 each (1999–2024), [huggingface.co/manelalab](https://huggingface.co/manelalab). Licence MIT (HF metadata). *Checked 2026-12-12: OK; 78 repos listed, including chrono-bert-v1-19991231 … -20241231.*
- **DatedGPT vintages** 2013–2024 (base + instruct), [huggingface.co/datedgpt](https://huggingface.co/datedgpt). *Checked 2026-12-12 via HF API: OK (12 base checkpoints).* Licence not yet read.
- **Kelly et al. PIT LMs:** the paper says checkpoints are on HF, but an HF search on 2026-12-12 did not locate the repository. *Status: not confirmed; optional.*
- **Hoberg–Phillips Data Library** (TNIC 1989–2021, ETNIC 1989–2023), [hobergphillips.tuck.dartmouth.edu](https://hobergphillips.tuck.dartmouth.edu/) and [tnic_doc2vec.html](https://hobergphillips.tuck.dartmouth.edu/tnic_doc2vec.html). Free download; no licence stated; cite the papers. *Checked 2026-12-12: OK.* **Keyed by Compustat gvkey** (the readme says the CIK→gvkey map came from WRDS), so a direct comparison needs **[WRDS]**. Without WRDS, use our TNIC-style and doc2vec replicas on the same texts.
- **Stock returns.**
  - Free: [Stooq bulk daily data](https://stooq.com/db/h/) (*checked 2026-12-12: OK*). It lacks most delisted firms (survivorship).
  - Clean, survivorship-free: CRSP **[WRDS]**.
  - Mitigation: every comparison is *within* firm-year across vintages, so survivorship changes the sample but not the hindsight contrast. Report CRSP results if WRDS is confirmed.
- **Ken French Data Library** (market and industry factors for excess returns), [mba.tuck.dartmouth.edu/.../data_library.html](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html). *Checked 2026-12-12: OK.*
- **He's replication code** (for reproducing his peer metric on our data), [github.com/rootchunhe/news-embeddings](https://github.com/rootchunhe/news-embeddings). *Checked 2026-12-12: OK.*
- **GICS history** is not public and is not used.

## Experiments & evaluation
- **E1, replicate the headline (non-PIT).** Use a modern non-PIT embedding model and ChronoBERT-2024 on 2000–2020 filings against SIC-3 and the TNIC-style baseline on criteria 1–4. This should reproduce the "LLM > TNIC" pattern.
- **E2, the grid.** Compute Q(v,t) for all ChronoBERT cells, estimate α, β and h_d, and report the leak-distance profile ĥ_d with firm-cluster bootstrap CIs. Report the hindsight share of the E1 advantage.
- **E3, scale.** Repeat E2 for ChronoGPT (subset of vintages) and DatedGPT (2013–2024). Test whether ĥ grows with model size.
- **E4, mechanism.** Run future-peer proximity, M&A counterparties and SIC changes as event studies in leak distance. Add the entity-neutering ablation and heterogeneity by size and visibility.
- **E5, downstream consequence.** Run a standard peer-based use case two ways, once with leaky peers and once with PIT peers:
  - a "TNIC-style" industry momentum/return-spillover strategy (peer-return signal → next-month return);
  - comparables valuation.

  Report the Sharpe-ratio or error gap. Long-short is monthly, with 10 bp/side costs and turnover from criterion 4.
- **Statistics.**
  - Firm-cluster bootstrap (1,000 draws) over the whole grid.
  - Holm correction over the four criteria.
  - Equivalence tests (TOST) with a pre-stated smallest effect of interest: 10% of the E1 advantage. This makes a null result a real finding.
  - Pre-register the specification in the repo before running E2.
- **Leakage safeguards.**
  - Outcome windows start the day after filing.
  - Whitening and thresholds are fit within the filing-year cross-section only.
  - Doc2vec/TNIC baselines are trained on text available by year *t*.
  - The "PIT" vintage is the latest with cutoff < filing date. December cutoffs vs February–March filings are handled explicitly.
  - Ticker/CIK mapping uses filing-time data, not today's map.
- **Splits.** 2000–2007, 2008–2012, 2013–2019, 2020–2025, plus the post-2013 Common Crawl regime.

## Expected results & what would count as failure
- **Expected:**
  - ĥ_d > 0 and rising in *d* for return comovement and valuation, larger for ChronoGPT than ChronoBERT;
  - concentrated in large, visible firms;
  - largely removed by entity neutering;
  - a hindsight share of roughly 20–50% of the non-PIT advantage over TNIC-style peers [conjecture].
  - The real-time PIT encoder probably still beats SIC-3 but may not beat the TNIC-style baseline on comovement.
- **Failure** means the grid cannot separate capability from hindsight: the placebo *d < 0* coefficients are non-zero, or β_v is so collinear with *d* that CIs on ĥ cover everything. A tight null (TOST rejects effects above 10%) is *not* failure. It is a publishable "LLM peers are not hindsight" result, though a weaker paper.

## Risks & mitigations
- **Scoop by He or the ChronoBERT/Kelly groups.** He's v2 is already moving toward firm identity. *Mitigation:* post a preprint early (target ~April 2027) and emphasise the 10-K/TNIC framing and the grid design, which He explicitly says his design lacks.
- **Small effect at 149M parameters.** 2611.21554 could not resolve a ladder premium in macro nowcasting. *Mitigation:*
  - compute a minimum detectable effect (MDE) on the M2 pilot before committing; use the larger families, the event-level tests (more power), and equivalence testing.
- **Capability × year interaction breaks additivity**, for example because newer models understand cloud-era business language better. *Mitigation:*
  - the additivity test on *d ≤ 0* cells;
  - restricting to "old-language" firms (stable SIC);
  - sensitivity bounds.
- **Identifier and returns data without WRDS.** *Mitigation:* use CIK-keyed EDGAR throughout and Stooq returns, and accept survivorship in the sample with the within-firm-year argument. Flag the CRSP/TNIC results as [WRDS] robustness.
- **Item 1 extraction noise** (EDGAR-CORPUS stops at 2020). *Mitigation:* use the same parser for all years and a length/quality filter, and spot-check 200 filings.

## Compute & timeline
**Compute.** About 120k Item-1 documents (≈5k firms × 25 years) × 26 ChronoBERT vintages × about 4 chunks ≈ 12M forward passes of a 149M model, roughly 6–10 GPU-hours on one RTX 4090-class GPU in bf16 (estimate). ChronoGPT-1.6B on 9 vintages takes about 3–4 GPU-days. Similarity matrices are 5k × 5k per cell (cheap). Storage is about 50–100 GB of embeddings (fp16).

**Timeline** (start January 2027):
- **M1:** EDGAR pipeline (Item 1 for 2021–2026, filing dates, SIC history, merger filings); link the EDGAR-CORPUS years; Stooq/XBRL panels.
- **M2:** TNIC-style and doc2vec baselines; the E1 replication. **First result: the E1 table.**
- **M3:** ChronoBERT grid (E2); placebo and additivity tests; pre-registration committed before estimation.
- **M4:** ChronoGPT/DatedGPT (E3); entity neutering; future-peer diagnostic (E4).
- **M5:** E5 downstream; heterogeneity; robustness. Preprint draft; arXiv ~end of April 2027.
- **M6:** EMNLP 2027 ARR submission if results are strong (~late May, TBA). Release the PIT-Peers dataset.
- **M7–M8:** [WRDS] robustness if available; ICAIF 2027 submission (~early August, TBA).

## Skills to learn + reading list
Skills to learn:
- peer and comparables evaluation (Bhojraj-style);
- panel fixed effects and cluster bootstrap;
- EDGAR parsing;
- equivalence testing.

Reading list, in order:
1. Bhojraj, Lee & Oler, "What's My Line?" (JAR 2003): the evaluation protocol.
2. Hoberg & Phillips, "Text-Based Network Industries and Endogenous Product Differentiation" (JPE 2016): TNIC construction.
3. He, Lv, Manela & Wu, "Chronologically Consistent Large Language Models" (2502.21206; JFE 2026): the vintage chain.
4. Chun He, "The Information Content of News Embeddings" (2611.33458): especially §4.3, Tables 5 and 9, and §7.
5. Engelberg et al., "Lookahead Bias in Large Language Models: Measurement and Mitigation" (2612.05165).
6. Wu & Yang, look-ahead survey (2612.13003): the open questions.
7. Kelly, Malamud, Schwab & Xu, "Scaling PIT LMs" (2607.11889): economic evaluation of embeddings.
8. Molinari et al., SAE company similarity (2412.02605): the typical non-PIT LLM-similarity design.
9. Cao, Chen, Tucker & Wan, "Can generative AI help identify peer firms?" (RAST 2025).
10. Cameron & Miller's practitioner guide to cluster-robust inference [textbook-style; not cited in the paper unless verified].

## Scores
- **Novelty 3/5 (×2):** He 2611.33458 already shows cross-encoder, pre/post-cutoff peer-valuation differences, and vintage twins exist for returns. The new parts are the grid identification on 10-K similarity, TNIC-type baselines and the future-peer diagnostic. Novelty: medium.
- **Significance 3/5:** it changes how LLM-peer results should be read and gives a free PIT peer resource. It is a measurement paper, not a new method.
- **Feasibility 4/5 (×1.5):** all core data and models were confirmed public on 2026-12-12; inference only; one GPU suffices. CRSP/TNIC comparisons are [WRDS] robustness.
- **Venue fit 4/5:** a natural ICAIF paper; EMNLP Findings is plausible with a representation framing.
- **Risk 3/5:** risk of a near-null result at small model sizes and scoop risk from an active group; equivalence testing makes a null publishable.
- **Time to first result 4/5:** the E1 table is ~2 months away, and the first grid ~3 months.
- **Weighted total:** 3×2 + 3 + 4×1.5 + 4 + 3 + 4 = **26.0 / 37.5**.
