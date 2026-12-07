# Sleep Hygiene Intervention Study: Pilot Data and Analysis

**Author:** Tailin (Talia) Chen
**Type:** Independent student-led pilot study, 2025
**Version:** 2.0 (December 2026): data-entry correction, re-analysis and documentation update. See [CHANGES.md](CHANGES.md).

---

## Overview

Irregular schedules and screen use before bed are common causes of poor sleep in young adults. This pilot study asked whether two low-cost behavioural interventions, kept for one week, change daytime sleepiness and sleep duration compared with each person's own baseline.

- **Participants:** 28 young adults (aged 18–30) completed the full 12-day protocol and are included in the analysis (Group A n = 15, Group B n = 13). Participants were recruited online, joined a group chat that used nicknames only, and were identified by codes (P001–P030) in all data.
- **Data collection:** daily online questionnaires; all measures are self-reported.
- **Analysis:** Python (pandas, SciPy, matplotlib).

## Study design

Mixed design: every participant has a **5-day baseline** (22–26 Sep 2025) followed by a **7-day intervention** (28 Sep–4 Oct 2025). Each participant was in **one** of two intervention groups, so the groups are compared between subjects and each group is compared with its own baseline.

| Phase / group | Length | What participants did |
|---|---|---|
| Baseline (everyone) | 5 days | Kept their usual routine and logged daily |
| Group A: fixed sleep window | 7 days | Fixed bed and wake times, no caffeine after noon, calm and clean sleep environment |
| Group B: no device before bed | 7 days | No screens 30 min before bed, less artificial light after 22:30, daylight within 1 h of waking |

## Measures

| Measure | How it was recorded |
|---|---|
| **KSS** (Karolinska Sleepiness Scale, 1 = extremely alert, 9 = very sleepy) | Three times a day (morning, afternoon, evening); the daily mean is analysed |
| **Sleep duration (h)** | Computed from self-reported sleep-onset and wake times, handling midnight crossings |
| **Compliance** | Share of the day's assigned tasks completed (0–1); recorded during the intervention phase only |

## Analysis

For every participant: change score = mean during intervention − mean during baseline.

1. **Within each group** (exploratory): one-sample t-test of the change scores against zero.
2. **Between groups:** Welch's t-test on the change scores, with Cohen's d.
3. Compliance is summarised descriptively.

No correction for multiple comparisons was applied; with n = 13–15 per group the study is underpowered, so all results are treated as preliminary.

## Results

| Outcome (intervention − baseline) | Group A (n = 15) | Group B (n = 13) | A vs B |
|---|---|---|---|
| **Δ KSS** | −0.09 ± 0.94, 95% CI [−0.61, 0.44], p = 0.73 | −0.46 ± 0.74, 95% CI [−0.91, −0.01], p = 0.046 | p = 0.25, d = 0.44 |
| **Δ Sleep duration (h)** | +0.28 ± 0.47, 95% CI [0.02, 0.54], p = 0.036 | +0.30 ± 0.94, 95% CI [−0.27, 0.87], p = 0.27 | p = 0.93, d = −0.03 |

Values are mean ± SD. Within-group p-values test the change against zero.

- **Between groups:** no significant difference on either outcome.
- **Within groups (exploratory):** sleepiness fell slightly in Group B (no device before bed), and sleep duration rose by about 17 minutes in Group A (fixed sleep window). Both p-values are just under 0.05, uncorrected, and there was no control group, so these could reflect chance, expectation effects or simply getting used to logging.
- **Compliance:** mean 87.3% ± 10.7% of tasks completed per participant (A: 87.4%, B: 87.2%), so both protocols were feasible to follow for a week.

### Figures

![Daily sleepiness](figures/KSS_trend.png)
![Daily sleep duration](figures/SleepDuration_trend.png)
![Daily compliance](figures/Compliance_rate_trend.png)
![Change in sleepiness by group](figures/delta_kss_boxplot.png)
![Change in sleep duration by group](figures/delta_sleep_boxplot.png)

## Data cleaning and corrections

- Times standardised to `HH:MM`; sleep that crosses midnight is handled in the duration calculation.
- Participant IDs standardised (`P001` format); baseline and intervention records matched by ID.
- **12-hour time entries:** sleep-onset times between 10:00 and 17:59 are read as PM (12 h added). This affected one participant (P015, five baseline nights entered as "11:00"/"11:30", meaning 23:00/23:30), whose baseline sleep had previously been computed as 19.5–20 h. Every corrected entry is listed in [`outputs/data_corrections.csv`](outputs/data_corrections.csv). This correction changed the Group B sleep-duration result reported in version 1.0 (see [CHANGES.md](CHANGES.md)).

## Reproduce the analysis

```bash
pip install -r requirements.txt
python scripts/01_make_combined.py   # merge data, apply corrections -> outputs/combined_dataset.csv
python scripts/02_stats_delta.py     # change scores and tests -> outputs/results_summary.csv
python scripts/03_plot_export.py     # figures -> figures/
```

## Repository structure

```
data/raw/        original questionnaire exports (.xlsx)
data/cleaned/    cleaned baseline and intervention tables (inputs to the pipeline)
src/             helpers: ID standardisation, time correction, sleep duration
scripts/         the three-step pipeline; scripts/legacy/ holds earlier exploratory versions
outputs/         combined dataset, results tables, correction log
figures/         figures used in this README
Supporting Images/  screenshots of recruitment, consent information and data handling
```

## Limitations and next steps

- Small groups (13–15) and no control group, so the study cannot separate intervention effects from practice or expectation effects.
- All measures are self-reported; sleep times entered by hand are prone to errors like the 12-hour-format case above. A next version should validate times at entry and add objective measures (actigraphy or a wearable).
- One week of intervention is short for circadian change; a longer design with a crossover (each person tries both interventions) would give more power.
- Compliance could be added as a covariate in a mixed-effects model of the daily data.

## Ethics and transparency

This was an independent, non-medical behavioural study run during my gap year (2025), not under an institutional review board. Participants received written information about possible risks (for example temporary daytime sleepiness when adjusting schedules), could withdraw at any time, and are identified only by codes; no identifiable information is in this repository. Some code was written with open-source examples and AI-assisted debugging.

Data and materials are also on OSF: <https://osf.io/5s6me/overview>

## License

Code and data are released under the [MIT License](LICENSE).
