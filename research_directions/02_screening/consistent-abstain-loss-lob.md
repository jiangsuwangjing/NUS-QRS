# consistent-abstain-loss-lob — Re-screening (sharpened from cost-aware-lob-training)

**Sharpened idea:** A provably (Bayes-)consistent surrogate loss for the buy / sell / abstain decision under spread and fees. It would show that the standard thresholded 3-class limit-order-book (LOB) labels are inconsistent unless the threshold equals half-spread plus fees. It would add an empirical map of when the surrogate helps, by tick size, spread-to-volatility ratio and fee tier.

## Search log
This log covers only new queries aimed at the sharpened delta: consistent or abstention surrogates, cost-dependent labels and spread thresholds. Queries #11–#12 of the first screening are not repeated.

| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API (relevance) | `("consistent surrogate" OR "calibrated surrogate" OR "Bayes-consistent" OR "H-consistency" OR "classification-calibrated") AND (trading OR financial OR stock OR "order book" OR "transaction cost*" OR profit)` | 10 | 0 in finance. Only generic H-consistency work (learning-to-defer, top-k) |
| 2 | arXiv API (relevance) | `("example-dependent cost" OR "instance-dependent cost" OR "example-dependent costs" OR "cost-sensitive surrogate") AND (consisten* OR calibrat*)` | 0 | 0 |
| 3 | arXiv API (sort=submittedDate) | `("reject option" OR abstention OR "learning to abstain" OR "learning with rejection") AND (surrogate OR consisten*) AND (cost OR costs)` | 13 | **Mao, Mohri & Zhong, predictor-rejector multi-class abstention 2310.14772 (ALT 2024)**, their score-based abstention losses 2310.14770, **Ramaswamy, Tewari & Agarwal 1505.04137** (consistent multiclass with reject option). No finance |
| 4 | arXiv API (relevance) | `(label* OR labelling OR "triple barrier" OR "target construction") AND ("transaction cost*" OR "bid-ask spread" OR spread OR fees) AND (threshold*) AND (classif* OR "machine learning" OR "deep learning") AND (trading OR stock OR crypto* OR "order book")` | 0 | 0 |
| 5 | OpenAlex (from 2025-06-01) | `trading decision abstain classifier transaction cost threshold label Bayes optimal surrogate loss` | 8 | 0 |
| 6 | arXiv API (sort=submittedDate) | `(abstain OR abstention OR "no-trade" OR "selective prediction" OR "selective classification" OR "reject option") AND ("order book" OR "mid-price" OR "high-frequency" OR "bid-ask" OR "trading signal*")` | 1174 (noise) | 0 |
| 7 | WebSearch (Google-style) | `"cost-sensitive" OR "example-dependent cost" classification trading signals abstain "transaction costs" consistent surrogate loss Bayes-optimal trading rule mid-price` | 10 | **Finocchiaro, Shah & Tambe 2502.19522** (cost-agnostic vs cost-sensitive losses, H-consistency); **Scott 1009.2718** (calibrated surrogates, label-dependent costs); **Charoenphakdee et al. 2010.11748** (rejection via cost-sensitive classification) |
| 8 | WebSearch (OpenReview / ACM) | `site:openreview.net OR site:dl.acm.org learning with abstention trading "buy, sell, hold" loss function consistency transaction costs classifier` | 10 | **Chalkidis & Savani, "Trading via Selective Classification" (ICAIF '21, 2110.14914)**, plus 2310.14772 and 2310.14770 |

Two targeted full-text and abstract checks were also run:
- **TLOB 2502.15757** has a section titled "Alternative Threshold Definition Using Average Spread". It proposes and evaluates spread-based label thresholds.
- **ICAIF '26 Shuai & Yang** (10.1145/3858063.3858828) defines its targets with 8 and 16 bp cost hurdles.

Sources: arXiv API, OpenAlex and WebSearch (Google-style and OpenReview/ACM). There are 8 queries, and 3 of them (#3, #5, #6) are restricted to recent work.

## Citation traversal
- **Chalkidis & Savani 2110.14914** (the closest trading-plus-abstention paper)
  - *Forward cites (3):* a Forex decision-support paper (2025), a reject-option survey (ACM Computing Surveys 2025) and an unrelated medical paper. **No follow-up derives consistent abstention losses for trading.**
  - *Backward refs (25):* Chow's reject trade-off, hinge-loss reject option, SelectiveNet, selective classification for DNNs, and boosting with abstention. They use selective classification *post hoc* on a cost-agnostic classifier.
- **Finocchiaro, Shah & Tambe 2502.19522** (the closest theory)
  - *Forward cites (1):* convolutional Fenchel–Young losses (NeurIPS 2025).
  - The abstract shows a strict gap between thresholding a cost-agnostic model and training a cost-sensitive surrogate under limited model capacity. **That is the general form of the sharpened idea's "label threshold vs. cost" argument.**

## Closest prior work
- [Contrasting Cost-Agnostic and Cost-Sensitive Losses under Limited Model Capacity via H-consistency](https://arxiv.org/abs/2502.19522) (Finocchiaro, Shah, Tambe; arXiv preprint, 2025)
  - *What it does:* Proves that cross-entropy with threshold search is not H-consistent where a cost-sensitive surrogate is.
  - *How the sharpened idea differs:* It would specialise this to the 3-action spread-crossing problem with LOB features. That is an application of the theory, not new theory.
- [Predictor-Rejector Multi-Class Abstention: Theoretical Analysis and Algorithms](https://arxiv.org/abs/2310.14772) (Mao, Mohri, Zhong; ALT 2024), with [Consistent Algorithms for Multiclass Classification with a Reject Option](https://arxiv.org/abs/1505.04137) (Ramaswamy, Tewari, Agarwal; arXiv preprint, 2015) and [Calibrated Surrogate Losses for Classification with Label-Dependent Costs](https://arxiv.org/abs/1009.2718) (Scott; arXiv preprint, 2010)
  - *What they do:* Consistent or H-consistent surrogates for abstention and cost-sensitive classification.
  - *How the sharpened idea differs:* Here the "abstain cost" is the spread plus fees and varies by example. It is a direct instance of these frameworks.
- [Trading via Selective Classification](https://doi.org/10.1145/3490354.3494379) (Chalkidis, Savani; ICAIF 2021)
  - *What it does:* Lets a classifier abstain, which yields a trading strategy that can stay out of the market.
  - *How the sharpened idea differs:* Their abstention is post hoc and confidence-based, with no consistency w.r.t. after-cost P&L and no LOB spread.
- [TLOB: A Novel Transformer Model with Dual Attention for Price Trend Prediction with Limit Order Book Data](https://arxiv.org/abs/2502.15757) (Berti, Kasneci; arXiv preprint, 2025)
  - *What it does:* Proposes and evaluates **label thresholds set to the average spread**.
  - *How the sharpened idea differs:* TLOB has no consistency analysis. But the threshold-equals-spread recipe itself is prior art.
- [When Does a Crypto Limit Order Book Model Look Predictive? Target Semantics and Oracle-Population Pipeline Specialization](https://doi.org/10.1145/3858063.3858828) (Shuai, Yang; ICAIF 2026)
  - *What it does:* Uses cost-hurdle targets (8 and 16 bp) on OKX and finds that target definition changes skill only modestly.
  - *How the sharpened idea differs:* That paper is empirical, with no surrogate theory. Its finding lowers the expected payoff of a better loss.

## Delta statement
What remains new is a microstructure-specific instantiation:
- Classical abstention/cost-sensitive consistency theory applied to buy-at-ask / sell-at-bid / abstain with example-dependent spread and fees.
- An empirical map, across tick-size, spread-to-volatility and fee-tier regimes, of when a consistent surrogate beats spread-thresholded 3-class labels and plain return regression.

## Verdict: INCREMENTAL (novelty: medium-low)
The theory half is largely pre-empted.

**The headline claim is wrong as stated.** With linear after-cost payoffs, the Bayes rule is "buy iff E[Δm | x] > c_buy, sell iff E[Δm | x] < −c_sell, else abstain". Three consequences follow:
- Plain squared-loss return regression with a plug-in threshold is *already* consistent.
- The argmax of a thresholded 3-class model is inconsistent for *every* threshold, including half-spread plus fees, because the rule depends on the conditional mean, not on class probabilities. Counter-example: Δm = +10c with probability 0.3 and 0 otherwise. Then E[Δm] = 3c > c, so the optimal action is buy, but the label argmax is "stationary".
- So the "consistent unless threshold ≠ half-spread + fees" framing must be corrected. The corrected result is a short proposition.

**The other pieces are already taken:**
- Abstention and cost-sensitive surrogate consistency (Ramaswamy et al. 2015; Mao, Mohri & Zhong 2024; Scott 2010).
- The cost-agnostic versus cost-sensitive capacity gap (Finocchiaro et al. 2025).
- Spread-set thresholds (TLOB 2025) and abstaining trading classifiers (ICAIF '21).

**What could rescue it:** an *H-consistency / limited-capacity* result specific to LOB models, showing when the regression plug-in loses to a cost-sensitive surrogate, plus the empirical microstructure map. That is publishable at ICAIF, but not a NOVEL A* contribution.

## Feasibility
- **Data.** None of these hosts was opened in this session; the links are carried over from the first screening.
  - [Binance public data](https://github.com/binance/binance-public-data): trades and aggTrades, plus futures bookTicker (L1 bid/ask, which is enough for spread-aware payoffs).
  - [LOBSTER](https://vdc.univie.ac.at/data-access/lobster) samples, for large- versus small-tick equities.
  - Optional crypto L2 from [Tardis.dev](https://docs.tardis.dev/) (paid).
  - Fee tiers come from public exchange fee pages [not opened].
  - FI-2010 is unusable, because its prices are normalised.
- **Compute:** one consumer GPU.
- **Effort:** about 4 person-months for the empirical study and corrected proposition. Add about 2 if an H-consistency bound is attempted.
- **Skills gap:** the empirical part is small. The H-consistency theory is a real gap for an undergraduate working without a theory mentor.
- **[WRDS]:** not needed. TAQ would only broaden the equity side.
- **Feasibility score: 4/5** for the empirical version, 2–3/5 for an A*-grade theory version.

## Venue fit
- **ACM ICAIF:** the natural venue. The target-semantics, METT and selective-classification papers are all there.
- **ECML-PKDD (ADS track):** possible if the empirical map is strong.
- **NeurIPS / ICML:** unlikely unless a genuinely new consistency result emerges, for example for capacity-limited LOB models with example-dependent, heavy-tailed costs.
