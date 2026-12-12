# credit-fairness-partial-id — Novelty screening

**Idea:** Partial-identification bounds on fairness metrics of credit models (group TPR/FPR gaps, calibration by group) when outcomes of rejected applicants are missing (selective labels), including LLM-based scorers (gap GM-L1).

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(all:"partial identification" OR all:bounds OR all:"selective labels") AND all:fairness AND (all:lending OR all:credit OR all:loan)` | 40 | 5: **2101.00352 (Coston, Rambachan & Chouldechova, consumer lending)**, 2605.22291 (long-term fairness with selective labels), 2610.08272, 2510.00163 (partial-ID counterfactual fairness), 2508.13040 (bounding fairness from incomplete data) |
| 2 | OpenAlex (from 2020) | `auditing fairness unobserved confounding selective labels partial identification bounds` | 167 | 4: **Rambachan, Coston & Kennedy (REStat 2026)**, **Liu, Molinari & Velez 2606.14977**, Fragility of Fairness (NeurIPS'24), SEL-BALD (NeurIPS'24) |
| 3 | arXiv API (sort=**submittedDate**) | `(all:LLM OR all:"large language model") AND (all:credit OR all:loan OR all:lending) AND all:fairness` | 28 | 3: 2611.35677 (LLM mortgage underwriting audit on HMDA), 2508.21512 (LLM loan-approval fairness), 2608.17715 (LLM credit explanations). None uses outcome bounds. |
| 4 | OpenAlex (from **2025-06-01**) | `large language model credit scoring fairness rejected applicants selective labels bounds` | 122 | 1: 2605.22291 (ICML'26). Rest low quality. |
| 5 | WebSearch-OpenReview | `site:openreview.net fairness "selective labels" lending bounds partial identification credit` | 10 | 5: 2101.00352, 2212.09844, 2605.22291, 2306.07566 (selectively labelled data from multiple decision-makers), 2606.14977 |
| 6 | WebSearch-SSRN (shared with pd-oot-reject-inference #9) | `site:papers.ssrn.com reject inference machine learning credit scoring ...` | 10 | 1: CRC Edinburgh 2025 abstract "Reject inference: amplifying bias or achieving fairness in credit scoring" [unverified; conference abstract only] |
| 7 | OpenAlex (from 2019), sharper version | `assessing algorithmic fairness unobserved protected class data combination partial identification` | 973 | 3: Kallus, Mao & Zhou (FAccT'20), 2604.10770 (ML proxies + data combination), 2510.00163 |
| 8 | arXiv API, sharper version | `all:fairness AND (all:"selective labels" OR all:"missing outcomes" OR all:"reject inference") AND (all:"protected attribute" OR all:"unobserved race" OR all:proxy OR all:BISG OR all:"data combination")` | 2 | 2: 2205.04790 (unlabelled data in fair decisions), 2212.09844. Neither handles both kinds of missingness jointly. |
| 9 | Semantic Scholar | (not attempted; 429 on all earlier calls in this batch) | — | — |

## Citation traversal
- **Rambachan, Coston & Kennedy, REStat 2026 (2212.09844): forward, 35 citers.** Liu, Molinari & Velez 2606.14977 (sharp identification of the fairness-accuracy frontier under selective labels). Arnold, Dobbie & Hull, AER: Insights 2025 (non-discriminatory algorithms in selected data). "Falsifying Discriminant Validity of Predictive Algorithms" (FAccT'26). Partial identification of survival prediction performance (2610.32488). Predictive performance comparison of decision policies under confounding (ICML'24). None targets LLM credit scorers or public US lending data.
- **Coston, Rambachan & Chouldechova, ICML 2021 (2101.00352): forward, filtered for credit, LLM and bounds.** **"Hidden Tails: Certifying Tail-Risk Claims under Selective Labels" (2611.12713, NeurIPS 2026)**, with sharp CVaR bounds under selective labels applied to *historical LendingClub applicants*. Also "Differential validity in fair lending" (J. Legal Analysis 2026), "Self-Fulfilling Credit Scores" (NBER 2026), and fine-tuning multiplicity in tabular LLMs (ICML'25). Coston et al.'s own **backward** references (45) are the selective-labels canon:
  - the selective labels problem (KDD'17);
  - counterfactual risk assessments, evaluation and fairness (FAccT'20);
  - residual unfairness from prejudiced data (ICML'18);
  - reject inference in credit (deep generative reject inference, KBS 2020; "rule of thumb", 2014);
  - "Predictably Unequal? The Effects of Machine Learning on Credit Markets".
  Nothing closer.

## Closest prior work
1. [Robust Design and Evaluation of Predictive Algorithms under Unobserved Confounding](https://doi.org/10.1162/rest.a.1815) (Review of Economics and Statistics, 2026; [arXiv 2212.09844](https://arxiv.org/abs/2212.09844)), by Rambachan, Coston & Kennedy. It bounds how much outcomes differ between selected and unselected applicants (proxy-outcome and IV strategies) and estimates bounds on performance and **fairness metrics (TPR/FPR by group)**. Its application is **credit risk at a large Australian financial institution, with fairness across income groups**. **Difference:** proprietary data, no LLM scorers, income groups rather than race or sex.
2. [Characterizing Fairness Over the Set of Good Models Under Selective Labels](https://arxiv.org/abs/2101.00352) (ICML, 2021), by Coston, Rambachan & Chouldechova. It computes the range of predictive disparities over the set of good models under selective labels, with a **consumer-lending application**. **Difference:** proprietary lender data and classical models.
3. [Identification and Inference for Algorithmic Frontiers with Selective Labels](https://arxiv.org/abs/2606.14977) (arXiv preprint, 2026), by Liu, Molinari & Velez. It gives the sharp identification region and inference for the fairness-accuracy frontier when outcomes are observed only for selected people. **Difference:** econometric theory, not a credit-scorer audit.
4. [Hidden Tails: Certifying Tail-Risk Claims under Selective Labels](https://arxiv.org/abs/2611.12713) (NeurIPS 2026 per arXiv comment), by Mansouri. It gives sharp population CVaR bounds on predictor loss under selective labels, with a LendingClub applicant case study. **Difference:** tail risk of loss rather than group-fairness metrics, and no LLMs.
5. [Assessing algorithmic fairness with unobserved protected class using data combination](https://doi.org/10.1145/3351095.3373154) (FAccT, 2020), by Kallus, Mao & Zhou. It gives partial-identification bounds on disparities when the protected class is not observed in the outcome data, using an auxiliary dataset, with a lending motivation. **Difference:** it assumes outcomes are observed and has no selective labels.

Also relevant: [Hidden in the Reasons: A Fairness Audit of LLM Mortgage Underwriting with Real HMDA Applications](https://arxiv.org/abs/2611.35677) (arXiv preprint, 2026), by Agarwal et al. It audits LLM underwriting against real lender *decisions and denial codes* on HMDA, without outcomes or bounds.

## Delta statement
The only part not covered is applying existing bounds frameworks to **LLM credit scorers** and to **public US data**. The fairness-under-selective-labels bounds for credit models themselves already exist (REStat 2026, ICML 2021) and are extended by 2606.14977 and 2611.12713.

## Verdict: TAKEN (core idea)
Killing papers: **Rambachan, Coston & Kennedy (REStat 2026, doi:10.1162/rest.a.1815)** and **Coston, Rambachan & Chouldechova (ICML 2021, 2101.00352)**. Both bound fairness metrics of credit models when rejected applicants' outcomes are missing, on real lending data. Partial-ID machinery for selective labels has kept growing through 2026 (sharp fairness-accuracy frontier, CVaR bounds on LendingClub). Swapping in an LLM scorer does not change the identification problem, so a reviewer would see it as an application.

**Sharper version (possibly NOVEL, but hard):** *Two-sided missingness on public US mortgage data: sharp bounds on race-group error-rate and calibration gaps when (i) default outcomes are missing for denied applicants (selective labels; HMDA has race and decisions but no outcomes) and (ii) race is missing for performing loans (Freddie Mac/Fannie Mae have outcomes but no race). This combines a data-combination identification argument (Kallus et al.) with a selective-labels sensitivity model (Rambachan et al.), and is used to audit GBM and LLM underwriters.*
Extra queries #7 and #8 found no paper handling both kinds of missingness jointly (2 arXiv hits, neither joint). This is medium-high novelty, but it is an econometrics-theory paper (sharp identification region and inference) that is beyond a solo undergrad's current probability background in 6–9 months.

## Feasibility
*Link check:* the Fannie Mae page was confirmed via web search; the HMDA and Freddie Mac portal URLs are standard but were not re-fetched (sandbox proxy blocks them).
- **Data:**
  - [HMDA public loan/application register](https://ffiec.cfpb.gov/data-publication/) (race, sex, decision; no outcomes; no credit score in the public file).
  - [Freddie Mac Single-Family Loan-Level Dataset](https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset) (outcomes, no race).
  - [Fannie Mae Single-Family Loan Performance Data](https://capitalmarkets.fanniemae.com/credit-risk-transfer/single-family-credit-risk-transfer/fannie-mae-single-family-loan-performance-data).
  - LendingClub accepted and rejected files (Kaggle mirror) have no protected attributes.
  - German Credit (sex/age) is too small and has no selection.
  - No [WRDS].
- **Compute:** light, but the LLM scorer needs a 7–8B open model on a consumer GPU or API spend.
- **Effort:** about 6–8 person-months for the sharper version. The plain version (applying existing bounds to an LLM scorer) takes about 3 months but has low novelty.
- **Skills gap:** large. It needs partial identification, sensitivity models and debiased ML inference (graduate econometrics).
- **Feasibility score: 2/5** for the sharper version; 4/5 for the plain version, whose novelty is low.

## Venue fit
- The plain version fits **ACM ICAIF** or a FAccT/AIES workshop.
- The sharper version fits **NeurIPS/ICML** (which cite Rambachan/Coston), **FAccT** (not on the CORE A/A* target list) or **ECML-PKDD**. That is a hard bar for a first paper.
