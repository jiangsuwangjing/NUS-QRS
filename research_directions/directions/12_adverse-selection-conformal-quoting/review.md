# Phase 5 review: 12 adverse-selection-conformal-quoting (Reviewer 2, ICAIF 2027)

Reviewer: a fresh Phase 5 subagent that did not write the proposal. Date: 2026-12-13.
Files reviewed: proposal.md, related_work.md, novelty_check.md.

**No killing paper found.** Nothing I could find controls per-fill markout for quoting with a distribution-free guarantee. The theory, however, is a stated corollary of CDT (2310.05921) and of the boundary-action argument in 2605.14953. So the paper has to stand on its formulation and its empirics, and on both fronts the plan has problems that can be fixed but are serious.

## Summary
The proposal targets "average markout per fill ≤ α". It rewrites this as the per-quote loss ℓ = F·(A − α), which is always observed because an unfilled quote has loss 0. It then runs an unprojected CDT/ACI multiplier λ over a forecaster-driven quoting rule. Posting no quote is the safe boundary action once λ ≥ λ_max. The guarantee is made queue-robust by using a trade-through/touch bracket (F^L ≤ F ≤ F^U) on the replayed fills. The resulting bound is Σ F(A − α) ≤ (λ_max − λ_1)/η + (2d+1)B. The empirical part has three pieces:
- a fills-versus-toxicity frontier on free Bybit L2 data for 2023–26;
- a queue-sensitivity study;
- a forecaster training-regime study (T1 own fills / T2 IPW / T3 full tape), measuring the cost of fill selection.

### Check of the claimed guarantee (done carefully, as asked)
**The algebra is correct.** Let τ be the last step with λ_τ < λ_max. Every quote after τ is ∅, so its loss is 0. The only increments still able to raise λ are the d+1 losses ℓ_{τ−d}, …, ℓ_τ, each at most B. Hence λ_{T+1} < λ_max + (d+1)ηB. Telescoping gives Σ_{t≤T−d} ℓ^U_t = (λ_{T+1} − λ_1)/η, and the d losses still pending add at most dB. The stated bound follows. Only the **upper** bound ℓ ≤ B is used.

The guarantee is nonetheless weaker, and in places mis-stated, compared with how the pitch sells it:
1. **It covers clipped markouts, not markouts.** A is clipped to [−B₀, B₀], so the bound holds for Σ F(min(A, B₀) − α). The upper clip removes exactly the tail toxicity (crash fills) that a toxicity budget exists for. "Holds for any price path" is true only for the clipped quantity. Clipping from below is harmless and could be dropped, since the proof never uses a lower bound. An upper clip is unavoidable in this argument, so the claim must be restated as a bound on clipped markout, plus a separate empirical tail report.
2. **It is one cumulative budget, with no window.** λ is unprojected, so a long benign stretch drives λ far negative and "banks" credit. That credit can later be spent on a long toxic stretch while the cumulative bound still holds. A desk's budget is per day or per rolling window. The proposal's own metric ("frequency of daily violations") is therefore **not** guaranteed.
3. **Design bug: λ < −1 rewards toxicity.** The policy maximises q̂[(s/2 + δ·tick) − (1+λ)â]. When λ < −1, the sign of â flips and the rule *prefers* high-markout offsets. The unprojected update can reach this region. Fix: project from below, λ_{t+1} = max(λ_t + ηℓ, λ_min) with λ_min ≥ −1 (or 0). Lower projection only makes λ larger, so Σηℓ ≤ λ_{T+1} − λ_1 still holds and **validity is preserved**. It also limits banking.
4. **The slack is not O(1/N) in practice at the horizons proposed.** With Δ = 1 s and h = 30 s, d = 31. With B ≈ B₀ + α ≈ 52 bps, (2d+1)B ≈ 3,300 bp-fills. That slack is spread over N_T fills: a day with 2,000 fills already adds about 1.6 bps, which is as large as α itself. The term (λ_max − λ_1)/η also trades off against responsiveness. The paper must report the realised slack per evaluation window, not just "≤ α + O(1/N)".
5. **The guarantee is not distinctive.** *Any* base policy wrapped in a kill switch has the same guarantee: quote by any rule, and stop for good once Σℓ^U exceeds a budget C. Practitioner "markout gating" already works this way (for example the non-peer-reviewed "Adverse-Selection Markout Gating Playbook", velobot-wiki.pages.dev, 2026, not an academic citation). So validity is not a contribution versus that baseline, and the entire paper rests on efficiency at matched toxicity. The proposal half-admits this ("guarantee itself cannot fail"). The evaluation does not yet include the baselines that would show it.
6. **Validity in replay depends on F^L really being a certain fill.** When A ≤ α, ℓ^U uses F^L. If F^L = 1 but the true F = 0, then ℓ^U < ℓ and the bound breaks. The trade-through rule needs:
   - correct alignment of book and trade timestamps relative to the posting time t (latency);
   - a check that Bybit trades flagged `RPI` do not break price-priority reasoning. I confirmed today that the public trade CSV has an `RPI` column. Bybit's docs describe a separate RPI order book in which RPI quantity is matchable only by retail takers.

   The simplest fully safe variant is ℓ^U = F^U·(A − α)⁺. It is more conservative, but it never needs F^L.

## Novelty attack (search log + findings)
| # | Source | Query / action | Result |
|---|---|---|---|
| R1 | WebSearch | online conformal control market maker quote spread markout budget guarantee arXiv 2026 | Found **2611.06159** (Cesa-Bianchi et al., Nov 2026, regret for market making with persistent orders, with exposure/budget terms). Verified and abstract read: adversarial regret, no markout or risk budget, no data. Not a killer. |
| R2 | WebSearch | "adverse selection" limit order "risk control" distribution-free guarantee quoting crypto perpetual | 2502.18625 (live Binance perp fill and adverse-selection study, title seen only, [unverified]) and 2508.20225 (already known). No guarantee papers. |
| R3 | WebSearch | "Conformal Decision Theory" market making OR "limit order" OR execution 2026 | Found **2610.09691** (Vischi et al., Oct 2026, online MM regret under LOB feedback). Verified and abstract read: regret only, no risk constraint, no data. 2511.01032 already known. |
| R4 | arXiv API | conformal AND (market making OR market maker OR limit order), by date | 5 hits, none relevant (2508.04344 "Performative Market Making" has no conformal content in its text). |
| R5 | arXiv API | (risk control OR conformal) AND (markout OR adverse selection OR toxicity) in q-fin.* | 0 hits. |
| R6 | arXiv API | conformal AND "bandit feedback" AND risk | Only 2506.14067 (already known). |
| R7 | arXiv API | "online conformal" AND (abstention OR safe action OR boundary action), by date | New: **2612.10763**, "Online Conformal Shielding" (Choi, Jung, Lee, Park; 7 Dec 2026). Verified and abstract read: a pre-execution safety layer whose threshold is updated from partial safety feedback, with the average safety cost of *executed* actions ≤ target + slack w.h.p. This is the same structure as "cost only on executed actions, abstention is safe". Robotics only. It strengthens the "theory is not new" point and must be cited. Not a killer. |
| R8 | arXiv API | queue AND "partial identification" | Only 2609.13597 (known). |
| R9 | OpenAlex | forward citations of 2605.14953 | 3, all known (SSRN panel CPD, 2611.22646, 2608.07139). None in finance. |
| R10 | OpenAlex | forward citations of 2609.13597 and 2310.05921 | API error/timeout. **Not completed.** |
| R11 | arXiv API | "conformal decision theory" OR "conformal controller", by date | Applications in robotics, multi-agent control, oversight (2605.28807), energy (2511.01032). No trading. |
| R12 | WebSearch | toxicity budget market making conformal per-fill markout guarantee 2026 | 2603.07752 (Barzykin, Mar 2026, dynamic slippage control in FX MM; verified; stochastic control, no guarantee). Also the practitioner markout-gating page. No academic hit. |

**Sources used:** WebSearch, arXiv API, OpenAlex, and arxiv.org abs pages. All ids I cite were verified today with `lit.py verify`.

**Findings.**
- No paper kills the application.
- The theory is now crowded from three directions: CDT; 2605.14953 (boundary actions); and 2506.14067 and **2612.10763** (abstention/shielding with cost only on executed actions). The last of these is from the Park group, posted 6 days ago, and is the closest structural match yet. The "linearised per-fill loss" is the obvious reduction once one reads 2612.10763's "average cost of executed actions".
- The adversarial market-making regret line (2611.06159, 2610.09691, plus 2605.19584 already cited) should appear in related work. An ICAIF reviewer will ask why there is no comparison with a regret-optimal quoting rule.
- Novelty stays **medium-low, application-level**. I agree with the proposal's own self-assessment.

## Evaluation attack
1. **The baseline that matters is missing: a kill switch with the same guarantee.** Add:
   - (a) fixed spread or AS with a cumulative-budget kill switch, which has an identical guarantee;
   - (b) a "λ-only" controller with offset = g(λ) and no forecaster, i.e. ACI on the spread itself, which isolates the forecaster's value;
   - (c) an ex-post tuned fixed spread at the same *realised* toxicity, giving an oracle frontier point.

   Without (a) and (b), the reader cannot tell what the conformal machinery adds.
2. **The economics are unrealistic as specified.** BTCUSDT tick = 0.1 at a price of about 46,900 (seen today in the 2026-12-11 snapshot), so one tick ≈ 0.02 bps. Bybit's non-VIP perpetual maker fee is 0.02% = 2 bps (Bybit help centre). With δ measured in ticks and α ∈ {0, 0.5, 1, 2} bps:
   - spread capture at the touch is ~0.01 bps per fill, against a 2 bps fee;
   - so "net P&L under the published maker fee" will be negative for every policy, and the P&L comparison is uninformative.

   Use a VIP or market-maker rebate tier (state the source), report P&L gross of fees as the primary measure, and define the δ-grid in bps rather than ticks. Small-cap symbols with wide ticks behave very differently, so report them separately.
3. **Re-posting every second is unrealistic.** Cancelling and re-posting each second puts the virtual order at the back of the queue every time. At the touch it then fills almost only through trade-throughs, which are exactly the toxic fills. This hard-wires adverse selection into the replay. Keep the order resting while δ is unchanged, and track the queue ahead.
4. **The bracket is too loose at the touch, and a tighter valid lower bound exists.** On deep BTC books, F^U (any print at p) against F^L (trade-through) will be extremely wide, and the queue-robust controller will probably never quote at δ = 0. That is the failure mode listed in the proposal. Danait et al.'s 0.4 bps comes from TSE, not crypto.

   A tighter valid bound: F^L′ = 1{trade-through OR cumulative sell volume at p since posting ≥ displayed depth at p when posted}. Cancellations can only move the order forward in a FIFO queue. This assumes no hidden or iceberg size [unverified for Bybit perps]. Measure the bracket width in M1, as planned, and make it a go/no-go gate.
5. **Leakage and look-ahead.**
   - The markout uses m_{t+Δ+h}. Features must be strictly before t, and the d-step delay must be enforced in the *forecaster's* training labels (walk-forward), not just in the controller.
   - "Top-decile volatility days chosen ex ante" is fine. The 60 sampled days should be drawn by a pre-registered rule.
   - The walk-forward claim ("train to M−1, test M" over 4 years) conflicts with ~60 sampled days in total, which is about 1–2 days per month. State the training-set size per fold.
6. **Statistics.** Holm correction is applied only across symbols, but the grid is 4 symbols × 3 h × 4 α × regimes × 6+ baselines. Either pre-register one primary comparison (for example h = 5 s, α = 1 bps, fills at matched realised toxicity against baseline (a)) or correct across the whole grid. A Diebold–Mariano test on daily P&L with ~60 days has low power. Report the minimum detectable effect.
7. **The T1/T2/T3 study is confounded.** The T3 "full counterfactual tape labels" depend on the queue rule, so T3 inherits the bracket ambiguity. T2's ε-randomisation changes the policy, and with it the data distribution. Fix a single queue rule for labels, and report T1→T3 under both the front and the back rule.
8. **External validity.** The no-impact assumption is stated, which is good. A guarantee for "the replay world" is not a guarantee about trading. Say plainly that live validity comes from ℓ being observed, and that the bracket helps only backtests.

## Feasibility attack
**Data: tested today with `curl -sIL`.** Everything resolves. The free data is genuinely available, and WRDS is not needed.

| File | Status | Size |
|---|---|---|
| Bybit `orderbook/linear/BTCUSDT/` listing | 200 | — |
| `2026-12-11_BTCUSDT_ob200.data.zip` | 200 | 278 MB |
| `2023-01-18_BTCUSDT_ob500.data.zip` | 200 | 88 MB |
| `public.bybit.com/trading/BTCUSDT/` listing | 200 | — |
| `BTCUSDT2026-12-11.csv.gz` | 200 | 129 MB |

- I partially decompressed both files.
  - The order book is JSON lines with `topic: orderbook.200.BTCUSDT`, `type: snapshot` / delta, and ms `ts`.
  - The trades CSV has `timestamp, symbol, side, size, price, tickDirection, trdMatchID, …, RPI`. So the aggressor side needed for F^U **is available**.
- Note the switch from ob500 to ob200 within the period. The depth needed for deep offsets may vary.
- I did not re-test Binance.

**Compute.** Feasible on one machine. The main risk is a correct numba replay of millisecond deltas with snapshot resets.

**Theory.** It is within the profile: one page of telescoping.

**Timeline.** M1–M2 is realistic. The ICAIF ~Aug 2027 deadline is reachable. Overall feasibility is high, and this is the proposal's strongest point.

## Score & recommendation
**5 / 10: Weak reject (in its current form) at ICAIF 2027.** The idea is clean, honest about its derivative theory, and feasible on verified free data.

As specified, however:
- the headline guarantee is on clipped markouts, cumulative and bankable, and shared by a trivial kill-switch baseline that is not in the plan;
- the policy has a sign bug for λ < −1;
- the P&L evaluation is fee-dominated on BTC;
- the cancel-and-re-post replay manufactures adverse selection.

All of these are fixable before writing. With the fixes, the paper would be a solid ICAIF weak accept (about 6–7). It is not a KDD/NeurIPS paper.

## Required changes
1. **Restate and harden the guarantee.**
   - Bound *clipped* markout explicitly and report the tail separately.
   - Add a lower projection λ ≥ λ_min ≥ −1. It fixes the sign bug, preserves validity and limits banking.
   - Add a windowed or per-day variant (restarts or a sliding window), and report the realised slack per window, given that (2d+1)B is large at h = 30 s.
   - Cite 2612.10763 and 2506.14067 as structural precedents.
2. **Add baselines with the same guarantee, and pre-register one primary test.** Use the kill-switch-wrapped fixed spread or AS, and a forecaster-free "ACI-on-spread" controller. Compare fills or gross P&L at matched realised toxicity, with one pre-registered primary (h, α, symbol set) and full-grid multiplicity control.
3. **Make the replay economically and mechanically realistic.**
   - Use a bps-denominated δ-grid and a gross P&L primary with an explicit rebate tier.
   - Keep orders resting with queue tracking instead of re-posting every second.
   - Use the tighter queue-volume lower bound F^L′ (or the F^L-free ℓ^U = F^U(A − α)⁺).
   - Handle RPI-flagged trades.
   - Make the M1 bracket-width measurement a go/no-go gate.

## Author response
(Author-revision subagent, 2026-12-13. The proposal was revised in place and is now 2,794 words by `wc -w`.)

**Guarantee check**
- **G1, clipped markout.** Accepted. Changed: the pitch, Proposed approach (Setup, Step 1, Proposition) and "What the bound does not cover". The bound is now stated on Ā = min(A, B₀) only; the lower clip is dropped. The unclipped tail Σ F(A − B₀)⁺ and the clip frequency are reported daily, with crash days reported separately.
- **G2, cumulative and bankable.** Accepted. Changed: Step 3 now has a windowed version, with λ restarting each UTC day (a 4 h window is an ablation). The Proposition is now stated per window w. The "daily violation" metric is replaced by per-day toxicity against α + S/N_w.
- **G3, the λ < −1 sign bug.** Accepted. Changed: Step 3 now uses the update λ_{t+1} = max(λ_min, λ_t + ηℓ^U_{t−d}) with λ_min = 0. The proof sketch notes that the lower projection only raises λ, so validity is preserved.
- **G4, slack not O(1/N).** Accepted. S is now called a daily budget in bp-fills. The ≈3,100 bp-fill figure at h = 30 s is stated, h = 5 s (S ≈ 250 + (λ_max−λ_1)/η) is made primary, and the realised S/N_w is reported. "S/N_w ≥ α" is added as failure mode (iii).
- **G5, a kill switch has the same guarantee.** Accepted. Changed: the pitch, Why this should work, Risks, and the Baselines (a)/(b). Validity is explicitly no longer the claim. The practitioner wiki is not cited, because it is not an academic source.
- **G6, F^L must be a certain fill (latency, RPI).** Accepted. Changed: Step 2. There is now a latency L (default 50 ms; sensitivity at 0 and 200 ms), RPI prints are excluded from F^L, and the F^L-free fallback ℓ^U = F^U(Ā−α)⁺ is added. Also new: in guarantee mode an order is ended at its first possible fill, so the action path does not depend on the queue history. This was needed for the bracket to remain valid once orders rest across steps.

**Novelty attack**
- **Cite 2612.10763 and 2506.14067 as structural precedents.** Accepted. They are in the Gap, Proposition remark and Novelty delta (OCS row). 2612.10763 is related_work #34 and in the bib.
- **Adversarial market-making regret line (2611.06159, 2610.09691).** Accepted for related work and the Gap/Novelty table (#35, #36). Partially rebutted on a direct empirical comparison: 2611.06159 assumes two-market hedging and 2610.09691 assumes a valuation-revelation feedback model, so neither maps onto a single-venue L2 replay without a new adaptation. We discuss them rather than benchmark against them.
- **2603.07752 and 2502.18625 surfaced in R2/R12.** Accepted. Both were verified (the latter is no longer [unverified]) and added as #37 and #38. 2502.18625 is also used as the source for the rebate tier and as motivation.
- **R10 forward-citation traversal not completed.** Not addressed in this revision; it remains open for the lead or a re-run. *Phase 7 (2026-12-13):* completed; 2609.13597 has 0 forward citations, 2310.05921 has 97 (OpenAlex). Two new adjacent papers (ICAIF 2026 doi:10.1145/3858063.3858769; arXiv 2610.15011) were added; see novelty_check.md, Phase 7 novelty re-check.

**Evaluation attack**
- **E1, missing baselines.** Accepted. Baselines (a) kill-switch fixed spread/AS with bound S, (b) ACI-on-spread, and (c) ex-post oracle are added.
- **E2, unrealistic economics.** Accepted. The δ-grid is now in bps, gross P&L is the primary economic measure, and there are three fee scenarios: Bybit 2 bps per the reviewer's help-centre check (not independently re-verified by me), −0.5 bps best-tier as reported in 2502.18625, and 0. The small-cap is reported separately.
- **E3, re-posting every second.** Accepted. Orders now rest until the target price changes. In guarantee mode an order also ends at its first possible fill (see G6). This still re-queues after touches, a residual pessimism we state; point-estimate modes keep resting through touches.
- **E4, loose bracket / F^L′.** Accepted. The queue-volume lower bound is now the F^L in Step 2, flagged [unverified] on hidden/iceberg size. The bracket width at δ ≤ 1 bps is the M1 go/no-go gate.
- **E5, leakage.** Accepted. There is now a label delay and Δ + h embargo for the forecaster, a pre-registered day rule (1st and 15th of each month, 92 days per symbol), and an expanding window with ≥ 10 training days at the first fold, with per-fold counts reported.
- **E6, statistics.** Accepted. There is one pre-registered primary test (h = 5 s, α = 1 bps, BTC/ETH/SOL pooled, fills against baseline (a) at matched toxicity), Benjamini–Hochberg over the full grid for everything else, the minimum detectable effect reported, and Diebold–Mariano dropped.
- **E7, T1/T2/T3 confound.** Accepted. One fixed label queue rule is used, T3 is reported under both front and back rules, ε-randomisation is confined to training months, and all regimes are evaluated in the same deterministic controller.
- **E8, external validity.** Accepted. The Stated assumption now says that the replay guarantee covers the replay world and that live validity comes from ℓ being observed.

**Feasibility**
- **ob500→ob200 depth change.** Accepted. The δ-grid is capped at the common visible depth (≈4 bps on BTC ob200).
- **Compute.** The numba replay is kept as the main cost, but the per-day runtime is marked as an estimate to be measured in M1. Binance was not re-tested, and I did not re-test it either.

**Scores.** Re-scored. Novelty 2, Significance 3, Feasibility 4, Venue 3, Risk 2 (down from 3), Time 4, giving 22.0/37.5 (from 23.0). This is consistent with the reviewer's view that the fixes are necessary but do not raise the ceiling: the paper still stands or falls on efficiency at equal guarantees.
