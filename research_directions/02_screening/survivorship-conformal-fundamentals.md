# survivorship-conformal-fundamentals — Re-screening (sharpened from coherent-conformal-financials)

**Sharpened idea:** Survivorship-corrected conformal forecasting of firm fundamentals. The paper would first show that intervals validated only on surviving firms under-cover once firms that later delist are included. It would then fix this with censoring-weighted (survival / inverse-probability-of-survival) conformal prediction, using public SEC XBRL data with exits identified from Form 15/25 filings.

## Search log
All queries are new and target the delta: conformal methods under survivorship, attrition or censoring, and survivorship in fundamentals forecasting. The first screening's queries #7–#8 are not repeated.

| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(all:conformal) AND (all:"missing outcomes" OR all:"missing outcome" OR all:attrition OR all:"informative dropout" OR all:"missing not at random" OR all:"selection bias" OR all:"sample selection" OR all:"missing at random")` | 25 | 7: **2604.00504 (conformal under experimental attrition)**, 2607.02898 (conformalized Lee bounds, sample selection), 2510.18149 (conformal for missing data, multiply robust), 2508.15489 (multiply robust conformal risk control, coarsened data), 2606.11136 (dyadic regression, complex missingness), **2605.17705 (Tu & Giesecke, online conformal for non-exchangeable panels)**, 2403.03868 (selection-conditional) |
| 2 | arXiv API (**sort=submittedDate**) | `(all:conformal) AND (all:censor* OR all:survival OR all:"right-censored" OR all:dropout OR all:attrition)` | 392 (top 30 read) | 1: 2611.15724 (conformal for censored life-history / multistate data). The rest is mostly conformal-field-theory noise. |
| 3 | arXiv API | `(all:survivorship OR all:delist* OR all:"survivor bias" OR all:"survival bias") AND (all:forecast* OR all:prediction OR all:"machine learning") AND (all:earnings OR all:fundamentals OR all:"financial statement*" OR all:firms OR all:accounting)` | 6 | 0 (2311.10756 is an earnings RNN with no survivorship calibration) |
| 4 | OpenAlex (from 2023) | `survivorship bias delisted firms machine learning earnings forecast evaluation` | 93 | 1 tangential: 2602.14233 (Kong et al., a bias taxonomy for evaluating finance LLMs, including survivorship). The others are generic reviews. |
| 5 | OpenAlex (from **2025-06-01**) | `conformal prediction missing outcomes inverse probability weighting attrition coverage` | 54 | 3: SSRN 6503641 (the same work as 2604.00504), 2607.02898, 2509.12533 (transporting predictions to partially unobserved outcomes). **No finance work.** |
| 6 | arXiv API (**sort=submittedDate**) | `(all:conformal OR all:"prediction intervals" OR all:"distribution-free") AND (all:firm* OR all:earnings OR all:bankruptcy OR all:default OR all:delist* OR all:"corporate") AND (all:panel OR all:missing OR all:attrition OR all:selection OR all:censor*)` | 21 | 0 new (EPSBench 2610.38293 was already known) |
| 7 | WebSearch-SSRN | `site:papers.ssrn.com survivorship bias delisted firms earnings forecasts machine learning prediction intervals evaluation` | 10 | 0 on interval calibration or survivorship. The hits are point-forecast ML earnings papers (van Binsbergen et al., *Man vs. Machine Learning* and its corrigendum; Dichev et al.). |
| 8 | WebSearch-OpenReview | `site:openreview.net conformal prediction "missing not at random" OR "informative missingness" OR attrition …` | — | **Not run:** the shared WebSearch budget for this turn was used up. |
| 9 | Semantic Scholar | `conformal prediction survivorship bias delisted firms forecasting` | — | No response (empty or timeout) |
| 10 | OpenAlex (from 2020) | `delisting bias survivorship accounting fundamentals forecast accuracy firms that stop filing` | 20 | 1: Forma (already known) |
| 11 | arXiv API | `(all:conformal OR all:"coverage guarantee") AND (all:survivorship OR all:"survivor bias" OR all:delisting OR all:"firm exit" OR all:"truncation by death")` | **0** | — |
| 12 | arXiv API | `(all:conformal) AND (all:"truncation by death" OR all:"terminal event" OR all:"competing risks" OR all:"semi-competing")` | 2 | 1: **2610.08602 (conformal cause-of-failure sets under competing risks, with censoring weights)** |

## Citation traversal
- **Forma, 2608.11327 (the closest application).**
  - **Full-text check:** *"a cell at horizon h is scoreable only if the firm reports at t+h, so long-horizon evaluation conditions on realized survivors; comparisons remain fair … but level interpretations carry that caveat."* The paper also designs slots "ex ante" to avoid "a survivorship and look-ahead leak".
  - The survivor problem is therefore **acknowledged but not corrected**.
  - **Forward (2):** 2612.05014 (same group) and an ORP 2026 LSTM profit-prediction paper. **Nobody has taken up the survivor caveat.** The backward references were covered in the first screening.
- **Song, 2604.00504 (the closest method: conformal under attrition).**
  - **Backward (52):** the full toolkit the sharpened idea would reuse.
    - Weighted conformal under covariate shift (Tibshirani et al. 2019).
    - Lei & Candès (JRSSB 2021).
    - Lee (2009) bounds; Heckman (1979); Hausman & Wise (1979) on attrition.
    - Horowitz & Manski (2000) on nonignorable missing outcomes.
  - **Forward:** 0.
- **Candès, Lei & Ren, Conformalized Survival Analysis (2103.09763).** I scanned the 200 newest citers for finance, firm, default or delisting terms.
  - Doubly robust conformalized survival (Sesia & Svetnik, ICML 2025).
  - Weighted conformal survival under covariate shift (2512.03738).
  - Conformal survival bands (PMLR 2025).
  - Conformalized survival counterfactuals (ICLR 2026).
  - Fraud detection with delayed feedback (finance, tangential).
  - **No application to firms, delisting or fundamentals.**

## Closest prior work
1. **[Long-Horizon Forecasting of Complete Financial Statements with Forma](https://arxiv.org/abs/2608.11327)** (ACM ICAIF 2026), by Johnson, Jiang, Chaudhuri, Chen, Falvey & O'Cofaigh.
   - **What it does:** probabilistic (Gaussian) statement forecasts on Compustat. It states that long-horizon evaluation conditions on realized survivors.
   - **How the sharpened idea differs:** it would quantify that survivor gap for interval coverage and correct it, on public XBRL data.
2. **[Conformalized Survival Analysis](https://arxiv.org/abs/2103.09763)** (arXiv preprint, 2021; I did not verify the journal version), by Candès, Lei & Ren.
   - **What it does:** censoring-weighted conformal lower bounds on survival *times*.
   - **How the sharpened idea differs:** the target here is a fundamentals *value* whose observation is truncated by firm exit, not a time-to-event. The weighting machinery is the same.
3. **[Conformal Inference of Counterfactuals and Individual Treatment Effects](https://doi.org/10.1111/rssb.12445)** (JRSSB, 2021), by Lei & Candès, together with **[Conformal Prediction Under Covariate Shift](https://arxiv.org/abs/1904.06019)** (arXiv 2019; NeurIPS per OpenAlex), by Tibshirani, Barber, Candès & Ramdas.
   - **What they do:** weighted conformal prediction for missing-at-random outcomes. **This is exactly the proposed "fix"**: reweight calibration survivors by 1/P(survive | x).
   - **How the sharpened idea differs:** application domain only.
4. **[Conformal Inference for Experimental Attrition in Social Science Research](https://arxiv.org/abs/2604.00504)** (arXiv preprint, 2026), by Xiangyu Song.
   - **What it does:** conformal prediction under attrition, including nonignorable attrition (Lee-type bounds per its references).
   - **How the sharpened idea differs:** domain (social-science experiments). Methodologically it is the same problem, with firm exit as attrition.
5. **[Online Conformal Prediction for Non-Exchangeable Panel Data](https://arxiv.org/abs/2605.17705)** (arXiv preprint, 2026), by Tu & Giesecke.
   - **What it does:** weighted online conformal for panels in which only some units' outcomes are revealed, motivated partly by financial panels.
   - **How the sharpened idea differs:** I read only the outline. It appears to treat revelation as feedback probabilities rather than informative exit, and it does not address survivorship or delisting.

Also relevant:
- [2610.08602](https://arxiv.org/abs/2610.08602): competing-risks prediction sets.
- [Sesia & Svetnik 2412.09729](https://arxiv.org/abs/2412.09729): doubly robust conformalized survival.
- [2607.02898](https://arxiv.org/abs/2607.02898): conformalized Lee bounds.
- [Kong et al. 2602.14233](https://arxiv.org/abs/2602.14233): survivorship listed as an LLM-finance evaluation bias.

## Delta statement
Nobody has measured how survivor-conditioned calibration inflates the apparent coverage of fundamentals forecasts, or corrected it. Queries #3, #6, #10 and #11, and Forma's forward citations, found nothing. **The proposed correction, however, is off-the-shelf weighted or doubly robust conformal prediction under missing-at-random outcomes.** The genuinely new piece would be a well-posed estimand for exiting firms. One example is **exit-aware prediction sets** on the extended space {value} ∪ {exit: bankruptcy / acquired / going-dark}, which are scoreable for *every* firm.

## Verdict: INCREMENTAL (novelty: medium-low)
The finance gap is real and Forma explicitly leaves it open. But the "fix" is standard conformal-under-MAR-missingness reweighting (Tibshirani et al. 2019; Lei & Candès 2021; Candès, Lei & Ren), and conformal methods for attrition and nonignorable selection already exist (Song 2026; 2607.02898).

There is also a conceptual problem: **truncation by death**. A delisted firm's post-exit fundamentals do not exist, so "under-coverage once delisted firms are included" can only be measured in two ways:
- **(a)** on horizons where exiting firms still report before exit. This is a measurable test: calibrate on firms that survive to t+H, then evaluate at h<H on all firms that still report.
- **(b)** under a MAR assumption, which is implausible for distress exits. Without it you are pushed to Lee-type bounds, and those give wide sets.

A domain-expert reviewer will see "weighted conformal applied to Compustat-like data". **To reach NOVEL (medium):** reframe around exit-aware composite prediction sets that jointly cover value or exit type, combining 2610.08602-style competing-risk sets with regression. Then show that survivor-calibrated intervals are miscalibrated exactly for distressed firms. Query #12 found no such joint continuous-plus-terminal-event conformal set.

## Feasibility
*Link check:* sec.gov is blocked by the sandbox proxy, so none of these was opened.
- **Data:**
  - [SEC Financial Statement Data Sets](https://www.sec.gov/dera/data/financial-statement-data-sets) (bulk XBRL, 2009 onward, point-in-time by filing date).
  - The [EDGAR XBRL APIs](https://www.sec.gov/edgar/sec-api-documentation) (companyfacts/frames).
  - The [EDGAR full-index](https://www.sec.gov/Archives/edgar/full-index/), for exit labels:
    - Form 25/25-NSE: delisting.
    - Form 15: deregistration. It is noisy, because it includes going-dark firms.
    - 8-K Item 1.03 (bankruptcy) and Item 2.01 (completed acquisition): exit *type*.
  - CRSP delisting codes would give cleaner labels **[WRDS]**, and I/B/E/S consensus could serve as a baseline **[WRDS]**.
- **Compute:** small. Gradient boosting or a small sequence model, plus conformal calibration and survival/propensity models, all fit on a CPU or one GPU.
- **Effort:** about 5–6 person-months.
  - XBRL tag standardisation: 1.5–2 months.
  - Exit labelling and type classification from filings: about 1 month.
  - Methods and experiments: about 2 months.
  - Write-up: about 1 month.
- **Skills gap (significant for this researcher):**
  - Weighted and doubly robust conformal theory.
  - Missing-data identification (MAR vs MNAR, Lee bounds).
  - Survival / competing-risks modelling.
  - Accounting data engineering.
- **Score: 3/5.** It rises to 3.5 if scoped to the empirical diagnosis plus off-the-shelf weighted conformal, but novelty then drops further.

## Venue fit
- **ACM ICAIF:** the main fit, as a direct follow-up to Forma's stated caveat.
- **KDD ADS or CIKM applied:** possible, with a public XBRL-plus-exit benchmark.
- **NeurIPS/ICML:** plausible only for the exit-aware composite-set method with guarantees, which is a stretch for a solo undergraduate in 6–9 months.
