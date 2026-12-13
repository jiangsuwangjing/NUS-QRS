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
  - "Panel Conformal Predictive Distributions … under Partial Feedback" (SSRN, Nov 2026; title-level only);
  - 2611.22646, "The Price of Hard Coverage Constraints in Online Conformal Prediction" (Nov 2026);
  - 2608.07139, "Online Conformal Prediction Beyond Feedback" (Aug 2026).
  - None is in market making.
- Backward references (OpenAlex, 30): bandits with knapsacks, Lyapunov constrained bandits, conformal PID, decaying step sizes, Feldman et al. risk control, and semi-bandit online conformal (ICML 2025; title seen in OpenAlex only). There are **no finance references.**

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
