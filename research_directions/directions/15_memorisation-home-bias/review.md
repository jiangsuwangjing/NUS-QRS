# Phase 5 review — 15 memorisation-home-bias

**Reviewer 2. Venue: ACL/EMNLP 2027 via ARR (secondary: ICAIF 2027). Date: 2026-12-13.**
**Verdict: no killing paper found. Score 5/10, Weak reject in the current form. Expected to rise to about 6/10 if scoped to HK only with model-level inference.**

## Summary
The proposal asks whether the look-ahead (memorisation) premium of LLM return signals is larger in a model's "home" market and language. The design is an event-fixed-effects triple difference (model origin × firm market × text language × Pre-cutoff). It runs about 10 open 7–9B base models over the official English/Chinese pairs of HKEX announcements, plus JP/KR/US cells. The primary outcome is a cloze outcome-recall log-odds M. The secondary outcome is a return-signal premium. The mechanism arm has two parts: a Llama-3.1 → Swallow dose contrast and OLMo-2 corpus exposure counts.

The idea is cleverly identified. The HKEX parallel corpus is a real asset, and I confirmed it is available (below). The main weaknesses are three:
- the cloze outcome is probably at floor for 7–9B models on HK announcements;
- the inference ignores that the treatment (origin, cutoff) varies at the *model* level, which has only ~10 units;
- the JP cell as written cannot be built from free data.

## Novelty attack (search log + findings)
I ran these independently of novelty_check.md, with different phrasings. Sources: WebSearch (general and restricted to ACL Anthology/OpenReview), the arXiv API via lit.py, OpenAlex and Semantic Scholar via lit.py (both failed: OpenAlex returned non-JSON or errors and S2 returned 429), and the FinCutBench forward-citation lookup (failed, OpenAlex error).

| # | source | query | result |
|---|---|---|---|
| R1 | WebSearch | LLM look-ahead bias Chinese-language vs English news same event memorization premium Qwen Llama 2026 arXiv | LAP 2512.23847, MemGuard-Alpha 2603.26797, Look-Ahead-Bench, 2611.33458 (news embeddings). All US; none crosses language with market |
| R2 | WebSearch | "knowledge cutoff" LLM memorization Japanese stocks TDnet OR EDINET return prediction 2026 | Only a non-academic EDINET-DB blog post that re-runs MemGuard-Alpha on Japanese stocks (not citable as prior work; it shows that practitioners are asking the JP question) |
| R3 | WebSearch | memorization bias LLM stock prediction across countries emerging markets cutoff difference-in-differences model vintages | Nothing cross-country |
| R4 | WebSearch | knowledge cutoff differs by language multilingual LLM temporal knowledge boundary per language 2025 2026 | LLMLagBench (future work: country-specific versions), MultiLoKo, LiveCLKTBench [unverified]. No per-language cutoff estimate found |
| R5 | WebSearch | "When LLMs Go Abroad" foreign bias … memorization | HBS WP 26-013 / SKBI 2026 version. The outcome is bias, not memorisation (confirmed) |
| R6 | WebSearch | HKEX bilingual announcements English Chinese LLM sentiment stock return look-ahead | No bilingual-HKEX LLM paper |
| R7 | WebSearch (aclanthology.org, openreview.net) | memorization language of prompt same document translated contamination detection multilingual LLM time cutoff | **Data Contamination Can Cross Language Barriers** (EMNLP 2024; Yao, Zhuang, Sun, Xu, Kumar, Shang; doi 10.18653/v1/2024.emnlp-main.990, verified). This is ML-side prior art for cross-lingual leakage and must be cited. It has no finance or time design |
| R8 | arXiv API | `all:memorization AND all:LLM AND (stock OR return) AND (Chinese OR Japanese OR multilingual)` by date | Only KTD-Fin 2605.28359 (already cited) |
| R9 | arXiv API | `(cross-lingual OR multilingual) AND ("knowledge cutoff" OR "temporal boundary" OR "training cutoff")` | Nothing relevant |
| R10 | arXiv API | `(look-ahead OR lookahead OR memorization) AND ("model origin" OR "Chinese LLM" OR DeepSeek OR Qwen) AND (financial OR stock)` | Look-Ahead-Bench only |
| R11 | lit.py s2 / cites / openalex | several | Failed (429 / non-JSON). **Forward citations of FinCutBench and LAP were not checked.** The lead should retry before submission |

**Findings.**
- **No paper kills the idea.** FinCutBench 2611.11588 remains the closest neighbour, and its language = market confound is real, per the author's own full-text read. I did not re-read FinCutBench myself, but its stated limitations match the proposal's summary.
- **Missing citations:**
  - Yao et al. EMNLP 2024 (cross-lingual contamination). It directly predicts that leakage passes through translation, so β₃ ≈ 0. Pair it with OWL.
  - MemGuard-Alpha 2603.26797 (Roy & Roy, arXiv 2026, verified). It is a US memorisation filter that also discusses Cao et al.'s foreign bias. [Phase 7: the Cao et al. link is not in the abstract and no arXiv HTML full text was available, so it is unconfirmed; it is not used as evidence.]
- **The novelty is modest for an NLP audience.** An EMNLP reviewer will see "cross-lingual memorisation, already shown (OWL, Yao et al., 2502.17955), now on finance text". The finance outcome and the timed-fact design are the real novelty and must be put up front.
- **Scoop risk is moderate.** The FinCutBench group already has CN/EN boundaries per model and has the obvious next step in its limitations.

## Evaluation attack
1. **Floor effect in the primary outcome M (the most serious problem).** The cloze asks a 7–9B base model whether the shares "rose/fell" after one HKEX announcement. The model can know this only if the *price reaction* was written down in pretraining text and memorised. For HK mid-caps that text is rare in any language. Lopez-Lira et al. show memorisation of index-level and large-cap data, and DatedGPT/LAP use large US firms or large models. Expect M ≈ 0 in both Pre states for most events. A DDD on noise will give β's that are "insignificant" but uninformative.
   - The pilot MDE step is the right gate, but the pilot must first show a significant **β₁** (a Pre main effect) on HK events before any interactions are run.
   - It should also be pre-specified on HSI/HSCEI constituents, not the full universe.
   - "Tens of thousands price-sensitive announcements" mixes in monthly returns and routine notices. My HKEX query for 2023-03-01 returned 1,472 EN documents in one day, mostly routine. The price-sensitive subset (inside information, results, profit warnings) must be counted.
2. **Inference at the wrong level.** Origin (Home) and cutoff (Pre) vary at the *model* level. There are ~10 models, with 3–4 per origin. Two-way clustering by date and firm treats the ~20 model × language rows per event as independent evidence about origin. β₂ is effectively a comparison of 3 CN-origin vs 4 US-origin models, i.e. a 7-observation contrast. Origin is also collinear with tokenizer, data mix, vintage and size.
   - **Required:** cluster or randomise at the model level (randomisation inference over origin labels; leave-one-model-out), and report β₂ per model pair.
   - Without this, β₂ is not credible at EMNLP or at ICAIF.
3. **Collinearity of vintage, origin and cutoff.** The CN models (Qwen2.5/3, GLM-4) have later cutoffs than Llama-3.1/OLMo-2 (late 2023). For any given event, "Pre = 1" therefore comes disproportionately from CN models, so Pre × Home is weakly identified. Show the support: a model × event-month matrix of Pre. Restrict to the overlap window where both origins have both Pre states.
4. **Language-specific cutoffs break the design.** If home bias exists, a model's effective cutoff should *differ by language*, since that is the hypothesis. The proposal uses a single ĉ_m, estimated partly from the same outcome-recall profile M that is then regressed on Pre. This is (a) circular, with post-selection bias in β₁, and (b) a mechanical source of a spurious β₃.
   - Estimate ĉ_m only from external probes (the FinCutBench bank, LLMLagBench-style questions).
   - Estimate a separate ĉ_{m,ℓ} where possible, or show results robust to ±6-month shifts.
5. **What "HomeLang" means for HK.** HKEX Chinese versions are **Traditional** Chinese and are often translations of English drafts. Mainland-origin models are trained mostly on Simplified Chinese. HomeLang = 1 for Qwen on Traditional-Chinese HKEX text is therefore not clearly "home". Add a Simplified-conversion arm (OpenCC) as a control. Lang et al. (TAR 2026) also show that the versions differ in information, so a version-difference covariate is needed, not only the MT translationese control.
6. **A+H dual listings and the market axis.** Many HK issuers are mainland firms with A-shares. Their price reaction is discussed in mainland Simplified-Chinese media, which leaks through the A-share channel. Home = 1[o(m) matches k(e)] must code HK-only vs A+H vs red-chip/H-share separately, or β₂ mixes two markets.
7. **Return-premium arm.**
   - Survivorship: yfinance drops delisted .HK tickers; many small HK issuers delist or suspend. Use HKEX daily quotations or flag missing prices.
   - Abnormal returns need a stated benchmark (HSI/HSCI market model).
   - Trading suspensions around inside-information announcements are common in HK, so AR[0,+1] is undefined for suspended stocks. Handle this explicitly.
   - Base-model "expected-return direction" scores are likely near random. The long-short decile portfolio after costs is a distraction for EMNLP: drop it to the appendix or to the ICAIF version.
8. **Multiple testing and forking paths.** There are 4 coefficients × 2 outcomes × 2 horizons × 4 markets × MT/official × the dose arm. Holm over "four pre-registered coefficients" understates the family. Pre-register one headline (HK, official pairs, M, β₂ and β₃) and label everything else exploratory.
9. **Placebo design.** The fake cutoff 12 months earlier is good. Also add a **shuffled-language placebo**: swap EN/ZH texts across events of the same firm-month.

## Feasibility attack
Data claims tested on 2026-12-13 with curl:
- **HKEXnews: confirmed strong.** The JSON endpoint `titleSearchServlet.do` returns historical results in both languages (2023-03-01: 1,472 EN / 1,442 ZH documents). The Chinese version is the adjacent NEWS_ID with a `_c.pdf` suffix and the same timestamp, e.g. `2023030103385.pdf` / `2023030103386_c.pdf`. Pairing is mechanical. This is the paper's best asset.
- **TDnet: confirmed limited.** The public viewer lists only 2026-11-13 to 2026-12-13, a 31-day rolling window. **Historical TDnet is not freely available.**
- **EDINET API v2** (`api.edinet-fsa.go.jp`) returns **401 without a subscription key**. The key is free with registration. EDINET holds statutory filings (annual and quarterly reports, large-holding reports), *not* TDnet timely disclosures such as kessan tanshin. English versions there are rare. JPX Disclosure Gate (200) covers only a voluntary English subset.
  - **Conclusion:** official JP/EN *event-announcement pairs* with history are not obtainable for free. The JP cell, and with it the Swallow dose arm on JP events, should be redefined (e.g. JP-language EDINET filings vs MT English) or dropped.
- **OpenDART, Hugging Face models (Qwen3-8B-Base, deepseek-llm-7b-base, glm-4-9b → zai-org, Swallow-8B), olmo-mix-1124, FinCutBench GitHub:** all 200.
- **api.infini-gram.io:** 403 at the root. This may be a POST-only API, so it is inconclusive. Whether an index of olmo-mix-1124 exists is [unverified]; check before promising exposure counts.

Compute is fine: log-prob scoring of 7–9B models on a 24 GB GPU. The 4-bit 32B fallback is feasible but slow. Building local suffix arrays over olmo-mix (~4T tokens) is **not** feasible on consumer hardware.

**Timeline.** Four markets, three translation regimes, cutoff estimation, a dose arm and corpus mediation, solo, by late May 2027, is not realistic. HK-only with 6–8 models plus a cutoff study is a realistic EMNLP paper. JP/KR/US belong in a later ICAIF extension. The econometrics (stacked DiD, wild bootstrap) is learnable but new to the researcher; budget M1–M2 for it.

## Score & recommendation
- **Score: 5/10. Weak reject (EMNLP).** For ICAIF, borderline weak accept if the HK floor-effect risk is cleared.
- **Killing paper: none.**
- **Why not lower:** the identification idea (parallel official text + event FE + staggered vintages) is genuinely unclaimed, and the HK data exist and pair mechanically.
- **Why not higher:**
  - a likely floor effect on M;
  - origin inference with ~7 effective units;
  - circular, language-agnostic cutoffs;
  - an infeasible JP cell;
  - over-scoping for a solo undergraduate in 5 months.

## Required changes
1. **Scope to HK official pairs and gate on a Pre main effect.** Drop JP/KR/US from the EMNLP version. The pilot must show a significant β₁ (Pre effect on M) on HSI/HSCEI and price-sensitive announcements before any interaction is estimated. If β₁ is null for 7–9B models, add 4-bit 32B models or pivot.
2. **Inference at the model level, with a support check.** Use randomisation or permutation inference over origin labels, leave-one-model-out estimates and per-model-pair β₂, and a Pre-support matrix showing the overlap window where both origins have both Pre states. Code A+H and red-chip status in the market axis.
3. **Language-specific, external cutoffs and a Traditional/Simplified control.** Estimate ĉ_{m,ℓ} only from external probes, not from M. Add an OpenCC Simplified-conversion arm and a version-difference covariate (per Lang et al.). Cite and position against Yao et al. EMNLP 2024 (cross-lingual contamination) and MemGuard-Alpha 2603.26797. Retry the FinCutBench and LAP forward-citation check before submission.

## Author response
_Author revision, 2026-12-13. Pre-review score 25.5 → post-review 25.0 / 37.5._

**Novelty attack**
- *Missing citation: Yao et al. EMNLP 2024.* **Accepted.** Verified (doi 10.18653/v1/2024.emnlp-main.990). Added to related_work.md §D, references.bib, the proposal's Problem & motivation, Gap, Novelty-delta table and reading list. It is used as the source of the β₃ ≈ 0 prediction.
- *Missing citation: MemGuard-Alpha 2603.26797.* **Accepted.** Verified. Added to related_work.md §A, references.bib, Gap and the Novelty-delta table.
- *Novelty modest for NLP; put the finance outcome and timed facts up front.* **Accepted.** Changed in the Problem & motivation (ML) paragraph and a new closing line in Gap: the claim is now "timed, outcome-based, market-fixed cross-lingual memorisation + per-language cutoffs". Novelty is kept at 3 (medium).
- *Forward citations of FinCutBench and LAP not checked.* **Accepted — done.** See novelty_check.md, "Phase 5 author revision". FinCutBench has 0 citers. Of LAP's 46 citers, the 25 most recent were read by title, and two new related papers were added (2611.21554; SSRN 7666459). Neither is a scoop. **Partly not addressable:** the 21 older LAP citers were not listed by the tool and remain unchecked.
- *Scoop risk from the FinCutBench group.* **Accepted.** The early arXiv post of per-language cutoffs + the HK pilot by M4 stays in the plan. The risk cannot be removed.

**Evaluation attack**
1. *Floor effect; gate on β₁; HSI/HSCEI; count price-sensitive events.* **Accepted.** Changed in Experiments step 1 (β₁ gate: significant in ≥3 of 4 pilot models, MDE ≤ ½·β̂₁; ~30B fallback; pre-defined pivot), Data (price-sensitive subset counted in M1; HSI/HSCEI universe), Risks and Expected results. The "tens of thousands" claim is removed.
2. *Inference at model level.* **Accepted.** Changed in Proposed approach → "Inference at the model level": RI over origin labels (70 relabellings; minimum p ≈ 0.03 is stated), leave-one-model-out, per-pair β₂ forest plot. Clustering is used only for within-model quantities. Origin collinearity with tokenizer, data and size is listed as a limitation in Risks; it is not solvable with ~10 models.
3. *Vintage–origin–cutoff collinearity; support matrix.* **Accepted.** A pre-support matrix and an overlap-window headline are added. Models are selected after the external cutoff step so that both origins have both Pre states.
4. *Language-specific, external cutoffs.* **Accepted.** ĉ_{m,ℓ} is now estimated only from FinCutBench's Chinese and English questions plus LLMLagBench-style probes, never from M. Robustness: ±6 months and a pooled ĉ_m. The circular "own recall profile" probe was removed.
5. *Traditional vs Simplified; version differences.* **Accepted.** Added an OpenCC ZH-S arm (script vs language contrast) and a VD_e covariate following Lang et al. (numeric mismatch + MT-similarity).
6. *A+H and red-chip coding.* **Accepted.** With HK-only scope, the market axis is now issuer type (mainland-linked vs HK-local), with A+H as a separate stratum. Point-in-time issuer-type history is flagged [to be verified in M1].
7. *Return-premium arm (survivorship, benchmark, suspensions, portfolio).* **Accepted.** Moved to the appendix/ICAIF version. HKEX quotations are primary; delisted/suspended stocks are flagged; HSI/HSCI market-model AR from the next open; AR measured from resumption after suspension. Portfolio results go to ICAIF only.
8. *Multiple testing / forking paths.* **Accepted.** One pre-registered headline (HK official pairs, M, β₂ and β₃, Holm over 2); everything else labelled exploratory.
9. *Shuffled-language placebo.* **Accepted.** Added to Experiments step 4.

**Feasibility attack**
- *TDnet history not free; EDINET needs a key and holds statutory filings; the JP cell is infeasible.* **Accepted.** The JP cell is dropped, and the Swallow dose arm is deferred with it. Data states the reasons. The earlier "historical collection must use EDINET/Disclosure Gate" claim is removed as factually wrong.
- *infini-gram index for olmo-mix [unverified].* **Partly rebutted.** 2611.21554 reports querying "its indexed stage-1 pretraining corpus with infini-gram" for OLMo-2, so an index exists. My GET to api.infini-gram.io/ also returned 403, so programmatic access is still unconfirmed. The mechanism arm is marked exploratory and droppable. Local suffix arrays are removed from the plan.
- *Over-scoped timeline.* **Accepted.** HK-only, 5 months to ARR. M1 is budgeted for the econometrics (DiD, RI). KR/US/JP move to an ICAIF extension.

**Required changes 1–3:** all **Accepted** as above. The one exception is the retry of the older LAP citers (tool cap), which stays partly open.

_Phase 7 (2026-12-13):_ the open item is closed. `lit.py cites 2512.23847 n=100` listed all 46 LAP citers; the 21 older ones were screened by title (abstracts via OpenAlex where available), and none varies language with the market fixed or contrasts model origin. See novelty_check.md, "Phase 7 novelty re-check".
