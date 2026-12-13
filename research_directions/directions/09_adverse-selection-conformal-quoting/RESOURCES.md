# Resources — Toxicity-Budgeted Quoting: Distribution-Free Control of Per-Fill Adverse Selection for Market Makers, Robust to Unobserved Queue Position

*Direction 09 of 10. A self-contained resource pack for whoever carries out this direction. Generated 2026-12-13 from
every file written for this idea in Phases 1–7 (landscape, screening, deep dive, review, verification).*

**Pitch.** An online conformal controller sets quote offsets so that each day's excess of *clipped* per-fill markout over a budget α is bounded by an explicit constant, for any price path and any queue history consistent with public data. Since a kill switch has the same kind of guarantee, the paper is judged on efficiency (more fills at matched toxicity than equally guaranteed baselines, on free Bybit L2 2023–26) and on the measured cost of fill-selected training data.

**Start here:** [proposal.md](proposal.md) (plan, method, evaluation, timeline) → [review.md](review.md) (what a hostile
reviewer attacked and how the plan changed) → [related_work.md](related_work.md) (annotated closest work) →
[novelty_check.md](novelty_check.md) (search logs you can re-run, Phase 7 citation audit) → [references.bib](references.bib).

Contents: 1. Reading list · 2. Closest prior work · 3. Datasets · 4. Code repositories · 5. Venues and deadlines ·
6. All papers cited in this direction (50) · 7. More papers found while screening this idea (8) · 8. Wider
context · 9. Tools for keeping the literature current · 10. Open checks before starting

## 1. Reading list and skills (in reading order)

Skills: L2 reconstruction, queue/markout accounting, the telescoping argument, block bootstrap. Reading in order: (1) Glosten & Milgrom (1985); (2) Avellaneda & Stoikov (2008); (3) Albers et al. (2502.18625); (4) Gibbs & Candès, ACI (2106.00170); (5) Lekeufack et al., CDT (2310.05921); (6) Gollapudi et al. (2605.14953) and Choi et al., OCS (2612.10763); (7) Danait et al. (2609.13597); (8) Cheung et al. (2612.12087), Cartea et al. (2312.05827); (9) Cesa-Bianchi et al. (2611.06159); (10) Qiao et al. (2609.30811).

## 2. Closest prior work (novelty delta)

These are the papers a reviewer will compare you against. Re-check them for new versions before submitting.

| | Decision-level guarantee | Cost only on executed actions / selection | Per-fill (ratio) toxicity budget | Queue-robust | Delayed feedback | Real LOB data + economics |
|---|---|---|---|---|---|---|
| CDT (2310.05921, ICRA 2024) | **yes** (adversarial) | no | no | no | no | toy stock demo |
| Gollapudi et al. (2605.14953) | **yes** (ACI + boundary actions) | **yes** (bandit) | no | no | no | no |
| Choi et al., OCS (2612.10763) | **yes** (executed-action safety cost) | **yes** | no | no | no | robotics |
| Cesa-Bianchi et al. (2611.06159); Vischi et al. (2610.09691) | regret only | partial (LOB-style feedback) | no | no | no | no |
| Cheung et al. (2612.12087); Albers et al. (2502.18625) | no | models / measures toxicity of fills | no | no (Albers: exact live queue position) | — | yes (crypto) |
| Danait et al. (2609.13597) | no | no | no | **yes** (envelopes) | — | TSE |
| **This work** | yes (CDT-type, windowed, with delay) | yes | **yes** (linearised clipped loss) | **yes** (queue-volume bracket) | **yes** | **yes**, Bybit (+ Binance), vs equally guaranteed baselines |

The theory is **not** new. Contributions: (1) the market-making formulation (linearised clipped per-fill loss, windowing, queue-robust bracket with RPI/latency handling); (2) evidence on whether forecaster-driven control beats a kill switch at equal guarantees; (3) the measured cost of fill selection. **Novelty: medium-low.**

## 3. Datasets

Copied from the proposal. "Link checked" notes come from alex's machine (2026-12-12/13); the cloud sandbox could not
open data hosts.

- **Bybit L2, linear perpetuals:** BTC/ETH/SOL-USDT plus one wide-tick small-cap (reported separately). Daily `*_ob500` (2023) / `*_ob200` (later) `.data.zip` (~280 MB/day BTC), JSON snapshot/delta lines with ms `ts`, at https://quote-saver.bycsi.com/orderbook/linear/BTCUSDT/. Free, no login. *Checked 2026-12-12; parsed by the reviewer 2026-12-13; re-checked 2026-12-13.* The δ-grid is capped at the common visible depth.
- **Bybit trades:** https://public.bybit.com/trading/BTCUSDT/, daily CSV with aggressor `side` and `RPI` flag (checked 2026-12-13).
- **Binance USDⓈ-M** (https://data.binance.vision/), cross-venue check: `bookTicker` 2023-05-16 → 2024-03-30 only; `aggTrades` to 2026-11.
- **Fees:** Bybit non-VIP maker 2 bps (Bybit help centre, per the reviewer's check); best-tier maker rebate −0.5 bps (Binance, reported by Albers et al.); zero.
- **Licence:** none stated on the Bybit/Binance download pages or Binance's public-data repo (checked 2026-12-13); exchange terms apply; no redistribution.
- **[WRDS]:** not needed. **Cost:** free. ~100 GB raw, streamed to 100 ms book features plus a trade tape.

## 4. Code repositories

- https://github.com/binance/binance-public-data — mentioned in 02_screening/adverse-selection-conformal-quoting.md, 02_screening/lob-conformal-quoting.md

## 5. Venues and deadlines

**Target venues + 2027 deadlines:**
- **ACM ICAIF 2027** (main): 2027 TBA, expect ~early Aug (2026: 2 Aug, extended to 9 Aug).
- **KDD 2027** cycle 2: paper 25 Jan 2027 (verified 2026-12-12, kdd2027.kdd.org), too early; realistic: KDD 2028 cycle 1 ADS, ~late Jul 2027.
- **CIKM 2027** (applied): 2027 TBA, expect ~May. Not NeurIPS/ICML: the theory is a corollary of CDT/OCS.

## 6. All papers cited in this direction

Every arXiv id and DOI that appears in this folder. Titles come from the arXiv API and OpenAlex (2026-12-13); all
were checked with `lit.py verify` in Phase 7. "Cited in" names the file(s) to open for the annotation.

| Title | First author | Year | Link | Cited in |
|---|---|---|---|---|
| Adverse Selection and Fill Timing in Limit Orders: A Dynamic Competing-Risks Framework | Cheung et al. | 2026 | [arXiv:2612.12087](https://arxiv.org/abs/2612.12087) | novelty_check, proposal, references, related_work |
| Online Conformal Shielding: Safe Adaptation under Coupled Distribution Shifts | Choi et al. | 2026 | [arXiv:2612.10763](https://arxiv.org/abs/2612.10763) | novelty_check, proposal, references, related_work, review |
| Friction Control for Risk-Based Authentication: The Price of the Guarantee in Poisoned Events | Ombiro | 2026 | [arXiv:2612.09077](https://arxiv.org/abs/2612.09077) | novelty_check |
| Learning to Measure: Virtual Metrology with Coverage Guarantees under Decision-Dependent Feedback in Plasma Etching | Li et al. | 2026 | [arXiv:2612.06659](https://arxiv.org/abs/2612.06659) | novelty_check |
| Online Conformal Prediction Methods for Sequential Loss Minimization | Wang et al. | 2026 | [arXiv:2611.38217](https://arxiv.org/abs/2611.38217) | novelty_check |
| The Price of Hard Coverage Constraints in Online Conformal Prediction | Liu | 2026 | [arXiv:2611.22646](https://arxiv.org/abs/2611.22646) | novelty_check, references, review |
| Capacity-Constrained Delayed Feedback for Online Conformal Risk Control | Wang et al. | 2026 | [arXiv:2611.17059](https://arxiv.org/abs/2611.17059) | novelty_check, references, related_work |
| Conformal Risk Certificates for Portfolio Optimization Under Uncertainty: A Gated Reinforcement-Learning Approach | Zarei et al. | 2026 | [arXiv:2611.14699](https://arxiv.org/abs/2611.14699) | novelty_check |
| Regret Bounds for Market Making with Persistent Orders | Cesa-Bianchi et al. | 2026 | [arXiv:2611.06159](https://arxiv.org/abs/2611.06159) | novelty_check, proposal, references, related_work, review |
| Probabilistic Limit Order Book Forecasting with Conditional Diffusion Models | Chen et al. | 2026 | [arXiv:2610.25495](https://arxiv.org/abs/2610.25495) | novelty_check, proposal, references, related_work |
| Conformal Sequential Decision Making With Cost and Sublinear Policy Regret Guarantees | Naram et al. | 2026 | [arXiv:2610.15011](https://arxiv.org/abs/2610.15011) | novelty_check, proposal, references, related_work, review |
| Market Impact Estimation via Causal Foundation Models | Thumm et al. | 2026 | [arXiv:2610.12537](https://arxiv.org/abs/2610.12537) | novelty_check |
| Optimal Regret for Online Market Making with Limit Order Book | Vischi et al. | 2026 | [arXiv:2610.09691](https://arxiv.org/abs/2610.09691) | novelty_check, proposal, references, related_work, review |
| UQ-LOB: Uncertainty-Aware Limit Order Book Mid-Price Forecasting | Manoharan et al. | 2026 | [arXiv:2609.31491](https://arxiv.org/abs/2609.31491) | novelty_check, proposal, references, related_work |
| Counterfactual Online Conformal Prediction Under Adaptive Logging | Qiao et al. | 2026 | [arXiv:2609.30811](https://arxiv.org/abs/2609.30811) | novelty_check, proposal, references, related_work |
| Same Book, Different Fills: Partial Identification of FIFO Execution from Aggregate Order Books | Danait et al. | 2026 | [arXiv:2609.13597](https://arxiv.org/abs/2609.13597) | novelty_check, proposal, references, related_work, review |
| Multi-Level Market Making with Reinforcement Learning | Cheridito et al. | 2026 | [arXiv:2608.18195](https://arxiv.org/abs/2608.18195) | novelty_check |
| Online Conformal Prediction Beyond Feedback | Skalse et al. | 2026 | [arXiv:2608.07139](https://arxiv.org/abs/2608.07139) | novelty_check, references, related_work, review |
| Conformal Kelly: When Marginal Coverage Transfers and the Economics Do Not | Ryan | 2026 | [arXiv:2608.01494](https://arxiv.org/abs/2608.01494) | novelty_check, references, related_work |
| Calibrating Conservatism for Scalable Oversight | Overman et al. | 2026 | [arXiv:2605.28807](https://arxiv.org/abs/2605.28807) | novelty_check, review |
| Zero-shot adaptation to order book dynamics | Asadulaev | 2026 | [arXiv:2605.21707](https://arxiv.org/abs/2605.21707) | novelty_check, references, related_work |
| Online Market Making and the Value of Observing the Order Book | Maran et al. | 2026 | [arXiv:2605.19584](https://arxiv.org/abs/2605.19584) | novelty_check, proposal, references, related_work, review |
| Efficient Online Conformal Selection with Limited Feedback | Gollapudi et al. | 2026 | [arXiv:2605.14953](https://arxiv.org/abs/2605.14953) | novelty_check, proposal, references, related_work, review |
| Bridging the Reality Gap in Limit Order Book Simulation | Noble et al. | 2026 | [arXiv:2603.24137](https://arxiv.org/abs/2603.24137) | novelty_check, references, related_work |
| Dynamic slippage control and rejection feedback in spot FX market making | Barzykin | 2026 | [arXiv:2603.07752](https://arxiv.org/abs/2603.07752) | novelty_check, proposal, references, related_work, review |
| Conformal Policy Control | Prinster et al. | 2026 | [arXiv:2603.02196](https://arxiv.org/abs/2603.02196) | novelty_check, references, related_work |
| Conformal Risk Control for Non-Monotonic Losses | Angelopoulos | 2026 | [arXiv:2602.20151](https://arxiv.org/abs/2602.20151) | novelty_check, references, related_work |
| Quoting Under a Misspecified Fill Law: Order-Book Queues, Adverse Selection, and Inventory-Control Certificates | Alonso | 2026 | [doi:10.5281/zenodo.22759527](https://doi.org/10.5281/zenodo.22759527) — Zenodo (CERN European Organization for Nuclear Research) | novelty_check, references, related_work |
| Conformal Trust Control for Learned Sequential Policies under Regime Shift | Li et al. | 2026 | [doi:10.1145/3858063.3858769](https://doi.org/10.1145/3858063.3858769) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, references, related_work, review |
| KANFormer for Predicting Fill Probabilities via Survival Analysis in Limit Order Books | Zhong et al. | 2025 | [arXiv:2512.05734](https://arxiv.org/abs/2512.05734) | novelty_check, proposal, references, related_work |
| Online Energy Storage Arbitrage under Imperfect Predictions: A Conformal Risk-Aware Approach | Wu et al. | 2025 | [arXiv:2511.01032](https://arxiv.org/abs/2511.01032) | novelty_check, proposal, references, related_work, review |
| Optimal Quoting under Adverse Selection and Price Reading | Barzykin et al. | 2025 | [arXiv:2508.20225](https://arxiv.org/abs/2508.20225) | novelty_check, references, related_work, review |
| Performative Market Making | Kleitsikas et al. | 2025 | [arXiv:2508.04344](https://arxiv.org/abs/2508.04344) | novelty_check, review |
| Online Conformal Abstention Under Adversarial Bandit Feedback | Lee et al. | 2025 | [arXiv:2506.14067](https://arxiv.org/abs/2506.14067) | novelty_check, proposal, references, related_work, review |
| The Market Maker's Dilemma: Navigating the Fill Probability vs. Post-Fill Returns Trade-Off | Albers et al. | 2025 | [arXiv:2502.18625](https://arxiv.org/abs/2502.18625) | novelty_check, proposal, references, related_work, review |
| Online conformal prediction with decaying step sizes | Angelopoulos et al. | 2024 | [arXiv:2402.01139](https://arxiv.org/abs/2402.01139) | novelty_check, references, related_work |
| Conformal Decision Theory: Safe Autonomous Decisions from Imperfect Predictions | Lekeufack et al. | 2024 | [doi:10.1109/icra57147.2024.10610041](https://doi.org/10.1109/icra57147.2024.10610041) — Proceedings - IEEE International Conference on Robotics and Automation/Proceedings | novelty_check, references, related_work |
| Detecting Toxic Flow | Cartea et al. | 2023 | [arXiv:2312.05827](https://arxiv.org/abs/2312.05827) | novelty_check, proposal, references, related_work |
| Conformal Decision Theory: Safe Autonomous Decisions from Imperfect Predictions | Lekeufack et al. | 2023 | [arXiv:2310.05921](https://arxiv.org/abs/2310.05921) | novelty_check, proposal, references, related_work, review |
| Conformal PID Control for Time Series Prediction | Angelopoulos et al. | 2023 | [arXiv:2307.16895](https://arxiv.org/abs/2307.16895) | novelty_check, references, related_work |
| Deep Attentive Survival Analysis in Limit Order Books: Estimating Fill Probabilities with Convolutional-Transformers | Arroyo et al. | 2023 | [arXiv:2306.05479](https://arxiv.org/abs/2306.05479) | novelty_check, proposal, references, related_work |
| Robust Market Making: To Quote, or not To Quote | Wang et al. | 2023 | [doi:10.1145/3604237.3626858](https://doi.org/10.1145/3604237.3626858) — ACM International Conference on AI in Finance (ICAIF) | novelty_check, references, related_work |
| Conformal Inference for Online Prediction with Arbitrary Distribution Shifts | Gibbs et al. | 2022 | [arXiv:2208.08401](https://arxiv.org/abs/2208.08401) | novelty_check, references, related_work |
| Conformal Risk Control | Angelopoulos et al. | 2022 | [arXiv:2208.02814](https://arxiv.org/abs/2208.02814) | novelty_check, references, related_work |
| Achieving Risk Control in Online Learning Settings | Feldman et al. | 2022 | [arXiv:2205.09095](https://arxiv.org/abs/2205.09095) | novelty_check, references, related_work |
| Adaptive Conformal Inference Under Distribution Shift | Gibbs et al. | 2021 | [arXiv:2106.00170](https://arxiv.org/abs/2106.00170) | novelty_check, proposal, references, related_work |
| Conformalized Survival Analysis | Candès et al. | 2021 | [arXiv:2103.09763](https://arxiv.org/abs/2103.09763) | novelty_check, references, related_work |
| High-frequency trading in a limit order book | Avellaneda et al. | 2008 | [doi:10.1080/14697680701381228](https://doi.org/10.1080/14697680701381228) — Quantitative Finance | novelty_check, references, related_work |
| *(title not resolved by OpenAlex — see the citing file)* | | | [doi:10.1016/s0304-405x(02](https://doi.org/10.1016/s0304-405x(02) | novelty_check, references, related_work |
| *(title not resolved by OpenAlex — see the citing file)* | | | [doi:10.1016/0304-405x(85](https://doi.org/10.1016/0304-405x(85) | novelty_check, references, related_work |

## 7. More papers found while screening this idea

Papers that appear in the screening notes for this idea ([lob-conformal-quoting](../../02_screening/lob-conformal-quoting.md), [adverse-selection-conformal-quoting](../../02_screening/adverse-selection-conformal-quoting.md)) but not in the final folder. They include the
papers that killed earlier versions of the idea, and adjacent work. Use them for related-work sections and for
avoiding ideas that are already taken.

| Title | First author | Year | Link | Screening note |
|---|---|---|---|---|
| Conformal prediction for censored life history data | Mao | 2026 | [arXiv:2611.15724](https://arxiv.org/abs/2611.15724) | adverse-selection-conformal-quoting |
| Aggregate Calibration Can Mask Stress-State Undercoverage: Bounded-Memory Forecast Intervals under Recurrent Financial Stress | Han et al. | 2026 | [arXiv:2611.04223](https://arxiv.org/abs/2611.04223) | lob-conformal-quoting |
| Deep Learning of Robust Market Making under Regime-Switching Order Flow | Moret et al. | 2026 | [arXiv:2609.11614](https://arxiv.org/abs/2609.11614) | lob-conformal-quoting |
| Adaptive Multi-Scale Forecasting and Gate-Localized Conformal Prediction for Multivariate Nonstationary Time Series | Ma et al. | 2026 | [arXiv:2607.23165](https://arxiv.org/abs/2607.23165) | lob-conformal-quoting |
| Proxy-Reliance Control in Conformal Recalibration of One-Sided Value-at-Risk | Zhong | 2026 | [arXiv:2603.22569](https://arxiv.org/abs/2603.22569) | lob-conformal-quoting |
| Taming Tail Risk in Financial Markets: Conformal Calibration for Nonstationary Portfolio VaR | Schmitt | 2026 | [arXiv:2602.03903](https://arxiv.org/abs/2602.03903) | lob-conformal-quoting |
| Robust Market Making: To Quote, or not To Quote | Wang et al. | 2025 | [arXiv:2508.16588](https://arxiv.org/abs/2508.16588) | lob-conformal-quoting |
| Extending Deep Learning Models for Limit Order Books to Quantile Regression | Zhang et al. | 2019 | [arXiv:1906.04404](https://arxiv.org/abs/1906.04404) | lob-conformal-quoting |

## 8. Wider context

- Area landscapes (state of the art 2023–26, open problems quoted from papers, weaknesses, public data, gaps): [microstructure](../../00_landscape/microstructure.md), [stats_methods](../../00_landscape/stats_methods.md).
- Ideas near this one that were killed, with the killing papers: [02_screening/rejected.md](../../02_screening/rejected.md).
- How the whole search was run: [METHOD.md](../../METHOD.md); ranking: [03_selection/scores.md](../../03_selection/scores.md).

## 9. Tools for keeping the literature current

From the repo root: `python3 -I research_directions/tools/lit.py <cmd>` (no arguments prints help). It needs network
access to export.arxiv.org, api.openalex.org and api.crossref.org.
- `arxiv '<query>' sort=submittedDate max=20` for new arXiv papers on the core terms.
- `cites <arXiv id or DOI> n=25` for new papers citing the closest prior work (section 2); run monthly.
- `verify <id> ...` before adding any citation.
- The exact queries used so far are in the search-log tables of [novelty_check.md](novelty_check.md); re-run them in
  the month before submission.

## 10. Open checks before starting

Month-1 go/no-go: width of the fill bracket at δ ≤ 1 bps on BTC; Bybit fee tiers; ob500→ob200 depth change.
