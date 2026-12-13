# Novelty check: adverse-selection-conformal-quoting (Phase 4, 2026-12-12)

## Claim being checked
An online conformal controller sets two-sided quote offsets so that the **realised average markout per fill** stays at or below a budget α. The fill-selection and censoring problem is handled by four pieces:
- (i) rewriting the per-fill ratio target as the always-observed per-quote loss F·(A − α);
- (ii) a "no quote" boundary action;
- (iii) a trade-through/touch bracket that makes the guarantee hold for every queue history consistent with public L2 and trade data;
- (iv) a delay term for markouts.

The guarantee is complemented by an empirical measurement of how much **fill-only (selected) training data** costs a toxicity forecaster. The study uses free Bybit L2 data from 2023 to 2026.

## Search log
Queries S1–S19 come from the two screening files and are summarised here. Queries N1–N9 were run today.

| # | date | source | query | hits | relevant |
|---|---|---|---|---|---|
| S1–S11 | screening (lob-conformal-quoting) | arXiv API, OpenAlex, WebSearch, OpenAlex cites | conformal × market making/LOB/fill probability; q-fin conformal; OpenReview UQ LOB; forward cites of 2306.05479; conformal risk control/survival × trading | see `02_screening/lob-conformal-quoting.md` | UQ-LOB, LOBGrad, Conformal Kelly, 2612.12087, 2605.19584; no conformal quoting |
| S12–S19 | screening (sharpened) | arXiv API, OpenAlex, Semantic Scholar | conformal/risk control × adverse selection/markout; conformal survival × fill; CDT/online CRC × decision; q-fin conformal × quote/spread | see `02_screening/adverse-selection-conformal-quoting.md` | 2611.17059, 2511.01032, Noguer Alonso (Zenodo), 2508.20225; no conformal market making |
| N1 | **today** | WebSearch | conformal risk control market making adverse selection markout fill 2026 | 10 | 0 conformal quoting; found **2605.21707** (adaptive AS with markout term, May 2026, no guarantee), 2603.07752 (FX slippage control), 2608.18195 |
| N2 | **today**, last 6 months | WebSearch | online conformal risk control action-dependent feedback selection bias decisions guarantee arXiv 2026 | 10 | **2605.14953** (ACI + boundary actions under bandit feedback), **2609.30811** (IPW online conformal under adaptive logging, Sep 2026), 2603.02196 (Conformal Policy Control, ICML 2026), 2506.14067 (NeurIPS 2026) |
| N3 | **today**, last 6 months | OpenAlex from 2026-06-01 | market making quote adverse selection conformal guarantee counterfactual fill trade-through queue position | 11 | 1 (Noguer Alonso, Zenodo, known); rest off-topic |
| N4 | **today** | Semantic Scholar | counterfactual fill limit order queue position partial identification backtest | — | **did not run: S2 HTTP 429** |
| N5 | **today** | WebSearch | "The Queue Is Not in the Data" sharp identification counterfactual execution (title flagged in screening) | 10 | 0. The title could not be found, so it stays [unverified]. Queue partial identification was found instead via arXiv: **2609.13597** (Danait et al.) |
| N6 | **today**, last 6 months | OpenAlex from 2026-06-01 | conformal decision theory online risk control trading limit order quoting | 5,848 (top 14 read) | 0 new (ICAIF'23 robust market making 10.1145/3604237.3626858; Noguer Alonso) |
| N7 | **today** | WebSearch (arXiv/OpenReview) | conformal OR "risk control" quoting "limit order" fill toxicity guarantee 2026 | 19 | 0 finance; 2602.20151 (CRC for non-monotone losses), 2603.02196 |
| N8 | **today** | arXiv API (by date) | `(conformal OR "risk control") AND ("selection bias" OR "partial feedback" OR "bandit feedback" OR "censored feedback") AND online` | — | **did not run: arXiv HTTP 429** |
| N9 | **today** | arxiv.org abs pages (fetched) | full abstracts of 2605.14953, 2609.30811, 2603.02196, 2506.14067, 2605.21707, 2608.07139 and the CDT full text (`lit.py text 2310.05921`) | — | Confirmed that CDT needs only "eventual safety" (no monotonicity, adversarial sequences) and includes a stock-trading toy |

**Sources used:** arXiv (API in screening; abs pages and HTML full text today), OpenAlex, Semantic Scholar (screening), and WebSearch (Google-style, OpenReview, arXiv). That is 5 sources. Today's searches comprise 7 completed queries plus 1 abs-page check; 4 of the completed queries are restricted to the last 6 months.

## Citation traversal
**Cheung et al., arXiv 2612.12087** (7 Dec 2026)
- Forward citations (OpenAlex, today): 0.
- Backward references (from the screening, 16 refs): DeepHit, Glosten–Milgrom, Kyle, the fill-survival papers, DeepLOB, and Lo–MacKinlay–Zhang. There are **no conformal, risk-control or guarantee references.** The threat is unchanged.

**Gollapudi et al., arXiv 2605.14953** (May 2026). This is the new closest paper on the theory side.
- Forward citations (OpenAlex, 3):
  - "Panel Conformal Predictive Distributions … under Partial Feedback" (SSRN, Nov 2026; title-level only) [unverified; not used as evidence];
  - 2611.22646, "The Price of Hard Coverage Constraints in Online Conformal Prediction" (Nov 2026);
  - 2608.07139, "Online Conformal Prediction Beyond Feedback" (Aug 2026).
  - None is in market making.
- Backward references (OpenAlex, 30): bandits with knapsacks, Lyapunov constrained bandits, conformal PID, decaying step sizes, Feldman et al. risk control, and semi-bandit online conformal (ICML 2025; title seen in OpenAlex only) [unverified; not used as evidence]. There are **no finance references.**

**Wu et al., arXiv 2511.01032**. Forward citations (OpenAlex, 7) are all in energy and storage, the same set as in the screening. There is no securities trading.

## Closest papers
| | Guarantee type | Loss observed every step? | Handles fill selection / partial feedback | Queue-robust | Domain / data | Gap left for us |
|---|---|---|---|---|---|---|
| CDT, Lekeufack et al. (ICRA 2024) | long-run, adversarial, eventual safety | yes (assumed) | not discussed | no | robotics; toy stock trading | per-fill ratio, selection, queue, delay, real LOB |
| Gollapudi et al. 2605.14953 | adversarial validity + i.i.d. efficiency | no (bandit) | **yes, generically** (boundary actions) | no | conformal selection, synthetic | market-making loss design, queue bracket, empirical cost |
| Wu et al. 2511.01032 | online conformal risk | yes | no | no | electricity arbitrage | everything finance-specific |
| Danait et al. 2609.13597 | none (sensitivity envelopes) | — | — | **yes** (front/back) | TSE execution | a guarantee that uses the bracket |
| Cheung et al. 2612.12087 | none (point predictions) | — | models toxicity jointly with fills | no | crypto passive orders | calibrated control with a budget |

## Is the fill-selection problem solved?
**Yes, for the guarantee, and the method is undergrad-level.** Once the per-fill target is written as the per-quote loss F·(A − α), an unfilled quote has observed loss 0. The loss of the chosen action is therefore always observed, and the CDT / boundary-action telescoping argument applies directly. Delay adds (2d+1)B, and the trade-through/touch bracket makes the bound hold under any queue history. The full statement and proof sketch are in proposal.md, Step 3.

**What is not solved, stated honestly:**
1. **No impact.** The guarantee covers the replay world under a no-impact assumption, or the realised live world. It does not cover counterfactual market reactions to our quotes.
2. **No fixed-time guarantee.** There is no finite-sample *expected* per-fill guarantee at a fixed time under action-dependent selection, i.e. a split-CRC-style guarantee. That would need IPW CRC with positivity, in the style of 2609.30811, and is left as a stretch goal.
3. **Selection still hurts efficiency.** It does not affect validity, but it does affect the forecaster. This is measured empirically (regimes T1/T2/T3) rather than bounded.

Because the solution is a known argument applied to a new loss, the *theory* novelty is low.

## Verdict: novelty medium-low (application-level NOVEL; theory not novel)
- No paper found controls per-fill adverse selection for market making with a distribution-free guarantee, makes such a guarantee queue-robust, or measures the cost of fill selection on real L2 data.
- However, the general partial-feedback online conformal problem was solved in 2026 (Gollapudi et al. 2605.14953; Lee et al., NeurIPS 2026; Qiao et al. 2609.30811), and CDT provides the theorem.
- Reviewers at ICAIF will accept "known guarantee, new and careful formulation, real evidence". NeurIPS/ICML reviewers would not.
- **New threat papers found today:**
  - **2605.14953** (theory overlap);
  - **2609.13597** (queue partial identification; overlaps our bracket idea);
  - **2605.21707** (adaptive AS with a markout term; empirical overlap, no guarantee).

## Addendum after Phase 5 review (2026-12-13)
The reviewer's searches (R1–R12 in review.md) added five papers, all verified with `lit.py verify`:
- 2612.10763 (Online Conformal Shielding): the closest structural precedent;
- 2611.06159 and 2610.09691: regret-optimal online market making;
- 2603.07752: FX slippage control;
- 2502.18625: the Binance maker-order experiment.

None of them is a killer. The verdict stays at **novelty: medium-low**. The theory novelty is now lower still, and the paper rests on efficiency against equally guaranteed (kill-switch) baselines.

## Phase 7 citation audit
(2026-12-13.) `lit.py verify` on arXiv ids returned HTTP 429 / hung, so every arXiv id was checked against the fetched `arxiv.org/abs/<id>` page (citation_title / citation_author / citation_date meta tags), "verified via abs page". Venue claims taken from the arXiv comment field were re-read on the abs page. DOIs were checked with `lit.py verify` (Crossref; Zenodo via OpenAlex). Data URLs were fetched once with `curl -sIL`.

| id | status | fix |
|---|---|---|
| 2103.09763, 2106.00170, 2205.09095, 2208.02814, 2208.08401, 2306.05479, 2307.16895, 2312.05827, 2402.01139, 2502.18625, 2508.20225, 2511.01032, 2512.05734, 2602.20151, 2603.07752, 2603.24137, 2605.14953, 2605.21707, 2608.07139, 2609.13597, 2609.30811, 2609.31491, 2610.09691, 2610.25495, 2611.06159, 2611.17059, 2611.22646, 2612.10763, 2612.12087 | OK, verified via abs page; title, authors, year match bib and text | none |
| 2310.05921 | OK via abs page; ICRA 2024 version confirmed by DOI below | none |
| 2603.02196 | OK via abs page; comment "ICML 2026" confirms venue | none |
| 2506.14067 | OK via abs page; comment "Accepted to NeurIPS 2026" | none |
| 2605.19584 | OK via abs page; comment "Accepted at COLT2026" | none |
| 2608.01494 | OK via abs page; comment confirms extended version of ICAIF '26 paper | none |
| 2508.04344 (review R4), 2605.28807 (review R11), 2608.18195 (N1) | OK via abs page (Kleitsikas et al.; Overman & Bayati; Cheridito & Weiss); mentioned only in search logs | none (not in bib, not used as evidence) |
| 10.1016/0304-405X(85)90044-3 | OK (Crossref): Glosten & Milgrom, JFE 1985 | none |
| 10.1016/S0304-405X(02)00134-4 | OK (Crossref): Lo, MacKinlay, Zhang, JFE 2002 | none |
| 10.1080/14697680701381228 | OK (Crossref): Avellaneda & Stoikov, Quant. Finance 2008 | none |
| 10.1109/icra57147.2024.10610041 | OK (Crossref): CDT, ICRA 2024 | none |
| 10.1145/3604237.3626858 | OK (Crossref): Wang, Ventre, Polukarov, ICAIF 2023 | none |
| 10.5281/zenodo.22759527 | OK (OpenAlex): Noguer Alonso, Zenodo, 2026-09-15 | none |
| "The Queue Is Not in the Data" (N5) | not found; already [unverified] | none; not used as evidence |
| SSRN "Panel Conformal Predictive Distributions … Partial Feedback"; semi-bandit online conformal (ICML 2025) | title-level only | tagged [unverified; not used as evidence] in traversal |
| Practitioner markout-gating page (review R12) | no URL given; not cited | none |
| Proposal Gap: "The only trading use is energy arbitrage (2511.01032)" | **claim false** after Phase 7 search (ICAIF 2026 doi:10.1145/3858063.3858769 is a trading/hedging use) | sentence corrected in proposal.md |
| 10.1145/3858063.3858769 (new) | OK (Crossref): Li, Guo, Luk, ICAIF 2026 | added to related_work #39 and bib |
| 2610.15011 (new) | OK via abs page: Naram, Durisi, Zecchin, Simeone, Oct 2026 | added to related_work #40, bib, Proposition remark |
| https://quote-saver.bycsi.com/orderbook/linear/BTCUSDT/ | 200; lists `2026-12-11_BTCUSDT_ob200.data.zip` | none |
| https://public.bybit.com/trading/BTCUSDT/ | 200; lists `BTCUSDT2026-12-12.csv.gz` | none |
| https://data.binance.vision/ | 200; no licence on page; GitHub repo binance/binance-public-data has no licence field | Data section now states "licence: none stated" |

**Counts:** 47 checked (37 arXiv ids, 6 DOIs, 3 data URLs, 1 claim), plus 2 new papers verified. 0 failed or removed. 1 false claim fixed. 2 title-level mentions tagged [unverified]. references.bib has 42 entries and covers every paper cited as evidence in the five files (CDT appears as both arXiv and ICRA entries); the three search-log-only ids above are not in the bib.

## Phase 7 novelty re-check
Window: 2026-06-13 → 2026-12-13. The arXiv API returned HTTP 429 (`lit.py arxiv`), so P1–P6 used the arxiv.org listing search ordered by announcement date (newest first), keeping only ids ≥ 2606.13.

| # | source | query | hits in window | relevant |
|---|---|---|---|---|
| P1 | arXiv listing, by date | `conformal "market making"` | 0 | none |
| P2 | arXiv listing, by date | `conformal "limit order"` | 1 | 2610.12537 (causal market-impact PFN), off-topic |
| P3 | arXiv listing, by date | `conformal "adverse selection"` | 0 | none |
| P4 | arXiv listing, by date | `"online conformal" abstention OR shield OR "safe action" OR "kill switch"` | 25 | 2612.10763 (known); **2610.15011** (new, see below); 2611.38217 (decision-aware online CP, time series, no finance); 2612.09077 (ACI for login friction; makes our point that holding a target is no evidence of selectivity); rest generic |
| P5 | arXiv listing, by date | `conformal risk control trading` | 11 | 2611.14699 (conformal risk certificates for RL portfolios, text-conditioned; no quoting or fills); 2612.06659 (ACI with IPW under decision-dependent delayed feedback, plasma etching; a cousin of our T2 regime); no market making |
| P6 | arXiv listing, by date | `markout guarantee quote` | 0 | none |
| P7 | OpenAlex, from 2026-06-13 | conformal risk control market making adverse selection fill quote guarantee | 138 (top 15 read) | only Noguer Alonso (Zenodo, known) |
| P8 | OpenAlex forward cites | 2609.13597 (Danait et al.), the review's unfinished R10 | 0 | none |
| P9 | OpenAlex forward cites | 2310.05921 (CDT), the review's unfinished R10; 97 citers, all 97 titles screened for finance/trading/market terms | 97 | **doi:10.1145/3858063.3858769** (Li, Guo, Luk, ICAIF 2026): CRC trust factor between a learned hedging policy and a fallback, S&P 500 options; **2610.15011**; 2611.17059, 2603.02196, 2605.28807 (known) |

**New papers (both verified, both now cited):**
- **Li, Guo, Luk, ICAIF 2026 (10.1145/3858063.3858769).** A decision-level conformal controller for a trading (option-hedging) policy with a safe fallback, at our target venue. It is not market making: there is no fill selection, queue bracket or per-fill markout. It removes any "first conformal control in trading" framing (the proposal never claimed that; the "only trading use" sentence was corrected) and shows ICAIF reviewers have seen this genre.
- **Naram, Durisi, Zecchin, Simeone, 2610.15011.** Per-episode hard cost budget for every state sequence via a switch to a zero-cost action, plus sublinear policy regret. This is our windowed proposition (per-day budget, no-quote as the zero-cost action) in general form, with a regret guarantee we lack. It is the fourth theory precedent.

**Verdict: no paper substantially does this.** Nothing in the window controls per-fill adverse selection for a market maker, uses a queue-robust bracket, or measures the cost of fill-selected training data. Novelty stays **medium-low (application-level)**; the theory is now crowded by four precedents (CDT, 2605.14953, 2612.10763, 2610.15011), and the paper rests, as already stated, on efficiency against equally guaranteed baselines. No score change made here (Novelty is already 2).

## Phase 7 format check
| # | criterion | result | reason |
|---|---|---|---|
| 1 | Template headings, ≤2,800 words, Scores with weighted total | **pass** | all 12 template headings plus header fields present; 2,797 words by `wc -w` after Phase 7 edits (trimmed to absorb two corrections); weighted total 22.0/37.5 checks arithmetically |
| 2 | ≥15 verified annotated papers incl. closest 3–5 | **pass** | 40 entries, all verified in Phase 7; closest (2612.12087, 2310.05921, 2605.14953, 2612.10763, 2609.13597) in section A/E |
| 3 | ≥8 queries, ≥3 sources, ≥2 last-6-months, traversal on 2 closest, table, verdict | **pass** | N1–N9, R1–R12, P1–P9 over arXiv, OpenAlex, Semantic Scholar, WebSearch; ≥10 window-restricted; traversal on 2612.12087 and 2605.14953 (Phase 4) plus 2609.13597 and 2310.05921 (Phase 7); comparison table and verdict present |
| 4 | Datasets exist, opened, cost and licence stated, WRDS flagged | **pass** | all 3 URLs return 200 with Dec 2026 files; cost free; licence now stated as "none stated, exchange terms, no redistribution"; WRDS "not needed" |
| 5 | Every citation passes; no [unverified] used as evidence | **pass** | 0 failures; the remaining [unverified] items (hidden/iceberg size assumption, two title-level traversal hits, one unfound title) are not used as evidence |
| 6 | Fresh review with Author response addressing every required change | **pass** | review.md required changes 1–3 each answered point by point; R10 gap closed in Phase 7 |
| 7 | Timeline to a 2027 submittable result on one consumer GPU | **pass** | M1 Jan 2027 → first result M2 → ICAIF 2027 (~Aug) in M6–7; CPU + one consumer GPU |
