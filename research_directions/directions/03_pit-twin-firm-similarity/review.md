# Review: Hindsight in the Peer Set (03_pit-twin-firm-similarity)

Reviewer 2 (fresh subagent; did not write the proposal). Date: 2026-12-13.
Venue reviewed for: EMNLP 2027 via ARR (primary per brief); ICAIF 2027 assessed too.

**Verdict at a glance: NOT KILLED. Score 5/10, Weak reject as written.** The closest new finding is Brini 2611.14325. It already measures a vintage-vs-available-vintage "look-ahead premium through the encoder" on a similarity/retrieval task, using ChronoBERT vintages and a replay control. The proposal mischaracterises that paper. The identification also has a concrete error (d = 0 counted as leak-free) and a structural weakness: late-vintage capability is identified from only one or two recent cross-sections.

## Summary
The proposal encodes 10-K Item 1 for 2000–2025 with all 26 ChronoBERT vintages, plus subsets of ChronoGPT and DatedGPT. It computes peer-quality criteria Q(v,t): return comovement, peer-multiple valuation error, fundamental comovement and stability. It then fits Q(v,t) = α_t + β_v + Σ h_d·1[v−t=d] to recover a leak-distance "hindsight premium". The paper adds future-peer, M&A and SIC-change event diagnostics and entity neutering, and releases a PIT peer dataset. It claims to be the first to separate capability from hindsight in LLM firm similarity.

## Novelty attack

### Search log (independent of novelty_check.md; 2026-12-13)
The arXiv API returned HTTP 429 on every call today, so arXiv ids were verified from the fetched `arxiv.org/abs/<id>` pages (citation_* meta tags).

| # | Source | Query / action | Result |
|---|---|---|---|
| R1 | OpenAlex (from 2026-05-01) | `temporal leakage language model embeddings industry peers 10-K vintage checkpoints` | ICAIF'26 "When Text Complements the Return Path: A Strong Baseline for Behavioral Equity-Peer Retrieval" (doi:10.1145/3858063.3858838; non-PIT peer retrieval, title/venue from OpenAlex only); nothing on vintages |
| R2 | OpenAlex (from 2025-06-01) | `chronologically consistent embeddings product market competition text similarity` | He SSRN 7751285 (= 2611.33458); Molinari ACL'25; nothing new |
| R3 | Semantic Scholar | `look-ahead bias firm embeddings peer identification pretraining` | 2611.33458 only |
| R4 | arXiv API | `ChronoBERT OR ChronoGPT OR DatedGPT` (newest) and `10-K/business description × look-ahead/PIT/hindsight × embedding` | **HTTP 429 (both)** |
| R5 | WebSearch | `ChronoBERT vintages 10-K firm similarity industry classification look-ahead bias 2026` | Surfaced **Brini 2611.14325** (vintage premium in retrieval); no 10-K peer paper |
| R6 | WebSearch | `"hindsight" OR "look-ahead" LLM embeddings "peer firms" "text-based network industries" point-in-time encoder` | Breitung & Müller "Global Business Networks" (masking for look-ahead, vs TNIC); Peng 2025 working paper on look-ahead control in business networks (PDF 404, unreadable); 2607.15640; 2604.19476 |
| R7 | WebSearch | `temporal contamination representation embeddings checkpoint vintage company similarity knowledge cutoff arXiv 2026` | 2602.17234 (claim-level leakage, EMNLP'26 Findings per snippet [unverified]), 2611.21554, 2607.11889; nothing on peers |
| R8 | WebSearch | `Breitung Müller "Global Business Networks" LLM look-ahead bias masking TNIC` | Confirms the masking approach (AEA 2024 poster); OpenAlex: *Global Business Networks*, JFE 2025, doi:10.1016/j.jfineco.2025.104007 |
| R9 | WebSearch | `Peng "Next-Generation Global Financial Business Networks" ... look-ahead bias control` | Working paper (June 2025) exists, but the PDF returned 404, so its content could not be read [unverified] |
| R10 | OpenAlex (from 2026-09-01) | `point-in-time language model peer firm similarity hindsight vintage` | Noise; nothing relevant |
| R11 | OpenAlex forward citations | 126 citers of ChronoBERT 2502.21206, newest 25 read | New since screening: **Levy & Merchant 2612.03106** "Scaling Past Memorization"; 2612.02996 (AI covariates with temporal contamination, simulation); 2611.36771 (Accounting for News, 8-K); none on peers |
| R12 | OpenAlex | `Global Business Networks Breitung Müller` | JFE 2025 confirmed; also 2611.02960 (text-based product-market networks for leverage, no look-ahead) |
| R13 | arxiv.org/abs + `lit.py text` | Read abstracts of 2611.33458, 2608.29669, 2611.21554, 2611.14325, 2607.15640, 2612.03106, 2612.02996, 2611.36771, 2611.02960; full-text regex on 2502.21206 and 2611.14325 | See findings |

### Findings
1. **Brini, *Point-in-Time Encoders for Earnings Calls*, arXiv 2611.14325 (Nov 2026; abstract and method sections read via `lit.py text`). Not a kill, but the most damaging omission.**
   - Brini trains chained and from-scratch encoder vintages (2010–2024) and also uses ChronoBERT vintage *Y* as a recipe. He defines a "look-ahead premium… the change in a score when a later vintage replaces the one available at the time". He measures it on *retrieval*, which is an embedding-similarity task, and on a nearest-neighbour forecast built from "the 50 most similar earlier calls of other firms".
   - He separates "extra training" from "later text" with a **replay control** (train the same number of tokens on already-read text). This is exactly the capability-vs-hindsight separation the proposal claims nobody has done, and it is a cleaner design than additive FE.
   - The proposal (Gap, and the related_work entry 11) says Brini runs "no peer, industry or similarity task". That is inaccurate for retrieval similarity. The delta that remains is *firm-peer* construction from 10-Ks with finance peer criteria, plus event diagnostics. For an EMNLP audience, whose interest is "temporal leakage in LM representations", Brini covers much of the ML claim.
2. **He 2611.33458 (abstract re-read).** It confirms the authors' reading: memory inflates the *firm-identity* component, the evidence comes from cross-architecture and cutoff comparisons, and the input is news. Not a kill.
3. **Gawronsky & Huang 2608.29669 (abstract read).** 100 large caps, news, 2018–2022, spatial factor model; ChronoBERT checkpoints appear only as robustness. Not a kill.
4. **Breitung & Müller, *Global Business Networks* (JFE 2025, doi:10.1016/j.jfineco.2025.104007; title, journal and year from OpenAlex; masking result from the AEA 2024 poster snippet, full text not read).**
   - This is an LLM business-description peer network benchmarked against TNIC, with masking as the look-ahead control. It is missing from related_work.md even though He cites it.
   - It is the "masking says it's fine" prior that this paper must engage with directly.
5. **Levy & Merchant, *Scaling Past Memorization*, arXiv 2612.03106 (Dec 2026, abstract read).** In more than 160 checkpoints, more data per unit of capacity attenuates memorisation, but repeated themes stay memorised.
   - ChronoBERT-2024 sees about 525B tokens at 149M parameters, an extreme data-to-capacity ratio.
   - Each yearly increment is only about 2.6B tokens (65B over 2000–2024, per 2502.21206).
   - Both facts give a strong prior that firm-specific hindsight in Family A is tiny. That prior should be stated, and it threatens the paper's main family.
6. **2611.21554.** It confirms the ladder idea exists and that its premia were undetectable at macro sample sizes, as the authors already state.

**Novelty conclusion.** This is still the first vintage-grid study of *firm-peer quality from 10-Ks* with event-level hindsight diagnostics. But the "first to separate capability from hindsight in encoder similarity" claim is false once Brini is counted, and the "PIT vintages on peers" claim is already eroded by 2608.29669. Novelty: **low-medium** for EMNLP, **medium** for ICAIF, where the finance peer framing carries more weight.

## Evaluation attack
1. **d = 0 is leaky but serves as the reference category. This is a definite error.**
   - ChronoBERT cutoffs are 31 December (2502.21206, Table 1). A 10-K filed in March of year y, encoded by vintage v = y, has seen about 9 months of post-filing text. That covers about 9 of the 12 months of the return-comovement outcome window.
   - The panel nevertheless says "β_v (capability) is identified from cells with d ≤ 0".
   - The leakage-safeguards section correctly defines the PIT vintage as the latest one with cutoff < filing date, which is d = −1. The regression contradicts it.
   - Fix: make d ≥ 0 the treatment (split d = 0 by filing month if desired), with d ≤ −1 as the reference.
2. **The capability of late vintages is identified from almost no data.**
   - Once d ≤ −1 is required, β_2024 rests only on filings made in 2025 and later, and β_2023 on filings from 2024 and later.
   - Filings from 2026 do not have complete 12-month windows, or t+1 fundamentals, until 2027. The EMNLP deadline (~May 2027) falls before the FY2026 fundamentals are in.
   - So the vintages behind the headline "final-vintage" hindsight share have their capability estimated from one or two recent cross-sections and extrapolated to 2000–2012 documents.
   - This is the age–period–cohort problem in disguise. The h_d estimates are only as good as the untestable additivity assumption *for old documents × new vintages*. That is exactly where the additivity test on d ≤ 0 cells has no support (all such cells have d > 0).
   - The plausible violation is benign: later vintages read later-era business language (cloud, SaaS) better. That violation loads onto h_d, not onto β_v.
   - Required: make the **jump-at-exactly-d = k event diagnostics** the primary identification, and the grid secondary. Or obtain a replay-style control as Brini does, though with released checkpoints that is impossible without training. In that case, use DatedGPT and ChronoBERT disagreement on the same leak distance as a partial check.
3. **The hindsight share does not answer the motivating question.**
   - The motivation concerns modern 7B+ embedders ("LLM beats TNIC"). The estimand is computed for a 149M model trained on curated, dated data.
   - A null for ChronoBERT says nothing about the share of the *modern-embedder* advantage that is hindsight. The proposal's own "either outcome is informative" argument fails here.
   - Required: state explicitly that the grid bounds hindsight *only within the PIT family*. Then add a bridging test that applies the event diagnostics to the non-PIT modern embedder (future-peer proximity for pre-cutoff vs post-cutoff filings), where the effect is most likely.
4. **Survivorship is not neutral, because it censors the mechanism itself.**
   - The "within firm-year across vintages" argument assumes missingness does not depend on v. Peer portfolios, however, need the *peers'* returns. A leaky encoder that pulls future acquisition targets or failing firms into the peer set will have those peers drop out of Stooq after delisting.
   - The hindsight channel is therefore differentially censored, and the bias runs toward zero.
   - The M&A-counterparty diagnostic is also undermined on the returns side.
   - Without CRSP, restrict outcome criteria to peers alive in Stooq over the whole window *and* report how the peer-attrition rate varies with v, or rely on XBRL fundamentals (criteria 2–3) as the primary outcomes.
5. **Multiple testing is under-counted.**
   - Holm over the 4 criteria ignores about 24 h_d coefficients × 3 families × several heterogeneity splits × 3 event diagnostics × 4 regimes.
   - Pre-register *one* scalar primary estimand per criterion (for example, mean h over d ∈ [3,10] for Family A, using criterion 1 or 2) and treat the rest as exploratory.
6. **Power.**
   - Each yearly increment is about 0.5% of total tokens, and per Levy & Merchant small models memorise firm-level detail weakly. The prior for h_d in Family A is near zero.
   - The 10% equivalence margin is relative to the E1 advantage. If E1 itself is small for ChronoBERT-2024, which is plausible because its GLUE (85.5) is below ModernBERT's, the TOST becomes either trivially passed or uninformative.
   - Commit to an *absolute* SESOI in R² units, and run the MDE on the M2 pilot *before* building Families B and C.
7. **Look-ahead in the criteria themselves.**
   - Valuation error uses "the first fiscal year end after filing". The peer medians must use *peers' values at the same date*, and the XBRL frames API returns filed-later restated values unless `filed` dates are filtered. State that only facts with a filed date ≤ the evaluation date are used.
   - The SIC-change diagnostic uses the EDGAR header *history*. The submissions API gives current SIC, so historical SIC must come from each filing's own header. Confirm this.
8. **Baselines.** Add Breitung–Müller-style *entity masking applied to the modern embedder* as a baseline correction. Reviewers will ask whether masking already fixes the problem. Also add NoLBERT (2509.01110) as a single-vintage PIT reference.
9. **E5 trading.** A monthly peer-momentum strategy on a survivorship-biased Stooq universe will not be credible at ICAIF. Make E5 the valuation use case only, or condition the trading result on WRDS.

## Feasibility attack
- **Models.** Verified today with the HF API. manelalab lists 78 repos (26 ChronoBERT, 52 ChronoGPT-related), datedgpt lists 24 (12 base and 12 instruct, 2013–2024), and chrono-bert-v1-19991231/-20241231 return HTTP 200. OK.
- **EDGAR-CORPUS.** HTTP 200, Apache-2.0, per-year jsonl. OK.
- **SEC.** `data.sec.gov/submissions` returns 200. `sec.gov/Archives/edgar/full-index/` returned **403** with a generic User-Agent. That is expected: SEC requires a declared UA with contact details. Feasible, but the proposal's "checked OK" holds only with a proper UA.
- **Stooq: the claim fails.** `stooq.com/db/h/` returns 200 to `curl -sIL`, but the bulk file endpoint (`/db/d/?b=d_us_txt`) serves a **JavaScript proof-of-work bot check** instead of the zip. Bulk data must be downloaded manually in a browser, and it is unclear how it can be refreshed or scripted.
  - Stooq also has no CIK keys, and ticker recycling makes historical CIK↔ticker linking for 2000–2010 error-prone. Expect weeks of linking work and nontrivial mismatch.
  - This is the weakest data link. Without WRDS, return-based criteria for 2000–2010 are not reliable.
- **Hoberg–Phillips library.** HTTP 200, but gvkey-keyed, so [WRDS] is needed as stated.
- **Compute is underestimated.**
  - ChronoBERT's context is 1,024 tokens and ChronoGPT's is 1,792 (2502.21206, Table 1). Item 1 sections commonly run to many thousands of tokens, so "~4 chunks" per document is optimistic. Expect roughly 2–5× more.
  - Family A is still fine on one GPU (about 1–2 days).
  - ChronoGPT-1.6B on 9 vintages is more like 1–3 GPU-weeks, not 3–4 days.
  - Recommendation: truncate to the first N chunks, or drop Family B in favour of DatedGPT.
- **Skills and theory.** These fit the profile: panel FE, cluster bootstrap and EDGAR parsing. The APC identification subtlety (point 2) is the one place where a finance-econometrics co-author or advisor would help.
- **Timeline.** M1 (an EDGAR Item 1 parser for 2021–2026, SIC history, merger filings, Stooq linking) is easily 2 months alone, not 1. The EMNLP May 2027 target is unrealistic for a solo undergrad starting in January. ICAIF in August 2027 is the realistic first submission.

## Score & recommendation
- **Score: 5/10, Weak reject** for EMNLP 2027 (ARR) as written.
- **For ICAIF 2027:** 6/10, borderline, *if* the changes below are made. The finance framing (10-K peers, TNIC, Bhojraj criteria) is the real contribution and fits ICAIF better.
- **Strengths:**
  - a clean, well-motivated question;
  - all core models are public;
  - the event-level diagnostics (future peers, M&A counterparties) are genuinely new and the most convincing part;
  - pre-registration and TOST are good.
- **Weaknesses:**
  - Brini 2611.14325 is omitted and mischaracterised;
  - d = 0 is used as the leak-free reference;
  - late-vintage capability is identified from one or two cross-sections, so the grid's h_d rests on untestable additivity;
  - the estimand does not transfer to the modern embedders that motivate the paper;
  - survivorship censors the hindsight channel;
  - the Stooq bulk route is not scriptable.

## Required changes (ranked)
1. **Fix and re-centre the identification.**
   - Treat d ≥ 0 as leaky (reference d ≤ −1).
   - Make the event diagnostics, a discontinuity at exactly d = k in future-peer, M&A-counterparty and SIC-change proximity, the *primary* identification. Present the FE grid as secondary, with an explicit APC/additivity caveat and bounds.
   - Pre-register one scalar primary estimand per criterion.
2. **Engage Brini 2611.14325 (and Breitung–Müller JFE 2025) head-on.**
   - Correct the "no similarity task" claim and position against Brini's replay-control premium in retrieval.
   - Add masking-of-the-modern-embedder as a baseline.
   - Add a bridging test that applies the same event diagnostics to the non-PIT modern embedder pre- vs post-cutoff, so the result speaks to the "LLM beats TNIC" claim.
3. **Make the outcome data survivorship-robust without WRDS.**
   - Use XBRL-based valuation and fundamental criteria (2009+) as primary outcomes, with only filed-date ≤ evaluation-date facts.
   - Report peer attrition by vintage.
   - Demote Stooq return comovement and E5 trading to [WRDS]-conditional robustness.
   - Re-budget compute for realistic chunk counts.
   - Retarget ICAIF 2027 as the main venue, with EMNLP only if the representation-level result is strong.

## Author response

*Lead (2026-12-13):* No point-by-point revision was made. In Phase 6 this direction was re-scored at 23.5/37.5 after this review and was first left out of the final 10 as reserve; it was **brought back** on 2026-12-13 after 16 fell to 21.5 in its revision. A full author revision follows below this note (see `research_directions/03_selection/scores.md`). The reviewer's points are accepted as the main reasons; the folder was moved to `02_screening/dropped_deep_dives/` and kept as a record.
