# tfm-reject-inference — Re-screening (sharpened from pd-oot-reject-inference)

**Sharpened idea:** Use a tabular foundation model's in-context prior as a reject-inference device. Rejected applicants enter the context, either unlabelled or BASL-pseudo-labelled. On Freddie Mac vintages, simulate a drifting, non-random (MNAR) acceptance policy, then test with Kozodoi-style unbiased (through-the-door) evaluation, out of time, whether the TFM corrects selection bias better than classical reject inference (reweighting, Heckman, augmentation, BASL with GBMs).

## Search log
All queries are new and aimed at the delta, which is TFM × selection/MNAR/unlabelled context. The first screen's TFM×credit and RI×credit queries were not repeated.

| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(all:TabPFN OR all:TabICL OR all:"prior-fitted" OR all:"tabular foundation model") AND (all:"sample selection" OR all:Heckman OR all:"missing not at random" OR all:MNAR OR all:"selective labels" OR all:"reject inference" OR all:transductive)` | 4 | 1: 2611.07886 (active in-context learning for TFMs, about which labels to acquire; no selection correction). The others cover fairness or relational data. |
| 2 | arXiv API (sort=**submittedDate**) | `(all:"in-context learning" OR all:"foundation model" OR all:"large language model" OR all:TabPFN) AND (all:"reject inference" OR all:"rejected applicants" OR all:"through-the-door" OR all:"accept-reject")` | 24 | 0. The "accept/reject" matches are about LLM decoding. |
| 3 | OpenAlex (from **2025-06-01**) | `tabular foundation model unlabeled test points in context semi-supervised transductive TabPFN distribution shift` | 11 | 0. Matches are outlier detection (FoMo-0D) and agriculture. |
| 4 | WebSearch (Google) | `prior-fitted network OR TabPFN "selection bias" OR "sample selection" OR "missing not at random" in-context unlabeled data 2025 2026` | 10 | 3: 2505.20003 (TabPFN for statistics, which includes **prediction under covariate shift and semi-supervised estimation**); 2605.19662 (TFMs on strategic data, ICML'26); 2601.17912 (TabPFN fairness). |
| 5 | WebSearch (OpenReview/arXiv) | `site:openreview.net OR site:arxiv.org TabPFN semi-supervised unlabeled samples context "test-time" adaptation covariate shift tabular foundation model` | 10 | 2: 2605.04363 (label shift in tabular ICL via test-time posterior adjustment, ICML'26); 2411.10634 (Drift-Resilient TabPFN, NeurIPS'24). |
| 6 | OpenAlex (from **2025-06-01**) | `reject inference credit scoring missing not at random acceptance policy simulation semi-supervised` | 224 | 2: "Polynomial Classification EM for Reject Inference in P2P Credit Scoring: Semi-Supervised Learning Under Non-Random Selection" (Research Square 2026, classical EM); 2510.12967 (CI-EX, already known). No TFM. |
| 7 | arXiv API (sort=**submittedDate**) | `(all:Heckman OR all:"sample selection" OR all:"selection bias" OR all:"missing not at random") AND (all:"in-context" OR all:amortized OR all:"pretrained transformer" OR all:"foundation model")` | 270 (noisy) | 0 in the newest 15. Only 2611.10962 (survey non-probability samples), which is off-topic. |
| 8 | ACM DL page (WebFetch) | `doi:10.1145/3858063.3858811` (abstract check for an ICAIF'26 TFM-drift paper) | — | The page failed to load (client error), so the abstract was not read. |

Semantic Scholar was not tried because it gave 429 errors in earlier screens. The session's WebSearch budget ran out after query 5, so no further SSRN or OpenReview queries were possible.

## Citation traversal
- **Zhang, Tan, Tian & Li, "TabPFN: One Model to Rule Them All?" (2505.20003), forward, 31 citers.**
  - Relevant citers:
    - TFMs as nuisance learners for causal effect estimation (2611.11381);
    - PFNs for causal inference, a simulation study (2603.15928);
    - "Beyond IID: How General Are TFMs, Really?" (2606.30410, NeurIPS'26 D&B), whose suite includes HELOC, German credit and Home Credit stability;
    - "Robustness from the Prior: Regression in Context from Contaminated Tables" (2612.12150).
  - None treats accept/reject selection or credit reject inference.
- **Drift-Resilient TabPFN (2411.10634), forward, 77 citers (newest 40 read).**
  - Relevant citers:
    - "Coverage Beats Chronology: Distilling TFMs for Drifting, Rare-Event Financial Risk" (Qin, ACM ICAIF 2026; abstract not readable because the ACM page failed);
    - "When to Trust a PFN: Detecting Harmful Shift" (2611.34767, NeurIPS'26);
    - label-shift adjustment for tabular ICL (2605.04363, ICML'26);
    - TFMs for strategic data (2605.19662, ICML'26);
    - "The Anatomy and Boundary of Adaptation under Temporal Tabular Shift" (2609.12136);
    - BRACE interbank rating (2611.37669).
  - So TFM-under-shift is active, and it reaches finance at ICAIF'26. MNAR *selection* (outcome-dependent missing labels) and reject inference appear in none of them.

## Closest prior work
1. [TabPFN: One Model to Rule Them All?](https://arxiv.org/abs/2505.20003) (arXiv preprint, 2025), by Zhang, Tan, Tian & Li.
   - What it does: shows that out-of-the-box TabPFN can match or beat specialised methods for **prediction under covariate shift** and **semi-supervised** parameter estimation.
   - How the sharpened idea differs: under MAR (selection on observables), reject inference is a covariate-shift problem, so this paper already gives the generic result. The sharpened idea's delta has to be **MNAR** selection (selection on unobservables), a *drifting* acceptance policy, and credit-specific unbiased evaluation.
2. [Fighting Sampling Bias: A Framework for Training and Evaluating Credit Scoring Models](https://arxiv.org/abs/2407.13009) (European Journal of Operational Research, 2025), by Kozodoi, Lessmann et al.
   - What it does: BASL self-labelling plus Bayesian evaluation on the through-the-door population, with a simulated acceptance loop.
   - How the sharpened idea differs: it uses classical learners and a static policy. Here the TFM is the reject-inference engine and the policy drifts across vintages.
3. [Drift-Resilient TabPFN: In-Context Learning Temporal Distribution Shifts on Tabular Data](https://arxiv.org/abs/2411.10634) (NeurIPS 2024), by Helli, Schnurr, Hollmann, Müller & Hutter.
   - What it does: a PFN prior for temporal shift.
   - How the sharpened idea differs: it covers covariate and concept drift, not outcome-dependent label missingness from a lender's policy.
4. [When to Trust a PFN: Detecting Harmful Shift in Tabular Foundation Models](https://arxiv.org/abs/2611.34767) (NeurIPS 2026), by Nguyen, Bergström, Rabanser & Krishnan.
   - What it does: a detector for when a PFN's in-context prior fails under shift.
   - How the sharpened idea differs: it is generic and does not cover selection. It is the natural tool for the planned "when does it fail" diagnostic, so the idea must *use* it rather than claim it.
5. [Out of Time: Calibration and Stability of Tabular Foundation Models on Credit Default Vintages](https://doi.org/10.5281/zenodo.22999138) (Zenodo preprint, 2026), by Khobotov (from the first screen).
   - What it does: out-of-time TFM PD evaluation on Freddie Mac and LendingClub, accepts only.
   - How the sharpened idea differs: it has no rejects and no selection mechanism.

## Delta statement
No paper uses a tabular foundation model, through its context or its prior, to correct MNAR accept/reject selection in credit scoring, and none evaluates any TFM on the through-the-door population under a drifting acceptance policy. Existing TFM work stops at covariate shift (selection on observables), temporal drift and label shift.

## Verdict: NOVEL (novelty: medium; borderline INCREMENTAL)
- Eight new queries and two traversals found no TFM-based reject inference and no TFM under MNAR selection.
- The skeptical case has two parts:
  - **The MAR half is already implied** by Zhang et al. (TFM handles covariate shift out of the box).
  - **The stated mechanism does not exist off the shelf.** In TabPFN/TabICL, context rows need labels and test rows do not attend to one another, so unlabelled rejects in context can only work through:
    - (a) pseudo-labels (TFM inside BASL), which reviewers will read as "BASL with a stronger learner", i.e. INCREMENTAL;
    - (b) a TFM-estimated selection or propensity model inside IPW/Heckman, also incremental;
    - (c) a *selection-aware PFN prior* pretrained on synthetic data with MNAR acceptance and missing labels for rejects. Option (c) is the genuinely novel version.
- Option (c), plus a failure diagnostic (MNAR strength versus gain), would be a solid ICAIF/KDD-ADS paper. Options (a) or (b) alone are a benchmark crossover.

## Feasibility
- **Data (public, no [WRDS]):**
  - [Freddie Mac Single-Family Loan-Level Dataset](https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset) (free registration; quarterly vintages).
  - Optional second dataset: LendingClub accepted and rejected files via a Kaggle mirror ([wordsforthewise/lending-club](https://www.kaggle.com/datasets/wordsforthewise/lending-club), path [unverified]). The rejected file has few fields and no outcomes.
  - Freddie Mac contains only acquired loans, so the acceptance policy *must* be simulated. MNAR is induced by selecting on a withheld feature or on outcome-correlated noise.
  - Hosts not re-opened this session; the first screen found the proxy blocks them.
- **Compute:**
  - TabPFN/TabICL inference with contexts of 10k–50k rows fits one consumer GPU.
  - Option (c), fine-tuning or pretraining a small PFN on a custom synthetic MNAR prior, takes days to a few weeks on one GPU at a reduced scale. Check which TabPFN/TabICL releases include prior-training code, and their licences, before committing to (c).
- **Effort:**
  - About 3–4 person-months for (a)/(b).
  - About 5–6 for (c).
- **Skills gap:**
  - Selection econometrics (Heckman, IPW, MNAR identification).
  - PFN prior design and training for (c), which is the steepest part.
  - Acceptance-policy simulation.
  - Calibration testing.
- **Feasibility score:**
  - 4/5 for (a)/(b).
  - 3/5 for (c).

## Venue fit
- **ACM ICAIF** is the safe target. The TFM-under-drift-in-finance line is already there (ICAIF'26).
- **KDD ADS** or **CIKM applied** for the diagnostic and benchmark framing.
- **NeurIPS/ICML** workshops on TFMs or distribution shift for option (c).
- A main-track A* paper only if the selection-aware prior comes with an identification argument, which is unlikely for a first solo paper.
