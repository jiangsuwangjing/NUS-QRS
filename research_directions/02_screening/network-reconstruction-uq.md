# network-reconstruction-uq — Novelty screening

**Idea:** Propagate the uncertainty from reconstructing interbank networks (an ensemble of maximum-entropy / fitness-model networks consistent with public balance-sheet aggregates) into GNN-based systemic-risk estimates, giving bank-level systemic-risk scores and rankings with uncertainty (gap GM-C9).

## Search log
| # | Source | Query | Hits | Relevant hits |
|---|---|---|---|---|
| 1 | arXiv API | `(all:"network reconstruction" OR all:"maximum entropy" OR all:"fitness model") AND (all:interbank OR all:"systemic risk" OR all:DebtRank)` | 32 | 8: 1209.6459 (fitness-model bootstrap of systemic risk), 1109.6210 (reconstruction for robust systemic-risk estimation), 1509.00607 (max-ent fire-sale risk), 2109.14360, 2402.11136, 2602.21869 (Bayesian out-of-sample reconstruction, Comm. Phys. 2026), 1703.04549, 2604.14232 |
| 2 | arXiv API (sort=**submittedDate**) | `(all:"graph neural network" OR all:GNN) AND (all:interbank OR all:"systemic risk" OR all:contagion OR all:"financial network")` | 46 | 5: 2604.14232 (ST-GAT on FDIC data, *single* max-ent reconstruction), 2608.27295, 2607.14416, 2611.37669, 2602.03981 (DeFi exposures) |
| 3 | OpenAlex (from 2022) | `graph neural network surrogate contagion DebtRank Eisenberg-Noe clearing reconstructed interbank network uncertainty` | 0 | — |
| 4 | OpenAlex (from 2014) | `Bayesian methodology systemic risk assessment financial networks unknown liabilities` | 1037 | 3: **Gandy & Veraart (Mgmt Sci 2017)**, Bayesian-network contagion (SIAM JFM 2018), network-valuation review |
| 5 | OpenAlex (from **2025-06-01**) | `graph neural network systemic risk reconstructed network uncertainty` | 3531 | 2: **Gonon, Meyer-Brandis & Weber (SIAM JFM 2026)**, SSRN 7522878 (dynamic GNN surveillance, low quality) |
| 6 | WebSearch-SSRN | `site:papers.ssrn.com interbank network reconstruction uncertainty systemic risk graph neural network ensemble` | 10 | 5: 1411.7613 (Cimini et al., Sci. Rep. 2015), 1909.01274 (Lebacher et al.), 1109.6210, 2604.14232, 2410.07222 |
| 7 | arXiv API, sharper version | `(all:conformal OR all:"credible interval" OR all:amortized OR all:"uncertainty quantification") AND (all:"systemic risk" OR all:interbank OR all:"financial network" OR all:contagion) AND (all:"neural network" OR all:GNN OR all:graph)` | 9 | 0 (2203.01912 Bayesian spillover graphs is only tangential) |
| 8 | OpenAlex (from 2023), sharper version | `uncertainty systemically important bank ranking network reconstruction ensemble` | 604 | 1: 2603.21895 (firm-level reconstruction). Nothing on calibrated ranking intervals. |
| 9 | OpenAlex (via forward citations, see below) | — | — | **Godorozha et al. (ICAIF 2026)**; **Pang et al. (Applied Economics 2025)** |

## Citation traversal
- **Gonon, Meyer-Brandis & Weber (SIAM JFM 2026; arXiv 2410.07222).**
  - **Backward:** cites the reconstruction canon: Cimini et al. Sci. Rep. 2015; "The missing links: A global study on uncovering financial network structures from partial data" (JFS 2017); enhanced reconstruction (NJP 2014); Gandy & Veraart (Mgmt Sci 2017); adjustable reconstruction for CDS (JMVA 2018). The text says its random-liability-matrix setting "opens the door for network reconstruction techniques ... that provide ... many possible [networks]". That is *this idea*, flagged as future work.
  - **Forward:** 16 citers, mostly low-quality GNN systemic-risk applications (2604.14232, IEEE DAPPS 2026, ICAD 2026). No one has done the reconstruction-ensemble GNN.
- **Gandy & Veraart (Mgmt Sci 2017): forward (filtered).**
  - **"Reconstructing Systemic Risk: How Synthetic Network Generators Shape Banking Stress Tests" (ICAIF 2026).** It compares 8 reconstruction methods across 14 truth generators on cascade error *and* on identifying the most systemic banks.
  - **"Beyond single-network assumptions: structural uncertainty and systemic risk in financial networks" (Applied Economics 2025).** It reports systemic-risk intervals over sampled network structures.
  - "Graph Generation Methods under Partial Information" (2603.11478).
  - All three are closer than expected.

## Closest prior work
1. [Computing Systemic Risk Measures with Graph Neural Networks](https://arxiv.org/abs/2410.07222) (SIAM Journal on Financial Mathematics, 2026), by Gonon, Meyer-Brandis & Weber. A GNN computes systemic risk measures (bailout-capital allocations) over *random* liability matrices. It explicitly points to reconstruction ensembles as an application. **Difference:** trained on synthetic random graphs (ER and others), with no maximum-entropy posterior ensemble, no public-data pipeline and no calibrated intervals.
2. [A Bayesian Methodology for Systemic Risk Assessment in Financial Networks](https://doi.org/10.1287/mnsc.2016.2546) (Management Science, 2017), by Gandy & Veraart. It puts a posterior over unknown liability matrices given row and column sums (Gibbs sampler) and propagates it to default probabilities. **Difference:** it uses classical clearing models, not a GNN. *Propagating reconstruction uncertainty into systemic risk is therefore established.*
3. [Systemic risk analysis in reconstructed economic and financial networks](https://arxiv.org/abs/1411.7613) (Scientific Reports, 2015), by Cimini, Squartini, Garlaschelli & Gabrielli. It computes ensemble DebtRank over fitness-model reconstructions. **Difference:** no GNN and no rankings with coverage.
4. [Reconstructing Systemic Risk: How Synthetic Network Generators Shape Banking Stress Tests](https://doi.org/10.1145/3858063.3858892) (ACM ICAIF, 2026), by Godorozha, Hashish & Inman-Altass. Across 69k evaluations it shows that reconstruction choice changes *which banks are flagged as most systemic* (DBCM is best on aggregate error but worse at top-5 identification). **Difference:** it measures method sensitivity but does not propagate a posterior to calibrated intervals and does not use a GNN.
5. [Beyond single-network assumptions: structural uncertainty and systemic risk in financial networks](https://doi.org/10.1080/00036846.2025.2597474) (Applied Economics, 2025), by Pang, Fan, Wu, Gao & Chen. It gives Gibbs-sampled systemic-risk intervals over four network typologies for Chinese banks. **Difference:** classical contagion only, no GNN.

Also note [Explainable Graph Neural Networks for Interbank Contagion Surveillance](https://arxiv.org/abs/2604.14232) (arXiv preprint, 2026), by Uddin. It trains an ST-GAT on a *single* maximum-entropy reconstruction of FDIC Call Reports, which confirms the narrow gap exists, but it is a weak target to "beat".

## Delta statement
The only uncovered piece is an *amortised GNN* that takes a reconstruction posterior (rather than one network) and outputs bank-level systemic-risk scores and top-k sets with calibrated coverage, validated against known-truth generators. Propagating reconstruction uncertainty into systemic risk is itself 2015–2025 work, and the ranking sensitivity was just published at ICAIF 2026.

## Verdict: INCREMENTAL (low; close to TAKEN for the general idea)
Propagating reconstruction uncertainty into systemic-risk estimates is TAKEN for classical contagion models: Gandy & Veraart (2017), Cimini et al. (2015), Pang et al. (2025) and Godorozha et al. (ICAIF 2026). The GNN systemic-risk-measure paper (Gonon et al., SIAM JFM 2026) already supports random liability matrices and names reconstruction ensembles as the next step. The remaining delta, "do it with a GNN", invites the reviewer question: "why not just run Eisenberg–Noe/DebtRank on each sampled network?"

**Sharper version (medium at best):** *An amortised, conformally calibrated GNN surrogate that maps public bank aggregates plus a maximum-entropy/Gandy–Veraart posterior to set-valued outputs ("the top-k systemically important banks, with 90% coverage") in seconds rather than hours of Monte Carlo. Coverage would be evaluated under generator misspecification using Godorozha et al.'s 14-generator protocol.*
Extra queries #7 and #8 found no conformal or amortised systemic-risk ranking work. The selling point would have to be speed plus coverage under misspecification, which is a moderate ICAIF contribution.

## Feasibility
*Link check:* the sandbox proxy blocks these hosts; the FFIEC CDR, EBA and BIS URLs are the standard portals but were not re-fetched this session [unverified paths].
- **Data:**
  - [FFIEC Call Reports bulk data](https://cdr.ffiec.gov/public/PWS/DownloadBulkData.aspx) (US bank interbank assets and liabilities aggregates).
  - [EBA EU-wide transparency exercise](https://www.eba.europa.eu/risk-and-data-analysis/risk-analysis/eu-wide-transparency-exercise).
  - [BIS locational banking statistics](https://data.bis.org/topics/LBS) (country level).
  - No true bilateral network is public, so validation has to use synthetic truth generators.
  - No [WRDS].
- **Compute:** small. Sampling about 10³ networks for about 100–8,000 nodes and training a GNN fits one GPU.
- **Effort:** about 4–5 person-months.
- **Skills gap:**
  - Network-science reconstruction (fitness model, DBCM, Gandy–Veraart sampler).
  - Clearing and contagion models (Eisenberg–Noe, DebtRank).
  - Conformal prediction for set-valued outputs.
  - None is in the current background.
- **Feasibility score: 3/5**

## Venue fit
- **ACM ICAIF** is the most plausible; the directly competing reconstruction paper appeared there in 2026.
- KDD/CIKM applied tracks only if framed as general "GNNs on uncertain graphs with calibrated set outputs". Unlikely to clear A* on novelty.
