# File index

## Analysis and documentation

| File | Purpose |
| --- | --- |
| `analysis.ipynb` | All 22 analysis cells, explanatory text, and recorded outputs |
| `run_analysis.py` | Sequential execution of the notebook cells and capture of tables, figures, and execution status |
| `reference_models.py` | Independent design-matrix implementation of Models 1–3 |
| `validate.py` | Checks of saved execution, input counts, numerical tables, and key statistics |
| `requirements.txt` | Exact scientific-package versions from the Python 3.12 verification run |
| `requirements-author.txt` | Direct scientific-package versions from the author's Python 3.9 notebook run |
| `requirements-notebook.txt` | Optional interactive-kernel dependencies |
| `data/README.md` | Input provenance, sample flow, and preprocessing scope |
| `data/provenance.json` | Retrieval date, input record counts, study window, and input roles |
| `docs/variables.md` | Model variables and operational classifications |
| `docs/methods.md` | Estimators, controls, covariance choices, and sensitivity specifications |
| `.gitignore` | Excludes local environments, caches, and temporary files |
| `.gitattributes` | Text line-ending and binary-file handling |

## Manuscript tables

These files are in `outputs/tables/`.

| File | Contents |
| --- | --- |
| `Table_2.csv` | Continuous-variable descriptive statistics |
| `Table_3.csv` | Hierarchical Models 1–3 and Model 3 VIFs |
| `Table_4.csv` | Model 3 and Model 4 coefficients |
| `Table_S1.csv` | Sample screening counts |
| `Table_S2.csv` | Date validation and screening diagnostics |
| `Table_S3.csv` | Frequent recorded publisher names and main-group assignments |
| `Table_S4.csv` | Country frequencies |
| `Table_S5.csv` | Frequent substantive-reason co-occurrences |
| `Table_S6.csv` | Reported investigation involvement by substantive concern |
| `Table_S7.csv` | Share without a substantive label within each field |
| `Table_S8.csv` | Model 3 publisher estimates under alternative estimators and sample definitions |
| `Table_S9.csv` | Publication-year cohort estimates |
| `Table_S10.csv` | Team-size odds ratios, intervals, and pseudo-R² |
| `Table_S11.csv` | Complete reason-label classification |
| `Table_S12.csv` | Affiliation-record sensitivity estimates |
| `Table_S13.csv` | Spearman correlations, bootstrap intervals, p-values, and BH q-values |
| `Table_S14.csv` | Nested publisher-block fit comparison |
| `Table_S15_Panel_A.csv` | Publisher by document-type composition |
| `Table_S15_Panel_B.csv` | Document-type and expanded-publisher estimates |
| `Table_S16.csv` | Alternative reason-count and category-indicator estimates |

## Additional numerical outputs

| File or group | Contents |
| --- | --- |
| `model_coefficients_main_reproduced.csv` | Unrounded Models 1–4 and Model A |
| `model_coefficients_all_reproduced.csv` | Main, stratified, and fully adjusted sensitivity coefficients |
| `model_coefficients_s8.csv` | Unrounded coefficients for the Table S8 specifications |
| `logit_all_coefficients.csv` | All fitted logistic coefficients, standard errors, p-values, and log-odds intervals |
| `s10_reproduced.csv` | Unrounded team-size odds ratios and estimation sample sizes |
| `spearman_inference_reproduced.csv` | Unrounded rank correlations, intervals, and multiplicity-adjusted inference |
| `spearman_matrix_reproduced.csv` | Correlation matrix used in Figure 3 |
| `reason_codebook_reproduced.csv` | Reason-label classes, categories, and observed frequencies |
| `reason_cooccurrence_reproduced.csv` | Co-occurrence matrix for the network labels |
| `reason_jaccard_reproduced.csv` | Jaccard matrix used to select and weight network edges |
| `network_nodes_reproduced.csv` | Network labels, frequencies, and community assignments |
| `phi_matrix_reproduced.csv` | Label by field Phi coefficients |
| `reason_lacking_shares_reproduced.csv` | Field-specific counts and shares without substantive labels |
| `publisher_document_counts_reproduced.csv` | Publisher by mutually exclusive document-type counts |
| `publisher_extended_counts_reproduced.csv` | Main versus expanded publisher-group counts |
| `group_tests_reproduced.csv` | Kruskal–Wallis statistics and effect sizes |
| `publisher_pairwise_reproduced.csv` | Pairwise Mann–Whitney results and Bonferroni-adjusted p-values |
| `vif_model3.csv` | Model 3 predictor VIFs |
| `breusch_pagan.csv` | Model 3 heteroskedasticity diagnostics |

`aud_reproduced.csv` contains the unrounded affiliation-audit publisher coefficients and p-values. `descriptives_reproduced.csv` contains the unrounded descriptive statistics. The two `CA_*_principal_coordinates_*.csv` files contain the category and field coordinates used in Figure 5. The `Table_*.csv` files are the corresponding presentation tables.

## Figures

Files in `outputs/figures/` map to Figures 1–6 and Figure S1 by their filename prefix. The data underlying the figures are computed in the same notebook run. The network node and edge data are also available as separate tables.

## Validation records

| File in `outputs/validation/` | Contents |
| --- | --- |
| `execution_report.json` | Driver execution or saved-interactive-output audit; the record type states which, and unavailable timing is null |
| `execution_report_reference.json` | Separately retained Python 3.12 driver execution record |
| `environment_reference.json` | Package versions for that reference execution |
| `word_table_validation.csv` | Numeric cells and significance markers checked against the 20 Word tables |
| `environment.json` | Python, platform, and scientific-library versions |
| `analysis_summary.json` | Unrounded key statistics, model sample sizes, and diagnostics |
| `key_statistics_validation.csv` | Computed statistics compared with fixed-study reference values |
| `sample_ID_validation.csv` | Raw versus processed study-window Record ID comparison |
| `independent_model_check.csv` | Formula and design-matrix model comparisons |
| `bulk_definition_audit.csv` | Cluster counts under recorded-name and pooled-group definitions |
| `bulk_definition_changed_records.csv` | Records with different cluster classifications under the two definitions |
| `influence_audit.csv` | Record-level Cook's distance and the `4/n` exclusion indicator |
| `country_harmonisation_audit.csv` | Recorded and harmonised country counts, with the changed-record indicator |
