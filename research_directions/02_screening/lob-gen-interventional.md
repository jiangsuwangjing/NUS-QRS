# lob-gen-interventional — Novelty screening

**Idea:** An interventional test suite for generative limit-order-book (LOB) models: inject metaorders and test whether the response follows square-root impact and its decay, as the empirical laws predict. (Gap GM-G2. It overlaps G-MS-2 in `00_landscape/microstructure.md`.)

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(metaorder OR "market impact" OR "price impact" OR "square-root law") AND (generative OR diffusion OR "world model" OR transformer OR "foundation model") AND ("order book" OR "order flow" OR LOB)` | 60 | **LOB-Impact 2610.27100**, LOB-Bench 2502.09172, **M3 2608.19227**, 2609.16930, 2610.12537, artificial market generator 2509.05065 |
| 2 | arXiv API (sort=submittedDate) | `("order book" OR LOB) AND (generative OR simulator OR "world model") AND (interventional OR counterfactual OR reactive OR responsive OR "impact decay" OR relaxation)` | 57 | 2610.27100, DiffLOB 2602.03776 (counterfactual regimes), FlowLOB 2608.13096, M3 2608.19227 |
| 3 | OpenAlex (from 2025-06-01) | `generative limit order book model metaorder injection market impact square-root law test` | 2 | LOB-Impact (ICAIF '26), causal-foundation-model impact estimation (ICAIF '26) |
| 4 | WebSearch (ACM/ICAIF title search) | `"Interventional Evaluation of a Generative Limit Order Book Model" Carr Calinescu Foerster` | 10 | LOB-Bench, LOB-Impact, 2306.12806 (conditional-generator responsiveness), 2610.28753 (state-space model (SSM) interpretability) |
| 5 | arXiv API (sort=submittedDate) | `("order book" OR LOB OR "order flow") AND (generative OR "state space" OR transformer) AND ("context length" OR "long memory" OR "long-range" OR "impact decay" OR propagator)` | 30 | Only LOB-Impact; the rest is physics or theory of impact (2606.16269, 2608.00988) |
| 6 | arXiv API (sort=submittedDate) | `(cryptocurrency OR crypto OR Bitcoin) AND "order book" AND (generative OR diffusion OR simulator) AND (impact OR metaorder)` | 2 | 0. **No crypto interventional test found** |
| 7 | OpenAlex (from 2025-06-01) | `generative order book model impact relaxation decay context window memory reactivity crypto` | 1 | 0 |
| 8 | Citation search (OpenAlex cites of LOB-Bench) | forward citations of 2502.09172 | 32 | **"Interventional Evaluation of a Generative Limit Order Book Model" (ICAIF 2026)**, **"Realistic but Not Reactive?" 2612.11367** |

## Citation traversal
- **LOB-Impact 2610.27100**
  - *Backward refs (33):*
    - Empirical impact laws: Tóth et al. PRX 2011, the Tokyo "double square-root" law (QF 2026), slow impact decay in ANcerno data.
    - Generative LOB models: LOBS5, MarS, the diffusion LOB model 2509.05107, the queue-reactive deep model 2501.08822.
    - All are inputs to, not competitors of, the benchmark.
  - *Forward cites (1):* "Realistic but Not Reactive?" 2612.11367 (Dec 2026). It decomposes how learned world models predict an agent's action effects on other actors, with traffic and market domains, realism metrics and decision metrics. **It goes further than the idea.**
- **LOB-Bench 2502.09172**
  - *Forward cites:* **"Interventional Evaluation of a Generative Limit Order Book Model" (Carr, Calinescu, Foerster; ICAIF 2026, 10.1145/3858063.3858820)**. Its title is essentially this candidate. Also LOB-Impact and RL in queue-reactive models 2511.15262.

## Closest prior work
- [LOB-Impact Benchmark: Emergent Market Impact in Generative Limit Order Book Models](https://arxiv.org/abs/2610.27100) (ICAIF 2026; Nigmatulin et al.)
  - *What it does:* injects metaorders into 5 autoregressive generative LOB models, with blind controls, and runs free-generation, injection and relaxation phases. It measures impact exponents of 0.63–1.21 against the square-root law and finds **no decay**. The benchmark is open source.
  - *Difference:* none in substance. It is exactly the proposed test suite.
- [Interventional Evaluation of a Generative Limit Order Book Model](https://doi.org/10.1145/3858063.3858820) (ICAIF 2026; Carr, Calinescu, Foerster)
  - *What it does:* interventional evaluation of a generative LOB model (title-level and Crossref-verified; full text not read).
  - *Difference:* none in substance at the title level.
- [Realistic but Not Reactive? Decomposing How Learned World Models Predict the Effects of an Agent's Actions on Other Actors](https://arxiv.org/abs/2612.11367) (arXiv preprint, Dec 2026; Donaghy)
  - *What it does:* a pre-registered decomposition of action-effect error into in-span and residual parts, covering market and traffic world models, with realism and decision metrics.
  - *Difference:* it generalises the reactivity question beyond impact laws.
- [M3: A State-Event Generative Foundation Model for Market Microstructure Dynamics](https://arxiv.org/abs/2608.19227) (arXiv preprint, 2026; Zhang et al.)
  - *What it does:* a foundation model for LOB states and events, with a "what-if" section that includes intervention diagnostics and a square-root-law impact check.
  - *Difference:* the impact test is one section of a model paper, not a suite.
- [MarS: a Financial Market Simulation Engine Powered by Generative Foundation Model](https://arxiv.org/abs/2409.07486) (ICLR 2025; Li et al.)
  - *What it does:* includes a "what if" market-impact analysis (Sec. 4.3 and App. K).
  - *Difference:* it is model-specific, with no decay or relaxation protocol.

## Delta statement
Nothing material is left beyond these papers. Metaorder injection, square-root exponent fitting and relaxation tests for generative LOB models are all published (two ICAIF '26 papers). A December 2026 preprint extends the question to general world-model reactivity.

## Verdict: TAKEN
- **Killing papers:**
  - LOB-Impact Benchmark ([2610.27100](https://arxiv.org/abs/2610.27100), ICAIF '26), with open-source code.
  - "Interventional Evaluation of a Generative Limit Order Book Model" ([10.1145/3858063.3858820](https://doi.org/10.1145/3858063.3858820), ICAIF '26).
  - Further crowding: M3, MarS and "Realistic but Not Reactive?" ([2612.11367](https://arxiv.org/abs/2612.11367)).
- **What survives** is only a *follow-up*. LOB-Impact itself flags its open problem: no decay, "tentatively attribute[d] to the still-short context windows". The survivor is a controlled study of *why* decay is missing, which is G-MS-2 in the microstructure landscape, not this candidate.
- **Sharper follow-up (risky, crowded by the Oxford group that owns the benchmark):** *"A controlled architecture study using the open LOB-Impact harness. Vary context length, add explicit memory tokens, or use a hybrid with a power-law propagator kernel, to test whether impact decay emerges, on non-NASDAQ (crypto) data where no interventional benchmark exists."*
  - Queries 5–7 found no crypto interventional benchmark and no context-length study.
  - The Oxford group (Foerster, Calinescu, Zohren) will very likely publish this next, so the scoop risk is high.

## Feasibility (for the follow-up only)
- **Data:**
  - NASDAQ via LOBSTER, which is paid; free samples cover 1 day and are too small for training.
  - Crypto L2/L3 data is not freely available at scale. Tardis.dev offers paid data plus free monthly first-day samples [unverified this pass]. Binance public data (https://data.binance.vision) has trades and some futures book-depth files but no full L3.
  - Links could not be checked from this sandbox (proxy block).
- **Compute:** training LOBS5-type generators needs a large GPU budget. The LOB-Impact models were trained by a well-resourced lab; on one consumer GPU only small models are possible.
- **Effort:** 6+ person-months.
- **Skills gap:** high (SSMs, JAX-LOB, market-impact econometrics).
- **Feasibility score: 2/5** for this researcher.

## Venue fit
- **ICAIF:** the venue where both killing papers appeared; a follow-up would go there too.
- **NeurIPS/ICML:** only if the context-length and memory question yields a general world-model finding, and 2612.11367 is already moving in that direction.
- **Recommendation:** drop this candidate, or fold it into G-MS-2 as a lower-priority option.
