import numpy as np
import pandas as pd


def norm_pid(x: str):
    """Standardize participant IDs, e.g. 'p1' -> 'P001'."""
    s = str(x).strip().replace(" ", "").upper()
    if s.startswith("P"):
        s = s[1:]
    digits = "".join(ch for ch in s if ch.isdigit())
    return f"P{int(digits):03d}" if digits.isdigit() else np.nan


def _to_minutes(hhmm: pd.Series) -> pd.Series:
    t = pd.to_datetime(hhmm.astype(str).str.slice(0, 5), format="%H:%M", errors="coerce")
    return t.dt.hour * 60 + t.dt.minute


def fix_12h_onset(df: pd.DataFrame):
    """Correct sleep-onset times that were typed in 12-hour format.

    A sleep onset between 10:00 and 17:59 is not plausible for a night's sleep
    in this protocol (it would imply 13-20 h in bed), so it is read as PM and
    12 h are added. Returns the corrected frame and the rows that were changed.
    """
    df = df.copy()
    onset = _to_minutes(df["sleep_onset_time"])
    mask = onset.between(10 * 60, 18 * 60 - 1)
    changed = df.loc[mask, ["participant_id", "date", "sleep_onset_time"]].copy()
    fixed = onset[mask] + 12 * 60
    df.loc[mask, "sleep_onset_time"] = [f"{m // 60:02d}:{m % 60:02d}" for m in fixed.astype(int)]
    changed["corrected_onset"] = df.loc[mask, "sleep_onset_time"].values
    return df, changed


def add_sleep_duration(df: pd.DataFrame) -> pd.DataFrame:
    """Sleep duration in hours from onset and wake time, handling midnight crossings."""
    onset = _to_minutes(df["sleep_onset_time"])
    wake = _to_minutes(df["wake_time"])
    dur = (wake - onset) % (24 * 60)
    df["sleep_duration_h"] = dur / 60.0
    return df


def harmonize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Unify column names and add kss_mean and sleep_duration_h."""
    if "sleep_duration_hr" in df.columns and "sleep_duration_h" not in df.columns:
        df = df.rename(columns={"sleep_duration_hr": "sleep_duration_h"})
    kss_cols = [c for c in ["kss_morning", "kss_afternoon", "kss_evening"] if c in df.columns]
    if kss_cols:
        df["kss_mean"] = df[kss_cols].mean(axis=1)
    if {"sleep_onset_time", "wake_time"} <= set(df.columns):
        df = add_sleep_duration(df)
    return df
