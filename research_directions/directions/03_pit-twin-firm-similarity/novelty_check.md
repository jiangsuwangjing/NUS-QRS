# Novelty check — pit-twin-firm-similarity

Date: 2026-12-12.

**Sources used:**
- arXiv: the API via `lit.py`, plus arxiv.org web search sorted by newest.
- OpenAlex.
- WebSearch (Google-style, plus SSRN- and arXiv-restricted searches).
- OpenAlex citation graph for traversal.
- Full text (arXiv HTML) of 2611.33458, 2608.29669, 2611.21554 and 2612.13003, for the passages quoted.

**Rate-limit caveat:** the arXiv *API* returned HTTP 429 all day (many parallel agents), so today's two API queries (N1, N2) did not run. arxiv.org's own search page worked and was used in their place (N11–N14).

## Search log
### From screening (pit-industry-embeddings.md, pit-twin-firm-similarity.md)
| # | Source | Query | Relevant hits |
|---|---|---|---|
| S1 | arXiv API (newest) | `("industry classification" OR "peer firms" OR "company similarity" OR "firm similarity") AND (embedding OR "language model" OR LLM OR "text-based")` | 2608.12594, 2607.15640, 2604.07956, 2509.01590, 2412.02605, 2407.18645, 2308.08031 (all non-PIT except 2607.15640, which splits a PIT "filing channel" from a look-ahead "knowledge channel" for supply-chain edges, not peers) |
| S2 | arXiv API | `("look-ahead" OR "point-in-time" OR "chronologically consistent" OR "temporal leakage") AND (industry OR peer OR similarity OR clustering) AND (embedding OR "language model")` | 0 |
| S3 | OpenAlex (2024+) | `industry classification large language model embeddings return comovement GICS SIC comparison` | Eshraghi & Vanneste SMJ 2026 (plus one ICAIF'26 peer-retrieval paper, see screening file) |
| S4 | WebSearch-SSRN | `industry classification LLM embeddings "look-ahead" OR "point-in-time" ... peer firms comovement TNIC` | Hoberg–Phillips ETNIC readme; 2308.08031 |
| S5 | arXiv API | `("look-ahead bias" OR hindsight OR "knowledge cutoff" ...) AND (embedding OR LLM) AND (firm OR company OR peer OR industry OR stock)` | 2612.05165, 2512.23847, 2502.21206, 2610.22745; none on similarity |
| S6 | arXiv API (newest) | `("look-ahead" OR "point-in-time" OR "chronologically consistent" ... ) AND LLM AND finance` | 2612.13003, 2612.05165, **2611.33458**, 2611.14325, 2609.30316, 2608.17223 |
| S7 | OpenAlex (2025-06+) | `look-ahead bias language model firm similarity peer firms industry classification embeddings pretraining cutoff` | SSRN 7751285 (= 2611.33458) |
| S8 | arXiv API | `("pretraining cutoff" OR ... OR "look-ahead") AND ("company similarity" OR "firm similarity" OR "peer firms" OR "industry classification" OR "comparable companies" OR "business description")` | **0 hits** |
| S9 | WebSearch (Google) | `"chronologically consistent" OR "point-in-time" language model "peer firms" OR competitor ... 10-K look-ahead 2026` | Kelly et al. 2607.11889; NoLBERT 2509.01110 |
| S10 | arXiv API (newest) | `(Hoberg OR TNIC OR "text-based network industry" OR "product similarity") AND (BERT OR LLM OR transformer OR embedding)` | 0 |

### New today (2026-12-12)
| # | Source | Query | Window | Hits | Relevant hits |
|---|---|---|---|---|---|
| N1 | arXiv API (newest) | `("vintage" OR "checkpoint" OR "point-in-time" OR "chronologically consistent") AND ("firm similarity" OR "peer firms" OR "industry classification" OR "product market" OR "10-K")` | all | — | **did not run (HTTP 429 twice)**; replaced by N11–N14 |
| N2 | arXiv API (newest) | `("look-ahead" OR lookahead OR "temporal contamination" OR memorization) AND (embedding OR embeddings OR representation) AND (firm OR stock OR company)` | all | — | **did not run (HTTP 429 twice)**; see N13 |
| N3 | OpenAlex | `look-ahead bias embeddings peer firms industry ChronoBERT 10-K business description similarity` | **from 2026-06-01** | 0 | — |
| N4 | OpenAlex | `look-ahead bias language model peer firms` | **from 2026-06-01** | 15,492 (top 15 read) | 2612.13003, 2612.05165, SSRN 7429342 (credit-risk look-ahead). None on peers. |
| N5 | OpenAlex | `firm similarity embeddings training cutoff` | **from 2026-06-01** | 2,439 (top 15) | SSRN 7751285 (He), Molinari ACL'25 industry track. Nothing new. |
| N6 | OpenAlex | `chronologically consistent language model industry` | from 2025-01-01 | 29,122 (top 15) | "Chronologic" 2609.23178 (general temporal LM, not finance). Noise otherwise. |
| N7 | WebSearch | `look-ahead bias LLM embeddings peer firms "firm similarity" 10-K vintage checkpoints 2026` | — | 10 | NoLBERT, 2604.19476, 2512.23847, Sarkar–Vafa. No vintage-on-peers paper. |
| N8 | WebSearch | `"chronologically consistent" OR "point-in-time" language model peer firms industry classification look-ahead December 2026` | recent | 10 | NBER w35247 (Kelly et al.), Look-Ahead-Bench 2601.13770. None on peers. |
| N9 | WebSearch | `site:arxiv.org hindsight bias language model embeddings company similarity industry peers pretraining cutoff` | — | 10 | **2608.29669 (Gawronsky & Huang)**, which uses 8 ChronoBERT checkpoints on news-based peers; HindsightBench 2607.18867 |
| N10 | WebSearch | `site:papers.ssrn.com ChronoBERT peers OR "industry classification" OR "product similarity" look-ahead 10-K embeddings 2026` | — | 10 (no SSRN pages returned) | 2604.19476, 2412.02605, 2308.08031. Nothing new. |
| N11 | arxiv.org search (newest first) | `ChronoBERT` | **newest; both hits ≤ 6 months except the original** | 2 | **NoLBERT-Calls 2611.19849** (PIT earnings calls), 2502.21206 |
| N12 | arxiv.org search (newest first) | `point-in-time language model peer` | newest 50 (Mar–Nov 2026) | 22 | 0 relevant |
| N13 | arxiv.org search (newest first) | `look-ahead bias embeddings firm` | newest | 1 | 2611.33458 only |
| N14 | arxiv.org search (newest first) | `industry classification language model` | **newest 50 ≈ Mar–Dec 2026** | 314 | MONETA 2604.07956 (known). No PIT or hindsight peer paper. |

Last-6-month-restricted queries: N3, N4, N5 (OpenAlex from 2026-06-01) and N11–N14 (newest-first; the relevant window is entirely 2026-H2).

## Citation traversal (2 closest)
1. **He, 2611.33458.**
   - **Backward (43 refs, OpenAlex, re-run today):**
     - Hoberg–Phillips RFS 2010.
     - Look-ahead papers: Sarkar–Vafa, Dated Data, Glasserman–Lin, Levy JAR 2026, Gao–Jiang–Yan, Entity Neutering, "The Memorization Problem", "AI's predictable memory".
     - DKPT w35093; Kelly et al. w35247; ChronoBERT JFE 2026; Asset Embeddings; Economic Representations; Global Business Networks.
     - None measures hindsight in firm similarity with a vintage chain.
   - **Forward:** 0 (posted 24 Nov 2026).
2. **Gawronsky & Huang, 2608.29669.**
   - **Backward (23 refs, OpenAlex; indexed under an earlier title, "Wasserstein-Barycentric Interaction Fields for Spatial Factor Models"):**
     - Spatial econometrics; Qwen3/BGE embeddings; Matryoshka; news-implied linkages; the authors' own SSRN papers.
     - No look-ahead or PIT literature in the indexed list.
   - **Forward (1):** "Information Games: Strategic Crowding and Firm Repositioning in Language-Model Space" (SSRN 7692545, same authors), title only.
3. **Also checked:**
   - 2611.21554 (checkpoint ladder): forward 0.
   - Kelly et al. 2607.11889 forward (7) and all 126 ChronoBERT citers, from screening: 0 peer/industry hits at that time. 2608.29669 was not caught then because it cites ChronoBERT only in a robustness section, and OpenAlex's reference list for it omits ChronoBERT.

## Closest papers vs this work
| | He 2611.33458 | Gawronsky & Huang 2608.29669 | Reading or Remembering? 2611.21554 | ChronoBERT 2502.21206 | Cao et al. RAST 2025 | **This work** |
|---|---|---|---|---|---|---|
| Text | News headlines | News articles (100 large caps, 2018–22) | FOMC statements/minutes | News | LLM knowledge (prompted) | **10-K Item 1, ≈5k firms/yr, 2000–2025** |
| Target | Return predictability; peers secondary | Peer map → spatial factor model | GDP/CPI nowcasts | News → returns | Peer identification | **Peer quality (comovement, valuation, fundamentals, stability)** |
| Vintage design | 3 different architectures | 8 ChronoBERT checkpoints as robustness | Checkpoint ladder | Real-time chain vs 2024 | None (as-of prompt) | **26 vintages × 26 filing years, plus 2 more families** |
| Identifies hindsight vs capability? | No (says so) | No ("do not identify a causal leakage effect") | Tried; CIs include zero | Partly (twin) | No | **Yes: vintage + year FE, leak-distance profile, placebos** |
| Industry benchmarks | SIC-3/NAICS-4/GICS-6 | Pairwise / equal-weight peers | — | — | Standard schemes | **SIC-3, TNIC-style, yearly doc2vec (TNIC/ETNIC [WRDS])** |
| Event diagnostics | No | No | Date-only memory probes | No | No | **Future peers, M&A counterparties, SIC changes, entity neutering** |

## Verdict: NOVEL — novelty: medium
**What is new:**
- No paper identifies the hindsight premium in firm similarity separately from capability growth with a same-architecture vintage × filing-year design.
- No paper does this on 10-K text against TNIC-type baselines.
- No paper tests whether leaky encoders move firms toward their *future* peers or merger counterparties.

**What erodes the delta:**
- (a) The twin/ladder method exists for returns (2502.21206, DKPT) and macro (2611.21554).
- (b) He 2611.33458 already shows memory inflating LLM firm-identity signal and reports peer-valuation rows per encoder.
- (c) 2607.15640 already separates "filing" from "knowledge" channels for LLM-extracted supply-chain edges, with one model and no vintage grid.
- (d) **New today:** 2608.29669 already runs ChronoBERT checkpoints through a news-based peer construction as a robustness check. "PIT vintages on peers" is therefore no longer untouched, though nobody has decomposed or identified the effect.

**Note for the lead:** `proposal.md` says, under Gap, "Firm-similarity papers with LLMs are all non-PIT" and "PIT encoder papers do not touch peers". These should get a one-line caveat citing 2608.29669. Its citations are otherwise correct.

**Scoop risk:** medium-high. He (v2 already) and Gawronsky & Huang (three versions in three months, plus a follow-up SSRN paper) are both active nearby.

## Phase 7 citation audit
(2026-12-13, cloud session.) Every arXiv id and DOI in proposal.md, related_work.md, novelty_check.md, review.md and references.bib was run through `lit.py verify` in batches (arXiv API, which answered today; Crossref for DOIs). Claims the proposal rests on were re-read in the arXiv HTML (`lit.py text` or the `arxiv.org/html/<id>` page). Data hosts (sec.gov, huggingface.co, hobergphillips, stooq, GitHub) are blocked by this sandbox's proxy (HTTP 403), so the local "links checked 2026-12-12" notes are kept, as the run rules require.

| id | status | fix |
|---|---|---|
| 2306.10649, 2308.08031, 2403.12958, 2407.18645, 2502.21206, 2512.23847, 2601.13770, 2603.11838, 2604.07956, 2604.19476, 2607.11889, 2607.15640, 2607.18867, 2608.12594, 2608.17223, 2608.29669, 2609.23178, 2609.30316, 2610.22745, 2611.02960, 2611.06808, 2611.14325, 2611.19849, 2611.33458, 2611.36771, 2612.02996, 2612.03106, 2612.05165, 2612.13003 | OK (`lit.py verify`); title, authors, year match bib and text; venues from arXiv comments confirmed (CompanyKG IEEE Trans. Big Data, MONETA ACL 2026, Xue et al. EMNLP 2026, PALM ICAIF'26 workshop, Brini IEEE BigData'26 workshop) | none |
| 2611.21554 | OK; authors are Arunkumar V, Gangadharan G. R., S. Senthilkumar | related_work #3 author string corrected (bib was right) |
| 2509.01110 (NoLBERT) | OK; arXiv journal_ref "NeurIPS 2025 (GenAI in Finance)"; full text: pretrained only on 1976–1995 text, patent application | venue added to related_work #9 and bib; "web snippet, not read" replaced by the checked description |
| 2412.02605 | OK; OpenAlex links doi:10.18653/v1/2025.acl-industry.73, verified with `lit.py verify` (ACL 2025 Industry Track) | DOI added to related_work #30 and bib note |
| 2509.01590 | OK; abstract: price-based clusters beat both GICS and LLM-news clusters (RMSE −15.9% / −14.7%); backtest after the Sept 2021 cutoff | **proposal claim corrected**: it was cited as showing LLM embeddings "find better peers than SIC or TNIC"; related_work #31 description corrected |
| 2611.33458 (He) | OK; quote "Comparisons across encoders alone cannot distinguish these effects" confirmed in v1 and v2 HTML; Table 5 = peer R² vs SIC-3/NAICS-4/GICS-6 (mixed: RoBERTa peers better on OI/Assets, worse on ΔSales and betas); Table 9 = per-encoder firm-identity P/B R² | **proposal corrected**: "one P/B peer row per encoder" → "peer R² vs SIC-3 (Table 5) and a P/B R² row per encoder (Table 9)" in Gap and Novelty delta; "(He, Table 5)" → "(cf. He, Table 5)" because He uses year-end OI/Assets, not t+1 ROA; related_work #1 corrected |
| Proposal motivation: "Several papers report that LLM embeddings find better peers than SIC or Hoberg–Phillips TNIC (2308.08031, 2412.02605, 2509.01590, 2611.33458; Breitung & Müller)" | **claim not supported as worded**: 2308.08031 reproduces GICS; 2412.02605 beats SIC; He is mixed; 2509.01590 finds price clusters beat LLM clusters; Breitung–Müller's abstract has no TNIC comparison; no cited paper benchmarks LLM peers against TNIC | sentence rewritten ("reproduce or beat SIC/GICS on some criteria … though price clusters (2509.01590) and financial-statement comps (2612.05014) beat them"); "LLM peers beat TNIC" removed from the pitch and the Significance score line |
| 2502.21206 (ChronoBERT) | OK; checked: 149M, 1,024 tokens, December cutoffs, incremental training on 65B tokens 2000–2024, Common Crawl added from 2013, 525B tokens for the 2024 vintage, GLUE 85.54, "modest" premium | none (supports Timing, the 2012→2013 robustness check and the review's numbers) |
| 2603.11838 (DatedGPT) | OK; twelve 1.3B models, each from scratch on ~100B tokens, 2013–2024, sequence length 2,048 | none |
| 2611.14325 (Brini) | OK; +0.0090 recall@1 (chained 2024), +0.0065 (ChronoBERT+FT), replay control, "50 most similar earlier calls", Capital IQ via WRDS all confirmed | none |
| 2612.03106, 2611.21554, 2608.29669, 2612.13003, 2611.06808 | OK; quoted phrases ("appear repeatedly…", "all include zero", "eight published ChronoBERT checkpoints", "do not identify a causal leakage effect", "do not reliably prevent", "leaving accuracy unchanged") found in the HTML | none |
| 2602.17234 (review R7) | OK: *All Leaks Count, Some Count More…*, Zhang, Chen & Stadie, 2026; no venue in the arXiv record | review.md R7 annotated with the title; EMNLP'26 Findings stays [unverified]; search log only, not evidence |
| 10.1002/smj.70106, 10.1007/s11142-025-09892-6, 10.1016/j.jfineco.2025.104007, 10.1016/j.jfineco.2026.104374, 10.1046/j.1475-679X.2003.00122.x, 10.1086/688176, 10.1093/rfs/hhq053, 10.1111/1475-679x.70058, 10.1287/mnsc.2024.06516, 10.2139/ssrn.4754678, 10.2139/ssrn.5182756, 10.2139/ssrn.7429342, 10.2139/ssrn.7692545, 10.2139/ssrn.7751285, 10.2139/ssrn.7774249, 10.3386/w35093, 10.3905/jfds.2023.1.143 | OK (Crossref); title, authors, year, journal match | none |
| 10.3386/w35247 | OK (Crossref); NBER title is the short form "Scaling Point-in-Time Language Models" | bib note records the shorter NBER title |
| 10.1145/3858063.3858838 (review R1) | OK (Crossref): Henao, ICAIF 2026 | review.md R1 annotated "Crossref-verified" |
| Breitung & Müller masking claim | OK; OpenAlex abstract: "masking firm-specific details can mitigate look-ahead bias" | none |
| Peng (2025) working paper (review R9) | not citable (PDF 404); already [unverified] | none; not cited |
| Data URLs (EDGAR-CORPUS, SEC full index, XBRL/FSDS, manelalab, datedgpt, Hoberg–Phillips, Stooq, He's GitHub) | not reachable from this sandbox (proxy 403) | local 2026-12-12 checks kept; Data now states that non-[WRDS] sources are free |
| 2612.05014 (new) | OK: Jiang, Johnson & O'Cofaigh, Dec 2026 | added to proposal (motivation, Gap), related_work #46, bib |
| 2609.20554 + 10.2139/ssrn.7486919 (new, same paper) | OK: Chen, Chen, Chen, Huang & Zhang, Sept 2026 | added to proposal (Gap), related_work #47, bib |
| 2610.37631, 2608.01322, 2606.18192, 2608.02985, 2610.12207, 2608.09089, 2607.09921, 2609.23916, 2611.22177, 2611.19530, 2611.18934, 2611.12966, 2612.11667, 2609.02900, 2608.07400 (new) | OK (`lit.py verify`) | search log only (P1–P8, C5 below); not in bib, not used as evidence |

**Counts:** 53 ids checked (34 arXiv, 19 DOIs), plus 1 linked DOI (ACL) and 18 new ids (17 arXiv, 1 SSRN) verified; 8 data URLs not reachable here. **0 failed, 0 removed.** **9 fixed**: 3 unsupported or mis-stated claims in the proposal (the motivation sentence and pitch, He's P/B row, He Table 5 attribution); 4 metadata fixes (NoLBERT venue, Molinari DOI/venue, 2611.21554 authors, Kelly NBER title); 2 descriptions (2509.01590 in related_work, 2602.17234 title in review.md). Two internal cross-references in related_work (#8 "family C", #14 "E4") were also brought in line with the revised proposal. references.bib now has 48 entries and covers every arXiv id and DOI cited in proposal.md and related_work.md (checked by script); ids that occur only in search logs are not in the bib.

## Phase 7 novelty re-check
Window: 2026-06-13 → 2026-12-13. The arXiv API answered today, so all arXiv queries ran through `lit.py arxiv … sort=submittedDate` (newest first); only ids ≥ 2606.13 count as in-window.

| # | source | query | hits (in window) | relevant |
|---|---|---|---|---|
| P1 | arXiv API, by date | `(look-ahead OR lookahead OR hindsight OR "point-in-time") AND (peer OR peers OR "firm similarity" OR "company similarity" OR "industry classification")` | 31 (12) | 2607.15640 (known); rest off-topic (peer review, RL hindsight) |
| P2 | arXiv API, by date | `(ChronoBERT OR ChronoGPT OR DatedGPT OR "chronologically consistent" OR vintage OR vintages) AND (firm OR firms OR company OR peer OR embedding)` | 10 (4) | 2611.14325 (known); 2610.12207 SciTBERT (PIT science LMs, no finance); 2608.09089 (LLM disclosure networks for tail risk, no hindsight test) |
| P3 | arXiv API, by date | `(look-ahead OR lookahead OR "temporal leakage" OR "temporal contamination" OR memorization OR "knowledge cutoff") AND (embedding OR embeddings OR representation) AND (firm OR firms OR company OR stock OR stocks)` | 9 (3) | 2611.33458 (known) only |
| P4 | arXiv API, by date | `("10-K" OR "business description(s)" OR "annual report") AND (embedding(s) OR "language model") AND (similarity OR peer(s) OR industry OR competitor)` | 26 (4) | 2608.01322 (LLM similarity of 10-K Item 7 for shadow-trading peers around 30 M&A events; no look-ahead test; null result) |
| P5 | arXiv API, by date | two variants with `abs:`/`cat:` filters | — | malformed (top-level OR returned all new papers); replaced by P5c |
| P5c | arXiv API, by date | `"peer firms" OR "company similarity" OR "firm similarity" OR "comparable firms" OR "peer identification"` | 21 (6) | **2612.05014** (new, see below); 2608.12594 (known); 2608.01322; 2609.02900, 2608.07400 off-topic |
| P6 | arXiv API, by date | `(merger(s) OR acquisition OR "M&A") AND (embedding(s) OR "language model" OR LLM) AND (look-ahead OR lookahead OR hindsight OR "knowledge cutoff" OR leakage OR memorization)` | 111 (40 read) | 2608.17223 (known); 2607.09921 (merger-arbitrage forecasting with hindsight-guided traces; generation side); 2609.23916 (time-incremental continued pretraining; general ML) |
| P7 | arXiv API, by date | `abs:("look-ahead bias" OR "lookahead bias" OR look-ahead OR "point-in-time") AND abs:(LLM OR "language model(s)" OR encoder OR embeddings)` | 378 (newest 40 read) | known: 2612.13003, 2612.05165, 2611.33458, 2611.19849, 2611.14325; new: 2610.37631 (PIT model families used to track knowledge acquisition, AACL 2026; no finance or similarity); trading-agent and backtest audits (2611.22177, 2611.19530, 2611.18934, 2611.12966); none on similarity |
| P8 | arXiv API, by date | `("knowledge cutoff" OR "pretraining cutoff" OR "training cutoff") AND (finance OR financial OR firm OR stock)` | 24 (9) | **2609.20554** (new, see below); 2606.18192 (Stanford EDGAR Filings Dataset, 152B-token pretraining corpus: a reason modern LMs have read later 10-Ks; not a threat); 2612.03106 (known) |
| O1 | OpenAlex, from 2026-06-13 | look-ahead bias embeddings peer firms industry similarity point-in-time | 471 (top 20 read) | 2612.05014 (new); He SSRN 7751285, 2607.15640, ICAIF'26 Henao (known) |
| C1 | `lit.py cites` (OpenAlex) | Brini 2611.14325 | 0 (Semantic Scholar also 0) | none |
| C2 | `lit.py cites` (OpenAlex) | He 2611.33458 and SSRN 7751285 | 0 and 0 (Semantic Scholar 429) | none |
| C3 | `lit.py cites` | Gawronsky & Huang 2608.29669 | 1 | SSRN 7692545 (known) |
| C4 | `lit.py cites` | Breitung & Müller JFE 2025, all 52 titles screened | 52 | He SSRN 7751285 (known); 2611.02960 (known); competitor-relation, knowledge-graph and network papers; none tests look-ahead in peer similarity |
| C5 | `lit.py cites` | ChronoBERT 2502.21206, newest 40 of 127 | 40 | known papers plus SSRN 7486919 (= 2609.20554) and 2608.02985 (LLM backtest leakage, TMLR); none on peers |

**New papers (both verified, both now cited):**
- **Jiang, Johnson & O'Cofaigh, 2612.05014.** A financial-statement transformer picks valuation comps that explain 62–81% of log multiples, against 15–33% for industry and TNIC/ETNIC comps; frontier LLMs, run on a 2025 sample that precedes their cutoffs, reach only 25–29%, and name 82–87% of firms from anonymised financial statements. It does not measure hindsight in representations and has no vintages. It matters twice: text-based peers have a low valuation ceiling (so our valuation criterion should be read relative to it, and the proposal no longer says LLM peers simply beat classifications), and anonymisation does not stop identification (a reason to *test* Breitung–Müller masking with B_mask).
- **Chen et al., 2609.20554 (also SSRN 7486919).** Annual vintages of financial time-series foundation models, with rolling-vintage and fixed-vintage-across-cutoff designs and an equal-length pre-origin update as a training-length control. Post-origin training mostly *lowers* accuracy. It is a vintage-comparison precedent on numerical series, so it erodes our secondary vintage × year grid, not the event-level design on text peers.

**Verdict: no paper substantially does this direction.** Nothing in the window tests whether an encoder vintage moves firm pairs toward future peers, merger partners or SIC groups at the year its training text covers the event, on 10-K text or any other, and nothing bridges such a test to modern embedders with and without masking. Forward citations of the two closest papers (Brini, He) are empty. Novelty stays **medium for ICAIF, low-medium for EMNLP** (as in review.md). The 2026-12-12 verdict above predates the revision: its first "what is new" bullet (capability vs hindsight separation) is superseded by Brini's replay control, and the current comparison is the proposal's Novelty delta table. The "note for the lead" above (cite 2608.29669 under Gap) was resolved in the revision. No score change.

## Phase 7 format check
METHOD.md numbers the acceptance criteria as below; the Phase 7 brief calls the review/Author-response check "criterion 2". Both are checked (rows 2 and 6).

| # | criterion | result | reason |
|---|---|---|---|
| 1 | Template headings, ≤2,800 words, Scores with weighted total | **pass** | title, One-line pitch, Area(s), Contribution type, Target venues and all 12 `##` headings present; 2,800 words by `wc -w` after Phase 7 edits (trimmed to absorb the corrections); 2.5×2 + 3 + 3×1.5 + 4 + 2.5 + 3 = 22.0/37.5 checks |
| 2 | ≥15 verified annotated papers incl. closest 3–5 | **pass** | 47 annotated entries, all verified in Phase 7; closest (Brini #11, He #1, Gawronsky & Huang #2, 2611.21554 #3, Breitung & Müller #44) present |
| 3 | ≥8 queries, ≥3 sources, ≥2 last-6-months, traversal on 2 closest, table, verdict | **pass** | S1–S10, N1–N14, R1–R13, P1–P8 and O1 over arXiv, OpenAlex, Semantic Scholar and WebSearch; ≥12 window-restricted; forward/backward traversal on He and Gawronsky & Huang (Phase 4) and forward on Brini and He (Phase 7); comparison table and verdict present |
| 4 | Datasets exist, opened, cost and licence stated, WRDS flagged | **fail (minor, open item)** | all links opened in the local run 2026-12-12 (not reachable from this sandbox); cost now stated ("Non-[WRDS] sources are free"); [WRDS] flagged for TNIC/ETNIC, Hoberg–Phillips, CRSP; licences stated for EDGAR-CORPUS (Apache-2.0), SEC (public domain), ChronoBERT (MIT), but the **DatedGPT checkpoint licence is still "not yet read"** (the paper is CC BY 4.0, which says nothing about the weights), and no terms are given for the Hoberg–Phillips library or He's code. Fix: read the HF model card and repo licence in a local run (hosts blocked here) |
| 5 | Every citation passes; no [unverified] used as evidence | **pass** | 0 failures; 3 unsupported or mis-stated proposal claims corrected; remaining [unverified] items (Peng 2025 WP, the 2602.17234 venue) sit in review search logs only |
| 6 | Fresh review with Author response addressing every required change | **pass** | review.md has "## Author response"; required changes 1 (1a–1d plus replay), 2 (2a–2d plus NoLBERT) and 3 (3a–3e) each answered point by point, and the proposal reflects them (d ≤ −1 reference, event-jump primary, grid with APC caveat and bounds, five pre-registered primaries, Brini and Breitung–Müller in Gap, masking baseline, bridging test, first-filed XBRL criteria, attrition, Stooq dropped, compute re-budgeted, ICAIF main) |
| 7 | Timeline to a 2027 submittable result on one consumer GPU | **pass** | M1 = Jan 2027 → first result (J_MA, J_FP) at M3 → preprint M6 (~June) → ICAIF 2027 (~early August) at M7; all encoders run on one RTX 4090-class GPU (~8 GPU-days estimated) |
