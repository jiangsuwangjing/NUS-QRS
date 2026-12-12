# sbi-misspecified-abm — Novelty screening

**Idea:** Use misspecification-robust simulation-based inference (SBI) to calibrate market agent-based models (ABMs), validated by posterior predictive checks (PPCs) on real limit-order-book (LOB) data. (Gap GM-G3, which is G-GS-5 in `00_landscape/generative_simulation.md`.)
*Clarification:* the robust methods are robust neural posterior estimation (RNPE), generalised-Bayes neural posterior estimation (NPE), and minimum-distance or preconditioned robust NPE. They would be applied to standard market ABMs: zero-intelligence, Chiarella-type, Preis-Golke-Paul-Schneider (PGPS) and Brock–Hommes. The study would report:
- calibration and coverage under deliberate misspecification;
- which stylized facts each ABM can never reproduce on real data.

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `("simulation-based inference" OR "neural posterior estimation" OR "approximate Bayesian computation" OR "likelihood-free") AND "agent-based" AND (financial OR market OR "order book")` | 2 | 2602.15572 (labour-market NPE) |
| 2 | arXiv API | `(misspecification OR misspecified OR "model criticism" OR "posterior predictive") AND ("agent-based" OR "order book" OR "market simulator") AND (calibration OR inference OR estimation)` | 7 | 2305.15340 (differentiable ABM Bayesian calibration, epidemiological ABM) |
| 3 | OpenAlex (from 2023) | `misspecification robust simulation-based inference agent-based model financial market calibration` | 413 | Dyer et al. JEDC 2024; Stillman et al. ICAIF 2023 |
| 4 | OpenAlex (from 2025-06-01) | `Bayesian estimation agent-based financial market model limit order book posterior predictive real data` | 275 | 2601.06920 (ANTR); Wang et al. TCSS 2025 (non-identifiability); none on misspecification |
| 5 | arXiv API (sort=submittedDate) | `("robust neural posterior" OR "generalized Bayesian" OR "model misspecification") AND "simulation-based inference" AND (economic OR financial OR market OR "agent-based")` | 1 | 0 |
| 6 | WebSearch (general) | `agent-based model financial market estimation misspecification posterior predictive check simulation-based inference real data 2025 2026` | 10 | 2601.06920, 2610.35442, 2311.11913. None does misspecification |
| 7 | arXiv API (sort=submittedDate) | `(misspecification OR misspecified) AND ("simulation-based inference" OR "neural likelihood" OR "neural posterior" OR "approximate Bayesian computation")` | 69 | Robust-SBI methods: 2602.18004, 2602.09161, 2601.22367 (ICML 2026), 2606.16923, 2609.36950. **None uses financial ABMs** (full-text grep for financ/Brock/order book/stylized returned no hits) |
| 8 | arXiv API (sort=submittedDate) | `(calibration OR "parameter estimation") AND ("market simulator" OR "market simulation" OR "agent-based financial" OR Chiarella OR "Brock-Hommes" OR "zero-intelligence")` | 39 | 2504.00538 (PGPS on real HF data), 2407.16566, 2609.13247, EvoMarket 2604.18046. None does misspecification |
| 9 | WebSearch-SSRN | `site:papers.ssrn.com agent-based model estimation financial market model misspecification Bayesian simulation-based Chiarella Brock Hommes` | 10 | Platt 2021 (Comput. Econ.), Platt 2019 comparison 1902.05938. Neither addresses misspecification |

## Citation traversal
- **Stillman et al., ICAIF 2023 (10.1145/3604237.3626881)**
  - *Forward cites (12):*
    - "Testing, not presuming, adequacy" 2609.24012: adequacy testing of *social* simulators, not markets.
    - "LOB-ID: Evaluating Synthetic Market Data by Inception Distances" 2608.13082.
    - EvoMarket, and MarS (ICLR 2025).
    - Nothing closer.
  - *Backward refs:* standard SBI references (sbi, SNPE). It calibrates ZI and extended Chiarella models, with one historical-data section, but runs no misspecification diagnostics.
- **Dyer et al., JEDC 2024 (10.1016/j.jedc.2024.104827)**
  - *Forward cites:*
    - DF-NPE 2610.35442 and SNPE adaptation 2601.07413 (both Brock–Hommes, parameter recovery only).
    - A JEBO 2026 empirical financial–macro ABM estimation.
    - A QUT thesis, "Robust Methods for Simulation-based Inference under Model Misspecification" (2026), which is generic and has no market application in its listing [contents unverified].
    - Nothing closer.
- **Full text of DF-NPE 2610.35442** states that "applications to market data would also require checks for simulator misspecification (Ward et al., 2022; Schmitt et al., 2024)". The authors list this as **future work**.

## Closest prior work
- [Deep Calibration of Market Simulations using Neural Density Estimators and Embedding Networks](https://arxiv.org/abs/2311.11913) (ICAIF 2023; Stillman et al.)
  - *What it does:* NPE with embedding networks calibrates ZI and extended-Chiarella LOB ABMs, including a historical-data case.
  - *Difference:* it assumes the model is correctly specified. There are no robust posteriors, no coverage-under-misspecification study and no systematic PPC.
- [Black-box Bayesian inference for agent-based models](https://doi.org/10.1016/j.jedc.2024.104827) (JEDC 2024; Dyer, Cannon, Farmer, Schmon)
  - *What it does:* a tutorial-style demonstration of NPE and neural ratio estimation for economic ABMs.
  - *Difference:* the demonstrations are well-specified. It neither treats robust or generalised Bayes nor uses real LOB data.
- [Simulation-Efficient Double-Flow Neural Posterior Estimation for Agent-Based Models](https://arxiv.org/abs/2610.35442) (arXiv preprint, 2026; Zhang, Li, Tang)
  - *What it does:* simulation-efficient NPE on Brock–Hommes.
  - *Difference:* parameter recovery only; it explicitly leaves misspecification checks on market data to future work.
- [Calibrating Agent-Based Financial Markets Simulators with Pretrainable Automatic Posterior Transformation-Based Surrogates](https://arxiv.org/abs/2601.06920) (arXiv preprint, 2026; Jiang et al.)
  - *What it does:* the ANTR surrogate-plus-search calibration for PGPS and Brock–Hommes.
  - *Difference:* it optimises fit and cost, with no posterior validity check under misspecification.
- [Preconditioned Robust Neural Posterior Estimation for Misspecified Simulators](https://arxiv.org/abs/2602.18004) (arXiv preprint, 2026; Kelly, Frazier, Warne, Drovandi). Related methods: minimum-distance robust NPE ([2602.09161](https://arxiv.org/abs/2602.09161)) and generalised-Bayes NPE ([2601.22367](https://arxiv.org/abs/2601.22367), ICML 2026).
  - *What it does:* these provide the robust-SBI toolkit.
  - *Difference:* they are validated on biology and toy examples, never on market ABMs or LOB data.

## Delta statement
None of these papers calibrates market ABMs with misspecification-robust SBI and validates the result with posterior predictive checks on real LOB or crypto data. None measures how standard NPE posteriors become overconfident or shift between regimes when the ABM is wrong. None maps which stylized facts each ABM family cannot reach.

## Verdict: NOVEL (medium strength)
- **Why NOVEL:** no paper combines robust SBI with market ABMs and real-data PPCs. The most recent ABM-SBI paper (Oct 2026) explicitly lists this as future work.
- **Main risk:** the contribution is **"known robust-SBI method × new domain"**. ICML or NeurIPS reviewers may call it an application paper. It also sits in a moving space: Zhang/Li/Tang and Peng Yang's group publish ABM-SBI work every few months.
- **Sharper version to make it a clear contribution:** *"Use the robust-NPE error-model or adjustment parameters as a per-summary 'misspecification fingerprint' to diagnose which stylized facts each ABM family (ZI, Chiarella, PGPS) structurally cannot reproduce across crypto and equity regimes. Show that standard NPE gives overconfident, regime-unstable parameters, while robust posteriors improve out-of-sample predictive coverage."*
  - Query 7 plus the full-text greps found no market application of these fingerprints.

## Feasibility
- **Data:**
  - Free LOBSTER sample files (1 day, 5 NASDAQ stocks; access page https://vdc.univie.ac.at/data-access/lobster, samples on lobsterdata.com [link not checked here, host blocked]).
  - FI-2010 LOB benchmark ([1705.03233](https://arxiv.org/abs/1705.03233), public on Fairdata/Etsin).
  - Crypto trades and depth snapshots from Binance public data (https://data.binance.vision) or Tardis.dev monthly free samples [unverified this pass].
  - Daily index returns for Brock–Hommes-type models.
  - No WRDS needed.
- **Compute:** small ABMs (ZI, Chiarella, Brock–Hommes) are cheap. 10^5–10^6 simulations fit on one GPU or CPU in JAX. The `sbi` library covers NPE, and robust-NPE reference code exists from the papers [repos not checked: GitHub blocked in this sandbox].
- **Effort:** about 5–6 person-months.
- **Skills gap:** the largest of this batch. It needs Bayesian workflow (simulation-based calibration, PPC, coverage), normalising flows and some ABM background. The researcher has basic probability only, so budget about 1 month to ramp up.
- **Feasibility score: 3.5/5.**

## Venue fit
- **ICAIF:** most realistic target.
- **ECML-PKDD (applied data science or research track):** if the fingerprint diagnostic is framed as a general tool.
- **ICML/NeurIPS:** only if a methodological piece is added, for example a robust-SBI variant for path-valued summaries.
- **AAMAS:** a reasonable alternative, though it is not on the target list.
