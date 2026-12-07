# Background: Sleep Intervention Study

## 1. Introduction

Human physiology follows rhythmic patterns that govern everything from hormone release to cognitive alertness. Among them, the **circadian system** coordinates the balance between sleep and wakefulness. When this internal clock drifts—through irregular schedules, inconsistent light exposure, or social jet lag—cognitive performance and emotional regulation can both decline.

This project examines how simple, behavior-based interventions might strengthen circadian alignment and improve daily alertness. The idea draws on recent studies of **glymphatic clearance** and the link between **circadian rhythms and brain metabolism**, focusing on whether small, consistent habits can produce measurable improvements in rhythmic stability.

---

## 2. Hypothesis and Objectives

**Hypothesis:**  
Behavioral adjustments that reinforce circadian regularity will lead to steadier daytime alertness, as reflected in self-reported *Karolinska Sleepiness Scale (KSS)* scores and sleep duration.

**Objectives:**  
1. Measure subjective alertness three times a day (morning, afternoon, evening) using KSS.  
2. Compare each participant's intervention week with their own baseline, under two conditions (A/B).  
3. Visualize daily trends and per-participant changes.  
4. Develop a reproducible, open-source workflow for behavioral physiology analysis.

---

## 3. Methods Overview

Each participant completed a 5-day baseline followed by a 7-day intervention in **one** of two groups (mixed design: within-subject change, between-group comparison).
Participants (n = 28 analysed) recorded KSS three times a day plus sleep-onset and wake times in daily online questionnaires.

**Procedure:**
- **Baseline (5 days):** normal routine.
- **Intervention A (7 days):** fixed sleep and wake times.
- **Intervention B (7 days):** no screens before bed, less evening light and more morning daylight.
- Data processed in Python (`pandas`, `scipy`, `matplotlib`); see the README for the pipeline.

---

## 4. Results Summary

Neither intervention differed significantly from the other. Within groups, sleepiness decreased slightly in Group B and sleep duration increased slightly in Group A, but these exploratory effects are small, uncorrected and from groups of 13–15 people. Full numbers are in the README.

---

## 5. Discussion

The results are consistent with, but do not demonstrate, the idea that **consistent routines promote circadian stability**.  
The main value of this pilot is a working protocol (high compliance) and an open, reproducible analysis pipeline.  
Limitations include a small sample and reliance on self-reported measures; expanding the dataset and incorporating markers like core-body temperature or melatonin onset would strengthen future work.

---

## 6. Reproducibility Statement

All data and analysis scripts are openly available:  
- **GitHub:** [https://github.com/chentalia317-alt/sleep-hygiene-intervention]  
- **OSF:** [https://osf.io/5s6me/overview]

The repository includes raw and cleaned datasets, a three-step Python pipeline, output tables and figures.  
This documentation is intended to support **transparency, reproducibility, and educational reuse** in behavioral rhythm research.

---

## 7. Reference

- Xie, L., Kang, H., Xu, Q., Chen, M. J., Liao, Y., Thiyagarajan, M., ... & Nedergaard, M. (2013). Sleep drives metabolite clearance from the adult brain. science, 342(6156), 373-377.
- Roenneberg, T., Pilz, L. K., Zerbini, G., & Winnebeck, E. C. (2019). Chronotype and social jetlag: a (self-) critical review. Biology, 8(3), 54.
---

*Authored by [[Talia Chen](https://github.com/chentalia317-alt)] (2025). Independent research on circadian rhythm and behavioral physiology conducted during high school.*
