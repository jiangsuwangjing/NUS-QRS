# Memorisation Home Bias: Do LLMs Leak More Look-Ahead in Their Home Market and Language? Evidence from Bilingual Hong Kong Disclosures

**One-line pitch:** Hong Kong issuers publish the *official* English and Traditional-Chinese versions of the same announcement at the same timestamp, and HK-listed firms split into mainland-linked (A+H, H-share, red-chip) and HK-local issuers. Combining these two facts with the staggered, language-specific knowledge cutoffs of open-weight base models gives a within-event triple difference: model origin × issuer type × text language. It is the first identified test of whether outcome memorisation of financial events is larger in a model's "home" market and language, and whether the effect comes from the *market* or the *language*.

**Area(s):** NLP/LLMs for finance (temporal validity, cross-lingual memorisation) + empirical finance (event studies)
**Contribution type:** (d) empirical study + (f) evaluation/audit + (e) identification and statistical design. It is a measurement paper; no new model.

**Target venues + 2027 deadlines:**
- **EMNLP 2027 via ACL Rolling Review (primary).** aclrollingreview.org/dates (checked 2026-12-12): the 4 Jan 2027 cycle is for ACL 2027; the EMNLP 2026 cycle was 25 May 2026. **EMNLP 2027: TBA, expect ~late May 2027.**
- **ACM ICAIF 2027 (finance extension: return premium, KR/US cells).** 2027 TBA, expect ~early August 2027. ICAIF 2026 was due 2 Aug (extended to 9 Aug) per earlier deep dives; the official site was not opened.

## Problem & motivation
**Finance.** LLM signals are now backtested on Hong Kong and mainland Chinese stocks, often with Chinese-origin models (Qwen, DeepSeek) reading Chinese text. The look-ahead literature, however, is almost entirely US-English: LAP (2512.23847), DatedGPT, ChronoGPT, Look-Ahead-Bench, MemGuard-Alpha (2603.26797) and the Memorization Problem. A practitioner needs to know three things:
- whether a Chinese-origin model "knows" more about the aftermath of mainland-linked HK firms' announcements than a US-origin model does;
- whether switching from the Chinese to the English version of the same announcement removes that knowledge;
- whether a model's knowledge cutoff is the same in every language.

The answers set how far after a model's cutoff an Asian-market backtest must start, and which model and language to use. Cao, Wang & Xiang (SSRN 5440116) show that model origin changes LLM forecasts about Chinese firms (optimism bias). Nobody has asked whether origin changes how much those forecasts *cheat*.

**ML.** Cross-lingual memorisation is established. Recall depends on the query language (2502.17955), memorised text is recalled across languages (OWL, 2505.22945), and benchmark contamination survives translation and evades overlap-based detectors (Yao et al., EMNLP 2024). All of this uses static benchmarks or literature, with no time dimension and no external outcome. Exchange announcements add three things: a timestamped fact, an official human translation released at the same moment, and an outcome (the price reaction) that a model can "know" only if it saw *later* text.

## Gap in the literature
- **FinCutBench** (2611.11588; read in full) estimates per-model knowledge boundaries from monthly MCQs on China (in Chinese) and the US (in English). App. D.3 reports home-market boundary shifts with mixed signs. The authors concede that each language corresponds to one market. Its downstream test uses a fixed 30-asset pool, 14 months per market.
  - **Missing:** language separated from market; event-level text; an origin × market × language estimate; control of the calendar regime.
- **Yao et al. (EMNLP 2024)** show contamination *crosses* language barriers. This predicts β₃ ≈ 0 (no language-specific premium) if leakage is fully cross-lingual. The paper injects contamination by continual pre-training and has no natural timing, no finance outcome and no model-origin contrast.
- **MemGuard-Alpha** (2603.26797) tests membership-inference filters and a cross-model cutoff-disagreement score for US financial signals. It is single-market and single-language and has no origin contrast.
- **Cao–Wang–Xiang** contrast GPT and DeepSeek on Chinese firms. Their outcome is optimism, measured out-of-sample only, so there is no memorisation design.
- **LAP** and **Beyond the Reported Cutoff** (2504.00042) are US-only. **KTD-Fin** (2605.28359) covers A-shares only, with no language or origin contrast. **FinForesight** (2611.01621) adds HK events and pre- vs post-cutoff scores, but for retrieval-based deep-research systems, with no language or origin contrast.

**Novelty for an NLP audience** is not "cross-lingual memorisation exists", which is known. It is (i) a *timed* fact with an *economic* outcome, (ii) language varied with the market held fixed via official parallel text, and (iii) *language-specific* knowledge cutoffs.

## Proposed approach
**Units.**
- Event *e*: a price-sensitive HKEX announcement by firm *i* at time *t_e*, in language ℓ ∈ {EN, ZH-T (official Traditional), ZH-S (OpenCC Simplified conversion of ZH-T)}.
- Issuer type *k(i)* ∈ {mainland-linked: A+H, H-share, red-chip; HK-local}, coded from the HKEX issuer lists at *t_e*. A+H firms are kept as a separate stratum because their outcome is also discussed in mainland media through the A-share channel.
- Model *m*: open-weight **base** model with origin *o(m)* ∈ {CN, US}, about 8–10 models with 4–5 per origin.

**Language-specific external cutoffs.** We estimate ĉ_{m,ℓ} **only from external probes, never from our outcome M.** The probes are FinCutBench's public question bank plus LLMLagBench-style dated probes, scored with FinCutBench's decline test (piecewise fit, bootstrap bands). Each FinCutBench language is one market (its App. D.3 Chinese/English boundaries share this confound), so we score each question set both as released and machine-translated. Per-language cutoffs with the market held fixed are, to our knowledge, unpublished: a deliverable in their own right. Then
Pre_{m,e,ℓ} = 1[t_e + h < ĉ_{m,ℓ}], with a ±2-month donut around each cutoff.

**Primary outcome: outcome-recall log-odds.**
M_{m,e,ℓ} = log p_m(true direction | text_{e,ℓ}, cloze) − log p_m(opposite direction | ·).
The cloze ("Following this announcement, the shares [rose/fell] …") is posed in the text's language. Scoring uses base-model log-probs only.

**Specification (HK official pairs).**

M_{m,e,ℓ} = μ_e + λ_{m,k} + κ_{m,ℓ} + β₁·Pre + β₂·Pre·Home + β₃·Pre·HomeLang + β₄·Pre·Home·HomeLang + γ·VD_{e} ×ℓ + ε

- Home = 1[o(m) = CN and k(i) mainland-linked].
- HomeLang = 1[ℓ ∈ ZH for a CN model, or ℓ = EN for a US model].
- The ZH-S vs ZH-T contrast separates *script* from *language*: Traditional HKEX text is not clearly "home" for mainland-trained models.
- **Event FE μ_e** absorb event difficulty and the calendar regime. **Model × issuer-type** and **model × language** FE absorb general competence.
- **VD_e** is a version-difference covariate following Lang et al. (TAR 2026), whose versions differ in information. It combines a numeric-token mismatch count with the cosine distance between the EN text and the MT(ZH-T→EN) text.
- A stacked 2×2 estimator per adjacent vintage pair (Callaway–Sant'Anna; Goodman-Bacon logic) is reported alongside.

**Inference at the model level.** Origin and cutoff vary across ~8–10 models, so event-level clustering overstates the evidence.
- **Randomisation inference over origin labels:** with 4 CN and 4 US models there are C(8,4) = 70 relabellings, so the smallest attainable two-sided p is ≈0.03.
- Leave-one-model-out estimates.
- β₂ and β₃ reported **per CN–US model pair** (forest plot).
- Two-way date × firm clustering only for within-model quantities (β₁ per model).
- **Pre-support matrix** (model × event-month × language). Headline estimates are restricted to the overlap window in which both origins have both Pre states. Models are chosen *after* the external cutoff step to create that overlap: early-cutoff CN bases such as deepseek-llm-7b-base, and the latest-cutoff US bases available.

**Mechanism (exploratory).** OLMo-2's stage-1 corpus is indexed by infini-gram (2611.21554 queried it for FOMC spans); our GET to the public API root returned 403, so access is unconfirmed. We count firm-name and stock-code mentions in EN, ZH-T and ZH-S before each cutoff, and test whether β₃ shrinks once log-exposure is controlled for.

## Why this should work
- **The parallel text is official and mechanically paired.** On 2026-12-13 the reviewer checked HKEXnews: the JSON title-search endpoint returns both languages historically (2023-03-01: 1,472 EN / 1,442 ZH documents). The Chinese file is the adjacent NEWS_ID with a `_c.pdf` suffix and the same timestamp.
- **Event FE turn a confounded descriptive comparison into a within-event contrast.** The issuer-type axis keeps the exchange, the trading rules and the disclosure regime fixed.
- **Both signs are informative.** Yao et al. predict β₃ ≈ 0; FinCutBench's mixed D.3 shifts suggest β₂ could be negative. A well-identified null is publishable.
- **The main risk is a floor effect, and it is gated (below).** The recall outcome is far less noisy than returns, but for 7–9B models on HK firms it may be near zero. The study therefore starts with a pre-specified β₁ gate on large caps.

## Novelty delta

| Dimension | FinCutBench 2611.11588 | Yao et al. EMNLP 2024 | MemGuard-Alpha 2603.26797 | Cao–Wang–Xiang SSRN 5440116 | LAP 2512.23847 | **This work** |
|---|---|---|---|---|---|---|
| Outcome | knowledge boundary (MCQ) | benchmark score under injected contamination | MIA contamination score / filtered alpha | forecast optimism | look-ahead premium | timed outcome recall (+ return premium, ICAIF) |
| Language varied with market fixed | No | translation, no market | No | No | No | **Yes (official EN/ZH-T, + ZH-S)** |
| Natural timing (cutoffs) | Yes, per model | No (injected) | cross-model cutoff disagreement | No | proxy | **Yes, per model × language** |
| Origin contrast | descriptive | No | No | 2 closed models | No | **8–10 open bases, model-level RI** |
| Market axis | CN vs US (= language) | — | US | CN | US | **mainland-linked vs HK-local, A+H separate** |

## Data
- **HKEXnews** (https://www1.hkexnews.hk/search/titlesearch.xhtml?lang=en and ?lang=zh; 200, checked 2026-12-12). Free; scrape politely. **Price-sensitive subset:** inside information, results announcements and profit warnings, identified by HKEX headline category. Counted in M1 before any power claim.
- **Universe:** HSI and HSCEI constituents for the gate (point-in-time lists from Hang Seng Indexes); the full Main Board for the extension. A+H, H-share and red-chip flags come from HKEX issuer lists [these lists not yet opened; point-in-time availability to verify in M1].
- **Prices (outcome sign):** HKEX daily quotations as primary [not yet opened], yfinance as a cross-check. Delisted and suspended stocks are flagged, not dropped. Suspension days are excluded, and AR is measured from resumption.
- **OpenCC** (https://github.com/BYVoid/OpenCC; 200): Traditional→Simplified conversion. **MT:** an open MT model (or <$50 of a commercial API) for VD_e.
- **Models** (Hugging Face; 200 per the reviewer's check). CN: Qwen2.5-7B, Qwen3-8B-Base, deepseek-llm-7b-base, glm-4-9b (zai-org). US: Llama-3.1-8B (gated), gemma-2-9b (gated), OLMo-2-1124-7B. Further vintages are added after the cutoff step to fill the support matrix. Fallback: 4-bit ~30B bases.
- **External cutoff probes:** FinCutBench bank (https://github.com/FinCutBench/FinCutBench; 200).
- **Not used:** TDnet's public viewer is a 31-day rolling window, and EDINET (free API key) holds statutory filings rather than timely-disclosure pairs. The JP cell is therefore dropped. KR (OpenDART, MT only) and US are deferred to the ICAIF extension.
- **[WRDS]:** not needed. **Cost:** ~$0–50.
- **Licences** [unverified; hosts unreachable in Phase 7, confirm in M1]: Apache-2.0 (Qwen2.5/3, OLMo-2, OpenCC); custom (Llama-3.1, Gemma-2, DeepSeek, GLM-4); HKEXnews and FinCutBench terms unread.

## Experiments & evaluation
**Pre-registered headline (only one):** HK official pairs, outcome M, coefficients β₂ and β₃, with Holm correction over these two. All else is exploratory.

1. **Pilot gate (M2).** Run 2 CN and 2 US models on price-sensitive announcements of HSI/HSCEI constituents (2022–2025), using ĉ_{m,ℓ} from the external probes.
   - **Gate:** β₁ (Pre main effect on M) must be significant at 5% *in at least 3 of the 4 models*, and the MDE for β₂/β₃ must be ≤ ½·β̂₁.
   - If the gate fails, add 4-bit ~30B bases.
   - If it still fails, **pivot**: the paper becomes "language-specific knowledge cutoffs of open LLMs + an outcome-recall floor for HK disclosures". This is a smaller EMNLP Findings/workshop paper.
2. **Cutoffs:** ĉ_{m,ℓ} with bootstrap bands for every model. Robustness: shift all cutoffs by ±6 months, and use a single language-agnostic ĉ_m.
3. **Main DDD** on the overlap window, with model-level RI, leave-one-model-out estimates and per-pair β₂.
4. **Controls and placebos:**
   - ZH-S vs ZH-T (script);
   - VD_e (version differences);
   - a translationese control: MT(EN→ZH) scored against the official ZH-T;
   - a **fake cutoff 12 months earlier**;
   - a **shuffled-language placebo**: swap EN/ZH texts across events of the same firm-month;
   - a shuffled-outcome cloze.
5. **Exploratory:** OLMo-2 exposure mediation.
6. **Appendix / ICAIF:** a return-signal premium (HSI/HSCI market-model AR[0,+1] from the next open; suspensions handled as above). Any portfolio results after 10/20 bp costs plus stamp duty go to the ICAIF version only.

**Leakage safeguards:** the announcement timestamp is the information time; boilerplate is stripped; no retrieval; cutoffs never estimated from M.

## Expected results & what would count as failure
- **Expected:**
  - β₁ > 0 only for large caps;
  - a small or zero language effect β₃, consistent with Yao et al. (leakage crosses languages);
  - a positive β₂ concentrated in A+H issuers;
  - per-language cutoffs differing by 0–3 months for CN-origin models.
- **Also publishable:** β₂ ≈ β₃ ≈ 0 with tight CIs, i.e. "home" does not change how much a model cheats.
- **Failure:** the β₁ gate fails even at ~30B, in which case we take the pivot above; or the RI CIs for β₂ span every plausible effect because there are too few models.

## Risks & mitigations
| Risk | Mitigation |
|---|---|
| Floor effect on M (7–9B models know little about HK price reactions) | β₁ gate on HSI/HSCEI price-sensitive events; ~30B fallback; pre-defined pivot |
| Only ~8–10 model units; origin collinear with tokenizer, data mix, vintage and size | Randomisation inference over origin labels, LOMO, per-pair β₂; state the limit in the title-level claims |
| Vintage–origin–cutoff collinearity | Pre-support matrix; overlap-window headline; choose models to straddle cutoffs |
| Circular or language-agnostic cutoffs | ĉ_{m,ℓ} only from external probes; ±6-month robustness |
| Traditional ≠ "home" script; versions differ in content | OpenCC ZH-S arm; VD_e covariate |
| A+H leakage through mainland media | Separate A+H stratum |
| Pre/post gaps may reflect recency, not leakage (Zhang & Stadie, TMLR 2026) | Event FE compare models on the same event; ±2-month donut; fake-cutoff placebo |
| Forking paths | One pre-registered headline; the rest exploratory |
| Scoop by the FinCutBench group (they already hold CN/EN boundaries) | Post the per-language cutoff result plus the HK pilot to arXiv by ~M4 |
| infini-gram access for OLMo-2 | Mechanism is exploratory; drop it if access fails |

## Compute & timeline
**Compute:** 8–10 bases at 7–9B (bf16, vLLM, prompt log-probs) on one 24 GB GPU. Roughly 15k price-sensitive events × 3 text versions × 10 models × 2 prompts ≈ 0.9M passes of ~800 tokens, i.e. 1–3 GPU-days. The ~30B fallback in 4-bit is about 5× slower.

**Timeline:**
- **M1 (Jan 2027):** HKEX scraper, PDF→text and pairing; price-sensitive count; issuer-type flags. Read DiD and randomisation-inference material (new to the researcher).
- **M2:** external cutoff probes for the 4 pilot models; **β₁ gate**; MDE; pre-registration note.
- **M3:** ĉ_{m,ℓ} for all models; support matrix; final model set.
- **M4:** main DDD with RI; ZH-S arm and placebos; arXiv preprint.
- **M5 (May):** write-up; ARR submission for EMNLP 2027.
- **M6–M8:** ICAIF extension (return premium, KR MT cell, exposure mediation).

## Skills to learn + reading list
**Skills:** event studies; staggered DiD; randomisation and permutation inference with few treated units; base-model log-prob scoring with vLLM; CJK PDF extraction; Traditional/Simplified conversion.

**Reading list, in order:**
1. Li et al., *FinCutBench* (2611.11588): §5, App. D.3/E.
2. Yao et al., *Data Contamination Can Cross Language Barriers* (EMNLP 2024).
3. Gao, Jiang & Yan, *Detecting Lookahead Bias in LLM Forecasts* (2512.23847).
4. Lopez-Lira, Tang & Zhu, *The Memorization Problem* (2504.14765).
5. Roy & Roy, *MemGuard-Alpha* (2603.26797).
6. Cao, Wang & Xiang, *When LLMs Go Abroad* (SSRN 5440116).
7. Srivastava et al., *OWL* (2505.22945).
8. Callaway & Sant'Anna (2021); Goodman-Bacon (2021).
9. Cameron, Gelbach & Miller (2008), on few-cluster inference.
10. Lang, Stice-Lawrence, Wong & Wong, *TAR* 2026 (translation differences).

## Scores
| Criterion | Score | Justification |
|---|---|---|
| Novelty (×2) | 3 | Timed, outcome-based, market-fixed cross-lingual design plus per-language cutoffs are unclaimed. Cross-lingual leakage itself is known (Yao et al., OWL), and FinCutBench saw home shifts descriptively: novelty: medium. |
| Significance | 3 | HK-only narrows the reach. Per-language cutoffs and the origin test still change how Asian-market LLM backtests choose windows and models. |
| Feasibility (×1.5) | 4 | HK pairs confirmed and mechanically pairable; one GPU; single market; external cutoff bank exists. The issuer-type history and infini-gram access are minor unknowns. |
| Venue fit | 4 | EMNLP (timed cross-lingual memorisation) and ICAIF (return extension). |
| Risk (higher = lower risk) | 2 | Floor effect on M is plausible; only ~8–10 model units for origin inference; scoop risk from the FinCutBench group. The gate and pivot limit, but do not remove, the downside. |
| Time to first result | 4 | The pilot β₁ gate and per-language cutoffs land in ~2 months. |
| **Weighted total** | **3×2 + 3 + 4×1.5 + 4 + 2 + 4 = 25.0 / 37.5** | |

Pre-review 25.5 → post-review 25.0: Feasibility 3→4 (HK-only, JP cell dropped); Significance 4→3 (narrower); Risk 3→2 (floor effect and ~8-unit origin inference now first-order).
