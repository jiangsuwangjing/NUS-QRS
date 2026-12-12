# pd-oot-reject-inference — Novelty screening

**Idea:** Evaluate tabular foundation models (TabPFN, TabICL, etc.) and GBMs for credit PD out-of-time and under reject-inference sampling bias at the same time, on Freddie Mac and LendingClub (gap GM-B9).
*Clarification:* the target metric is calibration (observed/expected, Brier, ECE) as well as AUC, measured on later vintages and on the through-the-door population, not only on accepts.

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(all:TabPFN OR all:"tabular foundation model" OR all:"in-context learning") AND (all:credit OR all:default OR all:lending OR all:loan)` | 59 | 4: 2605.18147 (Baesens et al. TFM credit comparison), 2605.18635 (TFM resampling for credit), 2508.21512 (LLM loan approval), 2501.10677 (pretrained model credit scoring) |
| 2 | arXiv API (sort=**submittedDate**) | `(all:"reject inference" OR all:"sampling bias" OR all:"selection bias" OR all:"selective labels") AND (all:credit OR all:scoring OR all:lending)` | 171 (noisy) | 2: 2610.08272 (performative prediction with selective labels), 2611.08706 (reject-inference-aware RL in payment fraud) |
| 3 | OpenAlex (from **2025-06-01**) | `reject inference credit scoring out-of-time temporal validation` | 9081 | 3: **Khobotov, "Out of Time: Calibration and Stability of TFMs on Credit Default Vintages" (Zenodo 2026)**; LogisticCEMD2 reject inference on LendingClub accepts+rejects (Research Square 2026); 2610.08869 (macro conditioning) |
| 4 | WebSearch (Google) | `"reject inference" "TabPFN" OR "tabular foundation model" credit scoring sampling bias` | 10 | 4: 2407.13009, 2605.18147, 2605.18635, 2601.17912 (TabPFN fairness, WWW'26). No TFM + reject-inference paper. |
| 5 | OpenAlex (from **2025-06-01**) | `tabular foundation model credit default selection bias rejected applicants` | 184 | 1: FT-Transformer for P2P default with chronological validation (ACM proc. 2026). Rest generic. |
| 6 | OpenAlex | `Fighting sampling bias: A framework for training and evaluating credit scoring models` (venue check) | — | 1: Kozodoi et al., EJOR 2025 |
| 7 | arXiv API | `all:TabPFN AND (all:"selection bias" OR all:"covariate shift" OR all:"missing not at random" OR all:"semi-supervised" OR all:unlabeled)` | 8 | 2: 2505.16226 (TabPFN v2 in open environments), 2601.17912. No reject inference. |
| 8 | OpenAlex (from 2025-01-01) | `in-context learning tabular foundation model sample selection bias semi-supervised unlabeled rejected` | 232 | 2: 2611.34767 (detecting harmful shift for PFNs), 2605.18147 |
| 9 | WebSearch-SSRN | `site:papers.ssrn.com reject inference machine learning credit scoring out-of-time LendingClub rejected applications` | 10 | 4: 2206.00568 (RMT-Net, reject-aware MNAR), 1904.11376 (deep generative reject inference), 2510.12967 (CI-EX), CRC 2025 abstract "Reject inference: amplifying bias or achieving fairness" [unverified] |
| 10 | Semantic Scholar | `reject inference tabular foundation model credit` | failed (429 / timeout) | — |

## Citation traversal
- **Kozodoi et al., EJOR 2025 (2407.13009): backward, 99 references.** These are the classic reject-inference canon: the 1976 sample-selection estimator paper; "Learning and evaluating classifiers under sample selection bias" (ICML 2004); "Does reject inference really improve the performance of application scoring models?" (JBF 2003); "Reject inference, augmentation, and sample selection" (EJOR 2007); "Can reject inference ever work?" (1993); bound-and-collapse Bayesian RI (JORS 2012). None is out-of-time and none uses TFMs. **Forward, 25 citers:** Baesens et al. TFM comparison (2605.18147); "Adaptive Online Credit Scoring under Delayed and Selective Labels" (Bahadori et al., SSRN 2026; no abstract available, a BNPL streaming architecture); a graph semi-supervised reject-inference method (Annals of OR 2025); "ROI-Optimized Walk-Forward Loan Default Prediction" (low-tier). No TFM-under-selection study.
- **Baesens et al. 2026 (2605.18147): forward, 7 citers.** PaMIR (2610.03259), Verifiable TFMs (2612.00649), BRACE interbank rating (2611.37669), TFM vs GBM for churn (2611.12942), findr (2608.24582), TabPFN for insurance pricing (2605.22892). None combines out-of-time evaluation with reject inference. The review's own research agenda asks for "temporal and cross-institutional holdouts" and names "selection mechanisms" as an open boundary condition.

## Closest prior work
1. [Out of Time: Calibration and Stability of Tabular Foundation Models on Credit Default Vintages](https://doi.org/10.5281/zenodo.22999138) (Zenodo preprint, 2026), by Khobotov. It evaluates TabPFN-3/3.5 and TabICLv2 **out of time on LendingClub and Freddie Mac** against a WoE scorecard and tuned GBM on every later cohort, with calibration (O/E, Brier, PSI) as the target. It finds the TFMs under-predict defaults and that an intercept shift only partly fixes this. **Difference:** accepts only, with no reject inference or selection-bias correction. *It takes the out-of-time half of this idea on the same datasets, but it is not peer-reviewed.*
2. [Tabular Foundation Models for Credit Risk Prediction: A Dedicated Review and Empirical Comparison](https://arxiv.org/abs/2605.18147) (arXiv preprint, 2026), by Baesens, Goethals, Lessmann et al. It is a large PD/LGD comparison of TFMs against CatBoost and others on 14 PD datasets, covering class imbalance and data size. **Difference:** it does not evaluate out-of-time or under sampling bias, and lists both as future work.
3. [Fighting Sampling Bias: A Framework for Training and Evaluating Credit Scoring Models](https://arxiv.org/abs/2407.13009) (European Journal of Operational Research, 2025), by Kozodoi, Lessmann, Alamgir, Moreira-Matias & Papakonstantinou. It offers bias-aware self-labelling (BASL) and Bayesian evaluation of scorecards on the through-the-door population, using a simulated acceptance loop plus proprietary fintech data. **Difference:** no TFMs and no explicit out-of-time vintage design. It is the methodological template that would be reused.
4. [PaMIR: Open Benchmark of Public Credit-Default Datasets](https://arxiv.org/abs/2610.03259) (arXiv preprint, 2026), by Liashkov et al. It has 19 public credit datasets, a repeated i.i.d. split and a **label-delayed stream** protocol, and explicitly positions itself as a credit track for TFMs. **Difference:** it does not model accept/reject selection.
5. [Balancing Performance and Reject Inclusion: A Novel Confident Inlier Extrapolation Framework for Credit Scoring](https://arxiv.org/abs/2510.12967) (arXiv preprint, 2025), by Ribeiro & Raimundo. It is a reject-inference method evaluated on accepts and rejects. **Difference:** it uses classical learners and has no out-of-time or TFM angle.

## Delta statement
No paper evaluates TFMs (or any PD model) jointly across later vintages *and* on the through-the-door population under a known or simulated acceptance policy. The specific open question is whether a TFM's pretrained prior extrapolates to the rejected region better or worse than GBMs with reject inference.

## Verdict: INCREMENTAL (borderline TAKEN for the out-of-time half)
The out-of-time TFM evaluation on LendingClub and Freddie Mac, with calibration as the target, already exists as a preprint (Khobotov 2026). PaMIR and Baesens et al. supply the benchmark and comparison infrastructure, and Kozodoi et al. supply the bias-aware evaluation. What remains is the *combination*, which a reviewer will call a benchmark crossover.

Public data also limits the reject-inference half. The LendingClub rejected file has only a handful of fields and no outcomes, so selection must be *simulated* on accepts (as Kozodoi did). That weakens the realism claim.

**Sharper version (could become NOVEL):** *"Is the pretrained prior a reject-inference device?" Put rejected applicants into a TFM's context, either unlabelled or with BASL-style pseudo-labels, and test with Kozodoi-style unbiased evaluation whether the in-context prior corrects MNAR selection better than GBM + reweighting/Heckman across Freddie Mac vintages with a simulated, drifting acceptance policy. The deliverable is a diagnostic for when it fails (harmful shift).*
Two extra queries (#7, #8) found no TFM-as-reject-inference or TFM-under-MNAR-selection work. The closest is generic PFN shift detection (2611.34767). This is medium-high novelty but still empirical.

## Feasibility
*Link check:* the sandbox proxy blocks these data hosts, so the URLs were not re-fetched this session; Freddie Mac and Home Credit are the standard official pages, and the Kaggle LendingClub mirror path is [unverified].
- **Data:**
  - [Freddie Mac Single-Family Loan-Level Dataset](https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset) (free registration; quarterly vintages 1999–).
  - LendingClub accepted (2007–2018) and rejected-application files via Kaggle mirror [wordsforthewise/lending-club](https://www.kaggle.com/datasets/wordsforthewise/lending-club) (official download withdrawn).
  - [Home Credit Default Risk](https://www.kaggle.com/c/home-credit-default-risk).
  - No [WRDS].
- **Compute:** TabPFN/TabICL inference on ≤50k-row contexts fits a consumer GPU; GBMs run on CPU.
- **Effort:** about 3–4 person-months.
- **Skills gap:** reject-inference and selection-model econometrics (Heckman, IPW, MNAR), a careful simulation of acceptance policies, and calibration testing.
- **Feasibility score: 4/5.** Low risk, but also a low ceiling unless the sharper version holds.

## Venue fit
- **KDD ADS**, **CIKM applied** or **ECML-PKDD ADS**, which welcome protocol papers that overturn rankings.
- **ACM ICAIF** is the safest.
- The plain combination is more likely to land at ICAIF or EJOR-type OR journals than at A* ML venues.
