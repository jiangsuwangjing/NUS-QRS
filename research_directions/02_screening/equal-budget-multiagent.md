# equal-budget-multiagent — Novelty screening

**Idea:** Compare multi-agent LLM trading systems with a single agent at equal token budget and net of token cost on post-cutoff data. `[LLM-agent]` (gap GM-B7)
*Clarification:* take a TradingAgents/FinCon-style role team (analysts, bull/bear debate, trader, risk manager) and a single agent given the **same total token budget**, spent as longer reasoning, self-consistency or sampling-and-vote. Run both on a window after the backbone's training cutoff and report net-of-token-cost returns, Sharpe and alpha, plus role-level attribution.

## Search log
| # | source | query | hits | relevant hits |
|---|---|---|---|---|
| 1 | arXiv API, sort=submittedDate | `("multi-agent" OR "multi agent") AND ("single-agent" OR "single agent") AND (trading OR stock OR portfolio OR investment) AND (LLM OR "language model")` | 52 | 3 (2604.02460; 2603.27539; 2612.08834 QuantCrew single-agent baseline, not trading) |
| 2 | arXiv API | `ti:"Pay for Their Own Intelligence"` (title check after traversal) | 1 | 1 (2607.10286 TradeLens) |
| 3 | arXiv API, sort=submittedDate | `("token budget" OR "compute-matched" OR "equal budget" OR "matched budget" OR "test-time compute" OR "inference cost") AND (trading OR stock OR portfolio OR financial) AND (agent OR agents)` | 92 | 1, generic (2610.06069 "Attention Tax, Handoff Tax" stylised model) |
| 4 | OpenAlex, from 2025-06-01 | `multi-agent LLM trading framework versus single agent ablation cost tokens TradingAgents` | 103 | 4 (ICAIF 2026 SLM-team vs single LLM 10.1145/3858063.3858884; 2612.01126; 2611.11657; 2606.29771 CLQT) |
| 5 | WebSearch-ACL | `site:aclanthology.org multi-agent LLM trading single agent baseline token cost equal budget 2026` | 10 | 3 (2604.02460; 2603.27539; 2602.23330) plus generic budget-aware MAS (BAMAS 2511.21572, AgentBalance 2512.11426) |
| 6 | WebSearch-ACM | `site:dl.acm.org ICAIF 2026 multi-agent LLM trading single-agent same token budget cost-adjusted returns` | 10 | 3 (2607.10286; 2602.23330; 2603.27539) |
| 7 | arXiv API, sort=submittedDate | `(Shapley OR attribution OR ablation) AND (role OR roles) AND "multi-agent" AND (trading OR stock OR portfolio)` | 7 | 0 trading (QuantCrew 2612.08834 only) |
| 8 | OpenAlex, from 2025-06-01 | `context length information overload single agent versus multi-agent LLM financial trading compute-matched` | 713 | 0 direct (ATLAS 2510.15949; RCR-Router, both generic) |
| 9 | OpenAlex forward cites of 2604.02460 (filtered: finance) | — | 1 | 1 (2610.27488 single vs multi agent on credit-memo review) |

Sources used: arXiv API, OpenAlex, WebSearch-ACL, WebSearch-ACM. Recent-only queries: #1, #3, #7 (sorted by submission date) and #4, #8 (from 2025-06-01).

## Citation traversal
- **TradeLens, "Can Agentic Trading Systems Pay for Their Own Intelligence?" (arXiv 2607.10286, Findings of EMNLP 2026).** Forward citations (5): rta-bench-1, Agent Policy-Value Audit (ICAIF 2026), the Agentic Trading survey (2605.19337), an SSRN review and TimeClaimBench. None of them matches token budgets. Backward references (71): FrugalGPT, "Reasoning in Token Economies: Budget-Aware Evaluation of LLM Reasoning Strategies" (EMNLP 2024), "Cut the Crap" (ICLR 2025), CostBench (ACL 2026), MASS (2505.10278). None compares single and multi-agent trading at matched budgets. Nothing closer.
- **Tran & Kiela (arXiv 2604.02460).** Its only finance citer is [The More the Better? Single- vs multi-agent on a financial review task](https://arxiv.org/abs/2610.27488): the team uses 2.2–2.4× the tokens, and sampling a single agent three times beats the team. That is a finance analogue, but for document review, not trading. Nothing closer.

## Closest prior work
1. [Can Agentic Trading Systems Pay for Their Own Intelligence?](https://arxiv.org/abs/2607.10286) (Findings of EMNLP 2026; Duan et al.; DOI 10.18653/2026.findings-emnlp.971). The TradeLens toolkit attributes profit and token cost. Its RQ4 compares CoT (single), AI-Trader (moderate) and DeepFund (multi-agent) net of cost and finds DeepFund the only architecture with positive net profit. *Differs:* budgets are **not matched**. There is no compute-equalised single-agent baseline (self-consistency or longer reasoning at the same tokens), no post-cutoff design and no role attribution.
2. [Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets](https://arxiv.org/abs/2604.02460) (arXiv preprint 2026; Tran, Kiela). Gives a data-processing-inequality argument and experiments: single agents match or beat multi-agent systems at equal reasoning tokens, and multi-agent systems help only when single-agent context use degrades. *Differs:* multi-hop QA, with no returns, frictions or market feedback.
3. [Benchmarking LLM Trading Agents on Multimodal Financial Data](https://arxiv.org/abs/2612.01126) (arXiv preprint, Dec 2026; Hou, Song, Gao). With identical reports, a team beats a single analyst in annualised return for all ten models, and 20-day momentum beats every configuration before costs. *Differs:* tokens are not matched (token logs appear only in an appendix). It covers 7 stocks over 2021–2025, mostly before the models' cutoffs, and does not net out token cost.
4. "Can a Multi-Agentic Small Language Model Framework Compete with a Single-Agent LLM in Portfolio Rebalancing?" (ICAIF 2026; Arora, Gupta, Gupta; [DOI 10.1145/3858063.3858884](https://doi.org/10.1145/3858063.3858884)). Compares a team of small models with one large model for rebalancing. *Differs (title-level only; abstract not accessible):* the question is model size versus team, not equal-token single versus multi-agent on the same backbone.
5. [Toward Reliable Evaluation of LLM-Based Financial MAS: Taxonomy, Coordination Primacy, and Cost Awareness](https://arxiv.org/abs/2603.27539) (PAKDD 2026 DMO-FinTech workshop; Nguyen, Pham). Proposes the "Coordination Primacy Hypothesis" and states that validating it "requires evaluation infrastructure that does not yet exist". *Differs:* a survey or position paper with no experiment.

## Delta statement
No trading paper holds the backbone and the total token budget fixed while switching between a role-decomposed team and a single agent that spends the same tokens on more reasoning or votes. No paper evaluates such a pair net of token cost on post-cutoff data with role attribution.

## Verdict: INCREMENTAL
The general result exists (Tran & Kiela, equal budgets). Its finance analogue exists for document review (2610.27488). Trading comparisons exist but are unmatched (TradeLens, 2612.01126, ICAIF SLM paper), and two of them point the *other* way (teams win). A plain "port Tran & Kiela to trading" would read as incremental; novelty is **medium**. It would still be a useful, falsifiable result for ICAIF, since unmatched studies favour teams. A sharper version could be **NOVEL**:
> *Sharper version:* "Test the information-theoretic crossover in trading: at a fixed token budget, vary the single agent's context load (number and length of filings, news and transcripts per decision) and show where role decomposition starts to beat a compute-matched single agent in net-of-token-cost, factor-adjusted returns on post-cutoff data. Then attribute any team gain to specific roles with Shapley values over role ablations."
Extra queries #7 and #8 found no context-load or role-Shapley study in trading. **Risk:** TradeLens's group (HKUST-GZ, Paradoox AI) or the DeepFund authors could add a matched baseline quickly.

## Feasibility
- **Data and code (public):** TradingAgents open-source framework ([arXiv 2412.20138](https://arxiv.org/abs/2412.20138); code at the Tauric Research GitHub named in its arXiv comment). DeepFund ([2505.11065](https://arxiv.org/abs/2505.11065)) and AI-Trader ([2512.10971](https://arxiv.org/abs/2512.10971)) are alternative harnesses. Prices come from Stooq or yfinance. Post-cutoff news can come from GDELT or free news APIs. [FNSPID](https://arxiv.org/abs/2402.06698) ends in 2023, so it suits only point-in-time models ([Chronologically Consistent LLMs, 2502.21206](https://arxiv.org/abs/2502.21206), [DatedGPT 2603.11838](https://arxiv.org/abs/2603.11838)). rta-bench-1's frozen markets with publication-minute headlines are another option. *Caveat:* code and data URLs could not be fetched from this sandbox (network policy) and were confirmed only through the papers.
- **Compute:** local Qwen3-8B or Llama-3.1-8B served with vLLM on one consumer GPU. Budgets are counted in tokens, so no API spend is needed. A 10-role team × about 250 days × 20–30 tickers × 3–5 seeds comes to roughly 50–150 GPU-hours. That is feasible but must be planned; the ticker count can shrink.
- **Effort:** about 3–4 person-months, mostly engineering of the harness and budget accounting, plus paired significance tests.
- **Skills gap:** low to moderate. Agent orchestration and vLLM are learnable, and Shapley over role ablations is simple combinatorics with few roles.
- **[WRDS]:** not needed.
- **Feasibility score: 4/5**

## Venue fit
ICAIF (direct audience, and TradeLens-style cost questions are live there). Findings of ACL/EMNLP for the "compute-matched MAS evaluation" angle (TradeLens appeared at Findings of EMNLP 2026). KDD Applied Data Science if framed as deployment economics.
