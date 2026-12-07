# Publisher, team, and disciplinary heterogeneity in retraction delay

Data and statistical analyses for the study of publication-to-retraction intervals across publisher groups, author teams, and disciplinary contexts.

The analysis uses a fixed Retraction Watch Database export retrieved on **18 April 2025**. Publications and retractions are both restricted to 2000–2024. The preprocessed study-window file contains 56,752 records; excluding one record without institutional affiliation information gives a main analytic sample of 56,751.

## Run the analysis

The deposited notebook was last run interactively by the author with Python 3.9.13 on Windows. The direct scientific-package versions from that run are listed in `requirements-author.txt` and `outputs/validation/environment.json`.

The analysis was also independently verified with Python 3.12.14 on Windows. `requirements.txt` pins that verification environment; its package versions and execution record are retained as `outputs/validation/environment_reference.json` and `execution_report_reference.json`. The two runs agree on all 20 presentation tables, including significance markers; small differences in unrounded estimates reflect floating-point calculation.

For the Python 3.12 verification environment, install the packages and run:

```bash
python -m pip install -r requirements.txt
python run_analysis.py
python validate.py
```

`run_analysis.py` executes all 22 code cells in `analysis.ipynb` in order, saves their actual outputs in that notebook, and writes tables, figures, and validation results to `outputs/`. It stops at the first error. The driver does not require a Jupyter installation.

For an interactive session in the Python 3.12 verification environment, install `requirements-notebook.txt`, open `analysis.ipynb` in Jupyter or VS Code, and run all cells from the repository directory. For an existing Python 3.9 environment, `requirements-author.txt` records the author's direct scientific dependencies; Jupyter or VS Code kernel support is also needed. The initialisation-cell output has been cleared for presentation. Its code and all subsequent analysis outputs are retained. `validate.py` permits this single cleared setup cell and continues to check the execution records and outputs of the result cells.

`outputs/validation/execution_report.json` identifies whether it records a driver execution or an audit of saved interactive outputs. The current interactive audit has no execution duration because the notebook did not retain timing information. It does not replace the separately retained reference execution record.

## Data

| File | Records | Purpose |
| --- | ---: | --- |
| `data/raw/retraction_watch.csv.gz` | 63,275 | Retained RWDB export used for sample and field validation |
| `data/processed/study_window.csv.gz` | 56,752 | Preprocessed study-window input used to construct the analytic sample |

Both archives contain the retained CSV content without modification. Pandas reads them directly; decompression is not required. The source retrieval date is recorded in `data/provenance.json`. Record titles, names, affiliations, and other source strings retain their original language and spelling.

The statistical workflow starts from the preprocessed study-window file. The raw export independently validates the study-window Record ID set, publication and retraction dates, and the excluded affiliation entry. Team and institution counts are inherited from the processed file. Country counts are recomputed after including Taiwan in China and deduplicating country labels within each publication. The repository documents their analytical use; it does not reconstruct the upstream affiliation-parsing process. See [data documentation](data/README.md) and [variable definitions](docs/variables.md).

## Analysis

The dependent variable is `ln(RetractionDelay + 1)`. Models 1–3 add team size, collaboration and case covariates, and publisher indicators in sequence. Model 4 adds disciplinary, document-type, and publication-year indicators. Model A contains all Model 4 controls except publisher indicators, providing the nested publisher-block comparison.

OLS inference uses HC3 standard errors. The analysis also includes cohort and document-type estimates, alternative estimators, sample restrictions, expanded publisher groups, and alternative reason measures. Spearman intervals use 1,000 paired-record bootstrap samples with seed 20261114. Sensitivity analyses report their own estimation samples. Full specifications and reason coding are described in [methods](docs/methods.md).

## Outputs

| Location | Contents |
| --- | --- |
| `outputs/tables/Table_2.csv`–`Table_4.csv` | Main numerical tables |
| `outputs/tables/Table_S*.csv` | Supplementary Tables S1–S16, including two S15 panels |
| `outputs/tables/model_coefficients_*.csv` | Unrounded regression estimates and inference |
| `outputs/tables/s10_reproduced.csv` | Unrounded team-size odds ratios and estimation sample sizes |
| `outputs/tables/logit_all_coefficients.csv` | All logistic coefficients on the log-odds scale |
| `outputs/figures/` | Figures 1–6 and Figure S1 |
| `outputs/data/sample_analytic.csv.gz` | Reconstructed analytic sample and derived analysis variables |
| `outputs/validation/` | Execution record, environment, model diagnostics, and input checks |

Table 1 is conceptual and has no numerical reproduction step. Figure data and model estimates are validated; image rendering may vary with fonts and graphics-library versions. The [file index](docs/files.md) maps the numerical outputs to the manuscript.

## Validation

The notebook checks sample counts, raw and processed Record ID agreement, recomputed delays, the reason codebook, design-matrix rank, VIFs, and key model statistics. An independent matrix implementation in `reference_models.py` is compared with the formula implementation of Models 1–3.

Reference values are used only after estimation to check the fixed study inputs. Reported estimates, sample sizes, fit statistics, confidence intervals, and significance markers are taken from the data and fitted models.

`validate.py` checks the saved execution record, notebook outputs, numerical tables, and compressed input files. The numerical summary is in `outputs/validation/analysis_summary.json`.

## Attribution and software license

The source data are attributed to the Retraction Watch Database. Crossref provides [documentation on the database and its fields](https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/). The analyses use the deposited historical files rather than a current database download.

A software license has not been assigned to this deposit. Source-data terms are separate from the software license and are not changed by this repository.
