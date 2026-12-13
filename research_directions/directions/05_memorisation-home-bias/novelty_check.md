# Novelty check — memorisation-home-bias (Phase 4, 2026-12-12)

**Claim being checked.** No published or preprint work estimates whether the *look-ahead (memorisation) premium* of LLM return signals is larger in a model's "home" market and language. This proposal does that with a design that separates the three things that are confounded everywhere else:
- **model origin:** Chinese-origin vs US-origin open-weight base models, plus a Japanese continued-pretraining "dose" arm (Llama-3.1 → Llama-3.1-Swallow);
- **firm market:** HK/CN, JP, KR vs US;
- **text language:** the official Chinese and English versions of the *same* HKEX announcement, plus TDnet JP/EN pairs.

The design is an event-fixed-effects triple difference using staggered (estimated) knowledge cutoffs across model vintages.

## Search log
Queries 1–28 come from the two Phase 3 screening notes and are summarised here. The table lists the ones that matter; the rest are in `02_screening/multilingual-lookahead-audit.md` (13 queries) and `02_screening/memorisation-home-bias.md` (15 queries). Queries 29–36 were run today.

| # | date | source | query | hits | relevant |
|---|---|---|---|---|---|
| S1 | screening | arXiv API | (look-ahead OR memorization OR knowledge cutoff …) AND (Chinese OR A-share OR Japanese OR Korean OR multilingual) AND (stock OR financial) | 41 | KTD-Fin 2605.28359, JFinBench 2611.18130, FinCutBench 2611.11588 |
| S2 | screening | OpenAlex ≥2025-06 | look-ahead bias LLM Chinese stock market news return prediction | 964 | 2510.19203 (EN/JP news, no look-ahead test) |
| S3 | screening | WebSearch-SSRN | site:papers.ssrn.com look-ahead bias LLM China/Japan/Korea | 10 | US papers only |
| S4 | screening | arXiv API | ("home bias" OR "model origin" …) AND LLM AND (stock OR financial) | 14 | 0 |
| S5 | screening | OpenAlex ≥2025-06 | Chinese LLM versus US LLM memorization look-ahead stock returns home market language | 21 | **FinCutBench**; Motoki & Pinto (J. Bus. Ethics 2026) |
| S6 | screening | WebSearch | LLM memorization "home bias" model origin Chinese vs American … 2026 | 10 | **Cao, Wang & Xiang, "When LLMs Go Abroad"** (SSRN 5440116) |
| S7 | screening | arXiv API | (translated OR parallel) AND (look-ahead OR memorization OR leakage) AND (financial OR stock) | 6 | 0 |
| S8 | screening | arXiv API | (knowledge cutoff …) AND (natural experiment OR staggered OR difference-in-differences) AND (stock OR returns) | 0 | 0 |
| 29 | **today** | arXiv API (by date) | `(memorization OR look-ahead OR lookahead OR "knowledge cutoff") AND (Japanese OR Korean OR Chinese OR multilingual OR cross-lingual) AND (stock OR returns OR financial)` | — | **did not run: arXiv HTTP 429** |
| 30 | **today**, last 6 months | OpenAlex from 2026-06-01 | memorization look-ahead bias language model multilingual stock returns Japan Korea China parallel disclosures | 1 | 0 (Zenodo compilation) |
| 31 | **today**, last 6 months | OpenAlex from 2026-06-01 | LLM training data language coverage memorization domestic firms Chinese models versus Western models finance | 18 | 0 (generic surveys and policy papers) |
| 32 | **today**, last 6 months | OpenAlex from 2026-06-01 | knowledge cutoff financial knowledge Chinese English language models market-specific look-ahead | 473 (top 15 read) | 1: FinCutBench again. Adjacent: ICAIF'26 Taiwan–US cross-market sentiment (doi 10.1145/3858063.3858704), which has no memorisation test |
| 33 | **today** | OpenAlex from 2025-01-01 | bilingual announcements Hong Kong large language model stock return prediction | 18 | 1 adjacent, from accounting: **"Differential Communication and Local Information Advantage: Revelations from Translation Differences"** (The Accounting Review 2026), on differences between language versions of disclosures; no LLMs |
| 34 | **today** | arXiv API (by date) | `all:"look-ahead" AND all:LLM AND (all:Japanese OR all:Korean OR all:"Hong Kong")` | 1 | 0 (2603.27539, a multi-agent evaluation taxonomy; arXiv listing only, not cited) |
| 35 | **today** | Semantic Scholar | memorization language model financial knowledge home market Chinese English | — | **did not run: S2 HTTP 429** |
| 36 | **today** | WebSearch | LLM memorization look-ahead bias Japanese OR Korean OR Hong Kong stocks language model origin 2026 | 10 | 0 new (LAP 2512.23847, Look-Ahead-Bench, FinCAD, MemGuard-Alpha; all US) |
| 37 | **today** | WebSearch | "look-ahead bias" LLM Qwen Llama Chinese stocks English vs Chinese news memorization premium 2026 | 10 | 0 new. It found a May 2026 SKBI-conference version of Cao–Wang–Xiang (both models report the same cutoff, so the authors rule out cutoff timing as the explanation). Not a memorisation design. |
| 38 | **today**, last 6 months | WebSearch | "knowledge cutoff" OR "temporal boundary" LLM financial knowledge Chinese English market language confound Qwen DeepSeek home market November 2026 | 10 | 0 new (2504.00042, Cao et al.) |
| 39 | **today** | WebSearch | cross-lingual memorization parallel text same fact English Chinese Japanese knowledge recall asymmetry | 10 | 3 ML-side anchors: 2502.17955 (factuality depends on the language of inquiry), 2505.22945 OWL (cross-lingual recall of memorised text), 2505.15722 (multilingual memorisation by language similarity). None is in finance or has a cutoff design. |

- **Sources used:** arXiv API, OpenAlex, Semantic Scholar (screening only; 429 today), WebSearch (general and SSRN-restricted), and the FinCutBench HTML full text.
- **New today:** 11 queries (29–39); 9 ran.
- **Restricted to the last 6 months:** 30, 31, 32, 38.

## Full-text read of the flagged threat: FinCutBench (arXiv 2611.11588v2, 10 Nov 2026)
Read in full from arxiv.org/html/2611.11588v2: main text, Appendices D.3 and E.2–E.3, and Limitations.
- **What it is.** 9,000 four-option closed-book MCQs (200 per month, Jan 2023–Sep 2026), released monthly on GitHub.
  - Four axes: macro/policy, sector/supply chain, market path, asset moves.
  - "Covering the Chinese and U.S. markets in Chinese and English, respectively." Language is therefore **identical to market by construction**.
- **Estimand.** A per-model *FinCut Boundary*: a decline test (Hoeffding + Holm) plus a three-phase piecewise fit of monthly accuracy, with resampling stability. This is a **knowledge-recall** date, not a return-signal premium.
- **Models.** DeepSeek-V4.1-Flash (API), Qwen3.5/3.8 (vLLM), GPT-5.6/6, Gemini-3.8-Flash and Claude-Haiku-4.5/5.5. Mostly large or closed models; there is no matched-base or continued-pretraining contrast.
- **Downstream test.**
  - Zero-shot ranking of a *fixed 30-asset pool per market* (15 stocks + 15 ETFs) from **price/volume feature tables**, not text events.
  - 14 months per market; 4 target models (one of Chinese origin) relative to Qwen2.5-72B.
  - US relative Rank IC falls by 0.331 (p = 0.0049); China falls by 0.051 (p = 0.25).
  - Model level: Qwen3.8-27B falls −0.144 in China and −0.315 in the US. The Chinese-origin model has a *larger* US premium, which goes against a naive home-bias story.
  - Earnings recall and forecasting use large US firms only.
- **Home-market remark (App. D.3).** DeepSeek and Qwen3.8 have Chinese boundaries one month later than English ones, and Haiku-5.5's English boundary is two months later. But Sol and Gemini also have later Chinese boundaries, and Astra shows no difference. The authors say "these results describe differences in knowledge coverage between the two market-specific question sets". English accuracy is significantly higher only for three US closed models (+7 to +10 pp).
- **Limitations they state.** Only CN/US; a limited number of months; fixed asset pools; "observed differences between periods are jointly influenced by parametric knowledge, market conditions, and task difficulty"; "other markets … require separate validation".

**Delta, stated precisely.** FinCutBench (i) measures *when* knowledge ends, not *how much a return signal is inflated*. (ii) It cannot separate language from market, because every Chinese question is about China and every English question about the US. (iii) It has no origin × market × language interaction estimate, only a descriptive mixed-sign remark over 9 models. (iv) Its pre/post downstream test confounds the boundary with calendar regime: the post-Boundary months are different months for each model, and it has 14 monthly observations per market. (v) It has no JP/KR, no HK bilingual parallel text, and no event-level text signal.

This proposal adds:
- parallel text of the same event (language varies, market and event held fixed);
- event fixed effects across models, so calendar regime and event difficulty difference out;
- a data-dose contrast (Swallow vs Llama base);
- a triple-difference estimand with clustered or wild-bootstrap inference and pre-registered minimum detectable effects (MDEs).

FinCutBench is a **tool** here (boundary estimation, and its public CN/US question bank as an external cutoff probe) and a **source of preliminary evidence**, not a scoop. **Residual risk:** the same HKUST-GZ group could add JP/KR and translated questions within months. Their benchmark framing (monthly MCQs) differs from an event-level return-signal DDD, but a "FinCutBench-multilingual" release would weaken the language-confound part of our delta.

## Citation traversal
**FinCutBench (2611.11588)**
- *Forward:* 0 citers (OpenAlex, today).
- *Backward (42 refs, OpenAlex):*
  - US look-ahead work: LAP (SSRN 5985277 / 2512.23847), Look-Ahead-Bench, DatedGPT, the Memorization Problem, Profit Mirage, HindsightBench (2607.18867; lit.py verify failed in Phase 4, verified in Phase 7 and now cited as related_work #38), Simulated Ignorance Fails (IJCAI'26), FinCAD (EMNLP'26), and Glasserman & Lin (JFDS 2023).
  - Cutoff measurement: Dated Data 2403.12958, LLMLagBench 2511.12116, ChroKnowledge, prompted cutoffs (EMNLP'25).
  - Chinese benchmarks: FinEval, Chinese dynamic QA 2402.19248.
  - Cao et al. is *not* cited; neither is any multilingual-memorisation or parallel-text work.

**When LLMs Go Abroad (Cao, Wang & Xiang, SSRN 5440116)**
- *Forward (18 citers, OpenAlex, today):*
  - Motoki & Pinto (J. Bus. Ethics 2026), "Your AI, Not Your View" (ICAIF'25), "Your AI, On a Dial" (2608.22852; lit.py verify failed in Phase 4, verified in Phase 7: Park et al., arXiv 2026), Kong et al. (ICML'26, 2602.14233), an ICAIF'26 bias-detection framework, currency-bias embeddings (Findings ACL'26), "The Analyst in the Prompt" (EMNLP'26), and a Financial Innovation fairness review (Nov 2026).
  - **None** measures memorisation or look-ahead by model origin, market or language.
- *Backward (screening, 35 refs):* home-bias classics plus the US look-ahead papers. The paper's own design is out-of-sample only.

## Closest 3–5 papers

| Paper | Outcome | Markets | Language varied independently of market? | Model-origin contrast | Pre/post-cutoff identification | Event-level text signal |
|---|---|---|---|---|---|---|
| FinCutBench 2611.11588 | knowledge boundary (MCQ recall); 30-asset ranking | CN, US | **No** (CN = Chinese, US = English) | descriptive, 9 models, mixed signs | per-model boundary; monthly pre/post vs Qwen2.5-72B | No (price tables) |
| Cao–Wang–Xiang SSRN 5440116 | forecast optimism bias | CN (US control) | No (news-injection treatment only) | **Yes** (GPT vs DeepSeek) | none (out-of-sample only) | Yes (forecasts) |
| LAP test 2512.23847 | look-ahead premium (LAP × forecast) | US | No | No | memorisation proxy | Yes (headlines) |
| KTD-Fin 2605.28359 | agent returns under identifier masking | CN A-share | No | No (10 frontier models, no origin test) | masking / de-anonymisation | partly |
| Beyond the Reported Cutoff 2504.00042 | knowledge gaps by firm size/attention | US | No | No | by year | No |
| **This work** (Phase 4 scope; HK-only after Phase 5) | look-ahead premium (event-level DDD) | HK/CN, JP, KR, US | **Yes (official bilingual pairs)** | **Yes, plus a data-dose arm** | staggered vintage cutoffs + event FE | Yes |

## Verdict: **NOVEL — novelty: medium**
- **What is new.** The identified, parallel-text, event-fixed-effects triple difference is unclaimed after 39 queries and two traversals.
- **Why medium, not high.**
  1. FinCutBench has already *seen* market-specific boundary shifts in both directions.
  2. The origin × market contrast for LLM forecasts is published (Cao et al.), though for optimism, not memorisation.
  3. Reviewers can argue that "home" simply means "more pretraining tokens". The proposal answers this directly with the Swallow dose arm and OLMo corpus counts, which turns the criticism into a mechanism test.
- **Scoop risk:** moderate. It comes from the FinCutBench group extending to more languages, and from the Cao–Wang–Xiang group adding a cutoff design.

## Phase 5 author revision (2026-12-13): new prior work and forward-citation retry
**New prior work raised by the reviewer (both verified with `lit.py verify`):**
- *Data Contamination Can Cross Language Barriers* (Yao, Zhuang, Sun, Xu, Kumar, Shang; EMNLP 2024; doi 10.18653/v1/2024.emnlp-main.990 / arXiv 2406.13236). Contamination is injected by continued pretraining on translated test sets. It is ML-side prior art for cross-lingual leakage and predicts β₃ ≈ 0. It has no timing, no finance outcome, no parallel official text and no origin contrast. **Not a scoop**, but it lowers the NLP-side novelty of "cross-lingual leakage" per se.
- *MemGuard-Alpha* (Roy & Roy, arXiv 2603.26797, 2026). Membership-inference contamination scores and signal filtering in a US setting. Single market and language. **Not a scoop.**

**Forward-citation retry (the reviewer's R11 had failed):**

| # | source | query | result |
|---|---|---|---|
| F1 | OpenAlex via `lit.py cites` | citers of FinCutBench 2611.11588 | **0 citers** (expected: posted 8–10 Nov 2026) |
| F2 | OpenAlex via `lit.py cites` | citers of LAP 2512.23847 | 46 total; the 25 most recent were read by title. Relevant: **2611.21554** *Reading or Remembering?* (FOMC temporal contamination; OLMo-2 infini-gram span counts; premia below MDE; US only) and **SSRN 7666459** *Do AI Models Remember Indian Company Financials? … by Firm Size* (non-US, firm-size recall; title-level only). Others are US trading-agent, survey or benchmark papers. **None varies language with the market held fixed, or model origin.** The 21 older citers were not listed by the tool (n=25 cap) and stay unchecked |
| F3 | OpenAlex via `lit.py cites` | citers of MemGuard-Alpha 2603.26797 | 3: the PIT survey 2612.13003, 2611.04070 (research agents), 2605.23959 (one-switch leakage benchmark). None relevant |
| F4 | OpenAlex via `lit.py cites` | citers of Yao et al. EMNLP 2024 (filtered on finance/temporal terms) | no finance or temporal-cutoff citer in the returned page |

**Updated verdict:** still **NOVEL — novelty: medium**. The NLP-side claim is narrowed to a *timed, outcome-based, market-fixed* cross-lingual memorisation design plus *per-language* knowledge cutoffs. "Cross-lingual leakage exists" is prior art (Yao et al., OWL). The Swallow dose arm is deferred with the JP cell. The new non-US look-ahead paper (India, firm size) raises mild scoop risk for an "Asian look-ahead" framing, but not for the origin × language design.

## Phase 7 citation audit
(2026-12-13.) Every arXiv id and DOI in proposal.md, related_work.md, novelty_check.md, review.md and references.bib was run through `lit.py verify` in three batches (arXiv API for ids, Crossref for DOIs); all returned OK. Venue claims were checked against the arXiv comment / journal_ref field or Crossref; content claims were spot-checked against abstracts (arXiv API, OpenAlex) and full text (`lit.py text`). Data hosts (HKEX, GitHub, Hugging Face) are unreachable from the cloud sandbox, so the 2026-12-12/13 link checks from Phase 4–5 are kept, not re-run.

| id | status | fix |
|---|---|---|
| 2401.17377, 2403.12958, 2404.17733, 2404.17790, 2407.21783, 2412.04862, 2412.15115, 2502.17955, 2502.21206, 2504.14765, 2512.23847, 2601.13770, 2603.11838, 2611.18130, 2612.13003 | OK; title, authors, year match bib and text | none |
| 2406.13236 (= doi 10.18653/v1/2024.emnlp-main.990) | OK; comment "EMNLP 2024 Main camera-ready"; Crossref confirms EMNLP 2024 proceedings | Proposal said contamination was injected "by fine-tuning"; full text says continual pre-training. Gap and novelty table corrected |
| 2504.00042 / 2505.22945 / 2605.24564 / 2501.00656 | OK; comments confirm CoLM 2025 / EMNLP 2025 Main / EMNLP 2026 Main / COLM 2025 short version | none |
| 2505.15722 | OK; journal_ref EMNLP 2025 | none |
| 2510.19203 | OK; comment "AI for Finance Symposium'25 Workshop at ICAIF'25" | none |
| 2602.14233 | OK; OpenAlex source "International Conference on Machine Learning" and ICML-format full text confirm the bib note | none |
| 2603.26797 | OK (Roy & Roy) | **Description incomplete.** The abstract also introduces Cross-Model Memorization Disagreement, which uses cutoff variation across models. related_work #32, the proposal Gap bullet and the novelty-table cell ("temporal proximity feature" → "cross-model cutoff disagreement") corrected. review.md's remark that MemGuard "discusses Cao et al." is not in the abstract (no HTML full text): flagged as unconfirmed, not used as evidence |
| 2611.11588 (FinCutBench) | OK; full text re-checked: CN-in-Chinese / US-in-English by construction, 30-asset pool, App. D.3 per-language (= per-market) boundaries | **Claim corrected:** the proposal said "there is no published per-language cutoff estimate", but D.3 reports Chinese vs English boundaries per model (confounded with market). Now reads "per-language cutoffs with the market held fixed are unpublished", and the cutoff step scores each FinCutBench question set both as released and machine-translated |
| 2611.21554 | OK; full text confirms OLMo-2 stage-1 corpus queried with infini-gram (novel 14-word FOMC spans) and US GDP premia below detectable size | none |
| 2605.28359 | OK; full text confirms A-share (CSI300) windows and ten frontier LLMs (mixed CN/US vendors, no origin test) | none |
| 2511.12116 | OK; full text confirms "country-specific versions" as future work; its question set is withheld | none (proposal already says "LLMLagBench-style" probes) |
| 2402.19248, 2603.27539, 2605.23959, 2611.04070, 2611.33458 | OK; mentioned only in search logs / traversal | none (not in bib, not used as evidence) |
| 2607.18867 (HindsightBench) | OK (Jia, Jul 2026). Phase 4 note said "lit.py verify failed" | note corrected; added as related_work #38 and bib |
| 2608.22852 ("Your AI, On a Dial") | OK (Park et al., Aug 2026). Phase 4 note said "lit.py verify failed" | note corrected; traversal-only, not in bib |
| 10.2139/ssrn.5440116 | OK (Crossref): Cao, Wang, Xiang, 2025 | none. No abstract via OpenAlex/S2; content claim rests on the Phase 3/5 reads of the SSRN/HBS page |
| 10.2139/ssrn.5985277 | OK (Crossref): SSRN version of LAP (Gao, Jiang, Yan) | none |
| 10.2139/ssrn.7666459 | OK (Crossref): Chandavarapu 2026; no abstract available | related_work #34 inferred a finding ("recall concentrated in large firms") from the title only; removed, entry marked **not used as evidence** |
| 10.1007/s10551-026-06385-7 | OK (Crossref): Motoki & Pinto, J. Bus. Ethics 2026 | **Description corrected** from the abstract: fraud-probability bias on synthetic transactions by country attribution, persisting under Chinese-language prompts |
| 10.2308/tar-2023-0274 | OK (Crossref): Lang, Stice-Lawrence, Wong, Wong, TAR 2026; abstract confirms translation differences between disclosure versions | none |
| 10.3905/jfds.2023.1.143 | OK (Crossref): Glasserman & Lin, JFDS 2023; abstract confirms anonymisation test | none |
| 10.1145/3858063.3858704 | OK (Crossref): Chen & Jang, ICAIF 2026 (Taiwan–US KG sentiment) | none |
| 10.1016/j.jeconom.2020.12.001, 10.1016/j.jeconom.2021.03.014, 10.1162/rest.90.3.414 | OK (Crossref) | related_work #31 still said "few-cluster JP/KR cells" (JP dropped, KR deferred); annotation updated |
| LAP annotation (#2) | abstract lists two applications | added the earnings-call → capex application |
| Proposal header "ICAIF … KR/JP cells" | inconsistent with the dropped JP cell | changed to "KR/US cells" |
| https://www1.hkexnews.hk/search/titlesearch.xhtml | 200 on 2026-12-12 (Phase 4); JSON endpoint and bilingual pairing confirmed by the reviewer 2026-12-13; not re-fetched (host unreachable here) | none |
| https://github.com/BYVoid/OpenCC, https://github.com/FinCutBench/FinCutBench, Hugging Face model pages | 200 per Phase 4/5 checks; not re-fetched | Data section had no licences: added a licence line tagged [unverified] |
| HSI/HSCEI point-in-time lists, HKEX issuer-type lists, HKEX daily quotations | no link given; never opened | tagged "[not yet opened]" in Data |
| 2611.01621, 2608.02985 (new) | OK: FinForesight (Liu et al., Nov 2026); Zhang & Stadie, TMLR 2026 (journal_ref) | added as related_work #36, #37 and bib; Gap (FinForesight) and Risks (Zhang & Stadie) updated in the proposal |

**Counts:** 46 identifiers checked (35 arXiv ids, 11 DOIs incl. SSRN 5985277), plus 3 data URLs carried over and 15 ids cited only in the re-check log below (all OK). **0 failed, 0 removed.** **9 fixes:** 1 unsupported proposal claim (per-language cutoffs), 3 incomplete or wrong descriptions (MemGuard-Alpha, Yao et al. injection method, Motoki & Pinto), 1 title-only inference used as evidence (Chandavarapu), 2 stale "verify failed" notes, 1 stale JP/KR annotation, 1 header inconsistency (KR/JP). Plus the licence line and "[not yet opened]" tags in Data. 3 new verified papers added. references.bib now has 40 entries covering every paper cited as evidence; search-log-only ids are not in the bib. proposal.md is 2,796 words after the Phase 7 edits.

## Phase 7 novelty re-check
Window: 2026-06-13 → 2026-12-13. arXiv queries used `lit.py arxiv … sort=submittedDate` (newest first); only ids submitted in the window are counted.

| # | source | query | hits in window | relevant |
|---|---|---|---|---|
| P1 | arXiv API, by date | `(memorization OR memorisation OR "look-ahead" OR lookahead OR "knowledge cutoff" OR contamination) AND (Chinese OR multilingual OR "cross-lingual" OR bilingual) AND (financial OR stock OR finance)` | 4 of 10 | FinCutBench (known); **2611.01621 FinForesight** (new, adjacent, see below); 2 off-topic |
| P2 | arXiv API, by date | `("knowledge cutoff" OR "training cutoff" OR "temporal boundary" OR "knowledge boundary" OR "effective cutoff") AND (language OR multilingual OR "cross-lingual" OR Chinese)` | 40 newest read (of 370) | 2611.06808 FinDendro (US facts; self-reports vs measured boundaries); 2611.22177, 2611.19530, 2611.18934 (US trading agents / evidence audit); 2610.16201 (cutoff of a classical-Chinese LM, not finance). None estimates per-language cutoffs |
| P3 | arXiv API, by date | `(look-ahead OR lookahead OR memorization OR memorisation OR hindsight OR "temporal contamination") AND (LLM OR "language model") AND (stock OR returns OR earnings OR announcement OR disclosure OR backtest OR backtesting)` | 50 newest read (of 112) | **2608.02985** Zhang & Stadie (TMLR 2026: pre/post-cutoff checks confounded by recency; now cited in Risks); 2607.18867 HindsightBench (now cited); 2612.05165 Engelberg et al. (neutering + chrono models, US news); 2609.30316 PALM; 2611.22177 (US earnings: 59.2% vs 53.3% direction recall pre vs post cutoff); 2607.09921 (global M&A, ICML 2026, no memorisation design). None varies language with the market fixed or contrasts origin |
| P4 | arXiv API, by date | `("home bias" OR "model origin" OR "country of origin" OR "Chinese LLMs" OR "Chinese-origin" OR "Western LLMs") AND (financial OR stock OR memorization OR knowledge)` | 11 | none relevant |
| P5 | arXiv API, by date | `(abs:"cross-lingual" OR abs:multilingual) AND (abs:memorization OR abs:contamination OR abs:"knowledge cutoff")` | 16 | 2608.09766 Cultivar (translation benchmark for contamination/localisation; not finance, no timing); listing only, not cited |
| P6 | arXiv API, by date | `abs:"knowledge cutoff" AND (abs:language OR abs:languages OR abs:multilingual)` | 14 | 2611.06808 again; none per-language |
| P7 | OpenAlex, from 2026-06-13 | language model look-ahead bias memorization Hong Kong Chinese English announcements model origin | 2 | none (book chapter, Zenodo) |
| P8 | OpenAlex, from 2026-06-13 | knowledge cutoff differs by language multilingual large language models temporal boundary | 461 (top 15 read) | none |
| P9 | OpenAlex forward cites | FinCutBench 2611.11588 (closest paper 1) | 0 | none. Semantic Scholar citations endpoint returned 429 |
| P10 | OpenAlex forward cites | Cao–Wang–Xiang SSRN 5440116 (closest paper 2) | 18 (unchanged since Phase 4) | abstracts of the two closest-sounding ones read: "The Analyst in the Prompt" (EMNLP 2026, persona/memory-context bias on SEC filings) and "Accuracy Is Not Enough" (ICAIF 2026, bias-detector benchmark). Neither measures memorisation by origin, market or language |
| P11 | OpenAlex forward cites, n=100 | LAP 2512.23847 (closes review R11 / Author-response gap) | all 46 listed | the 21 older citers screened by title, OpenAlex abstracts where present. Already-cited: 2611.21554, SSRN 7666459, 2603.26797, 2605.24564, DatedGPT, Look-Ahead-Bench, 2602.14233. New: 2608.02985, 2607.18867 (both cited now). Title-only SSRN items (verified by Crossref, no abstract): "Do LLM Valuation Agents Read the Filing? … Korean Listed Firms" (Park), "Beta Recall, Alpha Recall …" (Nguyen), "The Knowing-Using Gap …" (Li, Taylor, Xie), "Does Training on Future Data Pay? …" (Chen et al.): none indicates a language or origin contrast [content unverified; not cited] |

**Adjacent new paper (not a scoop):** **FinForesight, arXiv 2611.01621** (HKU group, Nov 2026). Backtests retrieval-based deep-research systems on CN, US and **HK** events (sources include HKEXnews), with instances generated relative to each model's cutoff; pretraining-era scores exceed post-cutoff scores. Its market-level appendix is descriptive (DeepSeek V4 Flash leads in CN), and its limitations say cross-market gaps mix language coverage and disclosure rules. It has retrieval rather than closed-book scoring, no parallel text, no origin × issuer × language design and no per-language cutoffs. It makes HK no longer untouched by look-ahead benchmarks, and a second HK-based group with an HKEXnews pipeline adds mild scoop risk.

**Methodological threat (now addressed in Risks):** Zhang & Stadie (TMLR 2026) show that pre- vs post-cutoff score gaps can be produced by recency alone. Our β₁ gate is such a gap; event fixed effects across models, the ±2-month donut and the fake-cutoff placebo are the stated answers.

**Verdict: no paper substantially does this direction.** Nothing in the window varies text language with the market held fixed, contrasts model origin for memorisation, or estimates per-language knowledge cutoffs with the market fixed. Novelty stays **medium**; no score change (Novelty already 3).

## Phase 7 format check
METHOD.md numbering is used. The Phase 7 brief labels the Author-response check "criterion 2"; that check is row 6 here and passes.

| # | criterion | result | reason |
|---|---|---|---|
| 1 | Template headings, ≤2,800 words, Scores with weighted total | **pass** | title, pitch, area, contribution type and venue fields plus all 12 template headings present; 2,796 words by `wc -w` after Phase 7 edits (trimmed to absorb the corrections); 3×2 + 3 + 4×1.5 + 4 + 2 + 4 = 25.0/37.5 checks |
| 2 | ≥15 verified annotated papers incl. closest 3–5 | **pass** | 38 entries, all re-verified in Phase 7; closest marked ★ (FinCutBench, LAP, Beyond the Reported Cutoff, KTD-Fin, Cao–Wang–Xiang) |
| 3 | ≥8 queries, ≥3 sources, ≥2 last-6-months, traversal on 2 closest, table, verdict | **pass** | S1–S8, 29–39, F1–F4, P1–P11 over the arXiv API, OpenAlex, Semantic Scholar (screening), WebSearch and full-text reads; 4 (Phase 4) + 8 (Phase 7) window-restricted; forward/backward traversal on FinCutBench and Cao–Wang–Xiang (Phase 4, forward re-run in Phase 7) plus all 46 LAP citers; comparison table and verdict present |
| 4 | Datasets exist, opened, cost and licence stated, WRDS flagged | **partial (fail on two points)** | HKEXnews (incl. bilingual pairing), OpenCC, Hugging Face models and the FinCutBench bank were opened (200) in Phase 4–5; cost (~$0–50) and "[WRDS] not needed" stated. **Not met:** (a) HSI/HSCEI point-in-time constituent lists, HKEX issuer-type lists and HKEX daily quotations have no link and were never opened (now tagged); (b) licences are now stated but [unverified], because these hosts are unreachable from the cloud sandbox. Fix: open them in a local session or in M1 |
| 5 | Every citation passes; no [unverified] used as evidence | **pass** | 0 failures among 46 identifiers; the Chandavarapu title-only inference was removed; the remaining [unverified] items (review R4 titles, title-only SSRN citers, the MemGuard–Cao remark) are not used as evidence |
| 6 | Fresh review with Author response addressing every required change | **pass** | review.md required changes 1–3 each answered point by point (all Accepted; infini-gram partly rebutted with evidence); the one open item (older LAP citers) closed in Phase 7 (P11) and noted in review.md |
| 7 | Timeline to a 2027 submittable result on one consumer GPU | **pass** | M1 Jan 2027 → β₁ gate M2 → arXiv preprint M4 → ARR submission for EMNLP 2027 in M5 (May); 8–10 7–9B bases on one 24 GB GPU, 1–3 GPU-days |
