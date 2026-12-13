# Hindsight in the Peer Set: Event-Level Tests of Look-Ahead in LLM Firm Similarity with Vintage-Twin Encoders

**One-line pitch:** Encode every 10-K business description (2000–2026) with 26 yearly ChronoBERT vintages and test whether a vintage moves a firm toward its *future* peers, merger partners or new SIC group exactly when its training text first covers that event; staggered event years identify hindsight without an additive capability model. Run before vs after a modern embedder's cutoff, with and without Breitung–Müller masking, the same test measures how much of the LLM-peer advantage is look-ahead; survivorship-free XBRL criteria price it.

**Area(s):** Industry and firm analysis (primary); NLP/LLMs, temporal validity (secondary).
**Contribution type:** (f) measurement result; (d) evaluation protocol plus a released PIT peer dataset; (g) bridge between Bhojraj-style peer criteria and LM temporal-validity methods.

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027 (main):** 2027 TBA, expect ~early August (2026: August 2, extended to August 9, per a mailing-list announcement).
- **EMNLP 2027 via ARR, only if the representation result is strong:** 2027 TBA, ~late May (2026: May 25; ARR page checked 2026-12-12). ACL 2027 (ARR January 4, 2027) is too early.
- **CIKM 2027 applied/short (alternative):** 2027 TBA (2026: May 23 / June 6).

## Problem & motivation
**Finance.** Peer groups feed industry controls, comparables valuation and relative-value trading. LLM-embedding peers reproduce or beat SIC/GICS on some criteria (2308.08031, 2412.02605, 2611.33458) and drive networks that predict M&A targets (Breitung & Müller, JFE 2025), though price clusters (2509.01590) and financial-statement comps (2612.05014) beat them. Those encoders read text written after the test years: a 2024 model reading a 2005 10-K may "know" the firm later merged with a rival or switched industry. As-of prompting does not fix this (2612.13003; 2611.06808).

**ML.** Look-ahead work mostly studies generations or return forecasts. Firm similarity tests what leaks into *representations*, against a dated target: who becomes whose peer or merger partner, and when. ChronoBERT's vintages are each continued from the previous one on one more year of text (2502.21206), so "the first vintage that read about an event" varies across firm pairs within one filing year.

## Gap in the literature
- **Brini, 2611.14325 (IEEE BigData 2026 LLM-for-Finance workshop; full text read)** is the closest ML paper.
  - Brini trains chained and from-scratch call-encoder vintages (2010–2024, Capital IQ via WRDS) and fine-tunes ChronoBERT. His **look-ahead premium** is "the change in a score when a later vintage replaces the one available at the time", measured on within-call retrieval (embedding similarity) and on a forecast from "the 50 most similar earlier calls of other firms".
  - A **replay control** (equal tokens of already-read text) attributes the chained gain to later text. Premia are small: about +0.009 recall@1 (chained 2024 vintage) and +0.0065 (ChronoBERT with fine-tuning); none for from-scratch vintages or return forecasts.
  - *What remains:* his premium is an aggregate gap that does not show *which* firm relations leak; the paper has no 10-K peers, peer criteria, modern non-PIT embedder or masking test. Replay needs the training corpus, which ChronoBERT's checkpoints lack.
- **Breitung & Müller, *Global Business Networks* (JFE 2025; abstract read).** GPT-3-generated business descriptions of 63,000 firms are embedded into time-varying networks that drive lead–lag returns and *predict M&A targets*. They argue that masking firm-specific details mitigates look-ahead, yet LLMs name 82–87% of firms from anonymised financials (2612.05014). Our masked vs unmasked, pre vs post-cutoff M&A diagnostic tests that claim.
- **He, 2611.33458 (full text read).** News-headline embeddings from RoBERTa, Llama-2 and ChronoGPT-1999; firm identity carries pretraining memory; peer R² vs SIC-3 (Table 5) and a P/B R² row per encoder (Table 9). Cross-encoder comparisons "cannot distinguish these effects"; no 10-K text, TNIC, events or vintage chain.
- **Other vintage comparisons:** news→returns ("modest" premium, 2502.21206); an FOMC checkpoint ladder with intervals that "all include zero" (2611.21554); a non-causal ChronoBERT robustness check on news peers for 100 firms (2608.29669); forecasting-model vintages whose post-origin training mostly *lowers* accuracy (2609.20554).
- **Prior on size.** Levy & Merchant (2612.03106) find memorisation fades only slowly with data per parameter, and repeated themes such as major events stay memorised. ChronoBERT (149M, ~2.6B new tokens a year) has a near-zero prior for obscure detail but not for widely reported mergers.
- **LLM firm-similarity papers are non-PIT** (2308.08031; 2412.02605; 2509.01590; 2604.19476) or prompt "as of" (Cao et al., RAST 2025).

**Missing:** event-level identification of hindsight in 10-K firm similarity, carried to modern embedders and masking, with survivorship-free peer-quality consequences.

## Proposed approach
**Timing.** Firm *i*'s fiscal-*t* 10-K is filed on *f(i,t)* in calendar year *y*; the text is Item 1. Vintage *v* read text to 31 December *v*; leak distance *d = v − y*. **Only d ≤ −1 is leak-free.** A d = 0 vintage has read ~9 months past a March filing, so d = 0 is leaky (reported by filing month, never a reference).

**Encoders and baselines.**
- **Family A (main):** ChronoBERT 1999–2024 (149M parameters, 1,024-token context, chained).
- **DatedGPT (replication):** 2013–2024 (1.3B; each vintage from scratch on ~100B tokens, 2603.11838). Its capability path differs from a chain's, so agreement at equal *d* is a partial check. ChronoGPT is dropped (1–3 GPU-weeks).
- **Modern reference:** one open embedder with a documented backbone cutoff *c*, preferably ≤ 2022 for more post-cutoff event years (pre-registered). NoLBERT (2509.01110) as a single-vintage PIT reference.
- **Baselines:** SIC-3 from each filing's header; TNIC-style word-vector cosine on the same texts; yearly doc2vec (ETNIC replica); official TNIC/ETNIC [WRDS].
- **Masking baseline:** Breitung–Müller-style masking of names, subsidiaries, brands, tickers, people and addresses (EDGAR names plus NER) before encoding with the modern embedder and ChronoBERT-2024.

**Similarity.** First 8 chunks of Item 1 (full length on a 10% check sample), mean-pooled; centred and whitened within each (encoder, filing-year) cross-section; pairs scored by cosine minus the two firms' median cosines (He; Hoberg–Phillips). Peers *P_v(i,t)*: top 10, or a threshold matching SIC-3's pair count.

**Primary identification: staggered event jumps.** Let *r_v(i,j,y)* be *j*'s similarity-rank percentile in *i*'s year-*y* list under vintage *v*. Events occur in year *e = y + k*, k = 1…5:
- **Future peer:** *j* enters *i*'s TNIC-style (encoder-free) peer set at *y+k*, not a peer at *y*.
- **M&A counterparty:** *i* and *j* announce a deal (EDGAR DEFM14A, SC TO-T, S-4, 8-K Items 1.01/2.01; counterparty linked to a CIK).
- **SIC change:** *i* moves to *j*'s SIC-3, read from each filing's own header (the submissions API gives only current SIC).

Hindsight predicts a jump in *r_v* at *v = e*, i.e. at exactly *d = k*. Matched controls (no event; same *i*, *y* and decile of the PIT rank *r_{y−1}*) share any capability change, which is differenced out within each (*v, y*) cell; because *e* is staggered across pairs, the jump is separated from the smooth leak-distance profile:

  r_v = μ_pair + λ_{v,y,stratum} + Σ_{m=−4}^{+4} γ_m · 1[v − e = m] · Event + u,

with m ≤ −1 pooled as reference and two-way clustering by *i* and *j*. Placebo: γ_{−4..−2} = 0. Late-year events show only at v = e + 1, so the scalar pools m = 0, 1. Robustness: drop the 2012→2013 transition (Common Crawl added).

**Positive control (replay-style).** Replay is impossible with released checkpoints, so we plant a known leak. For vintages 2008, 2014 and 2018, continue ChronoBERT-*v* by MLM on (a) Item 1 texts from *v+1…v+3* or (b) equal tokens of Item 1 text dated ≤ *v*. The diagnostic must detect (a) − (b); otherwise a natural-vintage null is uninformative.

**Bridging test.** For modern model *M*, Δ_M = (r_M − r_PIT) for event pairs minus matched controls, with PIT = vintage *y − 1*. **B = Δ_M(e ≤ c − 1) − Δ_M(e ≥ c + 1)**, matched on *k*; the ±1-year donut allows for effective cutoffs that differ from stated ones (2403.12958). B_mask repeats B after masking; Breitung–Müller predict B_mask ≈ 0. Family A bounds hindsight only *within* the PIT family; B speaks to modern embedders.

**Secondary: the vintage × year grid.** Q_c(v,t) = α_t + β_v + Σ_{d≥0} h_d · 1[v − y = d] + ε, reference d ≤ −1. **APC caveat:** β_2024 rests only on 2025–26 filings and β_2023 on 2024–26, so h_d for old documents × new vintages is extrapolated through untestable additivity, and the plausible violation (later vintages read later-era language better) loads onto h_d. **Bounds:** (i) a breakdown value, the multiple M̄ of the largest v × y drift slope on d ≤ −1 cells at which H_c's interval covers zero; (ii) an old-language subsample (stable SIC-2); (iii) ChronoBERT vs DatedGPT at equal d.

**Outcome criteria (survivorship-robust, no WRDS).** EDGAR keeps filings of later-delisted firms, so the event diagnostics are survivorship-free. Peer criteria use XBRL (filing years 2010+, full coverage from 2012):
1. *Valuation (primary):* absolute log error of *i*'s float-to-book and float-to-sales multiples predicted by the peer median. Market value is cover-page public float (dei:EntityPublicFloat), so no prices are needed [coverage to be checked in M1].
2. *Fundamentals (primary):* cross-sectional R² of *i*'s ΔSales and ROA in fiscal *t+1* on peer means (cf. He, Table 5).
3. *Stability (exploratory):* Jaccard overlap of *P_v(i,t)* and *P_v(i,t+1)*.

Every fact, for *i* and peers, is the **first-filed** value for the fiscal year ending within 12 months of *f(i,t)*, with filed date ≤ τ = *f(i,t)* + 15 months (companyfacts `filed`); later restatements are ignored. **Peer attrition** (share of *P_v(i,t)* with no qualifying filing by τ) is reported by *v* and *d*, with trimming bounds on H_c; a rise with *d* is itself a hindsight signature. CRSP return comovement and E5 trading are **[WRDS]-conditional robustness**; Stooq is dropped (see Data).

**Pre-registered primary estimands** (Family A; Holm over these five; the rest exploratory with Benjamini–Hochberg): J_FP, J_MA, J_SIC = (γ_0 + γ_1)/2 pooled over k; H_val, H_fund = mean ĥ_d over d ∈ [3,10] with breakdown values. Absolute SESOIs: 1 rank-percentile point (J), 0.01 mean absolute log error (H_val), 0.005 R² (H_fund). B and B_mask are the secondary pair.

**Deliverable.** **PIT-Peers**: leak-free top-50 peer lists per firm-year 2000–2026 (CIK-keyed, filing-date-stamped), event-pair files and code.

## Why this should work
- **Mechanism.** Item 1 names products, customers and competitors, which later text ties to pivots, mergers and reclassifications; firm identity carries pretraining memory (He) and headline events stay memorised (Levy & Merchant).
- **A staggered jump is hard to fake.** Capability is shared by controls in each (*v, y*) cell; a jump at exactly v = e, with e varying across pairs, is not.
- **The positive control calibrates power** before a null is read (cf. 2611.21554).

## Novelty delta
| | Text / task | Encoders | Hindsight vs capability | Peer criteria | Event / masking test |
|---|---|---|---|---|---|
| He 2611.33458 | News; returns, peers secondary | RoBERTa, Llama-2, ChronoGPT-1999 | Cross-encoder, pre/post cutoff ("cannot distinguish") | Peer R² vs SIC-3; P/B R² per encoder | No |
| Brini 2611.14325 | Earnings calls; retrieval, 50-NN forecast | Own vintages; ChronoBERT+FT | Later-vintage premium + replay (aggregate) | None | No |
| Breitung–Müller JFE 2025 | Generated descriptions; networks, M&A | OpenAI (non-PIT) | Masking only | Lead–lag, M&A prediction | Masking, no PIT comparison |
| Gawronsky–Huang 2608.29669 | News, 100 firms | Qwen3 + 8 ChronoBERT | Robustness, "not causal" | Factor fit | No |
| **This work** | **10-K Item 1; peers** | **26 ChronoBERT + 12 DatedGPT; modern ± masking** | **Staggered event jumps at d = k; grid with bounds; planted leak** | **XBRL valuation, fundamentals (survivorship-free)** | **Future peers, M&A, SIC; pre/post-cutoff bridge; masking** |

## Data
Links checked 2026-12-12 (`curl -sIL` or HF API) unless stated. Non-[WRDS] sources are free.
- **EDGAR-CORPUS** (Item 1, 1993–2020), [huggingface.co/datasets/eloukas/edgar-corpus](https://huggingface.co/datasets/eloukas/edgar-corpus), Apache-2.0. *OK.*
- **SEC EDGAR full index** (2021–2026 10-Ks, per-filing headers, merger filings), [sec.gov/Archives/edgar/full-index/](https://www.sec.gov/Archives/edgar/full-index/), public domain; needs a declared User-Agent (403 without, review 2026-12-13). *OK.*
- **XBRL companyfacts / Financial Statement Data Sets** (2009+), [sec.gov/dera/data/financial-statement-data-sets](https://www.sec.gov/dera/data/financial-statement-data-sets), `data.sec.gov/api/xbrl/...`. *OK (frames 200).*
- **ChronoBERT** 1999–2024, [huggingface.co/manelalab](https://huggingface.co/manelalab), MIT. *OK (78 repos).* **DatedGPT** 2013–2024, [huggingface.co/datedgpt](https://huggingface.co/datedgpt). *OK (12 base checkpoints); licence not yet read.*
- **Hoberg–Phillips Data Library**, [hobergphillips.tuck.dartmouth.edu](https://hobergphillips.tuck.dartmouth.edu/). *OK;* gvkey-keyed, so **[WRDS]**.
- **Returns:** CRSP **[WRDS]**, robustness only. [Stooq](https://stooq.com/db/h/) page *OK*, but bulk download is not scriptable (review) and survivorship-biased; not used.
- **He's code**, [github.com/rootchunhe/news-embeddings](https://github.com/rootchunhe/news-embeddings). *OK.*

## Experiments & evaluation
- **E1, headline:** modern embedder (± masking), ChronoBERT-2024 and the PIT vintage vs the baselines on criteria 1–3, filing years 2010–2020.
- **E2, primary:** J_FP, J_MA, J_SIC on Family A, event-time plots of γ_m, placebos, positive control.
- **E3, bridge:** B and B_mask per event type; share of the E1 advantage on events with B > 0 (exploratory).
- **E4, grid (secondary):** ĥ_d, H_val, H_fund with bounds; attrition by *v* and *d*; DatedGPT replication.
- **E5, consequence:** comparables valuation with leaky vs PIT peers; peer-momentum trading only with CRSP [WRDS].
- **Statistics:** firm-cluster bootstrap (1,000 draws, all cells recomputed); Holm over the five primaries; TOST against the SESOIs; MDE on the M3 pilot (two filing years) **before** DatedGPT and the modern embedder run. Heterogeneity (size, 8-K count, age) is exploratory.
- **Safeguards:** PIT vintage = latest cutoff < filing date; whitening within filing-year cross-sections; doc2vec/TNIC trained on text ≤ *y*; first-filed XBRL only; filing-time identifiers.

## Expected results & what would count as failure
- **Expected [conjecture]:** small J for Family A, concentrated in M&A pairs of large, visible firms; positive B for M&A and future peers in the modern embedder, roughly halved by masking; H_val, H_fund within SESOIs for Family A; the PIT vintage beats SIC-3 on valuation but may only tie TNIC-style peers.
- **Failure:** the positive control is undetected at the planted dose, or placebos are non-zero. A tight Family A null with B > 0 is a result ("PIT is cheap; modern embedders leak through events"); a null everywhere is publishable but weaker.

## Risks & mitigations
- **Family A effect too small** (Levy & Merchant; Brini's ≤0.01 recall premia). *Mitigation:* event-level tests, positive control, MDE gate, and the bridge, where the prior is larger.
- **Few post-cutoff events for B.** *Mitigation:* early-cutoff embedder; many future-peer events; B's MDE.
- **Scoop (He, Brini, Gawronsky & Huang active).** *Mitigation:* preprint ~June 2027 leading with the event design.
- **Counterparty linking** (DEFM14A/S-4 names to CIKs). *Mitigation:* public–public deals first; hand-check 200.
- **Public float ≠ market cap; Item 1 extraction noise.** *Mitigation:* the float definition is identical across vintages (CRSP check [WRDS]); one parser, quality filters, 200 spot checks.

## Compute & timeline
**Compute (estimates).** With 1,024-token context, Item 1 needs 8+ chunks, not ~4. Family A: ~130k documents × 26 vintages × 8 chunks ≈ 27M passes ≈ 3 GPU-days (one RTX 4090-class GPU, bf16). DatedGPT (2010–2026 filings, 2 × 2,048-token chunks) ≈ 3–4 GPU-days. Modern embedder (≤1.5B), ± masking, 2010–2023 ≈ 1 GPU-day. Positive control: six ~50M-token MLM runs, under an hour each. Storage ≈ 5 GB.

**Timeline** (from January 2027):
- **M1–M2:** EDGAR pipeline (Item 1 2021–2026, per-filing SIC, merger filings and counterparty CIKs); first-filed XBRL panel.
- **M3:** baselines; Family A encoding; pilot MDE; pre-registration. **First result: J_MA and J_FP.**
- **M4:** E2 with positive control; E4 grid.
- **M5:** E3 bridge; DatedGPT; E1, E5.
- **M6:** preprint (~June). EMNLP/ARR only if E2/E3 are strong by late May.
- **M7:** ICAIF 2027 (~early August, TBA); PIT-Peers release; [WRDS] robustness if available.

## Skills to learn + reading list
Skills: staggered event-study design; cluster bootstrap and TOST; EDGAR/XBRL parsing; light MLM continued pretraining.

Reading, in order: (1) Bhojraj, Lee & Oler (JAR 2003); (2) Hoberg & Phillips (JPE 2016); (3) He, Lv, Manela & Wu, 2502.21206; (4) Brini, 2611.14325; (5) Breitung & Müller (JFE 2025); (6) Chun He, 2611.33458, §4.3, Tables 5 and 9; (7) Levy & Merchant, 2612.03106; (8) Engelberg et al., 2612.05165, and "Entity Neutering" (SSRN 2025); (9) Wu & Yang, 2612.13003.

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 2.5 | Brini already measures a vintage premium on similarity with a replay control; He and Breitung–Müller cover memory and masking. New: staggered event identification on 10-K peers, the modern-embedder/masking bridge, survivorship-free criteria. |
| Significance | 3 | Changes how LLM-peer gains and the masking fix are read; free PIT peer resource; still a measurement paper. |
| Feasibility (×1.5) | 3 | Stooq removed, compute re-budgeted; counterparty linking, the 2021–26 parser and the first-filed XBRL panel are heavy solo work. |
| Venue fit | 4 | Natural ICAIF paper; EMNLP only if strong. |
| Risk (higher = lower) | 2.5 | Near-zero prior for Family A; few post-cutoff event years for the bridge; three active groups nearby. Positive control and TOST keep a null publishable. |
| Time to first result | 3 | First event result at M3, after a two-month pipeline. |
| **Weighted total** | **2.5×2 + 3 + 3×1.5 + 4 + 2.5 + 3 = 22.0 / 37.5** | |

Deep-dive 26.0 → Phase 6 post-review 23.5 → post-revision 22.0. Identification no longer rests on additivity, but Novelty falls 3 → 2.5 (Brini credited) and Risk 3 → 2.5 (near-zero Family A prior; headline rests on the bridge).
