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
