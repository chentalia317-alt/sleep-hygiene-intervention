"""Step 2: per-participant change scores (intervention mean - baseline mean) and tests.

For each metric and group: n, mean, SD, 95% CI, and a one-sample t-test of the
change against zero (within-group, exploratory). Between groups: Welch t-test
and Cohen's d. Compliance is summarized descriptively (recorded only during
the intervention phase).
"""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

METRICS = {"kss_mean": "Delta KSS (1-9)", "sleep_duration_h": "Delta sleep duration (h)"}


def deltas(df, metric):
    base = df[df.phase == "baseline"].groupby("participant_id")[metric].mean()
    inter = df[df.phase == "intervention"].groupby("participant_id")[metric].mean()
    groups = df[df.phase == "intervention"].groupby("participant_id")["group"].first()
    return (inter - base).dropna().to_frame("delta").join(groups, how="inner")


def describe(x):
    n = len(x); m = x.mean(); sd = x.std(ddof=1)
    half = stats.t.ppf(0.975, n - 1) * sd / np.sqrt(n)
    p_within = stats.ttest_1samp(x, 0).pvalue
    return n, m, sd, m - half, m + half, p_within


def cohens_d(a, b):
    sp = np.sqrt(((len(a) - 1) * a.var(ddof=1) + (len(b) - 1) * b.var(ddof=1)) / (len(a) + len(b) - 2))
    return (a.mean() - b.mean()) / sp


def main(infile, outfile, comp_out):
    df = pd.read_csv(infile, encoding="utf-8-sig")
    rows = []
    for metric, label in METRICS.items():
        d = deltas(df, metric)
        a = d.loc[d.group == "A", "delta"]; b = d.loc[d.group == "B", "delta"]
        row = {"metric": label}
        for g, x in (("A", a), ("B", b)):
            n, m, sd, lo, hi, p = describe(x)
            row.update({f"{g}_n": n, f"{g}_mean": m, f"{g}_sd": sd, f"{g}_ci_low": lo,
                        f"{g}_ci_high": hi, f"{g}_p_vs_zero": p})
        t = stats.ttest_ind(a, b, equal_var=False)
        row.update({"welch_t": t.statistic, "welch_p": t.pvalue, "cohens_d_A_minus_B": cohens_d(a, b)})
        rows.append(row)
    out = pd.DataFrame(rows)
    Path(outfile).parent.mkdir(parents=True, exist_ok=True)
    out.round(3).to_csv(outfile, index=False, encoding="utf-8-sig")
    print(out.round(3).T.to_string())

    inter = df[df.phase == "intervention"]
    per_p = inter.groupby(["group", "participant_id"])["compliance"].mean().reset_index()
    comp = per_p.groupby("group")["compliance"].agg(["count", "mean", "std"])
    comp.loc["All"] = [len(per_p), per_p.compliance.mean(), per_p.compliance.std(ddof=1)]
    comp.round(3).to_csv(comp_out, encoding="utf-8-sig")
    print(comp.round(3).to_string())


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--infile", default="outputs/combined_dataset.csv")
    ap.add_argument("--out", default="outputs/results_summary.csv")
    ap.add_argument("--compliance_out", default="outputs/compliance_summary.csv")
    args = ap.parse_args()
    main(args.infile, args.out, args.compliance_out)
