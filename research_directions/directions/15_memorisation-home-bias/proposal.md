# Memorisation Home Bias: Do LLMs Leak More Look-Ahead in Their Home Market and Language?

**One-line pitch:** Use the *official* Chinese and English versions of the same Hong Kong exchange announcement (plus Japanese/English TDnet pairs) and the staggered knowledge cutoffs of successive open-weight model vintages. Together these give an event-fixed-effects triple difference: model origin × firm market × text language. It is the first test of whether the look-ahead (memorisation) premium of LLM return signals is larger in a model's "home" market and language, and of whether this comes from the *market* or from the *language*.

**Area(s):** NLP/LLMs for finance (temporal validity, multilingual memorisation) + empirical asset pricing (event studies)
**Contribution type:** (d) empirical study + (f) evaluation/audit + (e) identification and statistical design. It is a measurement paper; no new model.

**Target venues + 2027 deadlines:**
- **EMNLP 2027 via ACL Rolling Review (primary).** aclrollingreview.org/dates, checked 2026-12-12, lists the January 2027 cycle at **4 Jan 2027**. That date belongs to ACL 2027 and is too early. The EMNLP 2026 cycle was 25 May 2026. **EMNLP 2027: TBA, expect ~late May 2027.** Multilingual memorisation and model-origin effects fit an NLP audience, and EMNLP 2026 accepted look-ahead work (FinCAD).
- **ACM ICAIF 2027 (fallback / finance framing).** 2027 TBA, expect ~early August 2027. ICAIF 2026 was due 2 Aug, extended to 9 Aug 2026, per earlier deep dives; the official site was not opened.
- **CIKM 2027 applied/resource track (alternative, framed as a cross-market audit resource).** 2027 TBA, expect ~late May 2027. CIKM 2026 full papers were due 23 May 2026.

## Problem & motivation
**Finance.** LLM signals are now being backtested on Chinese, Japanese and Korean stocks, often with Chinese-origin models (Qwen, DeepSeek) on Chinese-language news. The look-ahead literature, however, is almost entirely US-English: LAP (2512.23847), DatedGPT, ChronoGPT, Look-Ahead-Bench and the Memorization Problem. A practitioner needs answers to questions such as:
- Is the look-ahead inflation that DatedGPT measured for US news (a premium of 26.4 bp per s.d.) larger when a Chinese model reads Chinese announcements about Hong Kong firms?
- Is it smaller, because pretraining coverage of local-language disclosures is thinner?
- Does switching to the English version of the same announcement remove it?

These answers set how far after a model's cutoff an Asian-market backtest must start, and which model and language a non-US desk should use. Cao, Wang & Xiang (SSRN 5440116) show that model origin changes LLM forecasts about Chinese firms (a "foreign bias" in optimism). Nobody has asked whether origin changes how much those forecasts *cheat*.

**ML.** This is a clean natural experiment in *cross-lingual memorisation*. ML work shows that factual recall depends on the language of the query (2502.17955) and that memorised text can be recalled across languages (OWL, 2505.22945). But that work has no external, economically meaningful outcome and no way to time when a fact entered training. Exchange announcements provide a timestamped fact, an official human translation released at the same moment, and an outcome (the price reaction) that the model can only "know" if it saw later text.

## Gap in the literature
- **FinCutBench** (2611.11588, Nov 2026; read in full) estimates per-model knowledge boundaries from 9,000 monthly multiple-choice questions on the Chinese market (in Chinese) and the US market (in English). Its Appendix D.3 notes boundary shifts "consistent with coverage of their home markets" for DeepSeek and Qwen3.8, but Sol and Gemini also have later Chinese boundaries. The authors concede that "each language corresponds to one market in the question sets". Its downstream ranking test uses a fixed 30-asset pool fed price-feature tables, with 14 monthly observations per market. Pooled across models, the premium is significant in the US (ΔIC = −0.331) and not in China (−0.051). Qwen3.8 shows a *larger* US premium (−0.315 vs −0.144).
  - **Missing:** language separated from market; a return-signal premium from text; JP/KR; an origin × market × language interaction estimate; control of calendar regime.
- **Cao–Wang–Xiang** contrast GPT and DeepSeek on Chinese firms. The outcome is optimism bias, out-of-sample only, so there is no memorisation design.
- **LAP test** (2512.23847) and **Beyond the Reported Cutoff** (2504.00042) are US-only. **KTD-Fin** (2605.28359) is A-share only, with no language or origin contrast.
- **Motoki & Pinto** (J. Bus. Ethics 2026) study country-label sensitivity, not memorisation.
- **Multilingual memorisation** papers (2505.15722, 2505.22945, 2502.17955) have no time dimension and no finance outcome.

## Proposed approach
**Units.**
- Event *e*: an announcement by firm *i* in market *k(e)* ∈ {HK/CN, JP, KR, US} at time *t_e*, available in language ℓ ∈ {local, EN}.
- Model *m*: open-weight **base** model with origin *o(m)* ∈ {CN, US, JP-dose, KR} and estimated cutoff *ĉ_m*.
- Pre-cutoff indicator: Pre_{m,e} = 1[t_e + h < ĉ_m], where *h* is the outcome horizon, so the model could have seen the price reaction.

**Two event-level outcomes per (m, e, ℓ).**
1. **Outcome-recall score (direct memorisation):**
   M_{m,e,ℓ} = log p_m(true outcome | text_{e,ℓ}, cloze) − log p_m(counterfactual outcome | ·).
   The cloze asks the model to complete the sentence "Following this announcement, the shares [rose/fell] …" plus a magnitude bin, in the same language. Base-model log-probs need one forward pass and no generation.
2. **Signal score:** s_{m,e,ℓ} = the model's zero-shot expected-return direction score from the *announcement only*. The economic premium is the extra predictive slope of s for abnormal returns AR_e[0,+1] (and [0,+5]) when Pre = 1.

**Triple difference with event fixed effects (primary estimand).**

M_{m,e,ℓ} = μ_e + λ_{m,k} + κ_{m,ℓ} + β₁·Pre + β₂·Pre·Home + β₃·Pre·HomeLang + β₄·Pre·Home·HomeLang + ε,

where:
- Home = 1[o(m) matches k(e)] and HomeLang = 1[ℓ is o(m)'s language].
- **Event FE μ_e** absorb event difficulty, newsworthiness and market regime. The same announcement is scored by ~10 models in two languages, so calendar shocks cannot drive the estimate. This is the main fix relative to FinCutBench.
- **Model × market FE** and **model × language FE** absorb general competence (e.g., Qwen is better at Chinese everywhere).
- Pre varies *within event across models* because vintages have different cutoffs (Qwen2 → 2.5 → 3; Llama-3 → 3.1; OLMo-2). Following the heterogeneity-robust DiD literature (Callaway–Sant'Anna; Goodman-Bacon), we also report a **stacked 2×2** estimator per adjacent vintage pair. Each pair uses only events between the two cutoffs, treated for the newer model and untreated for the older one. This avoids forbidden comparisons.

**Reading the coefficients.**
- β₂ = market home bias, holding language fixed (identified from parallel text).
- β₃ = language home bias, holding the market fixed.
- β₄ = their interaction.

The same specification with AR_e on the left and s × (…) interactions gives the **economic premium** in IC/bp terms. The LAP-style interaction s × M (Gao et al.) serves as a third view.

**Mechanism arm ("home" = tokens?).**
1. **Dose contrast:** Llama-3.1-8B vs **Llama-3.1-Swallow-8B**. They share the same base; the Swallow model adds ~200B tokens of continued pretraining, mostly Japanese, from Swallow Corpus v2 (model card). This tests whether adding Japanese-language data raises the premium for JP firms in Japanese text, i.e. a within-architecture "home-making" treatment.
2. **Exposure counts:** for OLMo-2 (open pretraining mix), count firm-name and ticker mentions in each language before the cutoff (infini-gram-style n-gram counts over the released corpus). Test whether β₂ and β₃ shrink once log-exposure is controlled for.

**Cutoff estimation.** Vendors rarely document cutoffs. We estimate ĉ_m with FinCutBench's decline-test plus piecewise procedure applied to (a) our own outcome-recall profile by month and (b) FinCutBench's public CN/US question bank. ĉ_m is treated as estimated: we propagate uncertainty by re-running the DDD over the bootstrap distribution of ĉ_m, and exclude ±2 months around it (a donut).

**Inference.** Two-way clustering by announcement date and firm. Wild cluster bootstrap (Cameron–Gelbach–Miller) for the few-cluster JP/KR cells. Holm correction over the four pre-registered coefficients. MDEs are computed from a pilot and reported before the main run.

## Why this should work
- **Parallel text is real, not machine-translated.** HK-listed issuers publish announcements in English and Chinese simultaneously under the HKEX Listing Rules [rule text not re-read here; both language search portals were checked 2026-12-12]. Accounting research already exploits gaps between the language versions (Lang, Stice-Lawrence, Wong & Wong, *TAR* 2026).
- **Event FE turn a confounded descriptive comparison into a within-event contrast.** Everything specific to the date, the firm and the market is differenced out.
- **Preliminary evidence of heterogeneity exists in both directions:**
  - FinCutBench boundaries shift by market for 6 of 9 models;
  - Qwen3.8's downstream premium is larger in the US than in China;
  - GPT/Claude models are 7–10 pp more accurate on US/English questions.

  Whichever sign we find, a well-identified estimate is informative. A null result (no home bias; US/English dominance for all origins) is also publishable as the first identified measurement.
- **Power.** HKEX alone yields tens of thousands of price-sensitive announcements per year. With event FE, each event contributes ~20 model-language observations. Signal-to-noise for the *recall* outcome M is much higher than for returns, so the M-based DDD should be powered even if the return-based premium is not.

## Novelty delta

| Dimension | FinCutBench 2611.11588 | Cao–Wang–Xiang SSRN 5440116 | LAP 2512.23847 | KTD-Fin 2605.28359 | **This work** |
|---|---|---|---|---|---|
| Outcome | knowledge boundary (MCQ); 30-asset ranking | forecast optimism | look-ahead premium | agent returns under masking | look-ahead premium + outcome recall |
| Markets | CN, US | CN (+US control) | US | CN A-share | HK/CN, JP, KR, US |
| Language independent of market | No | No | No | No | **Yes (official bilingual pairs)** |
| Origin contrast | descriptive, mixed | Yes (2 closed models) | No | No | **Yes, 10 open bases + dose arm** |
| Identification | per-model pre/post vs one control model | out-of-sample only | memorisation proxy | masking | **event FE + staggered vintage DDD** |
| Mechanism (token exposure) | No | news-injection | No | No | **Swallow dose + OLMo corpus counts** |

## Data
All links were checked on 2026-12-12 with curl (HTTP status shown).
- **HKEXnews** announcements, English and Chinese title search: https://www1.hkexnews.hk/search/titlesearch.xhtml?lang=en and ?lang=zh. Link checked 2026-12-12: **OK (200 / 200)**. Free; scrape politely (PDF parsing). This is the primary parallel corpus.
- **Japan TDnet** (https://www.release.tdnet.info/index.html, **OK 200**). The public TDnet viewer shows only a short rolling window [unverified length], so **historical collection must use EDINET or the JPX Disclosure Gate English archive** (https://www.jpx.co.jp/english/equities/listed-co/disclosure-gate/, **OK 200**). English availability is selected on size and foreign ownership, so we match on both.
- **EDINET** (https://disclosure2.edinet-fsa.go.jp, **OK 200**): free API; Japanese filings with longer history.
- **Korea OpenDART** (https://opendart.fss.or.kr, **OK 200**): free API key; Korean only. The English side is machine-translated and flagged as the "MT arm".
- **SEC EDGAR** 8-K/press releases (https://www.sec.gov/edgar/search/): **403 with a generic browser UA, 200 with a declared UA** (SEC fair-access policy). The Chinese side is machine-translated.
- **Prices:** yfinance (https://pypi.org/project/yfinance/, **OK 200**) for .HK/.T/.KS/US; AKShare (https://github.com/akfamily/akshare, **OK 200**) for A-shares. Both are free and unofficial. Cross-check HK prices against HKEX daily quotations.
- **Models** (Hugging Face; all **OK 200**):
  - Qwen2.5-7B and Qwen3-8B-Base (Apache-2.0);
  - deepseek-llm-7b-base; glm-4-9b;
  - Llama-3.1-8B (gated, Llama licence); gemma-2-9b (gated);
  - OLMo-2-1124-7B and its data, allenai/olmo-mix-1124 (open);
  - Llama-3.1-Swallow-8B-v0.1;
  - EXAONE-3.5-7.8B-Instruct (**non-commercial licence; instruct only**, used as an exploratory KR-origin arm).
- **FinCutBench question bank** (https://github.com/FinCutBench/FinCutBench, **OK 200**) for external cutoff probing.
- **[WRDS]:** not needed. **API cost:** $0 for the core study. An optional DeepL/GPT MT robustness arm is <$50.

## Experiments & evaluation
1. **Pilot (HK only, 2 models).** Qwen2.5-7B vs Llama-3.1-8B on ~5k bilingual HKEX announcements (2023–2025). Estimate β₂ and β₃ and the MDEs, then pre-register.
2. **Cutoff estimation** for all models (own probe + FinCutBench bank), with bootstrap bands.
3. **Main DDD** over HK (official parallel), JP (TDnet EN subset), KR (MT) and US (MT). The official-pair estimates are the headline; MT cells are reported separately, with a **translationese control**: score HKEX's English text MT'd into Chinese against the official Chinese version.
4. **Mechanism:** the Swallow dose contrast; OLMo exposure-count mediation.
5. **Economic premium:** AR-based DDD. Report the IC difference and the long-short spread of a top-minus-bottom-decile signal portfolio, gross and after 10/20 bp costs (HK stamp duty included), pre vs post cutoff.

**Baselines and placebos:**
- the same DDD on **post-cutoff-only** events (a placebo Pre defined with a fake cutoff 12 months earlier);
- shuffled-outcome cloze;
- a cutoff-free control model (Qwen2.5-0.5B or a chronologically consistent ChronoGPT for the English side).

**Leakage safeguards:**
- the announcement timestamp is the information time;
- AR starts at the next open for after-hours releases;
- texts are stripped of post-dated boilerplate;
- no retrieval or tools.

## Expected results & what would count as failure
- **Expected:**
  - a sizeable language effect β₃ > 0 for Chinese-origin models on Chinese text;
  - a weaker market effect β₂;
  - a positive Swallow dose effect for JP-language events;
  - a smaller US-vs-HK premium gap for Qwen than for Llama.
- **Also a publishable outcome:** universal English dominance, i.e. β₂ ≈ β₃ ≈ 0 with a large US main effect. That would mean "home" does not protect local markets; *thinner coverage simply means less cheating everywhere*.
- **Failure:** the pilot MDE on M exceeds any plausible effect (e.g. no detectable pre/post difference in recall at all for 7–9B models on HK mid-caps). The fallback is a narrower paper on large caps plus larger open models via quantised 32B inference.

## Risks & mitigations
| Risk | Mitigation |
|---|---|
| Small open models memorise too little about Asian mid-caps (no signal) | Measure recall M first; restrict to HSI/Nikkei/KOSPI constituents; add 4-bit 32B models (Qwen2.5-32B, still on one 24 GB GPU) |
| Estimated cutoffs are noisy, which attenuates Pre | Bootstrap ĉ, donut window, stacked 2×2 per vintage pair |
| "Home = token share" critique | Own it as the mechanism: dose arm + OLMo counts |
| Selection in English availability (TDnet) | HK as headline (mandatory bilingual); match JP on size and foreign ownership |
| MT asymmetry for US/KR | Report the official-pair cells separately; translationese control |
| Scoop by the FinCutBench group or by Cao et al. | Post the HK pilot as an arXiv preprint early (~month 4) |
| Scraping terms for HKEX/TDnet | Rate-limited, research-only; release derived scores and IDs, not texts |

## Compute & timeline
**Compute.**
- 8–10 base models at 7–9B in bf16 on one 24 GB GPU with vLLM, prompt log-probs only.
- ~40k events × 2 languages × 10 models × 2 prompts ≈ 1.6M forward passes of ~800 tokens, roughly 2–4 GPU-days.
- The OLMo exposure counts use the public infini-gram-style API or local suffix arrays over a subset.

**Timeline (to EMNLP 2027 ~late May; ICAIF 2027 as fallback).**
- **M1 (Jan 2027):** HKEX scraper + PDF→text; AR pipeline; read the DiD/LAP papers.
- **M2:** HK pilot (2 models); MDE; pre-registration note.
- **M3:** cutoff estimation for all models; FinCutBench bank replication.
- **M4:** full HK DDD; arXiv preprint of the HK result.
- **M5:** JP (TDnet/EDINET) and KR (DART) cells; MT arms.
- **M6 (May):** Swallow dose + OLMo counts; write up and submit to ARR for EMNLP 2027.
- **M7–M8:** economic-premium backtests with costs; ICAIF 2027 version.

## Skills to learn + reading list
**Skills:** event studies (abnormal returns); staggered DiD and clustered or wild-bootstrap inference; base-model log-prob scoring with vLLM; PDF text extraction for CJK; reading Chinese helps for QA.

**Reading list, in order:**
1. Gao, Jiang & Yan, *Detecting Lookahead Bias in LLM Forecasts* (2512.23847).
2. Lopez-Lira, Tang & Zhu, *The Memorization Problem* (2504.14765).
3. Li et al., *FinCutBench* (2611.11588), especially §5 and App. D.3/E.
4. Cao, Wang & Xiang, *When LLMs Go Abroad* (SSRN 5440116).
5. Yan et al., *DatedGPT* (2603.11838).
6. Callaway & Sant'Anna (2021), *Difference-in-Differences with multiple time periods*.
7. Goodman-Bacon (2021), *DiD with variation in treatment timing*.
8. Cameron, Gelbach & Miller (2008), *Bootstrap-based improvements for inference with clustered errors*.
9. Aggarwal et al., *Language Models' Factuality Depends on the Language of Inquiry* (2502.17955).
10. Lang, Stice-Lawrence, Wong & Wong, *TAR* 2026 (translation differences in disclosures).

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 3 | The identified DDD with parallel text is unclaimed, but FinCutBench already saw home-market shifts descriptively and Cao et al. published the origin × market contrast for bias: novelty: medium. |
| Significance | 4 | Changes how every non-US LLM backtest must choose model, language and window; gives NLP a timed cross-lingual memorisation testbed. |
| Feasibility (×1.5) | 3 | Inference-only on one GPU and free data, but multi-market scraping, cutoff estimation and power are real work; TDnet history is limited. |
| Venue fit | 4 | EMNLP/Findings (multilingual memorisation) and ICAIF both fit well. |
| Risk (higher = lower risk) | 3 | Power risk for small models on mid-caps; moderate scoop risk from the FinCutBench group. |
| Time to first result | 4 | The HK two-model pilot gives a first β₂/β₃ estimate in ~2 months. |
| **Weighted total** | **3×2 + 4 + 3×1.5 + 4 + 3 + 4 = 25.5 / 37.5** | |
