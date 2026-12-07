"""Step 1: merge baseline and intervention data into one long-format dataset.

Also applies the documented 12-hour-format correction to sleep-onset times
and writes a log of every corrected row.
"""
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import argparse
from pathlib import Path
import pandas as pd
from src.ids_and_columns import norm_pid, harmonize_columns, fix_12h_onset

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--baseline", default="data/cleaned/baseline_cleaned_v7.csv")
    ap.add_argument("--a", default="data/cleaned/intervention_A_cleaned.csv")
    ap.add_argument("--b", default="data/cleaned/intervention_B_cleaned.csv")
    ap.add_argument("--out", default="outputs/combined_dataset.csv")
    ap.add_argument("--log", default="outputs/data_corrections.csv")
    args = ap.parse_args()

    base = pd.read_csv(args.baseline, encoding="utf-8-sig")
    A = pd.read_csv(args.a, encoding="utf-8-sig")
    B = pd.read_csv(args.b, encoding="utf-8-sig")

    for df in (base, A, B):
        df["participant_id"] = df["participant_id"].map(norm_pid)

    base["phase"] = "baseline"
    A["phase"] = "intervention"; A["group"] = "A"
    B["phase"] = "intervention"; B["group"] = "B"

    # Each participant belongs to one group; copy it onto their baseline rows.
    group_of = pd.concat([A, B]).groupby("participant_id")["group"].first()
    base["group"] = base["participant_id"].map(group_of)

    logs = []
    frames = []
    for df in (base, A, B):
        df, changed = fix_12h_onset(df)
        changed["phase"] = df["phase"].iloc[0]
        logs.append(changed)
        frames.append(harmonize_columns(df))

    combined = pd.concat(frames, ignore_index=True)
    combined["date"] = pd.to_datetime(combined["date"])
    combined["study_day"] = combined.groupby("participant_id")["date"].rank(method="dense").astype(int)
    combined["date"] = combined["date"].dt.strftime("%Y-%m-%d")

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    combined.to_csv(args.out, index=False, encoding="utf-8-sig")
    log = pd.concat(logs, ignore_index=True)
    log.to_csv(args.log, index=False, encoding="utf-8-sig")
    print(f"[OK] saved {args.out} ({combined['participant_id'].nunique()} participants, {len(combined)} rows)")
    print(f"[OK] {len(log)} sleep-onset entries corrected, logged in {args.log}")
