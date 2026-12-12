# vintage-text-nowcast — Novelty screening

**Idea:** Macro nowcasting (GDP, CPI) that feeds point-in-time text encoder features (ChronoBERT/ChronoGPT over dated Fed and news text) into a vintage-consistent model trained and evaluated on ALFRED real-time vintages, producing **density** forecasts (gap GM-A6). *Clarification:* the claimed delta is the triple combination: PIT text, real-time vintages and density forecasts.

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API (sort=**submittedDate**) | `(all:nowcast* OR all:"macroeconomic forecasting") AND (all:text OR all:news OR all:LLM OR all:"language model" OR all:"Beige Book" OR all:FOMC)` | 128 | 5: LiveMacroEval 2608.30110, 2606.22719, Fake Date Tests 2601.07992, 2512.21031 (Chib et al., macro transformer), 2608.23064 (sequentially valid inference for probabilistic inflation forecasts). The rest is weather noise. |
| 2 | arXiv API | `(all:"real-time" OR all:vintage* OR all:ALFRED OR all:"data revisions") AND (all:nowcast* OR all:GDP OR all:inflation) AND (all:text OR all:news OR all:"language model" OR all:neural OR all:"machine learning")` | 131 | 6: **Barbaglia et al. 2401.07179 (JAE 2024, text + vintages)**, **2611.21554**, 2410.20198 (LLM news sentiment and inflation), 2608.09033 (real-time vs revised ML), 2012.08155, Labonne 2012.02601 |
| 3 | OpenAlex | `News media versus FRED-MD for macroeconomic forecasting` | 149 | 0 directly. The paper was later found via 2611.21554's references and verified (JAE 2021). |
| 4 | OpenAlex (from 2022) | `real-time density nowcasting GDP newspaper text sentiment vintages` | 14 | 5: **Adämmer, Prüser & Schüssler (text + real-time vintages + quantile tail forecasts)**, Barbaglia et al. JBES 2022 and JAE 2024, Okuneva et al. "Nowcasting German GDP with Text Data" (SSRN 2025), FEDS 2024 manufacturing sentiment |
| 5 | WebSearch (Google) | `"Forecasting Macroeconomic Tail Risk in Real Time: Do Textual Data Add Value?" abstract` | 10 | 2: arXiv 2302.13999, published in IJF 41(1) 2025 (per RePEc listing); 2511.04935 (EDGAR-text growth-at-risk, quantile MIDAS) |
| 6 | WebSearch-SSRN / arXiv | `site:papers.ssrn.com OR site:arxiv.org "point-in-time" OR "chronologically consistent" language model nowcasting GDP inflation real-time vintages Beige Book` | 10 | 4: **2611.21554 "Reading or Remembering?"**, Kelly et al. NBER w35247 / 2607.11889, a FEDS Beige Book text study (1970–2025), ChronoGPT-Instruct 2510.11677 |
| 7 | OpenAlex `cites` + grep | The 126 forward citations of ChronoBERT (2502.21206), grepped for macro, nowcast, GDP, inflation and econom | 126 | 3: ChatMacro (SF Fed WP 2026-04), Fake Date Tests, Kelly et al. NBER |
| 8 | OpenAlex (from **2025-06-01**) | `language model text macroeconomic nowcasting real-time vintages density quantile forecast look-ahead` | 11 | 1 weak: Reddit "pulse" on US inflation with LLMs (Bank of Italy QEF 2026). Nothing combines PIT LMs, vintages and density forecasts. |
| 9 | Semantic Scholar | — | — | Not used (HTTP 429 earlier in this batch). |

## Citation traversal
- **"Reading or Remembering?" (2611.21554).**
  - **Backward (48 refs):**
    - The real-time literature: Croushore & Stark RTDSM; Giannone–Reichlin–Small; the JEL 2011 real-time survey; GDPNow.
    - Text-nowcasting work in econometrics: Thorsrud JBES 2018; Kalamara et al. JAE 2022; Ellingsen et al. JAE 2021.
    - The PIT-LM family: ChronoBERT/ChronoGPT (now in **JFE 2026**), StoriesLM, Time Machine GPT, DatedGPT 2603.11838.
    - Look-ahead measurement work: SSRN 2024; JFDS 2023; IJCAI 2026 "Simulated Ignorance Fails".
  - **Forward:** none yet (posted in November 2026).
- **MACROCAST (2606.28670).**
  - **Backward:** RTDSM, "Forecasting through the rear-view mirror" (RFS 2017), TSFM leakage 2510.13654.
  - **Forward:** 2611.21554 and SSRN 7164118 (temporal concentration in macro forecasting). Nothing closer.
- **Adämmer et al. (2302.13999).**
  - **Forward:** JEDC 2026 "Risky news and credit market sentiment"; JBES 2025 "Local predictability in high dimensions". Nothing closer.

## Closest prior work
1. [Reading or Remembering? Measuring Temporal Contamination in Language Models](https://arxiv.org/abs/2611.21554) (arXiv preprint, Nov 2026), by Arunkumar V, Gangadharan & Senthilkumar.
   - Reads FOMC statements and minutes from 2000–2026 with **chronologically consistent readers (ChronoGPT-Instruct)** and modern LLMs.
   - Feeds the document signals into a **real-time nowcaster** that uses the vintage available each month, with **first-release** GDP and CPI targets.
   - 150 monthly origins over 2012–2024; it measures the "lookahead premium" with placebo rotations.
   - **Difference:** RMSE point nowcasts only, FOMC text only, and a small linear nowcaster. It reports that its forecast comparison "has little power".
   - **This kills the core idea "PIT text encoder + real-time vintages".**
2. [Forecasting Macroeconomic Tail Risk in Real Time: Do Textual Data Add Value?](https://arxiv.org/abs/2302.13999) (arXiv 2023; published in the International Journal of Forecasting 2025 according to RePEc), by Adämmer, Prüser & Schüssler. Quantile and density forecasts (Bayesian quantile regression, GP, quantile random forests) using **real-time FRED-MD vintages** plus news-topic predictors. **Difference:** topic-model text instead of PIT transformer encoders. **This covers the "text + vintages + density" triple with older text methods.**
3. [MACROCAST: A Vintage-Consistent Time Series Foundation Model for Real-Time Macroeconomic Forecasting](https://arxiv.org/abs/2606.28670) (arXiv preprint, 2026), by Carriero, Pettenuzzo & Shekhar. A TSFM pretrained on synthetic data and fine-tuned on simulations from ALFRED-vintage models, which removes contamination and revision bias. **Difference:** numbers only; density forecasts are left to future work.
4. [Forecasting GDP in Europe with textual data](https://doi.org/10.1002/jae.3027) (Journal of Applied Econometrics, 2024), by Barbaglia, Consoli & Manzan. News-sentiment indices nowcast euro-area GDP flash estimates using historical vintages and release dates. **Difference:** lexicon/sentiment text and point forecasts.
5. [News media versus FRED-MD for macroeconomic forecasting](https://doi.org/10.1002/jae.2859) (Journal of Applied Econometrics, 2021), by Ellingsen, Larsen & Thorsrud. News-topic text against FRED-MD for forecasting. **Difference:** pre-LLM text and no PIT-encoder question.

Also relevant:
- [Bridging Dynamic Factor Models and Neural CDEs for Nowcasting GDP (NCDENow)](https://arxiv.org/abs/2409.08732) (CIKM 2024).
- [LiveMacroEval 2608.30110](https://arxiv.org/abs/2608.30110).
- [Fake Date Tests 2601.07992](https://arxiv.org/abs/2601.07992).
- [Kalamara et al. JAE 2022](https://doi.org/10.1002/jae.2907).
- [Bybee et al. JF 2024](https://doi.org/10.1111/jofi.13377).
- [ChronoBERT/ChronoGPT, JFE 2026](https://doi.org/10.1016/j.jfineco.2026.104374).
- [Sequentially valid inference for probabilistic inflation forecasts 2608.23064](https://arxiv.org/abs/2608.23064).

## Delta statement
Nobody has yet produced **density** (quantile or CRPS-scored) real-time nowcasts in which **PIT transformer text features** are measured against both topic-model text (Adämmer et al.) and non-PIT LLMs. That would quantify the look-ahead premium on calibration and tails, not just RMSE, inside a neural mixed-frequency model (NCDE/SSM). The delta is narrow: 2611.21554 did the point version a month ago, and Adämmer et al. did the density version with LDA text.

## Verdict: INCREMENTAL (low; core TAKEN)
"PIT text encoders + real-time vintages for nowcasting" is TAKEN by 2611.21554 (Nov 2026): ChronoGPT readers, vintage-consistent nowcaster, first-release targets and a look-ahead premium. "Text + real-time vintages + density/tail forecasts" is TAKEN with topic-model text by Adämmer, Prüser & Schüssler (IJF 2025). The remaining piece, "density instead of RMSE, with a neural nowcaster", is a third combination. 2611.21554 also reports little statistical power on 50 quarters, so a density extension on the same US sample is likely to be underpowered too.

**Sharper version (medium at best):** *"Is the LLM look-ahead premium in macro nowcasting detectable? A density-forecast study that uses PIT vs non-PIT readers on FOMC, Beige Book and news text with ALFRED vintages, and scores calibration and tails (CRPS, quantile scores, PIT histograms). It uses sequentially valid / e-value forecast comparison (as in 2608.23064) to address the power problem 2611.21554 reports, and pools GDP, CPI, payrolls and industrial production to raise the number of release events."* The search found no density-based look-ahead-premium study. Note that the anytime-valid evaluation part overlaps with the batch-mate idea `anytime-valid-es-backtest`.

## Feasibility
*Link check:* the sandbox proxy blocks stlouisfed.org, federalreserve.gov, philadelphiafed.org and huggingface.co [URLs not fetched]. These are standard public portals.
- **Data:**
  - [ALFRED](https://alfred.stlouisfed.org/) vintages (free API) [URL not fetched].
  - [FRED-MD/QD vintages](https://research.stlouisfed.org/econ/mccracken/fred-databases/) [URL not fetched].
  - [Philadelphia Fed RTDSM](https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/real-time-data-set-for-macroeconomists) [URL not fetched].
  - [FOMC historical materials](https://www.federalreserve.gov/monetarypolicy/fomc_historical.htm) [URL not fetched] and Beige Book archives: dated, public.
  - SPF density forecasts (Philadelphia Fed) as the professional benchmark.
  - ChronoBERT/ChronoGPT checkpoints (paper verified, JFE 2026; HF host not fetched).
  - No [WRDS] needed.
- **Compute:** small. Encoding about 10k documents with 1–2B PIT models fits a consumer GPU, and the nowcasters are tiny.
- **Effort:** about 3–4 person-months.
- **Skills gap:**
  - Real-time econometrics: vintage alignment, ragged edge, first-release vs revised targets.
  - Density-forecast evaluation (CRPS, PIT, quantile scores) and forecast-comparison tests (Diebold–Mariano, Clark–West, e-values).
  - Mixed-frequency models (MIDAS/DFM/NCDE).
- **Feasibility score: 4/5** (data and compute are easy). The novelty risk is what limits it, not feasibility.

## Venue fit
- **ACM ICAIF** or **CIKM** (NCDENow appeared at CIKM): the most plausible, but reviewers will compare with 2611.21554 directly.
- **IJCAI:** possible.
- An **ACL/EMNLP Findings** angle exists only if the paper is framed as temporal contamination of LMs, but 2611.21554 already holds that framing.
- Without the sharper power/density angle, a CORE A/A* acceptance is unlikely.
