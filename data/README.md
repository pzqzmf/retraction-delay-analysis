# Study data

The source data were downloaded from the Retraction Watch Database on 18 April 2025. The retrieval date was provided by the study author. The most recent retraction date in the retained raw export is 10 April 2025. The exact historical download endpoint was not retained.

## Deposited inputs

`raw/retraction_watch.csv.gz` contains the retained source export: 63,275 records and 20 columns. `processed/study_window.csv.gz` contains the retained preprocessed study-window file: 56,752 records and 24 columns. Gzip compression changes storage only; the decompressed CSV bytes match the retained source files.

The processed file is restricted to formal retractions whose publication and retraction years are both within 2000–2024. Its inherited author-team, institution, and source country counts were prepared before the statistical workflow in this repository. The analysis includes Taiwan in China and recomputes distinct country counts after harmonisation; publications bearing both labels contribute once to China. The institution- and country-string parsing that produced those counts is not included.

The notebook independently selects the study-window Record IDs from the raw export and compares that set with the processed input. It also recomputes delays from the raw date strings and checks the excluded affiliation entry. Record ID 34181 has an institution count of zero and no affiliation text in the retained source entry. Its exclusion gives the common main sample of 56,751 records.

## Sample flow

| Stage | Records |
| --- | ---: |
| Retained source export | 63,275 |
| Formal retractions | 58,386 |
| Publication and retraction years within 2000–2024 | 56,752 |
| Analytic sample after the affiliation exclusion | 56,751 |

The notebook retains zero-day delays and uses `ln(delay + 1)`. No negative delays occur in the analytic sample. The date check recomputes all 56,751 recorded delays from the raw fields using explicit month-first parsing. Sensitivity models that exclude records or restrict cohorts use their stated estimation samples.

## Source fields and derived variables

Retraction Watch fields include publication metadata, author affiliations, article types, retraction dates, notice types, and reason labels. Lists within source entries are generally separated by semicolons. Original strings are preserved, including non-English publication titles, author names, and affiliations.

The analysis recomputes distinct reason-label counts, substantive-label counts, category indicators, publisher groups, document-type groups, publication years, and the operational disciplinary assignment. The analytical definitions are in `../docs/variables.md`; provenance is recorded in `provenance.json`.

The generated `../outputs/data/sample_analytic.csv.gz` is an output, not an additional input dependency. No live download is required during analysis. Later database updates should not be substituted for these historical files when reproducing the reported results.

Source documentation: [Retraction Watch data at Crossref](https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/).
