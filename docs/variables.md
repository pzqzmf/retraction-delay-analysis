# Variables

## Main analysis variables

| Analysis name | Input or construction | Analytical use |
| --- | --- | --- |
| `RetractionDelay` | Recorded delay, validated against raw retraction date minus publication date | Publication-to-retraction interval in days |
| `LogRetractionDelay` | `ln(RetractionDelay + 1)` | OLS and median-quantile outcome |
| `TeamSize` | Inherited `TeamSize` field in the processed input | Number of listed authors |
| `InstitutionCounts` | Inherited `Institution-counts` field | Institutional breadth of collaboration |
| `CountryCounts` | Number of distinct country labels after including Taiwan in China and deduplicating within each publication | Geographic breadth of collaboration |
| `SubjectCounts` | Inherited `sub-counts` field; checked against distinct RWDB subject codes | Disciplinary breadth |
| `ReasonCounts` | Number of distinct recorded reason labels, after trimming the source label prefix | Main reason-count covariate; includes all four label classes |
| `SubstReasonCounts` | Number of labels coded as substantive reasons | Alternative reason-count covariate |
| `PublisherGroup` | Recorded-name matching described below | Main publisher indicators; reference: Other |
| `ExtendedPublisher` | Main grouping with SAGE, PLOS, and ACM separated from Other | Publisher-group sensitivity analysis |
| `Discipline` | Alphabetically first distinct RWDB subject code | Mutually exclusive regression indicator |
| `DocType` | Ordered article-type matching described below | Mutually exclusive document-type control and stratum |
| `PubYear` | Year of the original publication date | Publication-year control and cohort assignment |

The retained `Subject-counts`, `Sub`, and `First-corresponding` columns are legacy fields. They do not define the model's subject count, disciplinary assignment, or team-size variable. `CountryCountsRecorded` retains the inherited country count for comparison. Taiwan is included in China in both the country distribution and the model covariate; 101 co-labelled publications have a country count lower by one. The deposited source files retain their original strings. Upstream institution-string parsing is outside the deposited workflow.

## Publisher groups

Publisher names are matched case-insensitively in this order:

1. IEEE: names containing `ieee`.
2. Hindawi: names containing `hindawi`.
3. Elsevier: names containing `elsevier`.
4. Springer: names containing `springer`, `nature publishing`, or `biomed central`.
5. Wiley: names containing `wiley`.
6. Taylor & Francis: names containing `taylor and francis`, `taylor & francis`, or `dove press`.
7. Other: remaining recorded names.

Hindawi remains a separate historical brand. These categories do not reconstruct ownership at each publication date. The expanded specification separates recorded SAGE names, including the acquisition-annotated IOS Press names containing `sage`, PLOS names, and ACM names from Other.

## Document types and disciplines

Article types are matched once per record, in the order conference paper, research article, review article, clinical study, and Other. A conference match therefore takes precedence when a record has several source labels. Exact single-label counts in the descriptive text differ from these mutually exclusive model groups.

The seven RWDB codes are B/T, BLS, ENV, HSC, HUM, PHY, and SOC. The alphabetically first distinct code is used for regression and the disciplinary boxplot. All recorded memberships are retained for correspondence analysis and the field-level notice-information summary.

## Reason labels

The 106 observed labels are assigned to 77 substantive reasons, 11 response/procedural labels, 4 investigation-process labels, and 14 administrative/metadata labels. Each substantive label additionally belongs to one of six substantive categories. Category indicators are non-exclusive at the publication level.

`Reason0`–`Reason5` indicate, respectively, research misconduct; data and results unreliability; publication malpractice; publication process issues; ethical and compliance issues; and legal disputes. Records with no substantive label remain in the main analytic sample. The complete operational mapping is exported in `../outputs/tables/Table_S11.csv` and `../outputs/tables/reason_codebook_reproduced.csv`.

## Bulk-event indicators

Same-day clusters use the recorded `Publisher`, `Journal`, and `RetractionDate` fields. They do not use `PublisherGroup`. The primary threshold is at least 10 records per cluster. Thresholds of 5 and 20, and a ±3-day window within the same recorded publisher and journal, are used in the sensitivity analyses.
