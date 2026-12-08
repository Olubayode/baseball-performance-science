"""Original notebook calculations for a single pitching session."""

import pandas as pd

import numpy as np

vars_of_interest = ["pelvis_rot_vel", "torso_rot_glob_vel", "glove_knee_vel", "torso_side"]

def normalize_timeseries(df):
    use_cols = ["pitch_id", "event", "time_from_max_hand"]
    assert all(c in df.columns for c in use_cols), "Expected core columns missing."
    df = df.copy()
    # ensure sorting within pitch
    df.sort_values(["pitch_id", "index"], inplace=True, ignore_index=True)

    norm_rows = []
    for pid, g in df.groupby("pitch_id", sort=False):
        g = g.copy()

        # Release index: closest to 0 in time_from_max_hand OR explicit event
        rel_idx_candidates = g.index[g["event"].astype(str).str.contains("max_dom_hand_velo", na=False)]
        if len(rel_idx_candidates) > 0:
            rel_idx = rel_idx_candidates[0]
        else:
            # closest to zero
            rel_idx = (g["time_from_max_hand"].abs()).idxmin()

        # Foot contact proxy: 'max_stride' if present else first row
        fc_candidates = g.index[g["event"].astype(str).str.contains("max_stride", na=False)]
        fc_idx = fc_candidates[0] if len(fc_candidates) > 0 else g.index.min()

        # ensure ordering
        if fc_idx >= rel_idx:
            # fallback: use earliest as fc, latest as release
            fc_idx = g.index.min()
            rel_idx = g.index.max()

        window = g.loc[fc_idx:rel_idx].copy()
        # create a 0..100 time axis
        n = len(window)
        if n < 5:
            continue  # skip too-short records
        window["t_pct"] = np.linspace(0, 100, n)
        window["pitch_id"] = pid
        norm_rows.append(window)

    if not norm_rows:
        return None
    out = pd.concat(norm_rows, axis=0, ignore_index=True)
    return out

def summarize_curves(norm_df, label):
    if norm_df is None:
        return {}
    df = norm_df.copy()
    df["t_pct_i"] = df["t_pct"].round().astype(int).clip(0,100)
    summaries = {}
    for v in vars_of_interest:
        if v in df.columns:
            grp = df.groupby("t_pct_i")[v]
            mean = grp.mean()
            se = grp.std(ddof=1) / np.sqrt(grp.count())
            lo = mean - 1.96*se
            hi = mean + 1.96*se
            out = pd.DataFrame({
                "t_pct_i": mean.index.values,
                f"{label}_mean": mean.values,
                f"{label}_lo": lo.values,
                f"{label}_hi": hi.values,
            })
            summaries[v] = out
    return summaries

def per_pitch_features(norm_df):
    if norm_df is None:
        return pd.DataFrame()
    df = norm_df.copy()
    df["t_pct_i"] = df["t_pct"].round().astype(int).clip(0,100)

    feats = []
    for pid, g in df.groupby("pitch_id"):
        row = {"pitch_id": pid}
        # t of peaks
        for var in ["pelvis_rot_vel", "torso_rot_glob_vel"]:
            if var in g.columns:
                gi = g.set_index("t_pct_i")
                series = gi[var].astype(float)
                if series.notna().any():
                    t_peak = series.idxmax()
                    row[f"t_peak_{var}"] = t_peak
                    row[f"peak_{var}"] = series.max()
        # release-window stats (95..100%)
        gi = g.set_index("t_pct_i")
        for var, outname in [("glove_knee_vel","lead_knee_vel_release"),
                             ("torso_side","torso_side_release")]:
            if var in gi.columns:
                rel = gi.loc[gi.index.intersection(range(95,101)), var].astype(float)
                if rel.size>0:
                    row[outname] = rel.mean()
        feats.append(row)
    return pd.DataFrame(feats)

def compare_summary(f1, f2, label1="Start1", label2="Start2"):
    keys = sorted(set(f1.columns).intersection(f2.columns) - {"pitch_id"})
    rows = []
    for k in keys:
        a = pd.to_numeric(f1[k], errors="coerce").dropna()
        b = pd.to_numeric(f2[k], errors="coerce").dropna()
        if len(a)>1 and len(b)>1:
            mean_a, mean_b = a.mean(), b.mean()
            std_pooled = np.sqrt(((a.std(ddof=1)**2)+(b.std(ddof=1)**2))/2)
            d = (mean_b - mean_a) / std_pooled if std_pooled>0 else np.nan
            rows.append({
                "metric": k,
                f"{label1}_mean": mean_a,
                f"{label2}_mean": mean_b,
                "delta (B-A)": mean_b - mean_a,
                "Cohen_d": d,
                f"{label1}_n": len(a),
                f"{label2}_n": len(b),
            })
    return pd.DataFrame(rows)

def make_block_sep(feat_df, label):
    df = feat_df.copy()
    if {"t_peak_pelvis_rot_vel","t_peak_torso_rot_glob_vel","lead_knee_vel_release"}.issubset(df.columns):
        df = df.dropna(subset=["t_peak_pelvis_rot_vel","t_peak_torso_rot_glob_vel","lead_knee_vel_release"]).copy()
        df["sep_score_raw"] = -(df["t_peak_torso_rot_glob_vel"] - df["t_peak_pelvis_rot_vel"])
        # z-scores
        df["X_block"] = (df["lead_knee_vel_release"] - df["lead_knee_vel_release"].mean())/df["lead_knee_vel_release"].std(ddof=1)
        df["Y_sep"] = (df["sep_score_raw"] - df["sep_score_raw"].mean())/df["sep_score_raw"].std(ddof=1)
        return df[["pitch_id","X_block","Y_sep"]]
    else:
        print(f"{label}: missing required features for map.")
        return pd.DataFrame()

def quadrant_table(df, label):
    if df is None or df.empty:
        return pd.DataFrame({"label":[label],"Q1":[],"Q2":[],"Q3":[],"Q4":[]})
    def quad(x,y):
        if x>=0 and y>=0: return "Q1"
        if x>=0 and y<0:  return "Q2"
        if x<0 and y>=0:  return "Q3"
        return "Q4"
    q = [quad(x,y) for x,y in zip(df["X_block"], df["Y_sep"])]
    tbl = pd.Series(q).value_counts().reindex(["Q1","Q2","Q3","Q4"]).fillna(0).astype(int)
    out = tbl.reset_index()
    out.columns = ["Quadrant", f"{label}_count"]
    return out
