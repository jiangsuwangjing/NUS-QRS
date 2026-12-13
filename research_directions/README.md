# Ten research directions in AI / ML / statistics for markets

*Final output of the topic-selection search, December 2026. Branch `claude/project-thread-htaumy`.*

**How this list was produced.** 12 landscape reviews ([00_landscape/](00_landscape/)) → 56 candidates
([01_candidates/candidates.md](01_candidates/candidates.md)) → novelty screening of all 56 plus 16 sharpened re-screens
([02_screening/](02_screening/), 72 notes) → 19 deep dives → 18 adversarial "Reviewer 2" reports → author revisions →
scoring and selection ([03_selection/scores.md](03_selection/scores.md)) → citation audit and 6-month novelty re-check of
every final direction. 46 of the 56 screened ideas (plus 5 rejected on sight) were killed or dropped; each is logged with the paper that killed it in
[02_screening/rejected.md](02_screening/rejected.md). Method, sources and rubric: [METHOD.md](METHOD.md).

**Read this first — the honest summary.**
- **Novelty is "medium" for all ten.** None is a sure A* paper. 2025–26, and especially the ICAIF 2026 proceedings
  (Nov 2026), closed many gaps that looked open in Phase 1. What survived are mostly *evaluation, benchmark and
  identification* contributions (types d/e/f). These are the kinds of contribution that a careful solo researcher can
  defend against a reviewer.
- **ACM ICAIF 2027 (deadline expected early Aug 2027) is the realistic primary venue for 8 of 10.** CIKM 2027
  (resource / applied, ~late May) and EMNLP 2027 via ARR (~late May) are the A-venue targets for #2 and #5. All 2027
  dates are "TBA, expected" from 2026 patterns unless a proposal says it was verified.
- **Assumptions still unconfirmed:** one consumer GPU and public data only. **No selected direction needs WRDS.** #2 and #10
  use WRDS only for optional robustness checks.
- Every citation in the ten folders was run through `tools/lit.py verify` (arXiv API / Crossref / OpenAlex) in Phase 7.
  Dataset links were opened from alex's Mac on 2026-12-12/13; a few licences remain to check (see "Week-1 checks").

## Ranked table

Rubric (each 1–5): Novelty ×2, Significance, Feasibility ×1.5, Venue fit, Risk (higher = safer), Time to first result
(higher = faster). Maximum 37.5. Scores are **after** review and revision; revisions lowered every score by 0.5–5.5.
Ties at 25.0 are broken by Risk, then Time, then reviewer score. The tie at 22.0 is broken by the data check (#9 passes
in full) and diversity.

| # | Direction | Area(s) | Type | N | S | F | V | R | T | **Total** | Reviewer /10 | Primary venue (2027) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | [Hedging Reality Check](directions/01_hedging-benchmark-power/proposal.md) | derivatives + stats | d, f | 3 | 3 | 4 | 3 | 3 | 4 | **25.0** | 5 | ICAIF (~Aug) |
| 2 | [EDGAR-SCG supply-chain graph](directions/02_edgar-supply-chain-graph/proposal.md) | industry/firm | d (f) | 3 | 3 | 4 | 4 | 3 | 3 | **25.0** | 5 (~7 rescoped) | CIKM Resource (~late May) |
| 3 | [Post-publication survival audit](directions/03_post-publication-survival-audit/proposal.md) | stats + asset pricing | f, d | 3 | 3 | 4 | 4 | 3 | 3 | **25.0** | 5 (6 at ICAIF) | ICAIF (~Aug) |
| 4 | [Where do market simulators break?](directions/04_sbi-misspecified-abm/proposal.md) | generative/simulation + stats | c, f | 3 | 3 | 4 | 4 | 2 | 4 | **25.0** | 5 | ICAIF (~Aug) |
| 5 | [Memorisation home bias](directions/05_memorisation-home-bias/proposal.md) | NLP/LLM + empirical finance | d, f, e | 3 | 3 | 4 | 4 | 2 | 4 | **25.0** | 5 | EMNLP via ARR (~late May) |
| 6 | [LOB-WILDS](directions/06_lob-wilds-natural-shift/proposal.md) | microstructure + distribution shift | d, f | 3 | 3 | 3 | 4 | 3 | 4 | **24.5** | 5 (6–7 at ICAIF) | ICAIF (~Aug) |
| 7 | [Does the graph matter?](directions/07_graph-placebo-test/proposal.md) | industry/firm + stats | f (e) | 2.5 | 3 | 3 | 4 | 3 | 4 | **23.5** | 5 (6–7 at ICAIF) | ICAIF (~Aug) |
| 8 | [Portfolio cross-paradigm benchmark](directions/08_portfolio-cross-paradigm-bench/proposal.md) | portfolio + stats | d, f | 2.5 | 3 | 3.5 | 4 | 3 | 3 | **23.25** | 4 (6 at ICAIF) | ICAIF (~Aug) |
| 9 | [Toxicity-budgeted quoting](directions/09_adverse-selection-conformal-quoting/proposal.md) | microstructure + stats | a | 2 | 3 | 4 | 3 | 2 | 4 | **22.0** | 5 (6–7 after fixes) | ICAIF (~Aug) |
| 10 | [Hindsight in the peer set](directions/10_pit-twin-firm-similarity/proposal.md) | industry/firm + NLP | f, d, g | 2.5 | 3 | 3 | 4 | 2.5 | 3 | **22.0** | 5 (~6 at ICAIF) | ICAIF (~Aug) |

**Diversity constraints (all met):** 8 of 12 areas (derivatives, industry/firm, statistics/methods, asset pricing,
generative/simulation, NLP/LLM, microstructure, portfolio) · 0 mainly-LLM-agent directions (cap 2) · industry/firm: #2, #7,
#10 · statistics/methods: #1, #3, #4, #7, #8, #9 · single GPU with fully public data: all ten (#2 and #10 have optional WRDS
robustness checks). Not represented: risk management, market integrity and TS forecasting. Their survivors were killed
in review, or their ideas were already published in 2026.

**Reserves**, if a direction dies in week-1 checks: *LLM market-simulator leakage protocol* (23.5 before revision; the
review found four 2026 neighbours) and *report-judge validity* (21.5 after revision). Both are in
[02_screening/dropped_deep_dives/](02_screening/dropped_deep_dives/).

## The ten directions

**1. Hedging Reality Check: a rebuildable multi-regime benchmark and power design for deep vs classical option hedging.**
Deep and RL hedgers are almost always shown to win on simulated paths. The few real-data checks (e.g. Deribit BTC) find
that tuned cost-aware classical rules win. This direction builds a rebuildable real-quote benchmark from free sources
(Deribit BTC 2021–26, ETH 2024–26, SPX 2010–23). It tests tuned Whalley–Wilmott / no-trade-band rules jointly against the
published deep/RL hedgers with released code, under one pre-registered expected-shortfall hypothesis with a StepM-type
multiple-testing correction. The headline deliverable is an empirical *power design table*: how many independent weeks
are needed to detect a δ% ES gain. It is expected to show that most published claims are underpowered. It needs no new
hedger, it fits a risk-analytics and CFA background, and a first result (the classical-pair power table) is due by about
month 3. Main risk: whether the ES test holds its size at the available sample, and the OptionsDX data licence.

**2. EDGAR-SCG: an open, point-in-time US customer–supplier graph from SEC filings, with a threshold-aware temporal
link-prediction benchmark.** Supply-chain research relies on Compustat Segments or commercial graphs. No open,
filing-date-stamped, full-universe graph exists; the closest public ones cover a few dozen firms or one snapshot. This
direction extracts customer disclosures from 10-K/10-Q/8-K filings (2010–2025) with an LLM pipeline and audited
point-in-time entity resolution, and handles anonymised "Customer A" mentions explicitly. It then poses edge birth and
death as a leakage-safe temporal link-prediction task, and shows how random negatives and non-point-in-time graphs
inflate scores. It is a resource paper (CIKM 2027 Resource track), with M&A and spillover tasks as a follow-up at ICAIF.
It builds data-engineering and NLP-extraction skills and depends on no unproven result. The main risks are extraction
recall and the engineering load before the late-May deadline.

**3. Do published stock-prediction models survive their own test window? A post-selection audit of the Qlib / CS-venue
model zoo.** Deep stock-prediction papers at KDD/CIKM/AAAI report gains over baselines on test windows that ended 3–6
years ago. This direction re-runs 6–8 of them on A-share data from *after* each paper's own window. It splits the gap
between the published number and today's performance into a reproduction gap (data vendor and protocol) and a
post-selection decay, both measured against an equally tuned LightGBM. It then tests, with power stated up front, which
published "A beats B" orderings still hold. It is the ML analogue of McLean–Pontiff anomaly decay. The ICAIF 2026
shared-condition audit and the anomaly-decay literature are the closest work; neither follows models past publication.
It is the fastest to start (Qlib is open), and its statistical tooling (MCS, power, seed variance) carries over to #1, #7
and #8.

**4. Where do market simulators break? A ground-truth benchmark for per-summary misspecification diagnostics, with an
audit of daily financial agent-based models.** Robust simulation-based inference (RNPE, RSNL) claims to tell a modeller
*which* summary statistic a simulator cannot reproduce. A 2025 review notes that no benchmark checks this against ground
truth. This direction builds one on two daily market ABMs (Brock–Hommes, Chiarella), with pre-registered per-summary
misspecification labels. It compares the spike-and-slab, Γ-adjustment and predictive-p-value mechanisms, then audits which
stylized facts each ABM misses on index and BTC/ETH data, with controls for non-stationarity. Everything runs on one GPU
with JAX, and the data are free. It teaches Bayesian workflow and SBI, both in demand. Main risk: the localisation AUROC
may be mediocre for correlated summaries (reviewer: 5 at ICAIF, 3 at NeurIPS, so ICAIF only).

**5. Memorisation home bias: do LLMs leak more look-ahead in their home market and language? Evidence from bilingual
Hong Kong disclosures.** The look-ahead / point-in-time LLM literature is crowded, but every identified test is
US-English, and market and language are confounded. Hong Kong issuers publish official English and Traditional-Chinese
versions of the same announcement at the same moment. HK-listed firms also split into mainland-linked and HK-local
issuers. Combining both facts with the staggered, language-specific cutoffs of open-weight base models gives a
within-event triple difference: model origin × issuer type × language. That separates a "home market" effect from a
"home language" effect. FinCutBench and "When LLMs Go Abroad" are the closest work and do neither. Inference-only, so one
GPU is enough. Risks: a near-null result (publishable with tight CIs) and unverified HKEX constituent lists.

**6. LOB-WILDS: cause-labelled distribution shifts in crypto limit-order-book forecasting, with tick-rule natural
experiments.** LOB forecasting benchmarks split data by time only, and FI-2010 is pre-normalised. Nobody knows *which*
kind of shift breaks LOB models. This direction builds a free crypto LOB benchmark (Bybit, Hyperliquid) whose test splits
are labelled by cause: product (perp↔spot), venue, and dated tick-size rule changes. The tick-size changes are analysed
as difference-in-differences on the oracle-refit-minus-frozen gap, with a null control. It scores 5 forecasters and 4
adaptation families under proper scoring rules, and reports after-cost P&L honestly (expected ≈ 0). It brings the WILDS
benchmark idea from ML into microstructure. The scoop risk is real: a Tampere group has registered a crypto+cost LOB
benchmark, so the cause-labelled splits and natural experiments are what make this one different.

**7. Does the graph matter? A permutation-and-equivalence audit of relational stock prediction.** Dozens of stock-GNN
papers claim that firm-relation graphs add value. None tests the graph against a proper null. This direction gives a
pre-registered Monte Carlo permutation test with equivalence bounds. It asks whether a published model's graph beats
label-permuted copies of itself, free graphs (correlation, sector) and plain parameter sharing, using point-in-time
edges. It applies the test to 4 published models on US and Chinese data. The expected finding is that most of the
graph gain comes from parameter sharing. The closest prior work is a non-finance random-graph control (no tests, 3 seeds)
and GAPNet's single ablation row. Novelty is medium-low (2.5) but the risk is low. It reuses the harness and statistics
of #3, so the two make a natural pair.

**8. Which paradigm wins net of costs, and under which mandate? A frozen-protocol, power-planned portfolio benchmark.**
Decision-focused learning, end-to-end policies, deep RL and classical rules are each evaluated on their own terms. No
benchmark puts them on the same data, costs and mandates (long-only, long-short, cardinality, turnover cap) with
date-level inference and an ex-ante power plan. This direction asks whether any learned family beats nonlinear-shrinkage
global-minimum-variance net of costs, and whether the answer depends on the mandate. The closest work (QuantBench, the
"Unstable Gains" DRL audit, and a 2026 paper using model confidence sets) covers one paradigm or one mandate each. US data
is free (Ken French, Yahoo); CSI300 point-in-time membership still needs checking. Risk is low; the result is likely
"classical wins under M1", which is publishable at ICAIF.

**9. Toxicity-budgeted quoting: distribution-free control of per-fill adverse selection for market makers, robust to
unobserved queue position.** This is the only new-*method* direction. An online conformal controller sets quote offsets
so that each day's excess of clipped per-fill markout over a budget α is bounded by an explicit constant. The bound holds
for any price path and any queue history consistent with public L2 data. It does this through a fill bracket that
handles the fact that losses are only seen when a quote fills. The review showed that a kill switch has the same kind of
guarantee, so the paper is judged on efficiency: more fills at matched toxicity than equally guaranteed baselines, on
free Bybit L2 data 2023–26. Theory is a corollary of conformal decision theory, so this is ICAIF, not NeurIPS. Main risk:
the month-1 go/no-go on how wide the fill bracket is.

**10. Hindsight in the peer set: event-level tests of look-ahead in LLM firm similarity.** Papers report that LLM
embeddings find better peer firms than SIC codes. This direction asks how much of that is hindsight. It encodes every 10-K
business description (2000–2026) with 26 yearly ChronoBERT vintages. It then tests whether a vintage moves a firm toward
its *future* peers, merger partners or new SIC group exactly when its training text first covers that event; the
staggered event years identify hindsight. The same test is run before vs after a modern embedder's cutoff, with and
without masking. Outcomes are survivorship-free XBRL valuation criteria. Brini (2026) and He (2026) are close and were
handled head-on after review. Novelty is medium-low; it is the most marginal pick and the first to swap for a reserve.

## Recommended order to pursue

1. **Start (Jan 2027): #1 Hedging Reality Check**, with **#3 Post-publication audit** as the parallel fallback. #1 fits a
   risk-analytics and CFA background best and has a first result by about month 3. Its January data go/no-go (Tardis /
   OptionsDX / Deribit history) decides quickly whether it is viable. #3 needs only Qlib and a GPU. Both train the same
   statistical toolkit: bootstrap, SPA/StepM, model confidence sets and power analysis. Target: ICAIF 2027 (~early Aug).
2. **Second paper (mid-2027, after graduation): #7 Graph placebo test or #8 Portfolio benchmark.** Both reuse the #3 / #1
   evaluation harness, so the second paper costs much less than the first.
3. **If you want an NLP / LLM paper: #5 Memorisation home bias** (EMNLP via ARR, ~late May 2027, or ICAIF). It is
   inference-only and has a clean identification story, but is tight against graduation.
4. **If you want a data resource with long citation life: #2 EDGAR-SCG.** It has the highest engineering load. Aim for the
   CIKM Resource track only if extraction is working by March; otherwise target KDD 2028 D&B (~late July 2027).
5. #4, #6, #9 and #10 are good second-year directions, or a fit for co-authors: #4 if you want Bayesian/SBI depth, #6 or #9
   for microstructure, #10 if #5 works and you want a firm-level follow-up.

## Week-1 checks before committing (open items from Phase 7)

These hosts were unreachable from the cloud sandbox during the final audit and need a local check:
- #1: OptionsDX redistribution licence (only matters for a D&B-track version); depth of free Deribit history.
- #5: HSI/HSCEI point-in-time constituent lists and the HKEX issuer-type list (HKEXnews itself was opened).
- #7: Stooq data licence.
- #8: CSI300 point-in-time membership source.
- #10: DatedGPT model licence on Hugging Face.
- All: confirm compute (one consumer GPU assumed) and whether NUS provides WRDS. WRDS would strengthen #2 and #10 but is
  not required.

## Folder guide

**Resource packs:** each direction has its own `directions/NN_slug/RESOURCES.md` for the person who carries it out. It
covers the reading list, closest work, datasets, code repositories, venues, every paper cited (with titles and links),
extra papers from screening, and open checks. The shared index and a catalogue of papers from ideas that were not
selected are in [resources/](resources/README.md).

Each `directions/NN_slug/` also holds `proposal.md` (template from the brief: problem, gap, approach, novelty-delta table,
data, evaluation safeguards, failure criteria, risks, month-by-month timeline, skills and reading list, scores),
`related_work.md` (≥15 annotated, verified papers), `novelty_check.md` (search logs, closest-paper comparison, Phase 7
citation audit, 6-month re-check and format check), `review.md` (Reviewer 2 report and author response) and
`references.bib`.
