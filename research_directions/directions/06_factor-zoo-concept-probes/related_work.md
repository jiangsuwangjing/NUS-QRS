# Related work — factor-zoo-concept-probes (verified 2026-12-12)

Every entry below was verified on 2026-12-12 with `lit.py verify` (arXiv API or Crossref) or, when the arXiv API was rate-limited, from the arXiv abstract page's citation metadata. Venues come from that output; "arXiv preprint" means no venue was given. ★ marks the closest papers from screening.

## A. Closest work: interpretable or attributed deep factor models
1. ★ [The Hidden Structure of the Factor Zoo: When Asset Pricing Meets Kolmogorov-Arnold](https://arxiv.org/abs/2611.41373) (arXiv preprint, Nov 2026; SSRN 10.2139/ssrn.7739758). Liu, Wang, Xu & Zhang (KAPM).
   - **What it does:** builds an interpretable KAN factor model on JKP stock-level data. It attributes its own factors to the 13 JKP themes using input-side spline importance, and tests KAPM3 against the 152 anomalies one at a time.
   - **Relation:** the main threat. It is architecture-specific and input-side. It has no audit of other models, no joint sparse spanning, no rotation-invariant or selection-valid inference, no placebo null, no anticipation test, and it needs WRDS.
2. ★ [Interpretable Factors of Firm Characteristics](https://arxiv.org/abs/2508.02253) (arXiv preprint, 2025). Jiao, Zhou, Zhu & Zhu (C-IPCA).
   - **What it does:** labels IPCA factors by restricting loadings to clusters of characteristics.
   - **Relation:** this is interpretability by construction in a linear model. It is a comparison point; it does not audit trained deep models.
3. ★ [Neural Instrumented Factorization: Learning Dynamic Asset Pricing Factors and Loadings through Characteristics Control](https://doi.org/10.1145/3746252.3761049) (CIKM 2025). Uddin (NeurIF).
   - **What it does:** an attention factor model whose training includes penalties that align it with characteristics.
   - **Relation:** shows that CIKM fits this kind of work. Its alignment is imposed during training and it has no dictionary inference.
4. ★ [Deep Learning in Characteristics-Sorted Factor Models](https://arxiv.org/abs/1805.01104) (arXiv 2018; J. Financ. Quant. Anal. 2024). Feng, He, Polson & Xu.
   - **What it does:** uses deep characteristic-sorted factors to price anomalies.
   - **Relation:** works in the opposite direction, with deep factors explaining anomalies.
5. [KAN based Autoencoders for Factor Models](https://arxiv.org/abs/2408.02694) (arXiv preprint, 2024). Wang & Singh.
   - **What it does:** a KAN conditional autoencoder.
   - **Relation:** one of the architectures to audit (KAN-AE).
6. [Nonlinear Factor Decomposition via Kolmogorov-Arnold Networks: A Spectral Approach to Asset Return Analysis](https://arxiv.org/abs/2603.28257) (arXiv preprint, 2026). Breazu.
   - **What it does:** KAN-based factor decomposition of returns.
   - **Relation:** related KAN interpretability. It does not use a dictionary of anomalies.
7. [Interpretable machine learning for asset pricing](https://doi.org/10.1016/j.ecosta.2026.09.004) (Econometrics and Statistics, 2026). Kapetanios, Kempf & Massacci.
   - **What it does:** explains ML return models at the level of characteristics.
   - **Relation:** feature-level, not factor-dictionary level.
8. [Interpreting Firm Characteristic Behaviors in Machine Learning Asset Pricing Models](https://doi.org/10.2139/ssrn.6072868) (SSRN, 2026). Li, Wu & Yang.
   - **What it does:** post-hoc characteristic-sensitivity analysis.
   - **Relation:** feature-side as well. A comparison for our probes.
9. [An Information Bottleneck Asset Pricing Model](https://arxiv.org/abs/2507.23218) (arXiv preprint, 2025). Sun.
   - **What it does:** a bottleneck-regularised pricing model.
   - **Relation:** interpretable by design. It does not audit other models.
10. [Interpretable Deep Learning for Stock Returns: A Consensus-Bottleneck Asset Pricing Model](https://arxiv.org/abs/2512.16251) (arXiv preprint, 2025; SSRN 10.2139/ssrn.5165817 as "A Consensus-Bottleneck Asset Pricing Model"). Kim, Jeong & Jang.
    - **What it does:** analyst consensus serves as a bottleneck. The paper reports priced variation that canonical factors do not span.
    - **Relation:** its spanning claim concerns FF-type factors, not the full anomaly dictionary.
11. [Variational Autoencoder Asset Pricing models with economic restrictions](https://doi.org/10.1016/j.iref.2026.105402) (Int. Rev. Econ. & Finance, 2026). Chen, Wang & Huang.
    - **What it does:** a VAE pricing model with economic restrictions.
    - **Relation:** a candidate for the VAE architecture we audit.

## B. Deep and latent factor or SDF models (objects to audit)
12. [Autoencoder asset pricing models](https://doi.org/10.1016/j.jeconom.2020.07.009) (J. Econometrics, 2021). Gu, Kelly & Xiu.
    - **What it does:** the conditional autoencoder (CA1–CA3).
    - **Relation:** a core audited model.
13. [Empirical Asset Pricing via Machine Learning](https://doi.org/10.1093/rfs/hhaa009) (RFS, 2020). Gu, Kelly & Xiu.
    - **What it does:** introduces the 94-characteristic set.
    - **Relation:** this set is the pre-2016 input for the anticipation test.
14. [Deep Learning in Asset Pricing](https://doi.org/10.1287/mnsc.2023.4695) (Management Science, 2024). Chen, Pelger & Zhu.
    - **What it does:** the GAN-based deep SDF.
    - **Relation:** an audited model.
15. [Artificial Intelligence Asset Pricing Models](https://doi.org/10.3386/w33351) (NBER WP w33351, 2025). Kelly, Kuznetsov, Malamud & Xu.
    - **What it does:** transformer SDF (AIPM).
    - **Relation:** the basis for "AIPM-lite".
16. [Conditional Asset Pricing Transformer](https://arxiv.org/abs/2611.19783) (arXiv preprint, Nov 2026). Fu, Kong, Li & Mao (CAP-T).
    - **What it does:** a recent transformer SDF.
    - **Relation:** a possible extra audited model.
17. [Large and Deep Factor Models](https://arxiv.org/abs/2402.06635) (arXiv preprint, 2024). Kelly, Kuznetsov, Malamud & Zhang.
    - **What it does:** theory and evidence on very deep SDFs.
    - **Relation:** flagged in the novelty check as one to watch.
18. [Characteristics are covariances: A unified model of risk and return](https://doi.org/10.1016/j.jfineco.2019.05.001) (JFE, 2019). Kelly, Pruitt & Su.
    - **What it does:** IPCA.
    - **Relation:** the linear reference model.
19. [Factors That Fit the Time Series and Cross-Section of Stock Returns](https://doi.org/10.1093/rfs/hhaa020) (RFS, 2020). Lettau & Pelger.
    - **What it does:** RP-PCA.
    - **Relation:** a linear completeness baseline.
20. [Deep Fundamental Factor Models](https://arxiv.org/abs/1903.07677) (arXiv preprint, 2019). Dixon & Polson. Another deep factor model; a search hit.
21. [Deep Partial Least Squares for Empirical Asset Pricing](https://arxiv.org/abs/2206.10014) (arXiv preprint, 2022). Dixon, Polson & Goicoechea. Deep PLS; a search hit.
22. [Stochastic Discount Factors with Cross-Asset Spillovers](https://arxiv.org/abs/2602.20856) (arXiv preprint, 2026). Avramov & He.
    - **What it does:** an SDF with cross-asset interactions.
    - **Relation:** the only screening query 1 hit. It does not audit models.
23. [From Factor Models to Deep Learning: Machine Learning in Reshaping Empirical Asset Pricing](https://arxiv.org/abs/2403.06779) (arXiv preprint, 2024). Ye et al. A survey.
24. [Autoencoders for International Equity Markets](https://doi.org/10.2139/ssrn.7461560) (SSRN, 2026). Yuan.
    - **What it does:** autoencoders on international equities. The abstract has not been read.
    - **Relation:** watch for overlap with testbed T2.

## C. Factor zoo, spanning and selection inference
25. [Taming the Factor Zoo: A Test of New Factors](https://doi.org/10.1111/jofi.12883) (JF, 2020). Feng, Giglio & Xiu.
    - **What it does:** double-selection test of a new factor against about 150 factors.
    - **Relation:** our inference backbone. We extend it to rotation-invariant, multi-factor deep latents.
26. [Inference on Treatment Effects After Selection Amongst High-Dimensional Controls](https://arxiv.org/abs/1201.0224) (arXiv 2011; REStud). Belloni, Chernozhukov & Hansen. Double-selection theory.
27. [Stability Selection](https://arxiv.org/abs/0809.2932) (arXiv 2008; JRSS-B). Meinshausen & Bühlmann. Error-controlled selection of dictionary atoms.
28. [Interpreting Factor Models](https://doi.org/10.1111/jofi.12612) (JF, 2018). Kozak, Nagel & Santosh.
    - **What it does:** relates principal components of anomalies to the SDF.
    - **Relation:** the linear ancestor of this idea.
29. [Shrinking the cross-section](https://doi.org/10.1016/j.jfineco.2019.06.008) (JFE, 2020). Kozak, Nagel & Santosh. An SDF estimated directly over the anomaly space; a baseline.
30. [Bayesian Solutions for the Factor Zoo: We Just Ran Two Quadrillion Models](https://doi.org/10.1111/jofi.13197) (JF, 2022). Bryzgalova, Huang & Julliard. Bayesian factor selection; cited by KAPM.
31. [… and the Cross-Section of Expected Returns](https://doi.org/10.1093/rfs/hhv059) (RFS, 2015). Harvey, Liu & Zhu. Multiple testing in the factor zoo.
32. [Inferential Theory for Pricing Errors with Latent Factors and Firm Characteristics](https://doi.org/10.1287/mnsc.2025.04971) (Management Science, 2026). Choi & Yuan.
    - **What it does:** inference for alphas under latent factors.
    - **Relation:** may help with testing the residual SDF.
33. [Factor Zoo Meets the News Library](https://doi.org/10.2139/ssrn.7693359) (SSRN, 2026). Didisheim, Kelly, Pourmohammadi & Tian.
    - **What it does:** links factors to news text.
    - **Relation:** a different concept source (text). It does not audit deep latents.
34. [The Evolution of Predictive Analytics … From Factor Zoo to Factor Refinery](https://doi.org/10.70267/fer.v3n4.143161) (Financial Economics Research, 2026). Wu. A review.
35. [Is the Cross-asset Spillover Network Real? Identification and the Limits of Estimated Interaction Matrices](https://doi.org/10.2139/ssrn.6957600) (SSRN, 2026). Wu.
    - **What it does:** identification limits of estimated interaction matrices.
    - **Relation:** the same concern as our rotation and identifiability point.
36. "Factors or Fake" (SSRN, title-only search hit) **[unverified]**. Its metadata could not be confirmed, so it is not in references.bib.

## D. Anomaly data and post-publication decay
37. [Open Source Cross-Sectional Asset Pricing](https://doi.org/10.1561/104.00000112) (Critical Finance Review, 2022). Chen & Zimmermann. The OSAP dictionary and placebo portfolios.
38. [Is There a Replication Crisis in Finance?](https://doi.org/10.1111/jofi.13249) (JF, 2023). Jensen, Kelly & Pedersen. The JKP factors and 13 themes.
39. [Does Academic Research Destroy Stock Return Predictability?](https://doi.org/10.1111/jofi.12365) (JF, 2016). McLean & Pontiff.
    - **What it does:** documents post-publication decay of anomalies.
    - **Relation:** motivates the anticipation test.

## E. Interpretability methods transferred from ML
40. [Understanding intermediate layers using linear classifier probes](https://arxiv.org/abs/1610.01644) (arXiv preprint, 2016). Alain & Bengio. Linear probes.
41. [Interpretability Beyond Feature Attribution: Quantitative Testing with Concept Activation Vectors (TCAV)](https://arxiv.org/abs/1711.11279) (arXiv 2017; ICML 2018). Kim et al. The directional concept test.
42. [Sparse Autoencoders Find Highly Interpretable Features in Language Models](https://arxiv.org/abs/2309.08600) (arXiv preprint, 2023). Cunningham, Ewart, Riggs, Huben & Sharkey.
    - **What it does:** dictionary learning on activations.
    - **Relation:** in LLMs this lacks ground-truth concepts, which finance supplies.
43. [Sparse Autoencoders as Implicit Diversification Regularisers for Cross-Sectional Cryptocurrency Returns](https://arxiv.org/abs/2610.39205) (arXiv preprint, 2026). Han & Qu.
    - **What it does:** SAEs on crypto returns.
    - **Relation:** explicitly does not identify factors.
44. [Interpretable Company Similarity with Sparse Autoencoders](https://arxiv.org/abs/2412.02605) (arXiv preprint, 2024). Molinari et al.
    - **What it does:** SAE features for firm similarity.
    - **Relation:** concerns firm similarity, not pricing factors.
45. [SAE-FiRE: Enhancing Earnings Surprise Predictions Through Sparse Autoencoder Feature Selection](https://arxiv.org/abs/2505.14420) (arXiv preprint, 2025). Zhang et al.
    - **What it does:** SAE features for predicting earnings surprises.
    - **Relation:** has no factor dictionary.
46. [Sparse Latent Factor Forecaster (SLFF) with Iterative Inference for Transparent Multi-Horizon Commodity Futures Prediction](https://arxiv.org/abs/2505.06795) (arXiv preprint, 2025). Gupta.
    - **What it does:** sparse latent factors for commodities.
    - **Note:** novelty_check.md query 15 calls this "RSAE commodities". Its verified title is SLFF. The arXiv id is correct.
