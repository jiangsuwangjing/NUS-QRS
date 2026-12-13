# Novelty check — hedging-benchmark-power (Phase 4, 2026-12-12)

Scope of the claim being checked: an **open, rebuildable real-quote option-hedging benchmark** (Deribit BTC 2021–26 daily, ETH 2024–26, SPX 2010–23, all from free sources) with ≥6 regime windows per asset class, on which **tuned cost-aware classical rules** (WW, Leland, bands) and **~8 published deep/RL hedgers** are tested **jointly** (Hansen SPA / White RC, Romano–Wolf StepM, MCS, with CVaR made testable through the Rockafellar–Uryasev score), plus a **block-bootstrap power / minimum-detectable-effect analysis** and an **audit of published test-sample sizes**. The offline-RL no-trade-band idea (`no-trade-band-offline-hedging.md`, INCREMENTAL) is folded in as one zoo member (WW-NTBN trained on real paths), not as a contribution.

## Search log
Queries 1–19 are from Phase 3/3b screening (`02_screening/hedging-reality-check.md`, `hedging-benchmark-power.md`), summarised; queries 20–33 were run today. The arXiv export API and Semantic Scholar returned HTTP 429 all day, so arXiv was searched through the arxiv.org web search (sorted by announcement date) instead.

| # | date | source | query | hits | relevant |
|---|---|---|---|---|---|
| 1 | screening | arXiv API | hedging AND (benchmark OR "empirical comparison" OR "real data") AND (delta OR Whalley OR Leland) | 12 | 5 (2611.32790, 2608.29025, 2407.21138, 2512.12420, 2510.09247) |
| 2 | screening | arXiv API (by date) | hedging option AND (bootstrap OR Diebold-Mariano OR MCS OR significance) | 5 | 1 marginal (2603.10137) |
| 3 | screening | OpenAlex ≥2019 | hedging linear regressions neural networks empirical option benchmark | 3146 | 3 (Ruf & Wang) |
| 4 | screening | OpenAlex ≥2025-06 | does deep hedging beat delta hedging real data costs | 64 | 6 |
| 5 | screening | arXiv API | Ruf AND hedging AND neural networks | 2 | 2 |
| 6 | screening | WebSearch (OpenReview) | hedging benchmark real option data deep hedging | 10 | 0 OpenReview |
| 7 | screening | WebSearch (SSRN) | "deep hedging" empirical real data bootstrap 2025/2026 | 10 | 0 new |
| 8 | screening | arXiv API | hedging AND (power OR "minimum detectable" OR "multiple testing" OR "reality check") | 3 | 0 |
| 9 | screening | arXiv API (by date) | (benchmark OR dataset) AND ("option hedging" OR "deep hedging") | 2 | 1 (2608.29025) |
| 10 | screening | OpenAlex ≥2025-06 | benchmark suite option hedging RL real market | 209 | 0 |
| 11 | 3b | arXiv API | hedging AND (SPA OR reality check OR data snooping OR MCS) | 1 | 0 |
| 12 | 3b | arXiv API (by date) | Deribit AND (hedging OR option pricing OR IV) | 11 | 2 |
| 13 | 3b | arXiv API (by date) | deep/RL hedging AND (benchmark OR open-source OR reproducibility) | 16 | 4 entrants, no benchmark |
| 14 | 3b | arXiv API | q-fin AND (power OR MDE OR sample size) AND (backtest OR hedging) | 45 | 2 analogues, 0 hedging |
| 15 | 3b | OpenAlex ≥2025-06 | crypto options hedging neural delta costs | 20 | 1 thesis |
| 16 | 3b | OpenAlex ≥2010 | SPA test comparison of hedging strategies data snooping | 271 | 0 |
| 17 | 3b | Semantic Scholar | deep hedging benchmark real option data significance | 4 | 2 known |
| 18 | 3b | OpenAlex ≥2025-06 | power MDE evaluation window block bootstrap financial ML | 940 | 2 generic |
| 19 | 3b | arXiv API | no-trade band / WW AND neural / RL | 6 | 3 entrants |
| 20 | **today** | WebSearch | deep hedging benchmark real option data multiple windows statistical power 2026 | 10 | 0 new (Kumar, 2605.21696, 2407.14736, 2512.12420; none computes windows needed) |
| 21 | **today** | WebSearch | "hedging" "superior predictive ability" OR "model confidence set" neural option hedging | 10 | 1 tangential: HARP-Net 2611.40654 uses MCS for *pricing* models; no SPA on hedgers |
| 22 | **today**, last 6 months | OpenAlex from 2026-06-01 | option hedging benchmark RL deep hedging real market data comparison classical baselines | 558 (top 15) | 0 benchmarks; new methods only (Deep Diffusion RL, Comp. Econ. 2026; X Hedging 2611.25870) |
| 23 | **today**, last 6 months | OpenAlex from 2026-06-01 | bitcoin options delta hedging transaction costs Deribit neural network out-of-sample | 7 | 1 (2608.29025 only) |
| 24 | **today**, last 6 months | OpenAlex from 2026-06-01 | how many out-of-sample periods needed backtest statistical power MDE trading strategy | 428 (top 15) | 2 analogues for *trading*: Alpha Readiness Level (SSRN 7764318); Anytime-Valid Promotion Tests (ICAIF 2026). 0 hedging |
| 25 | **today** | WebSearch | ICAIF 2026 option hedging empirical evaluation bootstrap Whalley-Wilmott real data | 10 | 0 new (2603.10137, 2603.29994, 2504.06208, ProtoHedge ICAIF'25) |
| 26 | **today** | arXiv API (lit.py) | hedging AND (power OR SPA OR reality check OR multiple testing OR MDE), by date | — | **did not run: HTTP 429** (twice) |
| 27 | **today** | Semantic Scholar (lit.py) | deep hedging real option data benchmark statistical significance multiple hedgers | — | **did not run: HTTP 429** |
| 28 | **today**, last 6 months | arxiv.org web search (by date) | hedging benchmark real data | 15 | 1 (2608.29025) |
| 29 | **today** | arxiv.org web search | deribit hedging | 7 | 3 (2608.29025; 2611.00958; 2107.12041 inverse options) |
| 30 | **today**, last 6 months | arxiv.org web search (by date) | "deep hedging" (all 11 papers since June 2026 read by title/abstract) | 66 | 0 benchmarks: 2611.26652, 2611.25870, 2610.07162, 2609.34474, 2609.02014, 2608.20842, 2607.25258, 2607.13353 are methods/theory |
| 31 | **today**, last 6 months | arxiv.org web search (by date) | option hedging reinforcement learning | 45 | **1 new close paper: 2611.10956** (Chen, Cheng, Hull, Li, Poulos, Shi, Veneris & Wang, Nov 2026) |
| 32 | **today** | arxiv.org web search | hedging "statistical power" | 0 | 0 |
| 33 | **today** | WebSearch | Deribit options historical data free download academic dataset | 16 | data only (Tardis, Amberdata, community downloaders); no benchmark |

Sources: arXiv (API + web), OpenAlex, Semantic Scholar (screening), Google-style WebSearch (incl. SSRN/OpenReview), Crossref (verify). ≥3 sources, 14 new queries today, 7 restricted to the last 6 months.

## Citation traversal
- **Kumar, 2608.29025 (closest #1).**
  - Forward (OpenAlex, today): **0 citers**.
  - Backward (9 refs, today): Adam, LSTM, Black–Scholes, Rockafellar–Uryasev CVaR, Leland 1985, Buehler et al. deep hedging, Whalley–Wilmott 1997, Cao et al. (JFDS 2020), deep hedging of long-term derivatives. All classical/base; nothing closer.
  - Full text (arxiv.org/html, today): test window Sep 2023–Dec 2024, 11,546 episodes, **16 sampled days** (one per month), day-blocked bootstrap with 16 blocks; the author writes that the non-significant P&L/CVaR gaps come from the limited number of independent days. This directly motivates the power analysis.
- **FNUG, 10.1145/3858063.3858697 (closest #2).**
  - Forward (OpenAlex, today): **0 citers**.
  - Backward (27 refs, today): Holm 1979, Efron–Tibshirani bootstrap, Künsch 1989, Rockafellar–Uryasev, Leland, Buehler, Davis et al. 1993, Gatheral–Jacquier SVI, Whalley–Wilmott, Ruf & Wang JBES, Empirical deep hedging, Deep Hedging with Options Using the IV Surface, Cont & Vuletić, NTBN, SigFormer, ProtoHedge, EX-DRL, Nian et al. JBF, Enhancing BS delta via DL, Black–Scholes meets imitation learning, neural-SDE hedging. All methods or tools; no benchmark and no joint test across hedgers.
- **Extra hop — Neagu et al., 2504.05521 (closest many-hedger comparison), forward (9, today):** time-inhomogeneous risk-averse RL (ICAIF 2026), time-consistent deep hedging (2609.02014), "Is Deep Hedging RL?" (2607.13353), Adaptive-QLBS, Deep hedging 0DTE (JFS 2026), Huang & Lawryshyn (JRFM 2025), DRL on ATM SPX. No benchmark, no power analysis.

## Closest 3–5 papers
| Paper | Real data / windows | Hedgers compared | Joint (data-snooping) test | Power / MDE | Release | Overlap with this work |
|---|---|---|---|---|---|---|
| Kumar 2608.29025 (arXiv 2026) | BTC, 1 window, 16 days | 3 deep vs BS-delta, Leland, WW | no (pairwise) | no (but names sample size as the cause of non-significance) | no | single-window version of the BTC leg |
| **Chen et al. (8 authors) 2611.10956 (arXiv, Nov 2026) — new today** | SPX, 1 test path 2018–23 | 1 TD3 agent (4 training envs) vs delta and tuned hedge-ratio/no-trade rules | no (clustered + calendar-block CIs) | no (CI includes zero; "single test path") | no | single-agent version of the SPX leg; strongest evidence that claims are under-powered |
| FNUG (ICAIF 2026) | SPX 2018–25 | own method vs delta-vega, IV grid | Holm within own settings | no | no | evaluation protocol for one method |
| Neagu, Godin & Kosseim 2504.05521 (arXiv 2025) | simulated only | 8 DRL vs BS delta | no | no | code | many-hedger race, but simulated |
| François et al. 2407.14736 (arXiv 2024) | sim + real | deep vs delta (pairwise) | no | no | no | pairwise statistical question |

## Verdict: NOVEL (novelty: medium)
- No paper found (33 queries over arXiv, OpenAlex, Semantic Scholar, WebSearch/SSRN/OpenReview; two forward/backward traversals plus one extra hop) releases a real-quote hedging benchmark, runs SPA/RC/StepM/MCS across published hedgers, or reports a power/MDE analysis for hedging claims.
- **New threat paper: 2611.10956** (Chen, Cheng, Hull, Li, Poulos, Shi, Veneris & Wang, Nov 2026). It is the most careful real-data RL-vs-rules comparison yet (tuned rules incl. a no-trade band; calendar-block bootstrap), and it concludes its own 3.1% CVaR gain is not distinguishable from zero over six years. It does not kill this direction (one agent, one asset, one path; no joint test, no power analysis, no benchmark), but it raises the bar: reviewers will expect our SPX leg to include its agent and to explain its non-significance via the MDE curve. It is also a likely scooper if the authors extend to "other markets and longer-term evaluations", as they propose.
- Skeptical reading: every statistical component is textbook and the evaluation design of FNUG/Chen et al. is already careful. The contribution stands on (a) the benchmark resource with two asset classes and ≥12 windows, (b) the CVaR-SPA protocol and (c) a striking power/MDE headline. If the MDE turns out small, the paper drops to an ICAIF-level comparison.

## Phase 5 addendum (author revision, 2026-12-13)
- **2611.10956 authors corrected.** The arXiv abstract page lists eight authors (Chen, Cheng, Hull, Li, Poulos, Shi, Veneris, Wang). It is also re-framed as a *market-maker inventory* task, so its agent is **not** a zoo member. Its non-significance is a small effect (3.1%) over a long window (six years), not a short window.
- **Added precedent:** Kazak & Pohlmeier, "Testing out-of-sample portfolio performance", IJF 2019 (doi:10.1016/j.ijforecast.2018.09.010, `lit.py verify` OK). It studies the power of OOS portfolio horse races. This lowers the novelty of the generic "OOS comparisons are under-powered" framing; the hedging/ES instance (overlapping episodes, a zoo of learned policies, empirical alternatives) is still not covered.
- **Long-window counterexample:** 2510.09247 (nearly 17 years OOS, Sharpe/IR metrics) is now in the gap section and the novelty table.
- **2608.20842** (generator choice reorders hedgers) now motivates running each hedger under its own and the common protocol.
- The verdict is unchanged (**novelty: medium**). No killer was found by the reviewer or in this revision.

## Phase 7 citation audit (2026-12-13)
Method: DOIs via `lit.py verify` (Crossref); arXiv ids via the arXiv abstract page (`citation_title`/`citation_author`/`citation_date` meta tags; the export API returned HTTP 429 → "verified via abs page"); other URLs fetched once. Every id found in proposal.md, related_work.md, novelty_check.md, review.md and references.bib was checked against the title/authors/year claimed.

**arXiv ids (34; all verified via abs page, all match title/authors/year in the bib and text):**

| id | status | fix |
|---|---|---|
| 1911.05620 Ruf & Wang review 2019 | OK | — |
| 2004.08891 Ruf & Wang (arXiv of JBES 2021) | OK | — |
| 2103.01775 Imaki et al. NTBN | OK | — |
| 2107.12041 Alexander, Chen, Imeraj | OK | — |
| 2111.03477 Chen & Li, "Data-driven Hedging of Stock Index Options via Deep Learning" (review.md search log only) | OK | — |
| 2407.14736 François et al. | OK; FRL venue confirmed via OpenAlex (doi:10.1016/j.frl.2024.106590) | — |
| 2407.21138 François et al., IV-surface feedback (search logs only) | OK | — |
| 2504.05521 Neagu, Godin, Kosseim | OK | — |
| 2504.06208 François et al. | OK | — |
| 2505.06383 Paskaramoorthy et al. | OK | — |
| 2506.07299 Buehler, Horvath, Limmer, Schmidt (review.md log only) | OK | — |
| 2508.14757 He, Sutter, Gonon | OK; "NeurIPS 2025" confirmed by abs-page comment | — |
| 2510.09247 Bracha, Sakowski, Michańków | OK | — |
| 2512.12420 Lucius et al. (6 authors) | OK | — |
| 2603.10137 Poddar | OK | — |
| 2603.29994 Arzel, Lehdili | OK | — |
| 2604.15531 Nikolopoulos | OK | — |
| 2605.21696 Zernikov | OK | — |
| 2607.13353 Godin | OK | — |
| 2607.25258 Sakuma | OK | — |
| 2608.18120 Guo, Wang, Zhang, Tradable Itô Signatures (review.md log only) | OK (abs page/OpenAlex date 2026-07-14) | — |
| 2608.20842 Hashimoto et al. | OK | — |
| 2608.27734 Gençay | OK | — |
| 2608.29025 Kumar | OK | — |
| 2609.02014 Zhang, Godin | OK | — |
| 2609.13402 Han et al., diffusion vol surfaces (review.md log only) | OK | — |
| 2609.34474 Dupret, Hainaut, Motte | OK | — |
| 2610.07162 Schneider et al. | OK | — |
| 2611.00958 Zhong | OK | — |
| 2611.10956 Chen, Cheng, Hull, Li, Poulos, Shi, Veneris, Wang | OK (8 authors) | — |
| 2611.25870 Aaslund et al. | OK | — |
| 2611.26652 Cherrat, Kazdaghli, Kerenidis | OK | — |
| 2611.32790 Colombi, Di Francesco, Rossi | OK | — |
| 2611.40654 Bhambu et al. | OK | — |

**DOIs (28; all `lit.py verify` OK, title/authors/year/venue match):** 10.1007/s10479-025-06867-3 (Cont & Vuletić), 10.1007/s10614-026-11415-7 (Liu et al.), 10.1016/j.ijforecast.2018.09.010 (Kazak & Pohlmeier), 10.1016/j.jbankfin.2021.106277 (Nian et al.), 10.1016/j.jeconom.2018.10.008 (Patton, Ziegel, Chen), 10.1016/j.jfs.2026.101535 (Egebjerg), 10.1080/01621459.1994.10476870 (Politis & Romano), 10.1080/07350015.2021.1931241 (Ruf & Wang), 10.1080/14697688.2019.1571683 (Buehler et al.), 10.1080/14697688.2022.2136037 (Mikkilä & Kanniainen), 10.1111/1467-9965.00034 (Whalley & Wilmott), 10.1111/1468-0262.00152 (White), 10.1111/j.1468-0262.2005.00615.x (Romano & Wolf), 10.1111/j.1540-6261.1985.tb02383.x (Leland), 10.1145/3768292.3770347 (ProtoHedge), 10.1145/3858063.3858697 (FNUG), 10.1145/3858063.3858759 (Benhamou et al.), 10.1145/3858063.3858769 (Li, Guo, Luk), 10.1198/073500105000000063 (Hansen SPA), 10.1214/16-aos1439 (Fissler & Ziegel), 10.1214/aos/1176347265 (Künsch), 10.21314/jor.2000.038 (Rockafellar & Uryasev), 10.2139/ssrn.3000465 (Patton et al. SSRN 2017), 10.2139/ssrn.7764318 (Shcherbyna), 10.3390/jrfm18090497 (Huang & Lawryshyn), 10.3905/jfds.2020.1.052 (Cao et al.), 10.3905/jfds.2023.1.125 (Imaki et al.), 10.3982/ECTA5771 (MCS; Crossref lists no authors, Hansen/Lunde/Nason per OpenAlex — consistent).

**Other URLs:** optionsdx.com BTC and SPX product pages → HTTP 200 (`curl -sIL`); Deribit history API (`get_last_trades_by_currency_and_time`, BTC options, 2024-11-30/12-01 window) → GET returned trade JSON, so Nov–Dec 2024 data are still retained today (HEAD returns 400).

**Fixes:** 1 — related_work.md #26 said SPA is the "main joint test"; corrected to "mean-type scores only" to match the revised proposal (StepM is primary). No wrong title/author/year/venue found; nothing removed; references.bib already matches (all 54 entries verified above). No [unverified] item is used as evidence.

## Phase 7 novelty re-check (2026-12-13)
arXiv export API returned HTTP 429, so arXiv was searched through arxiv.org advanced search with a submitted-date filter 2026-06-13 → 2026-12-13, sorted newest first.

| # | source | query (window 2026-06-13→2026-12-13) | hits | relevant |
|---|---|---|---|---|
| P7-1 | arxiv.org advanced search | hedging benchmark | 74 | 0 threats. Hedging-related: 2611.32790, 2608.29025, 2609.02014, 2609.13402, 2608.18120 (known); new: 2611.10333 (Chan & Chu, objective-diversified hedge ratios for stock–market hedging, ES among objectives; not options, no benchmark/joint test/power), 2606.26731 (Sakuma, robust HVA for no-trade bands; simulated), 2612.02887 (MOT robust pricing) |
| P7-2 | arxiv.org advanced search | deep hedging | 23 | 0 threats; all known except 2609.33767 (Tan, Roberts, Zohren, options *trading* with Greek-neutrality penalty; not a hedging benchmark), 2608.01208 (XVA deep hedging) |
| P7-3 | arxiv.org advanced search | option hedging transaction costs | 4 | 0 new relevant (2612.01659 superhedging theory) |
| P7-4 | arxiv.org advanced search | hedging "statistical power" | 0 | 0 |
| P7-5 | arxiv.org advanced search | expected shortfall test power | 1 | 0 (energy paper) |
| P7-6 | arxiv.org advanced search | deep hedging real data expected shortfall bootstrap | 0 | 0 |
| P7-7 | arxiv.org advanced search | Whalley Wilmott | 1 | 2608.29025 only |
| P7-8 | OpenAlex (from 2026-06-13) | benchmark deep hedging real option data statistical power expected shortfall multiple testing | 227 (top 15) | 0 threats: known arXiv items (2610.07162, 2608.18120), Comp. Econ. diffusion RL (known), and low-quality/unrelated journal items |

New papers looked at by abstract (abs page): 2611.10333, 2609.33767, 2606.26731. None proposes a real-quote multi-hedger benchmark, a joint ES test across published hedgers, or an ES power/design table.

**Verdict: unchanged — NOVEL (novelty: medium). No new threat.** 2611.10956 (Chen et al.) and Kazak & Pohlmeier (2019) remain the closest work.

## Phase 7 format check (2026-12-13)
| # | criterion | result | reason |
|---|---|---|---|
| 1 | proposal follows template, ≤2,800 words, Scores with weighted total | PASS | All 13 template headings + header fields present; `wc -w` = 2,800 (at the limit); Scores table ends with weighted total 25.0/37.5 |
| 2 | related_work ≥15 annotated, verified papers incl. closest 3–5 | PASS | 44 annotated entries, all verified in the audit above; closest (Kumar, Chen et al., FNUG, Neagu et al., Bracha et al.) included |
| 3 | novelty_check ≥8 queries, ≥3 sources, ≥2 last-6-months, traversal on 2 closest, comparison table, verdict | PASS | 33 + 8 Phase-7 queries over arXiv, OpenAlex, Semantic Scholar, WebSearch; 7 + 8 restricted to last 6 months; forward/backward on Kumar and FNUG; table and verdict present |
| 4 | every dataset link opened, cost and licence stated, WRDS flagged | PASS (caveat) | OptionsDX pages 200 and Deribit API live today; Tardis/Yahoo/VIX checked in Phase 5; costs stated; OptionsDX licence stated as "not stated by vendor; written request" with fallback; OptionMetrics flagged [WRDS] |
| 5 | every citation passes verification | PASS | 34 arXiv ids + 28 DOIs + 3 URLs verified; 0 failures |
| 6 | fresh-reviewer review.md with Author response covering every required change | PASS | Required changes 1–3 (all sub-items) answered in Author response |
| 7 | timeline reaches a first submittable result for a 2027 deadline on one consumer GPU | PASS | Classical-pair design table by Mar 2027; ICAIF 2027 submission Aug 2027; ~2 GPU-weeks of small models |
