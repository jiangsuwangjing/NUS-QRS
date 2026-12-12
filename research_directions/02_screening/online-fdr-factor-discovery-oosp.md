# online-fdr-factor-discovery-oosp — Novelty screening

**Idea:** Use the post-publication decay of the Open Source Asset Pricing (OSAP) signals as ground truth to evaluate and tune sequential FDR procedures (alpha-investing, LORD/SAFFRON, online e-BH) for automated factor discovery (gap GM-D1).

Clarification: the ~200 published signals would be replayed as a sequential discovery stream. Labels ("true" vs "false" discovery) would come from post-publication or out-of-sample performance. The tuned procedure would then serve as the gate for LLM / AutoML factor miners.

## Search log
Searches were run on 2026-12-12.

| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(all:"false discovery rate" OR all:"online FDR" OR all:"alpha-investing" OR all:"alpha investing" OR all:"e-BH" OR all:"e-values") AND (all:"factor zoo" OR all:anomalies OR all:"trading strategies" OR all:"alpha factors" OR all:"factor mining" OR all:"asset pricing")` | 24 | 4 (Chen & Zimmermann publication bias 2209.13623; Komiyama et al. FDR under cross-sectional correlation 2102.07826; empirical-Bayes FDX 2111.03885; e-GAI 2506.01452) |
| 2 | arXiv API (sort=submittedDate) | `(all:"anytime-valid" OR all:"e-value" OR all:"e-process" OR all:"false discovery" OR all:"multiple testing") AND (all:"factor mining" OR all:"alpha mining" OR all:"LLM agent" OR all:"agentic" OR all:"strategy discovery" OR all:"factor discovery")` | 85 | 4 (**Benhamou et al. 2611.03384, ICAIF'26**; "Hard to Fool" 2611.06607; accept rules for autonomous experimentation 2612.15967; AI multiverse analysis of empirical finance 2611.25184) |
| 3 | OpenAlex (from 2022-01-01) | `post-publication decay anomalies false discovery rate out-of-sample ground truth multiple testing` | 1,144 | 1 (Chen & Zimmermann, Oxford Encyclopedia 2023; the rest are anomaly-*detection* noise) |
| 4 | OpenAlex (from 2025-06-01) | `online false discovery rate sequential testing factor discovery trading strategies` | 10,597 | 2 (**Gençay 2611.14539**; finite-resources FDR 2606.15393) |
| 5 | WebSearch (SSRN/arXiv) | `"online" false discovery rate OR "alpha-investing" anomalies factor zoo publication order sequential multiple testing post-publication returns` | 10 | 3 (Javanmard & Montanari online FDR 1603.09000; **Harvey, Sancetta & Zhao NBER w34898**; generalized alpha-investing 1307.0522) |
| 6 | WebSearch (general) | `Chen Zimmermann false discovery rate post-sample returns data-mined signals "peer-reviewed research" predict stock returns` | 10 | 2 (Chen, Lopez-Lira & Zimmermann 2212.10317; Fed WP 2018-033) |
| 7 | arXiv API (sort=submittedDate) | `(all:"post-publication" OR all:"open source asset pricing" OR all:"published anomalies" OR all:"McLean and Pontiff") AND (all:"false discovery" OR all:"multiple testing" OR all:LLM OR all:agent OR all:"factor mining" OR all:benchmark)` | 23 | 0 (no OSAP-as-benchmark paper) |
| 8 | Semantic Scholar | `online false discovery rate factor zoo anomalies sequential testing` | HTTP 429 | 0 (rate-limited) |
| 9 | OpenAlex (from 2023-01-01; sharper version) | `replay anomaly literature publication order online multiple testing data-mined signals benchmark false discoveries` | 80 | 0 |

Sources used: arXiv API, OpenAlex, WebSearch (SSRN/arXiv-scoped and general), and Semantic Scholar (failed). Recent-only queries: #2, #4, #7.

## Citation traversal
Closest two: (A) Qu, Chen & Wang, "Propose, Don't Judge" (arXiv 2609.27051); (B) Chen & Zimmermann, "Publication Bias in Asset Pricing Research" (arXiv 2209.13623).
- **A, backward (29):**
  - e-values and e-BH (Vovk–Wang AoS 2021; Wang–Ramdas JRSS-B 2022).
  - Online e-BH (2407.20683).
  - Online FDR via e-closure (UAI 2026, 2603.24792).
  - Stopped e-BH (SPL 2025).
  - PACE / anytime-valid certificates for self-evolving agents (2606.08106, 2607.00871).
  - AlphaAgent (KDD'25); AlphaGen (KDD'23).
  - The online-FDR-for-factor-mining toolkit is already assembled here.
- **A, forward (3):**
  - "Evaluating LLM Research Agents as Tests of Return Predictability" (2611.04070): agents report predictability in 16–44% of null samples.
  - "Deflate by Bits, Not Trials" (SSRN 7557458).
  - Agentic-trading survey (2605.19337).
- **B, forward (12):**
  - Chen, "Do t-Statistic Hurdles Need to Be Raised?" (Management Science, 2025, online 2024).
  - "Does Peer-Reviewed Research Help Predict Stock Returns?" (Chen, Lopez-Lira, Zimmermann).
  - "Replicating Anomalies Using the Aggregate Average" (SSRN 2024).
  - "Optimal Post-Hoc Theorizing" (2505.10370).
  - None evaluates online FDR procedures on a publication-order replay.

## Closest prior work
1. [Propose, Don't Judge: An Anytime-Valid Referee for LLM Agents That Mine Investment Factors](https://arxiv.org/abs/2609.27051) (arXiv preprint, Sep 2026; Qu, Chen, Wang). A frozen betting-based referee gives a false-discovery guarantee "at every stopping time for any proposal policy". It crosses script, bandit and LLM proposers with leaky referees, using a planted-truth synthetic world and a 10-year CSI 500 walk-forward. **Difference:** this is sequential FDR control for automated factor discovery, already done and benchmarked on planted truth. It uses no OSAP post-publication ground truth and runs no US anomaly replay.
2. [Can We Stop the Backtest Yet? Anytime-Valid Promotion Tests for Adaptive Financial Research Agents](https://arxiv.org/abs/2611.03384) (ICAIF 2026; Benhamou et al.). A budgeted, cost-adjusted e-process controls false promotion of trading rules under dependence and adaptive births. **Difference:** it gives familywise / false-promotion control for a 24-rule library, not FDR tuning on the published-anomaly record.
3. [Can a search hold its own bar? In-loop deflation and its exploits in autonomous strategy discovery](https://arxiv.org/abs/2611.14539) (arXiv preprint, 2026; Gençay). It studies in-loop deflated-Sharpe gates for LLM strategy search and their exploits. It explicitly disclaims an FDR guarantee (per Phase 1 notes). **Difference:** deflation gates, not online FDR, and no OSAP ground truth.
4. [Publication Bias in Asset Pricing Research](https://arxiv.org/abs/2209.13623) (Oxford Research Encyclopedia, 2023; Chen & Zimmermann), and [Do t-Statistic Hurdles Need to Be Raised?](https://doi.org/10.1287/mnsc.2023.03083) (Management Science, 2025, online Oct 2024; Chen). They use the published-anomaly record and out-of-sample / post-publication returns with empirical Bayes to estimate the literature's FDR, finding it is **below 10%**. **Difference:** this is a retrospective, offline FDR estimate, not an evaluation of online procedures. It also implies that OSAP contains very few "false" discoveries, which weakens the proposed labels.
5. [What Threshold Should be Applied to Tests of Factor Models?](https://doi.org/10.3386/w34898) (NBER Working Paper, 2026; Harvey, Sancetta, Zhao). It gives dependence-aware thresholds (t ≥ 3.0) and advocates local FDR for factor tests. **Difference:** offline thresholds, not online procedures or LLM mining.

Also relevant: [Does Peer-Reviewed Research Help Predict Stock Returns?](https://arxiv.org/abs/2212.10317) (arXiv / SSRN 2022; Chen, Lopez-Lira, Zimmermann). Data-mined signals show post-sample returns similar to peer-reviewed ones, so "data-mined" is not a clean null label either.

## Delta statement
Only the evaluation substrate is new: a chronological replay of the published-anomaly literature as a real-data testbed for online FDR procedures. The procedures themselves (anytime-valid / e-value FDR gates for LLM factor mining) exist (Qu et al. 2026; Benhamou et al. ICAIF'26). The finance literature (Chen & Zimmermann; McLean–Pontiff-style decay) shows that post-publication decay mostly reflects arbitrage, not falsity, so the proposed ground truth is weak.

## Verdict: INCREMENTAL (method side close to TAKEN)
- Sequential FDR control for automated factor discovery was published in Sep–Nov 2026 (Qu et al. 2609.27051, with planted-truth benchmarks; Benhamou et al., ICAIF'26; Gençay). The Phase 1 "crowded since Aug 2026" warning is confirmed.
- The remaining angle, OSAP post-publication decay as ground truth, is unclaimed but scientifically fragile. Chen & Zimmermann estimate the literature's FDR below 10%, and decay conflates arbitrage with falsity. With almost no "false" labels, an FDR benchmark has little power.

**Sharper version (medium-low; could be NOVEL only as a benchmark/resource paper):** "A chronological replay benchmark for online multiple testing in factor research. Stream the OSAP signals in publication order, interleaved with (i) planted-null decoys (sign-randomised or permuted signals with matched dependence) and (ii) LLM-generated near-duplicates of published signals. Score LORD/SAFFRON/online e-BH/e-GAI and the Qu et al. referee on power, FDR under real cross-signal dependence, and time-to-admission. Truth is defined by the planted nulls plus decay-adjusted out-of-sample survival, not by raw post-publication decay." Extra queries #7 and #9 found no such replay benchmark.

## Feasibility
- **Data:** OSAP monthly long-short signal portfolio returns and signal documentation with publication years ([Fed OSAP page](https://www.federalreserve.gov/econres/feds/open-source-cross-sectional-asset-pricing.htm); [CRAN downloader](https://archive.linux.duke.edu/cran/web/packages/OpenSourceAP.DownloadR/index.html)). These are free, and portfolio-level work needs no WRDS. Stock-level re-construction of decoys would need CRSP **[WRDS]**, but planted nulls can be simulated at portfolio level. Public availability of Chen–Lopez-Lira–Zimmermann data-mined portfolios is [unverified].
- **Compute:** CPU-level statistics; an optional small local LLM to generate near-duplicate signals.
- **Effort:** about 3–5 person-months.
- **Skills gap:** e-values / online FDR theory (LORD, SAFFRON, e-BH under dependence) and finance knowledge of publication bias. Moderate to high on the statistics side.
- **Feasibility score: 4/5.** Data and compute are easy; the risk is crowding and weak labels.

## Venue fit
- ICAIF (where Benhamou et al. appeared).
- KDD applied data-science track or NeurIPS Datasets & Benchmarks, only as a benchmark/resource paper with planted-truth decoys.
- An A* methods venue would need a new online-FDR procedure for strongly dependent, cost-bearing hypotheses, a space Qu et al. and the e-closure line (UAI 2026) already occupy.
