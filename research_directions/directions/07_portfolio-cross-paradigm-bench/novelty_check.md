# Novelty check — portfolio-cross-paradigm-bench (Phase 4, 2026-12-12)

Claim being checked: a **pre-registered benchmark that puts optimization-layer DFL, direct end-to-end policies, model-free DRL and strong classical rules under one protocol**, with (i) free survivorship-light universes, (ii) four mandates (long-only, long-short, cardinality, turnover-capped), (iii) the same cost model in training and evaluation, (iv) rolling regime-stratified splits, and (v) seed × configuration distributions with SPA / MCS / deflated-Sharpe inference and a family × mandate mixed model.

## Search log
Queries 1–10 are from Phase 3 screening (`02_screening/portfolio-cross-paradigm-bench.md`), summarised. Queries 11–20 were run today.

| # | date | source | query | hits | relevant |
|---|---|---|---|---|---|
| 1 | screening | arXiv API | (benchmark OR comparative study OR horse race) AND portfolio AND RL AND (mean-variance OR decision-focused OR end-to-end OR 1/N) | 15 | 2 (2602.17098; 2612.04137) |
| 2 | screening | arXiv API (by date) | (TradeMaster OR PRUDEX OR FinRL OR portfolio benchmark) AND portfolio | 22 | 4 (2302.00586, 2504.02281, 2603.21330, 2603.29086) |
| 3 | screening | OpenAlex ≥2024 | benchmark DFL RL classical portfolio transaction costs statistical tests | 725 | 1 (Turku thesis); 0 DFL benchmarks |
| 4 | screening | OpenAlex ≥2025-06 | portfolio management benchmark DL RL evaluation protocol | 3679 | 1 (Unstable Gains, JFDS 2026) |
| 5 | screening | arXiv API (by date) | (E2E OR DFL OR PtO OR DL) AND portfolio AND 1/N AND (costs OR Sharpe test OR multiple testing) | 4 | 2 (2607.00475; 2605.28853) |
| 6 | screening | WebSearch | NeurIPS D&B portfolio benchmark RL E2E classical costs | 10 | 4 (TradeMaster, QuantBench, FinWorld, PortBench) |
| 7 | screening | arXiv API | "Unstable Gains"; "Decision by Supervised Learning" | 86/4 | 1 (2503.13544) |
| 8 | screening | arXiv API | ti:(benchmark OR comparative OR evaluation) AND (E2E OR DFL OR PtO) AND portfolio | 6 | 0 |
| 9 | screening | Semantic Scholar | benchmark DFL vs DRL portfolio | — | did not run (429) |
| 10 | screening | OpenAlex | Sahu & Bhandari; Gollart & Okhrin abstract checks | 2 | 2 (partial) |
| 11 | **today** | WebSearch | benchmark decision-focused learning vs deep reinforcement learning portfolio 1/N transaction costs 2026 | 10 | 2 (2601.04062 DFL vs PtO only; 2611.35631 PPO study); 0 cross-paradigm |
| 12 | **today**, last 6 months | WebSearch | "portfolio" benchmark "end-to-end" "reinforcement learning" "equal-weight" deflated Sharpe model confidence set arXiv 2026 | 10 | 0 (2605.28853, 2605.17307, 2605.01384, 2610.20037: single new methods vs equal weight; none uses DSR/MCS) |
| 13 | **today** | WebSearch | arXiv 2026 "decision-focused" portfolio benchmark RL "risk parity" mandates long-only cardinality | 10 | 0 (2601.04062; 2508.11856 RL-BHRP method) |
| 14 | **today** | WebSearch | FinWorld platform portfolio benchmark | 10 | 1 (FinWorld 2508.02292, KDD 2026: RL-centred, no DFL) |
| 15 | **today** | arXiv API | `(abs:"decision-focused" OR abs:"end-to-end") AND abs:portfolio AND abs:"reinforcement learning" AND (abs:benchmark OR abs:comparison)` | — | **did not run: arXiv HTTP 429** |
| 16 | **today** | OpenAlex | decision-focused learning reinforcement learning portfolio benchmark comparison | 12,214 (top 15 read) | 1 (2306.10950 already known); 0 cross-paradigm |
| 17 | **today**, last 6 months | OpenAlex (from 2026-06-01 requested) | portfolio benchmark end-to-end optimization reinforcement learning equal weight transaction costs statistical significance | 664 (top 15 read) | 0 (single-method DRL papers, e.g. AlphaZeroBeta FI 2026; SSRN 7383934) |
| 18 | **today**, last 6 months | OpenAlex (from 2026-06-01 requested) | predict-then-optimize portfolio deep reinforcement learning empirical comparison | 10,703 (top 15 read) | 0 |
| 19 | **today** | OpenAlex refs of Unstable Gains | backward traversal (28 refs) | 28 | 1 **new close neighbour: Kruthof & Müller, FRL 2025, DOI 10.1016/j.frl.2025.106866** |
| 20 | **today** | OpenAlex cites | forward traversal of 2607.00475, 2601.04062, 2612.02021 | 1/1/0 | 0 (an SSRN survey; a regularized-SPO CCIS paper) |

Note on 17–18: the OpenAlex `from_date` filter appeared not to bind (older papers came back), so "last 6 months" coverage relies mainly on the top-ranked 2026 items and on query 12. arXiv API was rate-limited all session; arXiv ids were verified through fetched arxiv.org/abs pages instead.

## Citation traversal (two closest papers)
**QuantBench (2504.18600)** — forward (9 citers, OpenAlex, today): Quant-Arena (2610.30113, LLM agents), FactorBench (2610.06947, factor mining), AlphaEval (KDD 2026, alpha mining), "Can LLM-based Financial Investing Strategies Outperform the Market in Long Run?" (KDD 2026), MARS (AAAI 2026, multi-agent RL), DeltaLag (ICAIF 2025), DeepFund (NeurIPS 2025), a macro-investing survey. **None adds DFL or a cross-paradigm, multi-mandate protocol.** Backward: covered in screening (pipeline-level references; no DFL).

**Unstable Gains (JFDS 2026)** — backward (28 refs, today): PPO, DDPG, DQN; White reality check; Harvey–Liu–Zhu "…and the Cross-Section"; EIIE; "Deep RL that Matters"; overfitting in DRL; deflated Sharpe; FinRL ensemble; DRL+MPT (ESWA 2023); RL-for-trading surveys; "Hitchhiker's guide to statistical comparisons of RL"; **Kruthof & Müller (FRL 2025)**; deep deterministic portfolio optimization (JFDS 2020); POE environment. Forward (2): CapRL (LNCS 2026, a DRL method), an SSRN study on leakage in retail ML equity portfolios. **Nothing compares DFL with DRL and classical rules.**

## Closest 3–5 papers
| Paper | Paradigms | Mandates | Costs in training | Multiplicity-aware stats | What is missing vs this work |
|---|---|---|---|---|---|
| QuantBench (arXiv 2025) | pipeline: E2E alloc., MVO, ML predictors | 1 | no | no | DFL layers, mandates, inference |
| Unstable Gains (JFDS 2026) | DRL | 1 | reward | yes | DFL, E2E, classical as a paradigm, mandates |
| Kruthof & Müller (FRL 2025) | SAC vs 1/N | 1 | no | no (many datasets) | DFL, E2E, mandates, multiplicity |
| Pollok & Robik (arXiv 2026) | E2E vs rules | 1 | yes | limited | DFL, DRL, mandates; one asset class |
| Wang & Hasuike (arXiv 2026) | SPO/DFL vs PtO | 1 | penalty | no | DRL, E2E, strong classical (LW-GMV, 1/N) |

## Verdict: NOVEL (novelty: medium)
The specific combination — four paradigms × four mandates × common cost model × seed/config distributions with SPA/MCS/DSR — was not found in 20 queries across arXiv, OpenAlex, WebSearch and two citation traversals. Each neighbour covers one or two paradigms. Novelty stays **medium**: the ingredients (methods, tests, data) are all borrowed, the "1/N is hard to beat" headline is already partly established for DRL (Kruthof & Müller 2025; Unstable Gains), and QuantBench/FinWorld could add a DFL arm. The defensible delta is the DFL-vs-everything comparison, the mandate axis (motivated by 2612.02021), and the pre-registered multiplicity-aware protocol. **New neighbour found today:** Kruthof & Müller, FRL 2025 (DOI 10.1016/j.frl.2025.106866) — must be cited and reproduced as the DRL-vs-1/N sanity check; it is not a killer.

## Post-review addendum (2026-12-13)
The Phase 5 reviewer found four relevant papers this check missed, all verified today with `lit.py verify`: 2311.07633 (PtO/PnO benchmark with a stylised Markowitz QP; NeurIPS 2024 D&B), 2606.09420 (CRSP forecaster benchmark behind a constrained QP with cost sweeps), 2604.24486 (cross-family DL/DRL vs EW/60-40/MVO), and 2605.01176 (SPO turnover inflation). None compares DFL layers, E2E policies, DRL and classical rules under one protocol, so the verdict stays **NOVEL (novelty: medium)**. The delta is narrower: (a) DFL layers on the same leaderboard as E2E/DRL, (b) the mandate axis, (c) date-unit inference with an ex-ante power plan. Cost sweeps and constraint controls are no longer claimed as new.
