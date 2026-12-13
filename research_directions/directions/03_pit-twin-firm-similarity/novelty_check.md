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
