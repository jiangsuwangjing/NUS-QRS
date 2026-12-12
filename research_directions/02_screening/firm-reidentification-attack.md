# firm-reidentification-attack — Novelty screening

**Idea:** Show that LLMs re-identify "anonymized" firms from financial statements and filing snippets, quantify how much of the reported fundamental-analysis skill of LLMs this explains, and propose a provably harder anonymization (gap GM-A2).
*Clarification:* the target is the Kim–Muhn–Nikolaev-style protocol (standardized, anonymized balance sheet plus income statement → earnings-direction prediction), as well as masked 10-K, MD&A and earnings-call snippets. "Provably harder" means formal guarantees on linkage risk, for example k-anonymity, differential privacy, or bounded-information perturbation of statement numbers.

## Search log
| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(anonymiz* OR anonymis* OR masked OR masking) AND (firm OR company OR companies) AND (LLM OR "language model") AND (identif* OR reidentif* OR deanonym* OR "re-identification")` | 6 | 0. The wildcard query returned noise. |
| 2 | arXiv API | `("financial statement(s)" OR "10-K" OR "earnings call") AND (LLM OR GPT OR "language model") AND (anonymized OR anonymous OR anonymised OR "look-ahead" OR memorization)` (sort=submittedDate) | 6 | 2407.17866 (withdrawn KMN), 2611.19849 NoLBERT-Calls, 2611.14325 PIT encoders, 2607.28661 |
| 3 | OpenAlex | `large language models identify anonymized companies financial statements look-ahead bias` from 2024-01-01 | 2102 | **2511.15364 Anonymization and Information Loss**, 2612.05165, SSRN 7763038 (post-cutoff double-entry counterfactual audit of LLM statement analysis), SSRN 7666459 (Indian financials memory by firm size), SSRN 7429342 (credit risk) |
| 4 | OpenAlex | `de-anonymization firm identity LLM memorization anonymized financial data` from 2025-06-01 | 102 | **AlphaLeak (ICAIF 2026, doi:10.1145/3858063.3858725)**, 2605.28359, 2612.13003 |
| 5 | arXiv API | `(anonymization OR anonymisation OR "entity masking" OR blind) AND ("look-ahead" OR lookahead OR memorization OR leakage) AND (stock OR firm OR earnings OR financial)` (sort=submittedDate) | 20 | **2612.05165** (entity neutering), 2611.22177, 2611.19530, 2603.17692 Blindfolded LLMs, 2511.15364, 2605.28359, 2309.17322 |
| 6 | WebSearch-SSRN | `site:papers.ssrn.com LLM identify firm from anonymized financial statements re-identification look-ahead bias` | 10 | 2511.15364, 2504.14765 Memorization Problem, a seminar page on "Entity Neutering" (Mullins) |
| 7 | WebSearch-ACL | `site:aclanthology.org anonymized company entity masking LLM re-identification financial documents memorization` | 10 | 2504.14765, 2511.15364, RAT-Bench 2602.12806 (general text anonymization). No finance-specific ACL paper. |
| 8 | OpenAlex | `entity neutering large language models firm identity` from 2024-01-01 | 316 | 2612.05165, 2612.13003 |
| 9 | OpenAlex (sharper version) | `counterfactual perturbed financial statements LLM earnings prediction memorization differential privacy k-anonymity` from 2024-06-01 | 0 | — |
| 10 | arXiv API (sharper version) | `("differential privacy" OR "k-anonymity" OR "linkage attack" OR counterfactual) AND ("financial statement(s)" OR fundamentals) AND (LLM OR "language model")` (sort=submittedDate) | 94 | 2609.32835 FinancialAuditBench (DP benchmark construction; tangential). Nothing on certified anonymization of statements for look-ahead control. |

## Citation traversal
- **AlphaLeak (doi:10.1145/3858063.3858725, ICAIF 2026)**
  - *Forward:* 0 citers yet.
  - *Backward:* k-anonymity (Sweeney 2002), Narayanan–Shmatikov de-anonymization (S&P 2008), "the cost of privacy" (KDD 2008), RAT-Bench, Blindfolded LLMs, Profit Mirage, *AI's predictable memory in financial analysis* (Economics Letters 2025), Anonymization and Information Loss, and LLM Anonymization Against Agentic Re-Identification (2605.30848). Its reference list covers the privacy-attack transfer this idea proposes.
- **Anonymization and Information Loss (2511.15364)**
  - *Forward* (8 citers): AlphaLeak; MemGuard-Alpha (2603.26797); DatedGPT; Detecting Lookahead Bias; NoLBERT-Calls; "Remembering the Outcome: … LLM Assessments of Accounting Fraud" (SSRN 2026); the 2612.13003 survey.
  - *Backward:* Glasserman–Lin, Sarkar–Vafa, Lopez-Lira et al., and SFT on financial statements to predict earnings (SSRN 6484841). Nothing closer.

## Closest prior work
1. [AlphaLeak: What 'Blind' LLM Trading Benchmarks Still See](https://doi.org/10.1145/3858063.3858725) (ICAIF 2026)
   - *What it does:* a utility–linkability audit. Given one name-masked record, an LLM names the issuer on 71% of rows, and retrieval attacks reach 99.8%. **"Separate attacks recover identity from numeric profiles and longitudinal scores even when text is masked."** It finds that no tested representation combines near-chance linkability with utility.
   - *How it differs:* it studies stock-ranking records plus news, not full anonymized financial statements in the KMN design. It does not propose a certified anonymization.
2. [Anonymization and Information Loss](https://arxiv.org/abs/2511.15364) (arXiv preprint / SSRN, 2025–26)
   - *What it does:* a framework that separates information loss from look-ahead bias (the "anonymization gap"). Its pipeline includes explicit LLM re-identification tests after masking and paraphrasing, applied to credit-rating downgrades from calls and news.
   - *How it differs:* it quantifies the anonymization gap for text-based tasks, not statement numbers, and offers no formal guarantee.
3. [Lookahead Bias in Large Language Models: Measurement and Mitigation](https://arxiv.org/abs/2612.05165) (arXiv preprint, 2026; Engelberg, He, Lv, Manela, Mullins, Vulicevic, Wu)
   - *What it does:* "entity neutering", in which the LLM iteratively removes identifying information until it can no longer identify the firm, compared against chronologically consistent models.
   - *How it differs:* it is a mitigation for text and gives no provable bound.
4. [The Memorization Problem: Can We Trust LLMs' Economic Forecasts?](https://arxiv.org/abs/2504.14765) (arXiv preprint, 2025)
   - *What it does:* shows LLMs recall exact economic and financial values, and that masked inputs (e.g., an earnings call) can be re-identified.
   - *How it differs:* it demonstrates the attack anecdotally and in aggregate, but has no anonymization proposal.
5. [Can Blindfolded LLMs Still Trade? An Anonymization-First Framework for Portfolio Optimization](https://arxiv.org/abs/2603.17692) (ICLR 2026 FinAI workshop)
   - *What it does:* an anonymization-first trading pipeline with leakage checks.
   - *How it differs:* it is a defence, not an attack on statements.
- *Also relevant:*
  - [Financial Statement Analysis with LLMs](https://arxiv.org/abs/2407.17866) (withdrawn; the original target).
  - [LLM Anonymization Against Agentic Re-Identification](https://arxiv.org/abs/2605.30848) (general domain).
  - Nillabol, "Do LLMs Suffer from Accrual Fixation? A Strictly Post-Cutoff and Double-Entry Counterfactual Audit of LLM Financial Statement Analysis" (SSRN 2026, doi:10.2139/ssrn.7763038). Title confirmed via OpenAlex; content unread.

## Delta statement
The only residual delta is a *formally certified* anonymization of numeric financial statements, one that preserves accounting identities, together with a statement-only (KMN-style) re-identification rate. AlphaLeak already shows numeric-profile linkage and the linkability–utility trade-off. Wu et al. and Engelberg et al. already embed re-identification tests in anonymization pipelines.

## Verdict: TAKEN (attack part); sharper residual is low–medium novelty
- **Killing paper:** AlphaLeak (ICAIF 2026, doi:10.1145/3858063.3858725). It shows LLMs re-identify "blind" records (71% from a single masked record, 99.8% with retrieval), including from numeric profiles alone, and it frames this as a linkability–utility trade-off.
- The quantification of how much skill anonymization removes is done in Anonymization and Information Loss (2511.15364). The "LLM checks whether it can still identify the firm" loop is entity neutering (2612.05165).
- **Sharper version:** "Certified-linkage financial statements". The idea is to release KMN-style statements perturbed under a differential-privacy or k-anonymity mechanism that preserves double-entry identities and key ratios. Each statement would come with a provable upper bound on re-identification probability against a strong retrieval adversary, and earnings-direction utility would be measured as that bound tightens.
  - Two extra queries (#9, #10) found nothing doing this.
  - It is still at most medium novelty. AlphaLeak explicitly reports that no tested representation achieves both low linkability and utility, so a likely outcome is "utility vanishes at meaningful privacy levels". DP for tabular finance data is also established (e.g., 2602.09288 in the landscape files).

## Feasibility
- **Data:**
  - [SEC Financial Statement Data Sets](https://www.sec.gov/data-research/sec-markets-data/financial-statement-data-sets) (XBRL numbers, free).
  - [EDGAR full-text filings](https://www.sec.gov/edgar/search/).
  - Prices from [yfinance](https://pypi.org/project/yfinance/) or [Stooq](https://stooq.com/db/).
  - Compustat would be cleaner **[WRDS]** but is not required.
- **Compute:** 7–8B open LLMs (Llama/Qwen) on one consumer GPU for the attack. Optional small API budget for GPT-class models. A retrieval adversary over an XBRL index is cheap.
- **Effort:** about 3–4 person-months for the attack replication; +2–3 for the certified mechanism.
- **Skills gap:** privacy ML (DP mechanisms, k-anonymity, linkage attacks) and accounting identities. Accounting is helped by CFA L1; DP is moderate to steep.
- **Feasibility score:** 4/5 for the attack, which is not novel. 3/5 for the certified-anonymization version.

## Venue fit
- ICAIF is the natural venue (AlphaLeak appeared there, so a follow-up must clearly beat it).
- The certified version could target KDD ADS, CIKM, or ACL/EMNLP Findings if framed as text-plus-number anonymization with guarantees.
- The pure attack is not publishable at A/A* now.
