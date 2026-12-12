# tail-faithful-scenario-bench — Novelty screening

**Idea:** A real-data benchmark of generative stress-scenario models (GAN, VAE, diffusion, normalizing flows, TSFM sampling, copula baselines) on extremal dependence (tail-dependence coefficients, angular/spectral measure) and portfolio ES (gap GM-G5).

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(all:generative OR all:GAN OR all:diffusion OR all:VAE) AND (all:"tail dependence" OR all:"extremal dependence" OR all:"angular measure" OR all:"spectral measure")` | 744 (top 25 read) | 4: 2608.13056 (SSGEN, Gupta & Deo), 2504.21438 (Wasserstein–Aitchison GAN for multivariate extremes), 2205.01224 (COMET flows), 2011.13132 (generative heterogeneous tail dependence) |
| 2 | arXiv API (sort=**submittedDate**) | `(all:benchmark OR all:evaluation) AND (all:"synthetic financial" OR all:"financial time series generation" OR all:"scenario generation" OR all:"market generator")` | 369 (noisy) | 3: 2610.41405 (conditional neural SDE generator), 2611.26200 (Hull-White stress scenarios), 2610.35118 (credit-dependence scenario matching) |
| 3 | OpenAlex (from 2023) | `benchmark evaluation generative models financial time series stylized facts tail risk expected shortfall` | 115 | 6: **Sit (ICAIF 2026)**, Tail-GAN (Mgmt Sci), 2512.21798, Time-Causal VAE (SIAM JFM 2026), QuantDiffusion (ICAIF 2026), npj AI 2026 survey on financial time-series generation |
| 4 | OpenAlex (from **2025-06-01**) | `generative model multivariate extremes tail dependence evaluation financial returns diffusion GAN` | 110 | 5: **Sit (ICAIF 2026)**, **Sun, Wang & Wu (Research Square 2026, tail-risk networks)**, SSGEN (SSRN), regime-conditional diffusion for ES (SSRN 7535979), TailBooster (2608.11951) |
| 5 | WebSearch (Google) | `"When Synthetic Markets Look Real but Aren't" tail dependence generators` | 10 | 2: 2601.12990 (reliable financial time-series generation, ICASSP'26), 2501.03993 (synthetic data for portfolios). No arXiv copy of Sit. |
| 6 | WebSearch-ACM / WebSearch-OpenReview | `site:dl.acm.org OR site:openreview.net generative scenario benchmark "tail dependence" OR "angular measure" OR "extremal dependence" financial returns expected shortfall` | 10 | 3: Tail-GAN (2203.01664), 2607.10810 (diachronic sample integration for tail risk), 2411.12673 (tests for parametric angular measures) |
| 7 | arXiv API (sort=**submittedDate**), sharper version | `(all:"angular measure" OR all:"spectral measure" OR all:"tail measure" OR all:"extremal coefficient") AND (all:generative OR all:GAN OR all:diffusion OR all:"normalizing flow" OR all:synthetic)` | 620 (noise from physics/maths) | 0 |
| 8 | OpenAlex (forward citations of Tail-GAN, see below) | — | — | 2607.10700, 2607.10810, 2610.16851 (radial tail repair), 2608.11544, SSRN 7540098 |
| 9 | Semantic Scholar | (skipped; repeated 429 earlier) | — | — |

## Citation traversal
- **Tail-GAN (Cont, Cucuringu, Xu & Zhang, Management Science): forward, filtered.**
  - **"When Synthetic Markets Look Real but Aren't" (Sit, ICAIF 2026).**
  - **"Can Generative AI Preserve Tail-Risk Networks?" (Sun, Wang & Wu, Research Square 2026).**
  - "Radial Tail Repair: Post-Training Correction for Diffusion and Flow Models" (2610.16851).
  - CVaR-penalised Wasserstein gradient flows for extremes (2608.11544).
  - "An Extreme Value Perspective on Learning Stress Laws" (2607.10700).
  - "Diachronic Sample Integration" (2607.10810).
  - "When Stress Tests Miss the Risk" (SSRN 7540098).
  - The area is crowded as of late 2026.
- **SSGEN (Gupta & Deo, 2608.13056): backward, 68 references.** These are the generative-extremes canon: Tail-GAN; Heavy-Tailed Diffusion (ICLR'25); the Wasserstein–Aitchison GAN (Extremes 2026); ExceedGAN (Extremes 2026); "Generative machine learning for multivariate angular simulation" (Extremes 2025); ExGAN (AAAI'21); heavy-tailed diffusion simulation (Operations Research 2026). **Forward:** 0 citers. Nothing that is a real-data angular-measure benchmark.

## Closest prior work
1. [When Synthetic Markets Look Real but Aren't: Cross-asset tail dependence as a realism diagnostic for financial data generators](https://doi.org/10.1145/3858063.3858873) (ACM ICAIF, 2026), by Sit. It applies a rank-based lower-tail dependence diagnostic λL(q) to 10 generator configurations (Gaussian/t copula, WGAN-GP, diffusion and others) fitted to 80 S&P 500 stocks (2000–2024), with a block bootstrap. It shows that generators failing the diagnostic understate the 99% ES of random portfolios by 24–60%. **Difference:** pairwise tail coefficients only, no angular or tail measure, one asset class, and no reverse-stress or crisis-window evaluation. *This takes the core of the proposed benchmark.*
2. [Simulating Stress Laws under Extremal Dependence: Characterizing What Generative Models Must Preserve](https://arxiv.org/abs/2608.13056) (arXiv preprint / SSRN, 2026), by Gupta & Deo. It proves that preserving the limiting tail measure is the sharp criterion for valid stress generation and proposes SSGEN (diffusion for angles plus a Pareto radius). **Difference:** theory with synthetic experiments only, and no real-data benchmark.
3. [Can Generative AI Preserve Tail-Risk Networks? Evidence from Cryptocurrency Markets](https://doi.org/10.21203/rs.3.rs-11498528/v1) (Research Square preprint, 2026), by Sun, Wang & Wu. It gives a three-layer evaluation (distributional diagnostics, conditional lower-tail network preservation against bootstrap bands, and allocation ES) for bootstrap, GARCH-t copula and DDPM on 10 cryptocurrencies. **Difference:** crypto only, network rather than angular measure, three generators.
4. [Tail-GAN: Learning to Simulate Tail Risk Scenarios](https://doi.org/10.1287/mnsc.2023.00936) (Management Science, 2026 per Crossref; arXiv 2203.01664), by Cont, Cucuringu, Xu & Zhang. It trains a GAN with a VaR/ES-based loss on portfolio tail statistics. **Difference:** a method, not a benchmark.
5. [Simulation of Multivariate Extremes: a Wasserstein-Aitchison GAN approach](https://arxiv.org/abs/2504.21438) (Extremes, 2026; arXiv 2025), by Lhaut, Rootzén & Segers. It simulates from the angular measure of multivariate extremes and evaluates against it. **Difference:** an EVT method paper, not a finance-scenario benchmark across generator families.

## Delta statement
What is left uncovered is a *multivariate* (angular/tail-measure) test of SSGEN's sharp criterion across asset classes and crisis windows. Pairwise tail-dependence diagnostics on real data, plus their link to portfolio ES understatement across GAN, diffusion and copula generators, were published at ICAIF 2026 (Sit). Crypto tail-network preservation is also covered (Sun, Wang & Wu 2026).

## Verdict: TAKEN (core); a narrower follow-up is INCREMENTAL
Killing paper: **Sit, ICAIF 2026 (doi:10.1145/3858063.3858873).** It does what the gap description proposes: tail coefficients as a realism diagnostic for neural and copula generators on real equity data, linked to portfolio ES error. Together with the crypto tail-network evaluation (Sun, Wang & Wu 2026) and the 2026 burst of tail-aware generators (radial tail repair, CVaR-penalised flows, SSGEN), a "tail-faithfulness benchmark" is no longer an open gap. The Phase-1 note that "no shared real-data protocol" exists is now outdated.

**Sharper version (INCREMENTAL, medium-low):** *Test empirically whether pairwise λ is enough. Construct real-data cases (multi-asset: equities, credit ETFs, FX, commodities; crisis windows 2008, 2020, 2022) where generators pass Sit's pairwise diagnostic but fail a nonparametric angular-measure two-sample test, and show that only the latter predicts ES error for* arbitrary *(including long-short) portfolios and reverse-stress recovery. This would be an empirical validation of Gupta & Deo's sharp criterion.*
Extra queries #6 and #7 found no angular-measure test applied to financial generators. Novelty is limited because it is "Sit + higher-dimensional metric".

## Feasibility
*Link check:* the sandbox proxy blocks these hosts; the Stooq, FRED and French Data Library URLs are standard but were not re-fetched this session.
- **Data (public):**
  - Daily ETF and index returns via [Stooq](https://stooq.com/db/h/) or Yahoo Finance.
  - [FRED](https://fred.stlouisfed.org/) for rates and FX.
  - [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) for portfolio returns.
  - No [WRDS] needed (Sit used S&P 500 stocks, but sector ETFs or French portfolios suffice).
- **Compute:** small generators (GAN/VAE/diffusion, d≈20–100) fit on one consumer GPU.
- **Effort:** about 3–4 person-months.
- **Skills gap:** multivariate EVT (tail measure, angular measure estimation, extremal coefficients, block-bootstrap inference). This is beyond basic probability and a substantial learning curve.
- **Feasibility score: 4/5** for execution; the novelty ceiling is low.

## Venue fit
- **ACM ICAIF**, but the killing paper is from the same venue and year, so a resubmission there must clearly go beyond it.
- **NeurIPS Datasets & Benchmarks** only with a much broader multi-asset, multi-generator suite plus a released library. That is a hard bar given the 2026 prior art.
