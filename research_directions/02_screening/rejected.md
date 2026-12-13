# Rejected ideas

Every killed idea, the paper(s) that killed it, and why. Paper IDs were confirmed with `tools/lit.py verify` by the
screening agents; details and links are in each `<slug>.md` screening note in this folder.

## Rejected on sight at generation (Phase 2, "apply X to Y")
| Idea | Reason |
|---|---|
| TSFM for realized volatility (GM-F6 as stated) | Model-swap with no insight; also covered by doi:10.1016/j.finr.2026.100199. |
| LLM option-strategy agent (G-DV-7) | New agent framework; area saturated (llm_agents.md). |
| LLM-written stress narratives (GM-G7) | Evaluation design unclear; uses the LLM-agent quota for little insight. |
| Auction design robust to LLM bidders (GM-J8) | Mechanism-design theory beyond the solo/undergrad profile for 2027. |
| GNN for supply-chain momentum | Pure model application; no insight beyond existing work. |

## Phase 3 — TAKEN
| Slug | Killing paper(s) | Reason |
|---|---|---|
| firm-reidentification-attack | AlphaLeak, ICAIF'26, doi:10.1145/3858063.3858725; arXiv 2511.15364; arXiv 2612.05165 | Already shows LLMs name the issuer on 71% of masked rows (99.8% with retrieval) and recover identity from numeric profiles. The certified-anonymization residual is low–medium novelty and off-profile. |
| anytime-valid-es-backtest | E-backtesting, Management Science, doi:10.1287/mnsc.2023.01659 (arXiv 2209.00991); arXiv 2610.17681; doi:10.3390/math14152847 | ES e-backtest and ES-only e-process both exist; conformal joint VaR–ES calibration published. |
| credit-fairness-partial-id | Rambachan, Coston & Kennedy, REStat 2026, doi:10.1162/rest.a.1815; Coston et al., ICML'21, arXiv 2101.00352; arXiv 2611.12713 (NeurIPS'26) | Partial-identification fairness bounds under selective labels in credit are done. Residual (two-sided missingness HMDA×GSE) is novel but needs graduate econometrics — infeasible for the profile. |
| tail-faithful-scenario-bench | Sit, ICAIF'26, doi:10.1145/3858063.3858873; doi:10.21203/rs.3.rs-11498528/v1 | Tail-dependence diagnostic for GAN/diffusion/copula generators linked to ES understatement already published. |
| lob-gen-interventional | LOB-Impact, arXiv 2610.27100 (ICAIF'26); "Interventional Evaluation of a Generative LOB Model", doi:10.1145/3858063.3858820; arXiv 2612.11367; arXiv 2608.19227 | Interventional impact tests of generative LOB models exist, with an open harness. |
| differentiable-backtester-apg | IJCNN 2026, doi:10.1109/ijcnn69854.2026.11729518; JRFM 2026, doi:10.3390/jrfm19110855; arXiv 2112.02944; EIIE arXiv 1706.10059 | Direct policy optimisation through the backtest vs RL is established (back to Moody & Saffell 2001). |
| llm-monoculture-event-study | He 2026, "When ChatGPT Stops Talking", doi:10.2139/ssrn.6350140; AIDA, arXiv 2611.01656 | Multi-outage identification of LLM-induced correlated retail trading already done; AIDA covers address-level outages. |

## Phase 3 — INCREMENTAL, not carried forward
| Slug | Closest / killing paper(s) | Why not sharpened further |
|---|---|---|
| tsfm-membership-inference | arXiv 2611.35071; arXiv 2605.26161 (TSFMAudit); arXiv 2609.20554 | Loss-based membership gaps for TSFMs already measured (<5%); finance testbed would be medium at best. |
| tsfm-cutoff-live-bench | doi:10.1016/j.finr.2026.100199; arXiv 2608.17299 (LiveHouse-TS); arXiv 2512.20761 (TS-Arena, KDD'26) | Post-release evaluation exists; the statistical-resolution angle overlaps `agent-eval-power` / `seed-mcs` sharpened versions, which carry it. |
| staggered-cutoff-did | arXiv 2608.02985 (TMLR'26 RD/DiD leakage estimators); arXiv 2603.11838; arXiv 2612.03106 | Estimators exist; folded as a tool into the sharpened `multilingual-lookahead-audit`. |
| equal-budget-multiagent | arXiv 2607.10286 (TradeLens, Findings EMNLP'26); arXiv 2604.02460 | Sharpened version possible but LLM-agent quota (≤2) reserved for stronger ideas. |
| llm-call-cascade | arXiv 2609.30705; arXiv 2606.07392 | Generic cascades with regret bounds exist; LLM-agent quota. |
| llm-signal-plus-classical | arXiv 2605.16895; arXiv 2609.00187 (ICAIF'26) | Medium-low; LLM-agent quota. |
| retrain-trigger-drift | ICAIF'26 doi:10.1145/3858063.3858710; arXiv 2512.23596; arXiv 2608.30502 | Window selection with guarantees done; residual is low novelty. |
| countries-as-environments | Hellum, Pedersen & Rønn-Nielsen, doi:10.2139/ssrn.4620157; doi:10.1093/rapstu/raaf005; doi:10.1016/j.econlet.2025.112641 | Global-vs-local cross-country transfer already studied; stock-level data needs WRDS. |
| analogue-context-tsfm | arXiv 2511.09754 (History Rhymes); doi:10.3905/jpm.2025.1.798; arXiv 2606.04135 (SARAF, KDD'26) | Regime-analogue retrieval for forecasting exists; residual benchmark is medium-low. |
| online-fdr-factor-discovery-oosp | arXiv 2609.27051; arXiv 2611.03384 (ICAIF'26); arXiv 2611.14539; arXiv 2209.13623 | Anytime-valid FDR referees for factor miners exist; post-publication decay is weak ground truth. |
| network-reconstruction-uq | Gandy & Veraart, doi:10.1287/mnsc.2016.2546; arXiv 2410.07222; ICAIF'26 doi:10.1145/3858063.3858892 | General idea taken for classical contagion; residual low. |
| ppi-text-panels | arXiv 2612.02996; arXiv 2610.09601 | Theory for AI-generated covariates in clustered panels just appeared; empirical residual needs [WRDS] for publication-grade panels. |
| generator-memorization | arXiv 2512.21791; arXiv 2605.26161; arXiv 2611.35071 | Merged into sharpened `fidelity-metric-meta-eval` as one degradation. |
| sim2real-posterior-randomization | ICAIF'25 arXiv 2510.22206; arXiv 2106.10024; BayesSim arXiv 1906.01728 | Deferred as a follow-on to `sbi-misspecified-abm`. |
| lob-sae-interpretability | arXiv 2610.28753 (ICAIF'26, names SAEs as future work); arXiv 2611.18599 | High scoop risk from the originating group. |
| lob-ope-execution | arXiv 2609.13597; arXiv 2409.06514 | Sharp bounds version is theory-heavy for the profile; scoop risk. |
| dfl-constraint-gradients | arXiv 2307.16304; arXiv 2602.03461 (NeurIPS'26); arXiv 2612.02021 | Fixes exist; portfolio DFL crowded in 2026. |
| cost-turnover-dfl | arXiv 2512.11273 (IPMO); Jensen–Kelly–Malamud–Pedersen RFS 2026 doi:10.1093/rfs/hhag022; arXiv 2605.01176 | Cost-aware ML portfolios published in RFS; sharpened capacity version needs [WRDS]. |
| online-regime-dfl | arXiv 2505.13564; ReCAP KDD'26 doi:10.1145/3770855.3817620; NeurIPS'25 doi:10.52202/085713-2762 | Regime-gated continual portfolio learning exists. |
| no-trade-band-offline-hedging | arXiv 2603.29994; ICAIF'26 doi:10.1145/3858063.3858697 (FNUG); doi:10.1145/3858063.3858769 | Merged as a method arm into sharpened `hedging-reality-check`. |
| iv-transfer-illiquid | HyperIV (ICML'25, PMLR v267; doi:10.2139/ssrn.5078198); arXiv 2609.22893; arXiv 2512.11731 | Cross-asset IV generalisation already claimed; crypto data depth unverified. |
| ma-temporal-link-prediction | arXiv 2404.07298 (TDIN); Li et al. ICAIF'21 | Method close to taken; benchmark idea folded into `edgar-supply-chain-graph` as a second task. |
| vintage-text-nowcast | arXiv 2611.21554; Adämmer et al. arXiv 2302.13999 (IJF 2025) | Core taken in Nov 2026. |
| polymarket-manipulation | doi:10.2139/ssrn.5714122; arXiv 2605.00493; doi:10.51685/jqd.2026.011 | Crowded 2026 surveillance wave; comment-history data availability unverified. |

## Phase 3b (re-screening of sharpened ideas) and Phase 5 (review) kills
*(appended below as they happen)*

### Phase 3b — sharpened ideas that stayed INCREMENTAL or were deprioritised
| Slug | Closest / killing paper(s) | Reason |
|---|---|---|
| fidelity-metric-critique | STEB, arXiv 2505.21160; arXiv 2608.20842 | STEB already tests 41 time-series metrics against 13 graded degradations incl. training-copy ("segment leaking"); remaining delta (link to decision error) is medium-low. |
| consistent-abstain-loss-lob | arXiv 2502.19522; arXiv 2310.14772 (ALT'24); TLOB arXiv 2502.15757; ICAIF'21 doi:10.1145/3490354.3494379 | The headline claim was wrong: with costs linear in the move, regression + cost threshold is already consistent; the inconsistency of 3-class labels is a small observation. |
| survivorship-conformal-fundamentals | Forma arXiv 2608.11327; Lei & Candès doi:10.1111/rssb.12445; arXiv 2604.00504 | The fix is standard reweighted conformal for missing outcomes; delisted firms' future fundamentals do not exist. |
| amm-fee-ope (NOVEL, dropped at selection) | arXiv 2607.10960; arXiv 2607.08525 | Feasibility 2.5: dynamic-fee counterfactuals are weakly identified and Uniswap v4 hook volume is unverified. |
| pooled-episode-regime-conformal (NOVEL-borderline, dropped) | arXiv 2611.04223; Kandinsky CP arXiv 2502.17264 (ICML'25) | Two of three novelty claims fell (soft groups covered; lower bound a special case of Barber et al. 2020); premise weak because major crises are synchronous across markets. |
| tfm-reject-inference (NOVEL-borderline, dropped) | arXiv 2505.20003; arXiv 2407.13009 | Mechanism does not hold: TabPFN/TabICL context rows need labels, so rejects cannot be placed in context; remaining routes are incremental. |

### Phase 4/5 — deep dives dropped
| Slug | Killing paper(s) | Reason |
|---|---|---|
| arb-free-conformal-iv (deep dive 09) | Herlau & Herlau, "Arbitrage-Free Conformal Prediction Sets and Scenarios for Option Surfaces", ACM ICAIF 2026, doi:10.1145/3858063.3858754 (verified) | TAKEN: projects forecasts onto the no-arbitrage set, restricts the conformal ball to it, proves coverage, uses ACI on SPX. Remaining delta (bid–ask-consistent targets, partial strike observation) is low–medium; free bid/ask history only from ~Dec 2024 (Deribit). Deep-dive score 22.0/37.5. Folder kept in `dropped_deep_dives/`. |
| pit-twin-firm-similarity (03) | Brini arXiv 2611.14325; He arXiv 2611.33458; Gawronsky & Huang arXiv 2608.29669 | Not killed, but narrowed (Brini already measures a vintage look-ahead premium on similarity); d = 0 identification error; Phase 6 23.5/37.5, first reserve. |
| conformal-fdr-stock-selection (04) | Feldman et al. arXiv 2205.09095; arXiv 2612.14185 | Review 3/10: method reduces to a trailing hit-rate gate; Phase 6 22.0. |
| factor-zoo-concept-probes (06) | KAPM arXiv 2611.41373; LDFM arXiv 2402.06635; Chen–Lopez-Lira–Zimmermann arXiv 2212.10317 | Review 4/10: circular T1, non-null placebos, needs WRDS; Phase 6 19.5. |
| rashomon-capital-arbitrage (10) | Fisher, Rudin & Dominici arXiv 1801.01489 (JMLR 2019); Nendel & Streicher arXiv 2303.08217 | Review 4/10: G1 vacuous and not new; capital is concave in PD; Phase 6 21.5. |
| llm-sim-leakage-protocol (14) | arXiv 2611.22177, 2610.39939, 2603.17692, 2610.18602 | Review 5/10: novelty medium-low; label-swap confounded; overlaps 15; Phase 6 23.5. |
| agent-eval-power-audit (17) | Chowdhury & Sadat SSRN doi:10.2139/ssrn.7729500; Hardy et al. arXiv 2610.00651 | Review 4/10: noise-band audit pre-empted; logs too thin; Phase 6 22.5. |
| ncl-llm-forecasters (18) | Stratified Policies arXiv 2611.23154; MoDA arXiv 2609.14896 | Review 4/10: core theory wrong as written; compute 3–5× under; Phase 6 20.0. |
| probe-order-collusion-test (19) | Arslan et al. arXiv 2609.35402; Tran & Yu arXiv 2610.28787 | Review 4/10: probe not identified for quote-watching rivals; wrong null; Phase 6 20.5. |
| report-judge-validity (16) | Karvetski et al. arXiv 2606.30987; arXiv 2607.18867 | Selected in Phase 6, then dropped after author revision: novelty medium-low (LLM-scored rationale quality already validated against outcomes), leaky-judge arm only exploratory; 21.5/37.5. Replaced by 03. |
