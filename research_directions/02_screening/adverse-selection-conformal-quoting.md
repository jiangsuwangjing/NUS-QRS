# adverse-selection-conformal-quoting — Re-screening (sharpened from lob-conformal-quoting)

**Sharpened idea:** Use online conformal risk control (CRC) to bound a market maker's expected adverse-selection loss per fill, measured as markout after the fill. Combine it with conformal survival models for censored fill times. Together they set quote offsets under a toxicity budget, with a finite-sample, drift-robust guarantee.

## Search log
This log covers only new queries aimed at the sharpened delta: conformal risk control, decision-level conformal methods, conformal survival, adverse-selection quoting and markout. Queries #10–#11 of the first screening are not repeated.

| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API (sort=submittedDate) | `(all:conformal OR all:"risk control" OR all:"distribution-free") AND (all:"market making" OR all:"market maker" OR all:"adverse selection" OR all:markout OR all:"toxic flow" OR all:"order flow toxicity")` | 9 | 0. Only stochastic-control and AMM market-making papers |
| 2 | arXiv API (sort=submittedDate) | `("conformalized survival" OR "conformal survival" OR "survival analysis" OR censored) AND ("fill probability" OR "time-to-fill" OR "time to fill" OR "limit order" OR "execution probability" OR "order execution")` | 5 | 0 conformal. Point-estimate fill-survival models (KANFormer 2512.05734, 2306.05479); 2605.19584 (COLT '26 online market making) |
| 3 | arXiv API (sort=submittedDate) | `("conformal decision theory" OR "online conformal risk control" OR "conformal controller" OR "risk-controlling prediction") AND (decision OR control OR action)` | 36 | **2611.17059** (online CRC with delayed feedback, Nov 2026); **2511.01032** (conformal risk-aware online energy-storage arbitrage). Nothing in market making |
| 4 | OpenAlex (from 2025-06-01) | `market making quote placement adverse selection markout risk budget distribution-free guarantee online calibration` | 1 | **Noguer Alonso, "Quoting Under a Misspecified Fill Law …" (Zenodo, Sept 2026)** |
| 5 | Semantic Scholar | `conformal prediction market making quotes adverse selection` | 102 (the first try returned nothing; the retry succeeded) | **Barzykin et al. 2508.20225** (optimal quoting under adverse selection and price reading, stochastic control); Barzykin 2603.07752 (FX slippage control). 0 conformal |
| 6 | OpenAlex (from 2025-06-01) | `conformal survival analysis censored time-to-event online finance limit order execution` | 65 (noise) | 0 |
| 7 | arXiv API (sort=submittedDate, q-fin categories) | `(all:conformal) AND (cat:q-fin.TR OR cat:q-fin.CP OR cat:q-fin.MF) AND (all:quote OR all:quoting OR all:spread OR all:liquidity OR all:execution OR all:"limit order")` | 8 | 0 |
| 8 | arXiv API (sort=submittedDate) | `ti:"conformalized survival" OR ti:"conformal survival" OR (ti:conformal AND ti:censored)` | 12 | Candès, Lei & Ren 2103.09763 and many 2024–26 extensions, e.g. 2611.15724 (censored life-history data). **All biomedical or generic; none in finance** |
| — | WebSearch (SSRN/arXiv/OpenReview; Google-style) | `"conformal" "market making" … adverse selection markout`, and `conformalized survival analysis limit order fill time censored …` | not run | The shared WebSearch budget was exhausted before these ran. Semantic Scholar is the third source instead |

Sources: arXiv API, OpenAlex and Semantic Scholar. WebSearch was unavailable for this idea. There are 8 completed queries, and 7 of them are restricted to recent work: the arXiv queries sorted by submittedDate and the OpenAlex queries from 2025-06-01.

## Citation traversal
- **Cheung et al. 2612.12087** (adverse selection plus fill timing, competing risks, 7 Dec 2026)
  - *Forward cites:* 0, because it is too new.
  - *Backward refs (16):* DeepHit and Dynamic-DeepHit, competing-risk concordance, Glosten–Milgrom, Kyle, the two fill-probability survival papers (Quantitative Finance 2022/2024), DeepLOB, and Lo, MacKinlay & Zhang's limit-order execution models.
  - **There are no conformal, risk-control or guarantee references.**
- **Wu, Yi, Xu, Anderson 2511.01032** (conformal risk-aware online energy-storage arbitrage)
  - *Forward cites (7):* all in energy and batteries:
    - state-aware conformal risk allocation for PV-battery dispatch (CICED 2026);
    - conservative guard bands against the optimiser's curse (Operations Research Perspectives 2026);
    - AlphaSearch (KDD '26);
    - reachability guarantees for energy arbitrage.
  - *Backward refs (31):* Conformal Risk Control, online risk control (Feldman et al.), Conformal Decision Theory, conformal PID, end-to-end conformal calibration, conformal risk training and adaptive conformal inference (ACI).
  - **The decision-level conformal toolkit is mature, and is being applied to *energy* market trading, but not to securities market making.**

## Closest prior work
- [Adverse Selection and Fill Timing in Limit Orders: A Dynamic Competing-Risks Framework](https://arxiv.org/abs/2612.12087) (Cheung, Feng, Srinivas, Ramakrishnan; arXiv preprint, Dec 2026)
  - *What it does:* Jointly predicts time-to-fill and toxic versus benign fills, and cuts toxic cost in a passive-order backtest.
  - *How the sharpened idea differs:* It gives point predictions with no finite-sample guarantee and no two-sided quote-offset control. The sharpened idea wraps exactly this kind of model in a risk-control layer.
- [Online Energy Storage Arbitrage under Imperfect Predictions: A Conformal Risk-Aware Approach](https://arxiv.org/abs/2511.01032) (Wu, Yi, Xu, Anderson; arXiv preprint, 2025)
  - *What it does:* Online conformal risk calibration of a trading (arbitrage) decision in electricity markets.
  - *How the sharpened idea differs:* There, the loss is observed every period whatever the action. Here, the markout is observed only when a fill occurs, and the fill probability depends on the controlled quote offset. That is action-dependent censoring.
- [Conformal Decision Theory: Safe Autonomous Decisions from Imperfect Predictions](https://doi.org/10.1109/icra57147.2024.10610041) (Lekeufack, Angelopoulos, Bajcsy, Jordan, Malik; ICRA 2024), with [Achieving Risk Control in Online Learning Settings](https://arxiv.org/abs/2205.09095) (Feldman, Ringel, Bates, Romano; arXiv preprint, 2022; TMLR per OpenAlex)
  - *What they do:* Online calibration of a decision parameter so that realised risk stays below a budget.
  - *How the sharpened idea differs:* It instantiates this template. The new part would be risk *per fill*, which is a ratio, possibly non-monotone in the offset, and observed only on fills.
- [Capacity-Constrained Delayed Feedback for Online Conformal Risk Control](https://arxiv.org/abs/2611.17059) (Wang, Simeone; arXiv preprint, Nov 2026)
  - *What it does:* Online CRC when loss feedback arrives late.
  - *How the sharpened idea differs:* Markouts are delayed feedback, so this piece is being worked out generically. Action-dependent observation (fills) is not covered.
- [Quoting Under a Misspecified Fill Law: Order-Book Queues, Adverse Selection, and Inventory-Control Certificates](https://doi.org/10.5281/zenodo.22759527) (Noguer Alonso; Zenodo monograph, Sept 2026)
  - *What it does:* Value-loss certificates for quoting policies under fill-law misspecification. The abstract states that these are conditional guarantees from synthetic calculations, without empirical fill calibration or profitability.
  - *How the sharpened idea differs:* The sharpened idea is data-driven and distribution-free, uses real L2 data and controls the markout budget online.
- Also relevant:
  - [Optimal Quoting under Adverse Selection and Price Reading](https://arxiv.org/abs/2508.20225) (Barzykin, Bergault, Guéant, Lemmel; arXiv preprint, 2025), a model-based HJB quoting baseline.
  - [Conformal Kelly](https://arxiv.org/abs/2608.01494) (ICAIF 2026 per arXiv comment), which warns that coverage need not translate into economics.

## Delta statement
No paper found controls a market maker's *adverse-selection risk per fill* with a distribution-free online guarantee. That loss is observed only on fills whose probability depends on the controlled quote offset, so it is action-dependent and censored. No paper couples that control with conformal fill-time bounds to set two-sided quotes on real LOB data.

## Verdict: NOVEL (novelty: medium)
The combination is unclaimed, and the sharpened version has a real technical hook beyond "apply CRC". Online CRC and Conformal Decision Theory assume the loss is observed after every action and is monotone in the control parameter. Per-fill markout breaks both assumptions:
- deeper quotes fill less often, but their fills can be *more* toxic;
- non-fills censor the loss.

Skeptically, if the paper only plugs markouts into Conformal Decision Theory or online CRC, reviewers will call it INCREMENTAL. The tools are mature (2511.01032 already does conformal risk-aware trading in energy markets) and the delayed-feedback piece is being solved generically (2611.17059). The economic claim also rests on L2-based fill simulation with unidentified queue position, and Conformal Kelly shows that guarantees need not pay. Novelty holds only if the action-dependent censoring is handled and the queue-position sensitivity is reported.

## Feasibility
- **Data.** None of these hosts was opened in this session; the links are carried over from the first screening.
  - [Binance public data](https://github.com/binance/binance-public-data): trades and aggTrades, plus futures bookTicker and bookDepth.
  - Self-recorded public websocket L2, or [Tardis.dev](https://docs.tardis.dev/) L2 (paid).
  - [LOBSTER](https://vdc.univie.ac.at/data-access/lobster) samples for an equity check.
  - Fills must be simulated from L2 under queue-position assumptions. Bound this weakness and report sensitivity to it.
- **Compute:** one consumer GPU is ample; the conformal layers are cheap.
- **Effort:** about 6 person-months:
  - 1 for the data and fill simulator;
  - 1 for the fill-time survival and markout models;
  - 2 for the risk-control layer, including handling action-dependent censoring, for example inverse-propensity-weighted losses or per-quote rather than per-fill risk;
  - 2 for backtests against Avellaneda–Stoikov (AS) and fixed-spread baselines, and writing.
- **Skills gap:** moderate to high. Conformal survival with censoring weights and online risk control under action-dependent feedback go beyond basic probability. Market-making maths is manageable, and the CFA L1 and bank-risk background helps with markouts.
- **[WRDS]:** not needed.
- **Feasibility score: 3/5.** It is 4/5 if the risk is redefined per quote-interval, which is monotone and observed, at the cost of some novelty.

## Venue fit
- **KDD (ADS track), CIKM or ICDM:** methods plus streaming application.
- **ACM ICAIF:** the safest venue (Conformal Kelly and the fill-and-toxicity papers are there).
- **NeurIPS / ICML:** only with a new online risk-control guarantee under action-dependent, censored feedback, which is the genuinely publishable theoretical core.
