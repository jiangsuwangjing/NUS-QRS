# Novelty check — agent-eval-power-audit (Phase 4, 2026-12-12/13)

**Claim checked:** a cross-benchmark measurement study of LLM-trading-agent leaderboards. It (i) fits a crossed random-effects model with a common-day shock (backbone × scaffold × seed × window) to released per-run logs; (ii) reports per-benchmark minimum detectable Sharpe/alpha gaps and required days, seeds and windows; (iii) counts surviving published pairwise claims, using log-level tests plus a bounded summary-level audit; and (iv) gives a paired, factor-control-variate e-process whose expected stopping time follows from the fitted components.

## Search log
Queries 1–21 are from Phase 3 screening (`02_screening/agent-eval-power.md`, queries 1–11; `agent-eval-power-audit.md`, queries 12–21) and are summarised here. Queries 22–29 were run today.

| # | date | source | query (short) | hits | relevant |
|---|---|---|---|---|---|
| 1 | screening | arXiv API | (power OR sample size OR variance components) AND (LLM OR agent) AND (trading OR portfolio) | 24 | 2 (2608.27734; 2512.21326) |
| 2 | screening | arXiv API (date) | (anytime-valid OR e-process OR e-value) AND (trading OR Sharpe OR backtest) | 58 | 4 (2611.03384; 2612.17256; 2611.31539; 2609.27051) |
| 3 | screening | arXiv API (date) | (benchmark OR leaderboard OR arena) AND "trading agent" AND (significance OR seed OR variance) | 13 | 4 (2611.19530; 2610.05077; 2612.09395; 2510.02209) |
| 4 | screening | OpenAlex ≥2025-06 | statistical significance LLM trading agent benchmark luck skill | 115 | 3 |
| 5 | screening | arXiv API | skill AND luck AND LLM AND trading | 2 | 1 (2611.19530) |
| 6 | screening | arXiv API (date) | generalizability theory / random effects AND LLM evaluation | 92 | 1 generic (2611.41619) |
| 7 | screening | WebSearch-SSRN | LLM trading agents significance leaderboard seeds power | 10 | 3 |
| 8 | screening | WebSearch-OpenReview | trading agent benchmark variance seeds power anytime-valid | 10 | 2 |
| 9 | screening | arXiv API (date) | (control variate OR common shock OR paired) AND (e-process OR confidence sequence) AND (arena OR leaderboard) | 10 | 4 generic (2609.32248; 2609.32211; 2608.06362) |
| 10 | screening | OpenAlex ≥2025-06 | how many trading days needed to rank LLM trading agents | 281 | 0 direct |
| 11 | screening | OpenAlex cites | forward cites of 2512.21326 | 3 | 1 generic (2609.33012) |
| 12–21 | screening (3b) | arXiv / OpenAlex / S2 / WebSearch | minimum detectable / reanalysis of named benchmarks / paired factor-adjusted e-tests / variance components | — | 1 new (2605.16895 Alpha Illusion); others already known |
| 22 | **today** | arXiv API (date) | ("trading agent(s)") AND (variance OR power OR "sample size" OR seeds OR significance) | — | **did not run: arXiv HTTP 429** |
| 23 | **today, last 6 months** | OpenAlex from 2026-06-01 | statistical power seed variance LLM trading agents benchmark leaderboard ranking reliability | 339 (top 15 read) | 1 **possible threat**: "Ranking Inside the Noise Band on Finance-ML Leaderboards" (SSRN 7729500); 1 marginal (2606.19704 predictive validity of agent leaderboards, generic; arXiv verify failed → not cited) |
| 24 | **today, last 6 months** | OpenAlex from 2026-06-01 | re-analysis published leaderboard LLM agents trading significance paired test Sharpe difference | 14 | 0 direct (LiveOption 2609.33470; AutoAlphaBench 2611.37610; in-loop deflation 2611.14539; all off-target) |
| 25 | **today** | WebSearch | "Ranking Inside the Noise Band" finance leaderboards Chowdhury Sadat | 10 | 0: the paper is not indexed outside SSRN/Crossref |
| 26 | **today** | WebFetch SSRN abstract page 7729500 | — | — | **HTTP 403**: abstract unread |
| 27 | **today** | WebSearch | "noise band" leaderboard finance ML ranking SSRN 2026 | 10 | 1 marginal: SharpeBench (HackerNoon blog; open-source DSR + pass^k gate, no paper, unverified, not cited); "How Far Down the Backtest Leaderboard Should You Trust?" (Preprints.org, strategy search not agents; unverified) |
| 28 | **today** | WebSearch | SharpeBench AI trading agents deflated Sharpe arXiv | 10 | 0 new papers (2608.27734, 2610.05077, 2605.16895, all known) |
| 29 | **today** | WebSearch + GitHub page reads | StockBench / LiveTradeBench repositories and logs | 2×10 | data check only (see proposal "Data") |

Sources used: arXiv API, OpenAlex, Semantic Scholar (screening), WebSearch (SSRN, OpenReview, general), WebFetch, GitHub/HF pages. Recent-only today: #23, #24.

## Citation traversal (today)
- **rta-bench-1 (2611.19530), forward:** 2 citers (QBX 2612.10760; 2611.22177). Neither does variance or power work. **Backward** (from screening, 50 refs): Newey–West, White, Lo, Deflated Sharpe, plus the benchmarks. Nothing closer.
- **The Alpha Illusion (2605.16895), forward:** 13 citers, including Grid Is the Alpha (ICAIF 2026), Inside the Trading Loop (2611.11657), Beta-not-Alpha, UQ for financial foundation models survey (ICAIF 2026), a look-ahead non-interference paper, and the "Operating-Layer Dominance" position paper. None pools benchmarks, estimates variance components or re-tests leaderboard claims. **Backward:** Lo (2002), StockBench, AMA, FinBen and Agent Trading Arena; these are audit targets, not competitors.
- **PROMOTE (2611.03384):** 0 forward citations (screening). Its backward references are methodological (SPA, Romano–Wolf, betting CS, e-backtesting).

## Closest papers
| Paper | What it does | What it lacks vs this work |
|---|---|---|
| Beta, Not Alpha (2611.19530) | One benchmark, seed spread, factor/alpha splits | Variance model, MDE, cross-benchmark re-test, paired e-process |
| Alpha Illusion (2605.16895) | Position paper; Sharpe-SE argument; P1–P6 | Any measurement |
| 91-paper audit (2611.18934) | Codes reporting practices | Re-testing of gaps; power |
| PROMOTE (2611.03384) | Single-strategy cost-aware e-process | Pairing, common-shock control variate, variance-calibrated stopping |
| AV-AIVAT (2608.06362) / e-leaderboards (2609.32248) | Control-variate anytime-valid agent evaluation (poker) / bounded-score e-leaderboards | Trading returns: heavy tails, autocorrelation, factor structure, seeds × windows |
| SSRN 7729500 (unread) | Unknown: title suggests noise-band ranking on finance-ML leaderboards | Unknown. **Must read before committing** |

## Data go/no-go (the gating question)
Usable per-run logs: **rta-bench-1** (67 replayable entries with seeds) and **AI-Trader v1** (per-model position histories, 3 markets, single run). Partial: DeepFund (sample DB only; live site down), AMA (Supabase-backed Space, no file release). None: StockBench (inputs only), LiveTradeBench (site down, logs not committed). Verdict: **GO**. Two log-level benchmarks plus own seed runs plus a bounded summary-level audit is enough. Reported numbers alone would support only a sensitivity analysis.

## Verdict: NOVEL — novelty: medium
No paper found measures variance components, MDEs and claim survival across LLM-trading benchmarks, or calibrates a paired factor-adjusted e-process to them. The ingredients are known: generic noise decomposition, control-variate e-processes (AV-AIVAT) and single-strategy e-gates (PROMOTE). The contribution therefore rests on the measurement and the artifact. **Open threat:** SSRN 7729500 (title and authors verified via Crossref; abstract not readable from here). If it re-tests LLM-agent leaderboards, reposition toward the variance-component D-study and the e-process.
