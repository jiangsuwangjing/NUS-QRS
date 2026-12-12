# Market Integrity, AI's Effect on Markets, and Market Design for AI Agents — Landscape (Phase 1)

*Compiled December 2026. Verification rule: every paper cited below was confirmed with `lit.py verify` (arXiv API or Crossref), or with OpenAlex metadata or a fetched page for one item. Each entry carries its real title, authors and year. Venues come from the arXiv comment or journal_ref, Crossref, or OpenAlex. "arXiv preprint" means no venue was found. Quotes were pulled with `lit.py text` from arXiv HTML, or from the OpenAlex abstract where marked. Where a description goes beyond the title or abstract, it says so.*

## Scope

- **Algorithmic collusion**
  - Tabular and deep Q-learning pricing collusion in the Calvano-style Bertrand setting.
  - Collusion by RL agents in *financial* markets: informed speculators, market makers, execution games.
  - Collusion by LLM pricing and bidding agents: Bertrand markets, double auctions, prompt effects.
  - Auditing and detecting collusion from prices, strategy graphs, or chain-of-thought (CoT).
- **Herding and correlated behaviour from shared models**
  - Algorithmic monoculture theory.
  - Correlated LLM errors.
  - Simulated LLM trader populations.
  - Empirical evidence from ChatGPT outages and model launches.
  - Financial-stability analyses by central banks.
- **Manipulation detection**
  - Spoofing and layering in limit order books (LOBs).
  - Crypto pump-and-dump schemes and memecoin factories.
  - Wash trading on NFTs, crypto exchanges and prediction markets.
  - RL and LLM agents that learn to manipulate.
  - Information-injection attacks on LLM trading agents.
- **Crypto, DeFi and MEV (maximal extractable value)**
  - Measuring sandwich attacks and arbitrage, and attributing MEV.
  - Loss-versus-rebalancing (LVR) and automated market maker (AMM) fee design.
  - RL for MEV bidding.
- **Prediction markets**
  - Manipulability: field experiments, agent-based models (ABMs), settlement manipulation.
  - Polymarket microstructure and datasets.
  - LLM forecasters, leak-free evaluation, and monoculture in LLM-populated prediction markets.
- **Market design with ML agents**
  - Differentiable economics (learned auctions).
  - LLM agents in auctions and markets: MarketBench, interface simplicity.
  - Mechanism design for LLMs.

Out of scope: LOB forecasting and market-making RL, except where collusion or manipulation is the object (see `microstructure.md`); general LLM trading-agent performance (see the LLM/NLP landscape files).

## Query log

| # | Source | Query | Notable hits |
|---|---|---|---|
| 1 | arXiv API | `all:collusion AND (all:"reinforcement learning" OR all:"Q-learning") AND all:pricing` (relevance, 20) | Deng/Schiffer/Bichler 2406.02437 & 2503.11270; Bichler et al. survey 2504.16592; Keppo et al. 2603.20281; Eschenbaum & Meylahn 2608.07098; de Moraes & De-Losso 2610.21867 (ICAIF'26); asynchronous updating 2608.01406 |
| 2 | arXiv API | `all:collusion AND (all:"large language model" OR all:LLM)` (newest, 20) | About 70 hits, most from Sep–Dec 2026: Lee & Park 2609.18346 (Findings EMNLP'26), Gopikrishnan 2612.08633, Sticky Collusion 2610.39660, RL-trained cartels 2610.28787. **This sub-area is saturating.** |
| 3 | arXiv API | `ti:"algorithmic collusion" AND (LLM)`; `(auction OR financial market OR trading) AND collusion AND LLM` | Fish/Gonczarowski/Shorrer 2404.00806 (EC 2026); Agrawal et al. 2507.01413 (double auctions); prompt-optimisation collusion 2604.17774; test-time meta-game 2602.17203 (AAMAS 2026) |
| 4 | OpenAlex | `AI-powered trading algorithmic collusion price efficiency` (from 2023) | Dou/Goldstein/Ji NBER w34054; Fish et al. (238 citations); "Regulation of Algorithmic Collusion" (CSLAW'24) |
| 5 | arXiv API | `collusion AND (market making OR informed trading OR trading)` | Wang/Ventre/Polukarov 2510.25929 (ICAIF'25); Koulouris & Campajola 2610.00619 (execution games); BATTLE 2612.07868; Aldridge 2609.33058 |
| 6 | arXiv API | `(monoculture OR homogenization OR herding OR correlated) AND LLM AND (financial OR market OR trading)` | Ross/So/…/Lo 2609.04373; Consensus Trap 2612.05866; DPO monoculture in prediction markets 2606.26583; Strategic monoculture 2604.09502 (EC'26); Hansen & Lee 2510.01451 (Fed) |
| 7 | arXiv API | `all:"algorithmic monoculture"` | Kleinberg & Raghavan 2101.05853 (PNAS); PoA of monoculture 2604.00444 (WINE'25 version); Monoculture in matching markets 2312.09841 |
| 8 | arXiv API / OpenAlex | `ti:"correlated errors"`; OpenAlex `artificial intelligence financial stability herding systemic risk` | Kim/Garg/Peng/Garg 2506.07962 (ICML'25); Danielsson & Uthemann (J. Financial Stability 2025); IMF Fintech Note |
| 9 | arXiv API | `(spoofing OR pump and dump OR wash trading OR market manipulation) AND (detection OR learning)`, newest | Unusable: swamped by speech and GNSS spoofing. Refined in #10. |
| 10 | arXiv API | same terms restricted to `cat:q-fin.* OR cs.LG OR cs.CR OR cs.SI`, newest | Fabre & Challet 2504.15908; Fabre & Muni Toke 2502.04027; Lin & Yang 2508.17086; pump.fun CCS'26 2609.10246; Perseus 2503.01686; MELT 2602.13480; Telegram P&D 2610.10149 |
| 11 | arXiv API | `(MEV OR "maximal extractable value" OR "sandwich attack" OR "loss-versus-rebalancing") AND (learning OR detection OR design OR empirical)` | Canidio & Fritsch 2307.02074; Chi et al. 2405.17944; MEV SoKs 2411.03327, 2603.07716; RL MEV bidding 2510.14642; MEV origins 2604.27979 |
| 12 | arXiv API | `(AMM OR Uniswap) AND (RL OR dynamic fee OR LVR OR ML)` | Optimal dynamic fees 2506.02869, 2508.08152, 2606.21769; ABM dynamic fees 2606.23070; causal protocol-fee effects 2607.08525 |
| 13 | arXiv API | `"prediction market" AND (LLM OR ML OR Polymarket OR Kalshi)`, newest | ForecastGym, Forecast-Dojo, fake-news attack on LLM forecasters 2611.15102, smart money 2610.34754, combinatorial arbitrage 2610.23517 |
| 14 | arXiv API | `(prediction market OR Polymarket) AND (manipulation OR wash trading OR insider)` | Rasooly & Rozzi 2503.03312; Smart et al. ABM 2601.20452; Dai/Jia/Yu settlement manipulation 2606.31675; Hindcast 2607.14051; DePM SoK 2510.15612 |
| 15 | arXiv API | `(auction OR "mechanism design") AND ("LLM agents" OR "AI agents")` | Auction Arena 2310.05746; MarketBench 2604.23897; Zhu/Shah/Parkes 2609.36365; Mechanism design for LLMs 2310.10826 (WWW'24 best paper) |
| 16 | WebSearch (ACM DL) | `site:dl.acm.org ICAIF 2025 market manipulation OR collusion OR spoofing reinforcement learning agents` | Crossref ICAIF'25 DOI for 2510.25929; Byrd "Learning Not to Spoof" 2306.06087; Byrd LLM sentiment manipulation 2502.16343; Hide-and-Shill 2507.09179 |
| 17 | WebSearch (OpenReview) | `site:openreview.net LLM agents market collusion OR herding OR manipulation financial 2025` | Mostly arXiv mirrors: 2507.01413, LLM traders vs humans 2502.15800, Agentic-trading survey 2605.19337, Fed FEDS 2025-090 |
| 18 | WebSearch (SSRN) + WebFetch (EurekAlert) | `site:papers.ssrn.com generative AI herding correlated trading institutional investors evidence ChatGPT` | ChatGPT-outage natural experiment (J. Accounting & Economics 2025); crypto outage paper (SSRN 2026) |
| 19 | OpenAlex | `Does generative AI facilitate investor trading? ChatGPT outages`; `deep learning auction design regret differentiable economics` | JAE 2025 DOI; Dütting et al. JACM 2024; GemNet (EC'24); Robust data-driven auction design (KDD'25) |
| 20 | OpenAlex | `crypto wash trading`; `Polymarket wash trading network detection` | Cong/Li/Tang/Yang (Management Science 2023); NFT wash trading 2311.18717; Sirolly/Ma/Kanoria/Sethi SSRN 2025; Polymarket-v1 |
| 21 | arXiv API | `"pump and dump" AND (dataset OR Telegram) AND detection` | La Morgia et al. (ACM TOIT 2023); Hu et al. (SIGMOD'23); Bolz et al. 2412.18848; PumpSense 2605.09431 |
| 22 | arXiv API | `("trading agent(s)") AND (adversarial OR attack OR manipulat*) AND LLM` | TradeTrap 2512.02261; Wang & Saxena 2610.26438, 2609.19705; AutoRedTrader 2605.09185 |
| 23 | OpenAlex cites | forward citations of 2404.00806 (232 total) | 2026 wave of collusion detectors and "silicon cartel" testbeds (LNCS); OECD "Competition and agentic AI"; information design for LLM economies 2611.07667 |
| 24 | WebSearch | Polymarket/Kalshi/Manifold historical data; Flashbots mempool dumpster MEV datasets | Polymarket-v1 (HF), Jia et al. dataset suite 2604.20421, Dubach order book 2604.24366; Dune Flashbots tables; Heimbach et al. protected-order-flow sandwiches 2609.28115 |
| 25 | OpenAlex | `spoofing detection limit order book enforcement cases CFTC prosecuted` | No ML paper uses enforcement-labelled message-level data. Only legal and survey work turned up, which is evidence for G-MI-4. |
| 26 | `lit.py text` (arXiv HTML), about 20 papers | `future work \| limitation \| open question \| leak` | Quotes in the "Open problems" section |

Sources used: arXiv API (search, abstracts, full-text HTML), OpenAlex (search, forward citations, abstracts), Crossref (via `verify`), WebSearch (ACM DL, OpenReview, SSRN and general filters), and one WebFetch (EurekAlert press release).

## State of the art 2023–2026

| Paper | Venue/year | Link | Contribution |
|---|---|---|---|
| Fish, Gonczarowski, Shorrer — *Algorithmic Collusion by Large Language Models* | EC 2026 (arXiv 2024) | [2404.00806](https://arxiv.org/abs/2404.00806) | Off-the-shelf LLM pricing agents reach supra-competitive prices without being told to collude. Small prompt wording changes matter, and the agents show "price-war avoidance" reasoning. This is the reference paper for the sub-area. |
| Keppo, Li, Tsoukalas, Yuan — *On the Fragility of AI Agent Collusion* | arXiv preprint 2026 | [2603.20281](https://arxiv.org/abs/2603.20281) | Collusion among LLM agents weakens or disappears with heterogeneity (in objectives, data access, or LLM vs Q-learning opponents) and with more firms. Capability asymmetry (32B vs 14B models) does *not* break it. |
| Dou, Goldstein, Ji — *AI-Powered Trading, Algorithmic Collusion, and Price Efficiency* | NBER WP w34054, 2025 | [doi:10.3386/w34054](https://doi.org/10.3386/w34054) | RL informed speculators in a theory model sustain collusive supra-competitive profits "without agreement, communication, or intent", which hurts price efficiency. The paper identifies two distinct mechanisms. |
| Koulouris & Campajola — *Beyond Supra-Competitive Outcomes: Collusive Behaviour in Deep RL for Optimal Execution Games* | arXiv preprint 2026 | [2610.00619](https://arxiv.org/abs/2610.00619) | Deep-RL liquidating agents learn collusive behaviour. Incentive and deviation checks go beyond looking at price levels. |
| Wang, Ventre, Polukarov — *MARL for Market Making: Competition without Collusion* | ICAIF 2025 | [2510.25929](https://arxiv.org/abs/2510.25929) | Multi-agent RL market makers, including adversarially trained ones; the agents compete without colluding. |
| de Moraes & De-Losso — *Algorithmic Collusion Without Deterrence: Auditing the Punishment Mechanism in Q-Learning Pricing Agents* | ICAIF 2026 | [2610.21867](https://arxiv.org/abs/2610.21867) | Replicates Calvano et al. Audits on frozen policies show that impulse-response "punishment" does not identify a collusive mechanism (9 of 10 converged pairs). |
| Eschenbaum & Meylahn — *Auditing Algorithmic Collusion from Strategy Graphs* | arXiv preprint 2026 | [2608.07098](https://arxiv.org/abs/2608.07098) | A structural collusion screen built from the graph of a frozen policy's greedy responses; needs no price data or code. |
| Lee & Park — *Faithful yet Collusive: Why CoT Monitoring Cannot Detect Collusion in LLM Pricing Agents* | Findings of EMNLP 2026 | [2609.18346](https://arxiv.org/abs/2609.18346) | CoT faithfulness and collusiveness come apart, so auditing behaviour stays necessary. |
| Gopikrishnan — *Talk Is Not Coordination: Testing LLM-Collusion Detectors Against a Causal Control* | arXiv preprint 2026 | [2612.08633](https://arxiv.org/abs/2612.08633) | Pre-registered tests of five detector families against "talk without action" and "harm without agreement" controls. No single signal separates true coordination from both controls. |
| Agrawal et al. — *Evaluating LLM Agent Collusion in Double Auctions* | arXiv preprint 2025 | [2507.01413](https://arxiv.org/abs/2507.01413) | Sellers collude more with a communication channel and under profit pressure; oversight reduces coordination. Only GPT-4.1 and Claude-3.7 were tested. |
| Bichler, Durmann, Oberlechner — *Algorithmic Pricing and Algorithmic Collusion* | Business & Information Systems Engineering (accepted), 2025 | [2504.16592](https://arxiv.org/abs/2504.16592) | Short survey linking online learning and equilibrium learning to collusion results. |
| Ross, So, De Simone, Pozniak, Lo — *Why Better Models Can Create Riskier Systems: Evidence from LLM Agents in Financial Markets* | arXiv preprint 2026 | [2609.04373](https://arxiv.org/abs/2609.04373) | A "capability paradox": more capable LLM traders show more correlated non-corrective behaviour, which raises systemic risk in a simulated market. |
| Kim, Garg, Peng, Garg — *Correlated Errors in Large Language Models* | ICML 2025 | [2506.07962](https://arxiv.org/abs/2506.07962) | Large-scale evidence that errors are correlated across LLMs, especially within the same provider. Case studies on LLM-as-judge and labour-market monoculture. |
| Begin et al. — *Preference Optimization Drives Monoculture in LLM Prediction Markets* | arXiv preprint 2026 | [2606.26583](https://arxiv.org/abs/2606.26583) | DPO-tuned forecasters have pairwise error correlation ρ≈0.70. Ten agents carry the information of about 1.4 independent forecasters, and scaling the number of agents does not help. |
| Ballestero, Hosseini, Khanna, Shorrer — *Strategic Algorithmic Monoculture* | EC 2026 | [2604.09502](https://arxiv.org/abs/2604.09502) | Separates baseline (primary) from incentive-driven (strategic) similarity in LLM and human subjects. |
| Cheng, Lin, Zhao — *Does Generative AI Facilitate Investor Trading? Early Evidence from ChatGPT Outages* | Journal of Accounting and Economics, 2025 | [doi:10.1016/j.jacceco.2025.101821](https://doi.org/10.1016/j.jacceco.2025.101821) | Natural experiment: trading volume, short-run price impact and variance fall during ChatGPT outages, so investors measurably rely on GenAI. |
| Danielsson & Uthemann — *Artificial Intelligence and Financial Crises* | Journal of Financial Stability, 2025 | [doi:10.1016/j.jfs.2025.101453](https://doi.org/10.1016/j.jfs.2025.101453) | Economics view of how AI could amplify crises. Title-level only; the abstract was not retrieved. |
| Lin & Yang — *Detecting Multilevel Manipulation from LOB via Cascaded Contrastive Representation Learning* | arXiv preprint 2025 | [2508.17086](https://arxiv.org/abs/2508.17086) | Supervised-contrastive LOB encoder for spoofing and layering detection. Labels come from *injected* synthetic manipulation in LOBSTER data. |
| Fabre & Challet — *Learning the Spoofability of LOBs with Interpretable Probabilistic Neural Networks* | arXiv preprint 2025 | [2504.15908](https://arxiv.org/abs/2504.15908) | Unsupervised spoofing detection derived from the spoofer's cost-benefit problem, applied to crypto LOB data at about 100 µs per order. |
| Fabre & Muni Toke — *High-Frequency Market Manipulation Detection with a Markov-modulated Hawkes Process* | arXiv preprint 2025 | [2502.04027](https://arxiv.org/abs/2502.04027) | Point-process approach to manipulation regimes. Title-level only. |
| Szwajcok et al. — *Meme Coin Factories: Uncovering Large-Scale Manipulations on pump.fun* | ACM CCS 2026 | [2609.10246](https://arxiv.org/abs/2609.10246) | Large-scale measurement of manipulation in the Solana memecoin launchpad. Title-level only. |
| Hemenway Falk, Tsoukalas, Zhang — *Can AI Detect Wash Trading? Evidence from NFTs* | arXiv preprint (rev. 2025) | [2311.18717](https://arxiv.org/abs/2311.18717) | On-chain ground truth: about 38% of NFT trades and about 60% of value likely involve wash trading. Benchmarks indirect methods such as Cong et al.'s roundness test and trains ML detectors. |
| Sirolly, Ma, Kanoria, Sethi — *Network-Based Detection of Wash Trading* | SSRN 2025 | [doi:10.2139/ssrn.5714122](https://doi.org/10.2139/ssrn.5714122) | Graph-based wash-trading detection, applied to Polymarket (application seen in search results only; abstract not retrieved). |
| Canidio & Fritsch — *Arbitrageurs' Profits, LVR, and Sandwich Attacks: Batch Trading as an AMM Design Response* | arXiv preprint 2023 (rev.) | [2307.02074](https://arxiv.org/abs/2307.02074) | Function-maximising AMM with batch trading that removes LVR and sandwiches, evaluated against Uniswap v3 data. |
| Heimbach, Solmaz, Öz, Ferreira Torres — *No Place to Hide: Protected Order Flow Sandwich Attacks* | arXiv preprint 2026 | [2609.28115](https://arxiv.org/abs/2609.28115) | Sandwiches still happen through "protected" private order flow on six chains. |
| Dai, Jia, Yu — *Settlement Manipulation in Prediction Markets* | arXiv preprint 2026 | [2606.31675](https://arxiv.org/abs/2606.31675) | Theory plus evidence that Polymarket's 5-minute BTC contracts invited spot-price manipulation at settlement, which disappeared after a design change. |
| Rasooly & Rozzi — *How Manipulable Are Prediction Markets?* | arXiv preprint 2025 | [2503.03312](https://arxiv.org/abs/2503.03312) | Randomised field experiment on Manifold: single random trades move prices, which then partly revert. |
| Ye et al. — *Hindcast: Replaying Prediction Markets to Evaluate LLM Forecasters* | arXiv preprint 2026 | [2607.14051](https://arxiv.org/abs/2607.14051) | Closes two leakage channels in LLM forecasting backtests (retrieval of post-event text, and training-data recency) by replaying Polymarket markets against a frozen Reddit snapshot. |
| Fradkin & Krishnan — *MarketBench: Evaluating AI Agents as Market Participants* | arXiv preprint 2026 | [2604.23897](https://arxiv.org/abs/2604.23897) | LLM agents misjudge their own success probability and costs, so auctions built on their self-reports misallocate tasks. |
| Zhu, Shah, Parkes — *Engineering Simplicity: Simple Mechanism Interfaces Steer LLM Agents* | arXiv preprint 2026 | [2609.36365](https://arxiv.org/abs/2609.36365) | Sequential "obviously strategy-proof"-style interfaces improve LLM agents' choices in auctions and matching. |
| Dütting, Feng, Narasimhan, Parkes, Ravindranath — *Optimal Auctions through Deep Learning: Advances in Differentiable Economics* | Journal of the ACM, 2024 | [doi:10.1145/3630749](https://doi.org/10.1145/3630749) | Reference for learned mechanisms (the RegretNet lineage). GemNet (EC'24, [doi](https://doi.org/10.1145/3670865.3673454)) and robust data-driven auctions (KDD'25, [doi](https://doi.org/10.1145/3711896.3737111)) follow from it. |

Surveys and SoKs: Bichler et al. 2504.16592 (collusion); Materwala et al. 2411.03327 and Mancino & Sevim 2603.07716 (MEV); Rahman et al. 2510.15612 (decentralised prediction-market microstructure); Xia et al. 2605.19337 (agentic trading, 59 pp.); Ren et al. 2611.40358 (observability of LLM trading agents). All were verified on arXiv.

## Open problems stated by authors

- "It remains an open question to understand what in an off-the-shelf LLM's training (inadvertently) causes price-war–avoidant behavior … it is an open problem in computer science to precisely attribute output features to specific documents in an LLM's training data." — [Fish et al. 2404.00806](https://arxiv.org/abs/2404.00806)
- "our economic environment is simple and does not capture many real-world complexities, and we focus on one fixed time horizon. We leave exploring these frontiers to future research." — [Fish et al. 2404.00806](https://arxiv.org/abs/2404.00806)
- "Whether prompt-based regulation is feasible remains an open question—monitoring and verification seem impractical at present" and "How regulators should navigate such dual-use data remains an open question." — [Keppo et al. 2603.20281](https://arxiv.org/abs/2603.20281)
- "An open question is how to decorrelate model populations without sacrificing individual capability — whether through training for behavioral diversity, input perturbation, or regulatory requirements for model provenance disclosure." — [Ross et al. 2609.04373](https://arxiv.org/abs/2609.04373)
- "All empirical evidence in this paper comes from simulated financial markets … a simplified single-asset market with exogenous fundamentals and stylized liquidity. Real markets contain correlated assets, endogenous liquidity, strategic adaptation…" — [Ross et al. 2609.04373](https://arxiv.org/abs/2609.04373)
- "one limitation of current metrics … is that they treat incorrect answers identically … Future work should consider developing a metric that is robust to these characteristics." — [Kim et al. 2506.07962](https://arxiv.org/abs/2506.07962)
- "Future research can investigate the mechanisms underlying these GenAI effects and the potential risks of using GenAI for trading." — [Cheng, Lin, Zhao, JAE 2025](https://doi.org/10.1016/j.jacceco.2025.101821) (from the abstract via OpenAlex)
- "Behavioral auditing of pricing outcomes remains the necessary foundation for regulatory oversight … leaving open whether the results transfer to heterogeneous firms, to richer demand systems, or to markets with >3 participants." — [Lee & Park 2609.18346](https://arxiv.org/abs/2609.18346)
- "None of these signals actually tests whether the messages caused the pricing behavior." — [Gopikrishnan 2612.08633](https://arxiv.org/abs/2612.08633)
- "the validation is so far confined to finite, deterministic, frozen policies in stylized logit environments." — [Eschenbaum & Meylahn 2608.07098](https://arxiv.org/abs/2608.07098)
- "theoretical understanding of when and why such outcomes occur remains limited." — [Bichler et al. 2504.16592](https://arxiv.org/abs/2504.16592)
- "Future work should examine whether the mechanism persists under stronger price noise, larger agent populations and a broader range of deviations." — [Koulouris & Campajola 2610.00619](https://arxiv.org/abs/2610.00619)
- "Given the scarcity of real-world manipulation in high-frequency trading, we follow a widely adopted approach … by injecting multilevel manipulation into the selected datasets." Future work: "extending the framework to other types of market manipulation or more general sequential anomaly detection tasks." — [Lin & Yang 2508.17086](https://arxiv.org/abs/2508.17086)
- "Future research could focus on the time horizon of the spoofer and extend our model to multi-horizon spoofing or a horizon in trade time." — [Fabre & Challet 2504.15908](https://arxiv.org/abs/2504.15908)
- "One important limitation of our data is that we do not know which Uniswap transactions are noise trading, arbitrageurs rebalancing the pool, or sandwich attacks." Also: liquidations through the batch AMM are "left for future work." — [Canidio & Fritsch 2307.02074](https://arxiv.org/abs/2307.02074)
- "although we study 'manipulation through trade', it may also be interesting to study 'manipulation through buzz' … Second, it would be interesting to study optimal manipulation." — [Rasooly & Rozzi 2503.03312](https://arxiv.org/abs/2503.03312)
- "Due to resource constraints, we were unable to conduct experiments with longer auction trajectories or test models outside of GPT-4.1 and Claude-3.7-Sonnet." — [Agrawal et al. 2507.01413](https://arxiv.org/abs/2507.01413)

## Methodological weaknesses observed

1. **Supra-competitive prices are equated with collusion.** Much of the RL and LLM pricing work infers collusion from price levels or impulse responses. de Moraes & De-Losso ([2610.21867](https://arxiv.org/abs/2610.21867)) show that the Calvano-style impulse-response "punishment" is over-determined on frozen policies. Gopikrishnan ([2612.08633](https://arxiv.org/abs/2612.08633)) shows that price screens flag "harm without agreement", where a shared incentive with no coordination produces high prices. Few papers use a causal control.
2. **CoT is used as evidence of intent.** Several 2026 papers read reasoning traces. Lee & Park ([2609.18346](https://arxiv.org/abs/2609.18346)) show that faithfulness does not detect collusiveness, and Keppo et al. concede that CoT outputs "are not mechanistic explanations".
3. **Low statistical power, and closed models that change over time.** LLM collusion runs are expensive: Keppo et al. report more than 2,000 compute hours and only 10 replications per condition. Agrawal et al. test two closed models. Closed APIs change silently, so results are hard to reproduce. Prompt sensitivity (Fish et al.) means one prompt is not a population.
4. **Toy environments.** The usual setups are symmetric logit-Bertrand duopolies and triopolies (Lee & Park: N=2,3), a single asset with exogenous fundamentals (Ross et al.), or frozen deterministic policies (Eschenbaum & Meylahn). Almost nothing runs in a realistic LOB with a matching engine, latency and many heterogeneous participants. Exceptions are partial: Wang et al. at ICAIF'25 and Koulouris & Campajola.
5. **Synthetic manipulation labels.** LOB spoofing detectors are trained and tested on anomalies *injected* by the authors (Lin & Yang), so detectors may learn the injector rather than real spoofing. Unsupervised alternatives (Fabre & Challet) cannot report recall. No ML paper found uses enforcement-case (SEC/CFTC) data at message level (query #25).
6. **Ground truth is ambiguous in DeFi.** Canidio & Fritsch cannot separate noise, arbitrage and sandwich flow. Heimbach et al. note that multi-victim sandwiches blur attribution, and that order-flow-auction (OFA) data "provide positive evidence … but cannot establish that a transaction did not appear elsewhere".
7. **Temporal leakage in LLM evaluations.** Hindcast ([2607.14051](https://arxiv.org/abs/2607.14051)) shows that LLM forecasting backtests leak through retrieval and through training data. The same leak affects LLM trading and "LLM herding" studies that replay historical news, and few of them control for it.
8. **Weak identification in empirical "AI changed the market" studies.** The Consensus Trap ([2612.05866](https://arxiv.org/abs/2612.05866)) uses the GPT-4 launch (14 March 2023) as a single exogenous shock in crypto. *Our observation, not the author's:* that week also saw the SVB failure and the USDC depeg, so a single-date design is fragile. The outage design of Cheng et al. (eight events) is stronger but measures volume and informativeness, not correlated positioning.
9. **Stylised ABMs with hand-set behaviour.** The prediction-market manipulation ABM (Smart et al., [2601.20452](https://arxiv.org/abs/2601.20452)) and AMM fee ABMs set behavioural parameters by hand. In the field experiment (Rasooly & Rozzi), one trade of identical size was placed per market, which by the authors' own account may look suspicious to other traders.
10. **Costs and frictions are ignored.** Bertrand LLM pricing studies ignore menu costs and demand noise. MEV and AMM fee studies that use stochastic control (e.g. [2506.02869](https://arxiv.org/abs/2506.02869), [2606.21769](https://arxiv.org/abs/2606.21769)) often assume exogenous arbitrage and noise flow, which Canidio & Fritsch note respond endogenously to LP liquidity.

## Underused transfers

- **Causal inference and interventional testing for collusion detection.** Use randomised counterfactual probes (perturb one agent's price or observation; measure rival response on and off path), instrumental variables, or do-interventions on the communication channel. Gopikrishnan shows that no current detector "tests whether the messages caused the pricing behavior". This fits because agents in a simulator *can* be intervened on, unlike human cartels.
- **Sequential hypothesis testing with false-alarm control.** Examples are e-values and anytime-valid tests, conformal anomaly detection, and BH/e-BH multiple testing over many symbols. Standard in modern statistics but essentially absent from spoofing, wash-trading and collusion screens, which report AUROC on injected anomalies. Surveillance needs calibrated alarm rates per symbol-day.
- **Strategic classification, performative prediction, and adversarial games between manipulator and detector.** Byrd ([2306.06087](https://arxiv.org/abs/2306.06087)) and Hide-and-Shill ([2507.09179](https://arxiv.org/abs/2507.09179)) start this. Population-based training or PSRO-style detector-versus-RL-spoofer training is not yet used in market surveillance.
- **Ensemble-diversity theory for LLM populations.** Negative-correlation learning, an effective number of independent forecasters (N_eff, used by Begin et al.), quality-diversity search, and diversity-promoting decoding or fine-tuning. These directly answer Ross et al.'s open "decorrelate without losing capability" question.
- **Training-data attribution and influence functions** to explain where collusive or herding priors come from. Fish et al. name this as the blocking open problem. Small open models make attribution feasible.
- **Staggered difference-in-differences and synthetic control over many events.** Pool LLM-provider outages across OpenAI, Anthropic and Google status pages, plus model releases, instead of a single GPT-4 date. These are standard econometric tools that ML-venue papers in this area rarely use.
- **Off-policy evaluation (OPE) and offline RL for AMM fees and mechanism changes.** Logged on-chain swaps are a large bandit log. Doubly-robust OPE could evaluate dynamic-fee policies without full simulation. The current work is stochastic control or ABMs.
- **Temporal graph learning on on-chain transaction graphs** for wash trading on Polymarket and NFTs, and for pump-and-dump target prediction. It has begun (Sirolly et al.; Hu et al. SIGMOD'23; ST-GNN [2604.24590](https://arxiv.org/abs/2604.24590)), but has not been combined with text (Telegram, Polymarket comments) to detect "manipulation through buzz".

## Data and benchmark landscape

| Data | What | Access / licence | Notes |
|---|---|---|---|
| Ethereum and L2 on-chain data via Dune (Flashbots community tables, mempool dumpster) | Transactions, MEV bundles, mempool arrival times | Dune free tier; [docs.dune.com Flashbots catalog](https://docs.dune.com/data-catalog/community/flashbots/overview); [ethereum.org mempool-dumpster page](https://ethereum.org/es/developers/tools/mempool-dumpster/) | Gives public-mempool vs private-flow labels; sandwich labels need heuristics |
| ZeroMEV, EigenPhi | MEV and sandwich labels | Web dashboards ([zeromev.org](https://zeromev.org/), [eigenphi.io](https://eigenphi.io/); both cited by Canidio & Fritsch) | Labels are heuristic, so detectors trained on them inherit their errors |
| Polymarket-v1 database | Full Polymarket trades and markets | HF dataset `TimeSeventeen/Polymarket-v1` ([2606.04217](https://arxiv.org/abs/2606.04217)); licence: check dataset card | Also the Jia et al. dataset suite ([2604.20421](https://arxiv.org/abs/2604.20421), polymonitor.club); Polymarket order book microstructure (Dubach [2604.24366](https://arxiv.org/abs/2604.24366)) |
| Manifold Markets | Play-money markets used for randomised manipulation experiments | Public API (used by Rasooly & Rozzi) | The only platform where field experiments are cheap and ethical |
| Telegram pump-and-dump labels | Announced pumps with exact timestamps | La Morgia et al. (ACM TOIT 2023, [2105.00733](https://arxiv.org/abs/2105.00733)); Hu et al. (SIGMOD'23, [2204.12929](https://arxiv.org/abs/2204.12929)); Bolz et al. [2412.18848](https://arxiv.org/abs/2412.18848) | Rare *real* ground truth for manipulation; pair with exchange trade data |
| Memecoin launch traces | Solana and BSC launch behaviour | MELT dataset ([2602.13480](https://arxiv.org/abs/2602.13480)); pump.fun study ([2609.10246](https://arxiv.org/abs/2609.10246)) | Large, public, and labelled through rug-pull outcomes |
| NFT wash trading | On-chain direct evidence of self-trades | Method in Hemenway Falk et al. ([2311.18717](https://arxiv.org/abs/2311.18717)) | Ground truth comes from address linkage |
| LOBSTER (NASDAQ ITCH) | Message-level equity LOBs | Academic licence (paid); free samples | No manipulation labels, which is why injection is used |
| Crypto LOB feeds (Binance, Bybit, Tardis.dev) | Level-2 and trade data | Exchange APIs; Tardis commercial (terms not checked here) | Fabre & Challet use crypto LOB data for spoofing |
| Collusion testbeds | Calvano-style Q-learning, LLM Bertrand, double auction | Code from Gopikrishnan ([GitHub](https://github.com/saihariG/talk-without-action)), Auction Arena ([project page](https://auction-arena.github.io)), prediction-market ABM ([GitHub](https://github.com/ebbam/power_prediction)) | No shared standard benchmark with causal ground truth |
| LLM outage and release events | Natural experiments | Provider status pages (not verified here) | Used by Cheng et al. (JAE 2025) and Wang & Zhang (SSRN 2026, [doi](https://doi.org/10.2139/ssrn.7300331)) |

**What's missing:**

- A labelled, message-level spoofing and layering dataset linked to enforcement actions.
- A benchmark for collusion and manipulation *detectors* with interventional ground truth, in a realistic LOB or AMM.
- A leak-free market-replay benchmark for populations of LLM *traders*; Hindcast covers forecasters only.
- Any public measure of how much real order flow comes from LLM-driven strategies.

## Gaps

**Saturation warning:** LLM agents in Bertrand pricing games is now crowded. There are about 70 arXiv hits, with more than 15 from Sep–Dec 2026 alone (query #2, #23), and many are short single-author sprint papers. Avoid it unless the angle is clearly new: financial-market structure, causal detection, or real data.

**G-MI-1 — Causally grounded collusion detection for learning agents in *financial* markets (dealer markets, LOBs, execution) from observable quotes and trades.**
- *Evidence:* RL collusion is documented in trading by Dou et al. (NBER 2025) and Koulouris & Campajola (2610.00619). Detection methods are either price screens, which are fooled by harm without agreement (Gopikrishnan 2612.08633); CoT monitors, which do not detect collusion (Lee & Park, EMNLP-F'26); or strategy-graph audits "confined to finite, deterministic, frozen policies" (Eschenbaum & Meylahn). Impulse responses do not identify the mechanism (de Moraes & De-Losso, ICAIF'26).
- *Why A/A\*:* A detector that comes with a causal-control benchmark, and that works for stochastic, continuous, still-learning policies in a market-making or Kyle-style setting, connects to EC, NeurIPS and ICAIF. Regulators care about it.
- *Feasibility:* High. A Kyle or dealer model, or a small JAX LOB, plus tabular or small deep RL agents fits on one GPU. Probes are cheap simulator interventions. No proprietary data is needed.

**G-MI-2 — Measuring LLM-induced *correlated* trading (monoculture) in real markets with multi-event identification.**
- *Evidence:* Ross et al. state that all their evidence is simulated. Cheng et al. (JAE 2025) measure volume and informativeness, not cross-asset or cross-trader synchronisation, and call for research on "the potential risks of using GenAI for trading". The Consensus Trap relies on a single shock date that coincides with the March 2023 banking stress (our observation). Wang & Zhang (SSRN 2026) already use outages in crypto for *price impact*, so a new paper must target comovement, order-flow synchronisation, or crowding.
- *Why A/A\*:* It would be the first credible real-data test of a much-discussed systemic-risk mechanism. The design is staggered DiD over many outages and releases across providers, on 24/7 crypto plus TAQ-free equity proxies. It fits KDD or CIKM applied data science tracks and ICAIF.
- *Feasibility:* Medium-high. Crypto trade data and status-page outage timestamps are public. Mostly CPU work. The risk is weak effects and scooping by finance groups.

**G-MI-3 — Decorrelating LLM agent populations without losing individual accuracy, evaluated as market-level information aggregation.**
- *Evidence:* Ross et al. pose it as their main open question. Begin et al. find N_eff≈1.4 out of 10 DPO-tuned agents and that scaling does not help. Kim et al. (ICML'25) call for better correlation metrics. Ballestero et al. (EC'26) separate primary from strategic monoculture.
- *Why A/A\*:* A clear ML method question for NeurIPS, ICML or EMNLP. Diversity-aware fine-tuning or decoding (negative-correlation objectives, quality-diversity), measured by N_eff and Brier score in a leak-free prediction-market replay (Hindcast-style).
- *Feasibility:* High. Use 1–8B open models with LoRA on one consumer GPU and public Polymarket or Manifold resolutions. Leakage must be handled carefully, for example by using only questions after the model's knowledge cutoff.

**G-MI-4 — Manipulation detection with real or adversarial ground truth instead of injected anomalies.**
- *Evidence:* LOB detectors rely on injected manipulation (Lin & Yang 2508.17086). Unsupervised detectors cannot measure recall (Fabre & Challet). No ML work uses enforcement-labelled message data (query #25). Real labels do exist in crypto: Telegram pump announcements (La Morgia; Hu et al.; Bolz et al.) and on-chain wash trading (Hemenway Falk et al.; Sirolly et al.). The adversarial angle is open: Byrd shows RL agents learn to spoof (2306.06087), but detectors are not trained against adaptive manipulators.
- *Why A/A\*:* Two possible papers: (a) a benchmark that pairs real labelled crypto manipulation with adaptive RL manipulators, evaluated with calibrated false-alarm control (e-values or conformal); (b) a detector-versus-manipulator game showing the drop in robustness. Fits KDD, CIKM and ICAIF.
- *Feasibility:* High for crypto, using public labels and exchange trade data. The equity LOB variant needs LOBSTER (paid).

**G-MI-5 — Joint text and order-flow detection of prediction-market manipulation, including "manipulation through buzz".**
- *Evidence:* Rasooly & Rozzi call for studying "manipulation through buzz" and optimal manipulation. Dai, Jia & Yu document settlement manipulation on Polymarket 5-minute contracts. Polymarket-v1 and the Jia et al. suite make trades, comments and wallets public. Existing detection is network-only (Sirolly et al.) or single-author leakage scores (Nechepurenko series, 2605.00493 and related).
- *Why A/A\*:* A new multimodal temporal-graph task on a market that is fast-growing and politically salient. Fits KDD, CIKM, WWW and ICWSM, or ACL/EMNLP if the focus is the comment-text side.
- *Feasibility:* High. Data is public and the models are GNN plus a small LM. Labels are the bottleneck; options are weak supervision from settlement-time patterns (Dai et al.) and known insider cases.

**G-MI-6 — Market-level amplification of information-injection attacks when traders share a model.**
- *Evidence:* Wang & Saxena (2610.26438) note that agents "read the same feeds under near-identical policies, [so] a single fabricated post can push them into the same trade at the same moment". Their benchmark scores *individual* agent decisions on 15 stocks. Zhang & Stadie (2611.15102) show that one fabricated article shifts LLM forecasts. Byrd (2502.16343) simulates an RL agent posting sentiment to influence others. No one measures the *price impact* of injection as a function of population diversity and market mechanism (for example continuous vs batch auctions).
- *Why A/A\*:* Links security and robustness work with market design. It also gives a mechanism-design defence to test (frequent batch auctions, source-diversity requirements). Fits NeurIPS, ICAIF and EC workshops, then the main track.
- *Feasibility:* Medium-high. Use an ABM or JAX LOB with small open-LLM traders (cache LLM decisions to stay within compute). Pre-registered fake-news templates avoid real-world harm.

**G-MI-7 — Off-policy, data-driven evaluation of AMM dynamic-fee and LVR-mitigation designs with endogenous LP and arbitrageur response.**
- *Evidence:* Optimal-fee work is stochastic control with exogenous flows (2506.02869, 2508.08152, 2606.21769) or ABMs (Di Nosse & Lillo 2606.23070). Canidio & Fritsch note that flow types cannot be separated in data. Causal protocol-fee studies are just appearing (2607.08525).
- *Why A/A\*:* Bringing OPE and offline RL to logged on-chain swaps is a clean methods transfer and yields a policy-relevant answer. Fits ICAIF and KDD ADS.
- *Feasibility:* Medium. Uniswap swaps (via Dune) and CEX reference prices are public. The difficulty is modelling how LPs and arbitrageurs react to a counterfactual fee, which may need a hybrid of OPE and a structural model.

**G-MI-8 — Mechanism design for LLM bidders: auctions and allocation rules that are robust to miscalibrated, correlated LLM agents.**
- *Evidence:* MarketBench (2604.23897) shows that LLM self-reports are miscalibrated, so auctions built on them misallocate. Zhu, Shah & Parkes (2609.36365) show that interface simplicity changes LLM behaviour. Differentiable economics (JACM'24, GemNet EC'24, KDD'25) assumes classical rational or valuation-sampled bidders. Information design for LLM economies is just beginning (2611.07667).
- *Why A/A\*:* EC and NeurIPS interest is high. "Learned mechanisms trained against LLM-bidder behaviour models" is an open combination.
- *Feasibility:* Medium-low for a solo undergraduate. The theory is demanding and LLM bidder simulation costs API money or GPU time. An empirical-only version (testing classic auction formats with open LLM bidders on calibration and welfare) is feasible but risks being incremental.
