# Changes

## 2.0 (December 2026)

**Data correction**
- Found that participant P015 entered five baseline sleep-onset times in 12-hour format ("11:00" meaning 23:00). Their baseline sleep was being computed as 19.5–20 h per night.
- Added a documented rule (onset between 10:00 and 17:59 is read as PM) in `src/ids_and_columns.py`; corrected rows are logged in `outputs/data_corrections.csv`.

**Effect on results**

| | Version 1.0 README | Version 2.0 |
|---|---|---|
| Group B Δ sleep duration | −0.37 h (data actually gave −0.62 ± 3.68 h, driven by P015) | +0.30 ± 0.94 h |
| A vs B, sleep duration | p = 0.40 | p = 0.93 |
| SDs reported for Δ KSS | 0.62 / 1.17 (copied in error) | 0.94 / 0.74 |
| Compliance | 86.4% ± 7.2% | 87.3% ± 10.7% (per-participant means) |

The KSS results did not change; only their reported SDs were corrected.

**Documentation**
- README rewritten so design, sample size (28 analysed), baseline length (5 days) and measures (self-report only, KSS three times a day) are stated consistently.
- Added within-group tests, 95% confidence intervals and Cohen's d to the results table.
- Removed the "All rights reserved / redistribution prohibited" lines that contradicted the MIT License.

**Repository**
- Removed the committed Python virtual environment (`.venv`, ~390 MB) and added `.gitignore`.
- Removed the GitHub traffic-tracking workflow and scripts (unrelated to the study; the workflow had a misspelled username).
- Pipeline consolidated into `scripts/01–03`; earlier scripts moved to `scripts/legacy/`. Stale derived tables and plots in `data/cleaned/` were removed; outputs now live in `outputs/` and `figures/`.
- Fixed raw file names (`intervention_B_raw.xlsx.xlsx` → `intervention_B_raw.xlsx`).
