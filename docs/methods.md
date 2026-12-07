# Statistical specifications

## Hierarchical OLS models

All main OLS models use `LogRetractionDelay = ln(RetractionDelay + 1)` and HC3 covariance estimates.

| Model | Predictors |
| --- | --- |
| Model 1 | Team size |
| Model 2 | Team size, institution count, country count, subject count, and all-label reason count |
| Model 3 | Model 2 predictors and publisher indicators |
| Model 4 | Model 3 predictors and discipline, document-type, and publication-year indicators |
| Model A | Model 4 controls without publisher indicators |

Publisher coefficients use Other as the reference. Model 4 uses B/T, research article, and publication year 2000 as the indicator references. Model A and Model 4 are estimated on identical observations. Their R² difference, partial R², and HC3 joint Wald test describe the publisher block after the other measured controls are included.

Continuous covariates enter in their analysis units. Taiwan is included in China, and country counts are deduplicated within each publication after harmonisation. VIF calculations retain the single intercept already present in the design matrix and report VIFs for predictors only. Matrix rank, finite VIFs, heteroskedasticity diagnostics, and influential-observation checks are exported.

## Sensitivity analyses

Table S8 uses the Model 3 covariates with zero-day exclusion, median quantile regression, Gamma regression, winsorisation, a bulk-event indicator, bulk-event exclusions, and the unambiguous-date subset. Median quantile regression uses `ln(delay + 1)` and heteroskedasticity-robust quantile covariance. The Gamma model uses the strictly positive response `delay + 1` and a log link.

Publication-year cohorts are 2000–2009, 2010–2019, and 2020–2024. Document-type strata use Model 3 continuous covariates together with disciplinary and publication-year indicators. Expanded publisher grouping and alternative reason measurements use the Model 4 control set. The affiliation audit compares the pre-exclusion and final samples.

Additional coefficient exports include journal-clustered OLS inference, the Model 3 Cook's-distance exclusion, and the fully adjusted sensitivity specifications. Each export identifies the fitted model and its estimation sample size.

## Correlations and group comparisons

Spearman correlations use the six continuous variables reported in Figure 3. Percentile 95% intervals use 1,000 paired-record bootstrap samples, recomputing ranks within each resample, with seed 20261114. Two-sided Spearman p-values are accompanied by Benjamini–Hochberg q-values across the 15 pairs.

Kruskal–Wallis tests compare mutually exclusive document-type and publisher groups. Pairwise publisher comparisons use Mann–Whitney U tests with Bonferroni adjustment. The conference-paper versus research-article effect size is the absolute rank-biserial correlation.

## Substantive-reason network and field associations

The network contains the 20 most frequent substantive labels. Edge weights are Jaccard similarities; edges with weight at least 0.05 are retained. Weighted Louvain detection uses resolution 1 and seed 20261114. Community-specific layouts are used for readability. Node frequencies, community assignments, co-occurrences, and Jaccard weights are exported separately from the image.

Correspondence analysis uses the six-category by seven-field co-occurrence table, retaining all recorded memberships. Phi coefficients describe binary associations between individual labels and field membership. The field-level no-substantive-reason summary uses publications in each field as its denominator.

## Logistic models

Six separate binary logistic models use the presence of a substantive category as the outcome. Continuous predictors are standardised using the sample standard deviation (`ddof=1`). Baseline controls are team size, institution count, country count, and subject count. The controlled specification adds disciplinary and publisher indicators.

Table S10 reports team-size odds ratios per one-standard-deviation increase, Wald 95% confidence intervals, and McFadden pseudo-R². Full coefficient exports use the log-odds scale. Display precision increases when three-decimal rounding would mask whether an interval excludes one. Very small numerical p-values can underflow to zero; manuscript reporting uses inequalities such as `p < 0.001`.

## Interpretation

The outcome measures elapsed time between publication and formal retraction. It combines detection, communication, investigation, decision, and notice preparation. Regression coefficients are conditional associations among recorded retractions, and the R² comparisons describe model fit on the stated samples.
