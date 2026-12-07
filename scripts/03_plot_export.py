"""Step 3: figures.

- Box plots of per-participant change scores by group (with individual points).
- Daily trends (mean +/- SD) across the 12 study days, by group.
"""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

GROUPS = {"A": "A: Fixed sleep window", "B": "B: No device before bed"}
COLORS = {"A": "#2a6f97", "B": "#c8553d"}


def deltas(df, metric):
    base = df[df.phase == "baseline"].groupby("participant_id")[metric].mean()
    inter = df[df.phase == "intervention"].groupby("participant_id")[metric].mean()
    groups = df[df.phase == "intervention"].groupby("participant_id")["group"].first()
    return (inter - base).dropna().to_frame("delta").join(groups, how="inner")


def box(df, metric, ylabel, title, out):
    d = deltas(df, metric)
    data = [d.loc[d.group == g, "delta"] for g in GROUPS]
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.boxplot(data, tick_labels=list(GROUPS.values()), widths=0.5, showfliers=False)
    rng = np.random.default_rng(0)
    for i, (g, x) in enumerate(zip(GROUPS, data), start=1):
        ax.scatter(i + rng.uniform(-0.08, 0.08, len(x)), x, color=COLORS[g], alpha=0.7, s=22)
    ax.axhline(0, color="grey", lw=1, ls="--")
    ax.set_ylabel(ylabel); ax.set_title(title)
    fig.tight_layout(); fig.savefig(out, dpi=200); plt.close(fig)
    print(f"[OK] saved {out}")


def trend(df, metric, ylabel, title, out, baseline_days=5, clip=None):
    fig, ax = plt.subplots(figsize=(7, 4.5))
    for g in GROUPS:
        s = df[df.group == g].groupby("study_day")[metric].agg(["mean", "std"])
        ax.plot(s.index, s["mean"], marker="o", color=COLORS[g], label=GROUPS[g])
        lo, hi = s["mean"] - s["std"], s["mean"] + s["std"]
        if clip:
            lo, hi = lo.clip(*clip), hi.clip(*clip)
        ax.fill_between(s.index, lo, hi, color=COLORS[g], alpha=0.12)
    if baseline_days:
        ax.axvspan(0.5, baseline_days + 0.5, color="grey", alpha=0.08)
        ax.text((baseline_days + 1) / 2, ax.get_ylim()[1], "Baseline", ha="center", va="top", fontsize=9)
        ax.text(baseline_days + 4, ax.get_ylim()[1], "Intervention", ha="center", va="top", fontsize=9)
    ax.set_xticks(range(int(df.study_day.min()), int(df.study_day.max()) + 1))
    ax.set_xlabel("Study day"); ax.set_ylabel(ylabel); ax.set_title(title)
    ax.legend(frameon=False, fontsize=9, loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2); ax.grid(alpha=0.3, ls="--")
    fig.tight_layout(); fig.savefig(out, dpi=200); plt.close(fig)
    print(f"[OK] saved {out}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--infile", default="outputs/combined_dataset.csv")
    ap.add_argument("--outdir", default="figures")
    args = ap.parse_args()
    df = pd.read_csv(args.infile, encoding="utf-8-sig")
    o = Path(args.outdir); o.mkdir(parents=True, exist_ok=True)
    box(df, "kss_mean", "Change in mean KSS (intervention - baseline)", "Change in sleepiness by group", o / "delta_kss_boxplot.png")
    box(df, "sleep_duration_h", "Change in sleep duration, h", "Change in sleep duration by group", o / "delta_sleep_boxplot.png")
    trend(df, "kss_mean", "Mean daily KSS (1 = very alert, 9 = very sleepy)", "Daily sleepiness (mean ± SD)", o / "KSS_trend.png")
    trend(df, "sleep_duration_h", "Sleep duration, h", "Daily sleep duration (mean ± SD)", o / "SleepDuration_trend.png")
    inter = df[df.phase == "intervention"].copy()
    inter["compliance_pct"] = inter["compliance"] * 100
    trend(inter, "compliance_pct", "Tasks completed, %", "Daily compliance during intervention (mean ± SD, capped at 100%)", o / "Compliance_rate_trend.png", baseline_days=0, clip=(0, 100))
