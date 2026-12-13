# Review — 10 rashomon-capital-arbitrage

Reviewer 2 (fresh Phase 5 subagent, not the author). Venue reviewed for: **ACM ICAIF 2027** (alternative: KDD 2028 ADS). Date: 2026-12-13.

**No killing paper found.** One missed paper takes away G1's novelty entirely: **Fisher, Rudin & Dominici, JMLR 2019 (arXiv 1801.01489, verified), Proposition 7**. A second missed paper is a close conceptual neighbour: **Nendel & Streicher (arXiv 2303.08217, verified; to appear in J. Math. Econ. per the arXiv comment)**. Two further results are more serious than any novelty threat. First, the guarantees as specified are numerically vacuous (G1) or answer the wrong question (G3, G4). Second, the core "why this should work" argument gets the sign of the capital curve's curvature wrong.

## Summary
The proposal trains a pool of 500–2,000 PD models (scorecard, EBM, LightGBM, MLP) on Freddie Mac/Fannie Mae vintages. It keeps the models that are ε-close in out-of-time log loss and that pass an EBA-style validation battery (AUC, Jeffreys, PSI, monotonicity), and passes each one through grading, LRA calibration, floors and the Basel residential-mortgage formula. It then reports the min–max range of portfolio IRB capital (ρ). Four guarantees are layered on top:
- G1: an outer bracket under Hoeffding plus a union bound.
- G2: Wilks order statistics, a search certificate following Hays et al., and a strong-convexity ball for logistic scorecards.
- G3: a conformal "multiplicity buffer" across quarterly reference dates.
- G4: a rank test for capital cherry-picking.

The finance question is good and timely. The step-by-step ablation (raw PD → grading → LRA → floor → MoC) is the most valuable deliverable. The statistical wrapper is mostly prior art, mis-specified or too weak to inform.

## Novelty attack

### Search log (independent; phrasings differ from novelty_check.md)
| # | source | query | result |
|---|---|---|---|
| 1 | OpenAlex ≥2024 | underspecification probability of default models capital requirements variability equally accurate | 13 hits, 0 relevant |
| 2 | OpenAlex ≥2025 | model uncertainty IRB risk weights machine learning model selection range of RWA | Hibbeln et al. JFS 2026 (already cited); "Modelling IRB RWA: Looking Beyond Stress Tests" (Economic Notes 2025) and others off-target. No threat |
| 3 | arXiv API (worked today) | `all:rashomon AND (credit OR capital OR bank)`, by date | 4 hits: 2603.11750, 2101.00352 (cited), 2510.12734, 2507.03884. No threat |
| 4 | arXiv API | `("model multiplicity" OR "predictive multiplicity" OR "rashomon set") AND (conformal OR certif* OR guarantee OR "hypothesis test")`, by date | 20 hits, newest 2611.33375. No aggregate-capital or certified-range paper. (Re-runs the author's failed query 7) |
| 5 | arXiv API | `("model risk" OR "model selection") AND ("risk-weighted assets" OR "regulatory capital" OR "internal ratings")` | **Nendel & Streicher 2303.08217** (missed; see below), Baviera 2010.08028 (cited) |
| 6 | Semantic Scholar | range of regulatory capital across equally accurate ML credit models | HTTP 429 (not run) |
| 7 | WebSearch | Rashomon set probability of default IRB capital requirement range equally accurate models supervisor 2026 | EBA staff papers (PD floor rationale; estimation risk and the IRB formula). No Rashomon × capital paper |
| 8 | WebSearch | "model multiplicity" "risk-weighted assets" OR "capital requirements" ML credit scoring arbitrage | 2603.11750, the Ganesh et al. SoK, Alonso-Robisco & Carbó. No threat |
| 9 | WebSearch | test for cherry-picked model selection, permutation/rank p-value, declared hyperparameter distribution, Rashomon 2026 | Chou et al. 2611.07378 (cited); X-hacking (cited); 2608.26205 (selection-aware permutation; snippet only, [unverified]). No G4 precedent in finance |
| 10 | WebSearch | bounding aggregate statistic over Rashomon set, finite-sample guarantee, "set of good models" | **Fisher, Rudin & Dominici 1801.01489** (missed; see below) |
| 11 | lit.py text 1801.01489 | regex on "empirical Rashomon set / finite-sample / Hoeffding" | confirmed Proposition 7 and Theorem 4 (below) |
| 12 | WebFetch | MDPI page of Mathale & Moloi (Risks 14(12):300) | confirmed: Standard *Sample* (250k loans), 2016–2020 vintages, 14+1 models, "does not implement regulatory probability of default, expected credit loss, or capital", envelope "not a confidence or prediction interval". Their future work proposes declaring the comparison set in advance and repeating fits to capture development uncertainty, which is a step toward this proposal |
| 13 | lit.py cites | forward citations of 2512.23943, 10.3390/risks14120300, 1801.01489 | OpenAlex returned malformed JSON or hung (not run). The author's own traversal (1 day old) found 2 and 0 citers respectively |

Sources used: OpenAlex, the arXiv API, Semantic Scholar (failed), WebSearch, WebFetch (arXiv and MDPI), and lit.py full text. Last-6-months coverage comes from rows 3–4 (sorted by date, newest Nov 2026) and row 12.

### Findings
- **G1 is prior art: Fisher, Rudin & Dominici, "All Models are Wrong, but Many are Useful…", JMLR 20(177), 2019 (arXiv 1801.01489, verified).**
  - Their Proposition 7 ("Finite sample CIs from Rashomon sets") does what G1 does. For an arbitrary model characteristic φ, it inflates the empirical Rashomon set to ε′ = ε + 2B_ref·√(log(2/δ)/(2n)) and takes the min/max of φ over it, giving an outer CI on the population Rashomon range. Capital K(·; P_t) is one such φ. Theorem 4 is the variable-importance version of the same outer bound.
  - Their construction needs **no union bound over the pool**. Hoeffding is applied only to f_ref and the (fixed, population) extremiser, giving log(2/δ) instead of log(2|𝓜|/δ). So the proposal's G1 is both unoriginal and looser than the 2019 version.
  - The authors themselves note that the resulting widths are "impractically large", which matches my calculation below.
  - The paper is not cited anywhere in proposal.md, related_work.md or novelty_check.md. It must be cited, and G1 must be presented as an application of it.
- **Missed neighbour: Nendel & Streicher, "An axiomatic approach to default risk and model uncertainty in rating systems" (arXiv 2303.08217, verified; arXiv comment: to appear in J. Math. Econ.).** It defines worst-case PDs over a set of models and studies how these and the margin of conservatism affect CRR risk-weighted assets. That is the theoretical "sup over a model set → RWA" object. It is axiomatic, with no ML, no data and no validation battery, so it does not kill the idea. But the claim that the paper gives "the first computable version of the choice set" must be positioned against it, and the claim "no supervisory tool exists to price it" softened.
- **Remaining delta after these two papers:** (i) the *empirical* ablation of how much ML multiplicity survives an actual IRB pipeline on public loan-level data, and (ii) the validation battery as a constraint. Both are genuine. The guarantees add almost nothing new: G1 comes from Fisher et al., G2-Wilks is textbook, G2-search comes from Hays et al., G3 is split conformal, and G4 is a rank test. I agree with "NOVEL, medium" for the empirical question. **For the methodology, novelty is low.**

## Evaluation attack (with a correctness check of G1–G4)

### G1: correct in form, vacuous in magnitude
I recomputed r_n = B·√(log(2|𝓜|/δ₁)/(2n)) with p_min = 0.05% (the proposal's own PD floor), so B = log(1/p_min) ≈ 7.6.

| n | m | δ₁ | r_n | 2r_n |
|---|---|---|---|---|
| 10⁵ | 2,000 | 0.05 | 0.057 nats | 0.114 nats |
| 10⁶ | 2,000 | 0.05 | 0.018 nats | 0.036 nats |

The reference log loss is about −p log p − (1−p) log(1−p): 0.031 nats at a 0.5% default rate and 0.056 at 1%. (Mathale & Moloi report a 0.35% 12-month distress incidence.) The ε grid is {0.1%, …, 2%} of the reference log loss, i.e. ≈ 3·10⁻⁵ to 1·10⁻³ nats.

- **The inflation 2r_n exceeds ε by two to three orders of magnitude, and exceeds the *entire* log loss of the base-rate model.** R̂⁺ therefore contains every model in the pool, including a constant predictor, so the "certified" range is simply the pool's range.
- Bernstein does not rescue it. The range term of an empirical-Bernstein bound on the paired difference is ≈ 7·(2B)·log(·)/(3n) ≈ 4·10⁻³ at n = 10⁵, still ~4× the largest ε.
- There is no matching inner bracket (R̂⁻ is empty at these scales), so G1 cannot show the range is *large*, only that it is at most something huge.

The proposal lists "brackets too wide" as a risk, but it is not a risk: it is the default outcome under the stated ε grid.

Further G1 problems:
- **The ε grid is below statistical resolution in general.** With ~350–1,000 defaults per validation vintage, the SE of an AUC difference is ≈ 0.005–0.01, so "δ_AUC = 0.005" and ε = 0.1% select models largely on noise.
- **Conditional independence given "the" factor requires a one-factor world.** US mortgage defaults load on regional house-price factors (state/MSA), so losses within a vintage are not conditionally independent given one national factor, and the Hoeffding step fails as stated. In any case, a loss "conditional on that vintage's factor draw" is a strange population estimand for a supervisor.
- **f_ref must be fixed outside the pool or covered by the bound.** The proposal never says how f_ref is chosen. If it is the empirical best in the pool, the admission threshold depends on the holdout. That is harmless for G1 under the union bound, but it breaks the i.i.d.-given-admission premise of G2-Wilks.

**Fix:** either (a) drop the population estimand and define the target as the *empirical* validated Rashomon set that a supervisor actually sees (honest and simple), or (b) use Fisher et al.'s Prop. 7 (no union bound), choose ε on the scale of statistical resolution (e.g. ε ≥ 2·SE of the paired log-loss difference), and report outer *and* inner ranges as a function of ε.

### G2
- **Wilks.** The statement P(F(K_(j)) > q) = BinomCDF(j−1; m′, q) is correct for i.i.d. draws conditional on admission. Ties make it conservative. The two conditions above apply: f_ref must be fixed, and V must be applied with data-independent thresholds. It only speaks about quantiles q ≳ 3/m′, not the infimum, so "how low can a bank go" is answered only for searches up to roughly m′/3 draws. State it that way.
- **Strong-convexity ball. This is incorrect as stated.** λ-strong convexity holds for the *regularised training* objective, but R* is defined by *unregularised out-of-time* log loss on a different vintage, which is not λ-strongly convex. The ε-ball radius √(2ε/λ) does not bound the Rashomon set as defined. Also, K(β) through hard grading is piecewise constant (not Lipschitz), and the soft-binned surrogate certifies a different functional from the one banks compute. Either restate both sets on the same objective and give a separate bound for the surrogate gap, or drop this bullet.
- **Search certificate.** Borrowed from Hays et al. (ICLR 2026). Fine, but credit it as theirs.

### G3: valid in a narrow sense, unmotivated, and weak at the actual T
- **Correctness.** Split conformal needs exchangeability of the *scores actually used*, ρ̂⁺_t, not of ρ_t as the Proposition states. Given that and the G1 event at T+1, ρ_{T+1} ≤ ρ̂⁺_{T+1} ≤ b̂, so the 1 − α − δ₁ claim follows. That is a minor fix. But because G1 is vacuous, ρ̂⁺_t is essentially the pool range, so b̂ is a quantile of pool ranges, not of certified ranges.
- **Why forecast what you can compute?** At date T+1 the bank (or supervisor) has the development data, the validation vintage and the portfolio P_{T+1}, and can compute the range directly. G1 already gives a 1 − δ₁ statement at that date with *no* exchangeability across time. A conformal buffer learned from *past dates of the same issuer's portfolio* only makes sense as a flat supervisory add-on for banks that do not run the search. But the guarantee does not transfer to *another bank's* portfolio, which is the only place such an add-on would be used. A reviewer will ask this immediately.
- **T is too small for a useful guarantee.**
  - The compute and timeline sections plan ~20 reference dates (the proposal elsewhere says T ≈ 80–100; reconcile this).
  - With T = 20 and α = 0.1, the coverage conditional on the calibration set is Beta(19, 2): mean 0.905, SD 0.063, P(coverage < 0.8) ≈ 7%.
  - On non-overlapping annual blocks (the proposal's own fix for serial dependence), T ≈ 20 at most.
- **The ACI bound is vacuous at this T.** (max(α₁, 1−α₁) + γ)/(γT) = 0.95 at T = 20 and γ = 0.05; 0.22 at T = 88 and γ = 0.05; >2 for γ = 0.005. Calling ACI "honest" coverage is misleading when the long-run error bound exceeds 20 percentage points.
- **Weighted conformal.** Barber et al.'s gap is a TV distance that cannot be checked from data. Report it as a heuristic.

### G4: the size statement is exact, but against the wrong null
- **Correctness.** p = (1 + #{K_j ≤ K_b})/(m + 1) is super-uniform under exchangeability, and with ties it is conservative. The power formula 1 − (1−α)^B is correct for best-of-B with m → ∞ (0.64 at B = 20).
- **H₀ "a uniformly random draw from Π" is not what an honest bank does.** An honest bank picks the best-AUC or best-calibrated admitted model. Because the capital function is **concave** in PD (next section), better discrimination (more spread in grade PDs) mechanically *lowers* capital through Jensen. So an honest accuracy-maximising bank is systematically low-capital and **G4 will reject honest selection**.
- **Fix:** make H₀ "selected by the *declared* rule S from B draws of Π". The supervisor simulates S itself (draw B, apply S, record capital) to build the null distribution. Size stays exact under the declared rule, and the alternative becomes "selection on capital beyond S".
- **The supervisor needs the bank's data and code to sample Π**, so this is a model-approval-time tool. Say so.

### A factual error in the core argument
"Capital is convex in PD over the relevant range" is **false** for the residential-mortgage formula (R = 0.15). I computed K″(PD) numerically and it is negative everywhere from 0.05% to 20%: −8,600 at 0.05%, −287 at 1%, −6.5 at 20%.
- Example: pooling 1% gives K = 0.1003; splitting the same loans 50/50 into 0.5%/1.5% gives 0.0965.
- So re-sorting loans across grades at fixed average PD *lowers* capital, and the sign follows discrimination. This is the Fraisse & Laporte mechanism.
- The qualitative point (rank differences change K) survives, but the argument must be rewritten. It also implies ρ is partly explained by AUC differences inside the Rashomon set. **Report ρ conditional on AUC** (or regress K on AUC within R*) to separate "arbitrary choice" from "better model".

### Other evaluation issues
- **Output floor.** Under Basel III, aggregate IRB RWA cannot fall below 72.5% of standardised RWA. For low-LTV mortgages, IRB RWA is often well below SA. If the floor binds, ρ has *no* capital effect at the bank level. Report ρ before and after the floor, with SA RWA computed from LTV.
- **The PD floor is jurisdiction-specific.** The proposal uses 0.05% (Basel final). An EBA staff paper (search snippet only, [unverified]) quotes 0.03% under CRR. Make it a parameter.
- **Portfolio realism.** IRB PD models score the *outstanding* book with behavioural data. The proposal uses origination features only and a reference "portfolio at t" of unspecified composition. Define P_t as the performing stock at t, add at least current LTV, delinquency history and loan age, and say which features are point-in-time at t.
- **Label timing.** For validation vintage t−1y, loans originated late in t−1y have 12-month outcomes only after t. Use performance windows that end ≤ t, e.g. snapshot loans at t−1y and observe 12 months, rather than origination vintages.
- **Pipeline degrees of freedom.** The grade count K, master-scale boundaries, the LRA window and the MoC are themselves choices that move capital, possibly by more than model choice. Include them in Π, or vary them as a separate "pipeline multiplicity" arm. Otherwise the ablation attributes to "ML multiplicity" what may be grading arbitrariness.
- **Multiple testing.** Holm over dataset × ε is declared, but the headline ρ is a max-minus-min, an extreme statistic. A paired bootstrap over loans does not resample the search. Bootstrap the whole pipeline (resample loans *and* redraw the pool) on at least one date.
- **Baselines.** The Baviera add-on and bootstrap MoC are fine. Add (v) the simple rule "hold the capital of the median admitted model + k·IQR" and (vi) an ensemble/averaged PD model (the Hibbeln et al. fix), which removes multiplicity by construction and is the obvious practitioner answer.

## Feasibility attack
- **Freddie Mac: the access path in the proposal is out of date, but the data are available.** On 2026-12-13, `freddiemac.embs.com` returns **NXDOMAIN** (curl exit 6). The domain is retired, not merely "timing out". The landing page (HTTP 200) now says to register and sign in to **Clarity Data Intelligence**, with downloads at `claritydownload.fmapps.freddiemac.com/CRT/` (HTTP 401, i.e. login required, live). Coverage is about 56M loans originated 1999-01-01 to 2026-06-30, with performance through 2026-06-30. Academic use is free; commercial redistribution needs a licence. Update the data table.
- **Fannie Mae.** The Data Dynamics portal returns HTTP 200. The capitalmarkets page returns 403 to curl, as the proposal reports. Fine.
- **Sample vs full dataset.** Mathale & Moloi used the 250k-loan *Sample*. The proposal's n ≈ 10⁵ per vintage requires the full Standard dataset: tens of GB, as stated, and doable.
- **Compute is fine at 20 dates.** At T ≈ 80–100 (needed for the G3 story), 2,000 fits × 90 dates ≈ 180k LightGBM fits on 1–2M loans each. At 30 s each that is ~60 CPU-days on a laptop. Cut to annual dates or m = 500.
- **Theory load.** It is elementary, but the proposal contains three errors a statistics reviewer will catch: the G2 strong-convexity mismatch, exchangeability of ρ vs ρ̂⁺, and convexity of K. The fixes are within the profile.
- **Domain realism.** The researcher's bank risk internship helps. US agency mortgages are not an IRB book, but this is acceptable for ICAIF if framed as "the Basel formula on a public portfolio".
- **Timeline.** M2 first result is credible. ICAIF 2027 (~Aug 2027) is realistic *if* the guarantee layer is simplified.

## Score & recommendation
**Score: 4/10 — Weak reject** (ICAIF 2027, as proposed). With the changes below I would score it 6/10, a weak accept at ICAIF; it would be borderline at KDD ADS.
- **Strengths:** a real, regulator-relevant question; public data verified available (via Clarity, not the old portal); a cheap first result; an informative ablation; both outcomes publishable.
- **Weaknesses:**
  - G1 duplicates Fisher et al. (2019, uncited) and is numerically vacuous at the proposed ε.
  - The G2 linear bound is mis-stated.
  - G3 answers a question nobody asks, and its guarantee is weak at T ≈ 20.
  - G4's null flags honest accuracy-driven selection.
  - The convexity premise is wrong.
  - The output floor and pipeline degrees of freedom are ignored.
  - Nendel & Streicher is missed.

## Required changes
1. **Rebuild the guarantee layer around what is true and useful.**
   - Credit Fisher–Rudin–Dominici Prop. 7 for G1 and drop the union bound.
   - Choose ε at statistical resolution, or redefine the estimand as the empirical validated set.
   - Report outer and inner ranges vs ε, and show the r_n-vs-ε numbers.
   - Fix or drop the G2 strong-convexity claim.
   - Reframe G3 as a cross-*portfolio* supervisory add-on (e.g. calibrated on Freddie, tested on Fannie and Home Credit), or demote it to a secondary result, and state the Beta-coverage spread at the real T.
2. **Fix the economics.**
   - Correct the concavity argument.
   - Report ρ conditional on AUC (arbitrary choice vs better model).
   - Add the Basel output floor and SA RWA.
   - Use a point-in-time performing book with behavioural features and label windows ending ≤ t.
   - Treat grading, master-scale and LRA choices as a separate multiplicity arm.
3. **Redefine G4's null** as "selected by the declared rule S", with S simulated by the supervisor. Show size under honest best-AUC selection (which the current test would reject), power against capital-targeting selection, and add the ensemble-PD baseline. Also update related work (Fisher et al. 2019; Nendel & Streicher) and the Freddie Mac access path (Clarity; embs.com is NXDOMAIN).

## Author response

*Lead (2026-12-13):* No point-by-point revision was made. In Phase 6 this direction was re-scored at 21.5/37.5 after this review and was **not selected** for the final 10 (see `research_directions/03_selection/scores.md`). The reviewer's points are accepted as the main reasons; the folder was moved to `02_screening/dropped_deep_dives/` and kept as a record.
