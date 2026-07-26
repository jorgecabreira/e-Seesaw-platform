#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Jan 31 01:16:37 2026

@author: J. Cabrera-Moreno
        Postdoctoral Fellow
        Evolutionary Cognition Group
        Institute of Evolutionary Anthropology
        University of Zurich


"""

import pandas as pd
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import matplotlib as mpl
from scipy.stats import t
from statsmodels.stats.multitest import multipletests
from datetime import datetime


"""
Formats date column to datetime object
"""
def formatDate(df):
    # Convert the int64 datetime to string, then to datetime
    df['datetime'] = pd.to_datetime(df['date'].astype(str).str[:14], format='%Y%m%d%H%M%S')

    # # Extract the date part
    # df['date'] = df['datetime'].dt.date

    # # Sort by date (important for accurate session assignment)
    # df = df.sort_values(by='date')
    
    return df

def slope_and_r(x, y):
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    if len(x) < 2:
        return np.nan, np.nan
    b, a = np.polyfit(x, y, 1)
    r = np.corrcoef(x, y)[0, 1] if len(x) > 1 else np.nan
    return b, r

def classify_relative_slope(rel, thresh):
    if pd.isna(rel):
        return "insufficient data"
    if rel > thresh:
        return "increasing"
    if rel < -thresh:
        return "decreasing"
    return "stable"

def bootstrap_median_se(x, n_boot=10000, random_state=1):
    x = np.asarray(x.dropna(), dtype=float)
    
    if len(x) < 2:
        return np.nan
    
    rng = np.random.default_rng(random_state)
    boot_medians = [
        np.median(rng.choice(x, size=len(x), replace=True))
        for _ in range(n_boot)
    ]
    
    return np.std(boot_medians, ddof=1)


if __name__ == '__main__':
    
    # Main data file/
    file_path = '/Users/moreno/Desktop/CurrentProjects/Projects/2.eSeesaw/Data/processedData/all_data_eSeesaw_20260504.csv'
    df = pd.read_csv(file_path)
    
    # Filter out old data
    df = df[df['distance']==100]
    df = df[df['stage']=='2026']
    
    # Figure Output
    SAVE_FIG = False
    SAVE_TABLE = False
    
    # Parse date to datetime
    df = formatDate(df)
    DATESTAMP = datetime.now().strftime("%Y%m%d")
    
    is_trigger = (df["object"] == "button") & (df["state"] == "pressed")
    
    # Change family names
    FAM_MAP = {
        "Guapa": "Gp",
        "Lima": "Lm",
        "Grappa": "Gr",
        "Jaja": "Jj",
        "Mulan": "Ml",
        "Jandira": "Jn",
        "Mojita": "Mj"}
    df["family"] = df["family"].replace(FAM_MAP)
    
    STYLE = {
        "paper": {
            "figsize": (3.2, 0.6),
            "fontsize": 8,
            "axes_linewidth": 0.8,
            "tick_width": 0.8,
            "lines_linewidth": 0.8,
            "box_linewidth": 0.8,
            "flier_size": 4,
            "flier_edgewidth": 0.6,
            "scatter_size": 20,
            "ref_linewidth": 1.5},
        "poster": {
            "figsize": (14.5, 4),
            "fontsize": 24,
            "axes_linewidth": 2.5,
            "tick_width": 2.5,
            "lines_linewidth": 2.5,
            "box_linewidth": 2.5,
            "flier_size": 8,
            "flier_edgewidth": 2.0,
            "scatter_size": 300,
            "ref_linewidth": 4.0}}

    # Decide figures' size depending on usage: "poster" / "presentation" / "paper"
    CONTEXT = "poster"
    S = STYLE[CONTEXT]
    
    OUTDIR = Path("Figures")
    FIGSIZE = S["figsize"]
    FONTSIZE = S["fontsize"]
    
    sns.set_theme(style="white", font="Helvetica")

    mpl.rcParams.update({
        "font.size": FONTSIZE,
        "axes.titlesize": FONTSIZE,
        "axes.labelsize": FONTSIZE,
        "xtick.labelsize": FONTSIZE,
        "ytick.labelsize": FONTSIZE,
        "legend.fontsize": FONTSIZE,
    
        "axes.linewidth": S["axes_linewidth"],
        "xtick.major.width": S["tick_width"],
        "ytick.major.width": S["tick_width"],
        "lines.linewidth": S["lines_linewidth"],
    
        "pdf.fonttype": 42,
        "ps.fonttype": 42})

    
    # %%
    # ===============================
    # Figure 1B-up: Session-level engagement
    # ===============================
    # Count occurrences of "pressed" per session
    pressed_counts = df[is_trigger].groupby(['family','session_n']).size().reset_index(name='pressed_count')
    # # Define a shared color palette for 'session'
    # palette = sns.color_palette("tab10", n_colors=len(df['session_n'].unique()))
 
    # Create a 2-panel figure with 4:1 width ratio
    fig, axes = plt.subplots(ncols=2,figsize=(FIGSIZE),sharey=True,gridspec_kw={"width_ratios": [4, 1], "wspace": 0.15},)
    
    # ----- Left panel: families separated ------
    sns.boxplot(
        data=pressed_counts,
        x='family',
        y='pressed_count',
        color='grey',
        width=0.6,
        linewidth=S["box_linewidth"],
        ax=axes[0],
        flierprops=dict(
            marker='o',
            markersize=S["flier_size"],
            markerfacecolor='none',
            markeredgecolor='grey',
            markeredgewidth=S["flier_edgewidth"]
        )
    )
    axes[0].set_ylabel("Triggers per session")
    axes[0].set_xlabel("Family")
                                     
    # # Scatter plot overlay (stripplot)
    # sns.stripplot(data=pressed_counts, 
    #               x='family', 
    #               y='pressed_count', 
    #               color='#34383d',
    #               size=8, 
    #               alpha=0.4, 
    #               jitter=0.2,
    #               ax=axes[0])
    
    # ----- Right panel: all families pooled -----
    sns.boxplot(
        data=pressed_counts,
        y="pressed_count",
        width=0.6,
        linewidth=S["box_linewidth"],
        color='orange',
        ax=axes[1],
        flierprops=dict(
            marker='o',
            markersize=S["flier_size"],
            markerfacecolor='none',
            markeredgecolor='grey',
            markeredgewidth=S["flier_edgewidth"]
        )
    )
    axes[1].set_xlabel("All")
    # axes[1].set_title("All")
    axes[1].set_xticks([])  # keep it visually compact
    
    # Global title
    # fig.suptitle("Triggers per session across marmoset families", y=1.02)
    plt.tight_layout()
    
    if SAVE_FIG:
        plt.savefig(OUTDIR / f"{DATESTAMP}_Fig1B-up_Triggers_per_session_by_family.pdf", format='pdf', pad_inches=0)
    else:
        plt.show()
    
    # Across families, sessions showed substantial but bounded variability in the number of presses.
    
    
    # %%
    # ===================================
    # Figure 1B-down: Number of session per family
    # ===================================
    # Build per-session trigger counts. triggers = number of "pressed" events per (family, session_n)
    sess = (
        df.assign(is_trigger=is_trigger)
          .groupby(["family", "session_n"], as_index=False)["is_trigger"]
          .sum()
          .rename(columns={"is_trigger": "n_triggers"}))
    
    # Flag "0-trigger sessions"
    sess["is_zero_trigger"] = sess["n_triggers"].eq(0)
    
    # ---- Left panel data: sessions per family + 0-trigger sessions per family -----
    sessions_per_family = (
        sess.groupby("family")["session_n"]
            .nunique()
            .rename("n_sessions")
            .reset_index())
    
    zero_sessions_per_family = (
        sess[sess["is_zero_trigger"]]
        .groupby("family")["session_n"]
        .nunique()
        .rename("n_zero_sessions")
        .reset_index())
    
    counts = (
        sessions_per_family.merge(zero_sessions_per_family, on="family", how="left")
        .fillna({"n_zero_sessions": 0}))
    
    # # Sort families by total sessions (optional but usually clearer)
    # counts = counts.sort_values("n_sessions", ascending=False)
    
    # ---- Right panel: medians across all sessions ----
    median_sessions_all = float(sessions_per_family["n_sessions"].median())
    median_zero_sessions_all = float(counts["n_zero_sessions"].median())  

    
    # ---- Figure Plot: 4:1 panels; overlay orange bars -----
    fig, axes = plt.subplots(
        ncols=2,
        figsize=FIGSIZE,
        sharey=True,
        gridspec_kw={"width_ratios": [4, 1], "wspace": 0.25},)
    
    # --- Left: number of sessions per family (blue) + 0-trigger sessions (orange overlay) ---
    axes[0].bar(counts["family"], counts["n_sessions"], color='grey',label="All sessions")
    axes[0].bar(counts["family"], counts["n_zero_sessions"], color='#34383d', label="0-trigger sessions")
    axes[0].set_ylabel("Number of sessions")
    axes[0].set_xlabel("Family")
    # axes[0].set_title("Sessions per family (overlay: 0-trigger sessions)")
    axes[0].tick_params(axis="x", rotation=45)
    plt.setp(axes[0].get_xticklabels(), ha="right")
    axes[0].legend(frameon=False)
    
    # --- Right: median triggers/session across all families (single category) ---
    # Use a single x category so it reads as a compact summary panel
    axes[1].bar(["All"], [median_sessions_all], color='orange', label="Median")
    # axes[1].bar(["All"], [zero_sessions_per_family], label="All sessions")
    # axes[1].set_xlabel("All")
    # axes[1].set_title("All families")
    axes[1].tick_params(axis="x", rotation=0)
    axes[1].legend(frameon=False)
    
    plt.tight_layout()
    
    if SAVE_FIG:
        plt.savefig(OUTDIR / f"{DATESTAMP}_Fig1B-down_Sessions_per_family.pdf", format='pdf', pad_inches=0)
    else:
        plt.show()
        
    # Families contributed comparable numbers of sessions, with a small fraction of sessions showing no interaction.
    

    # %%
    # ========================================
    # Figure 1D: Distribution of session durations
    # ========================================
    # ---- Session keys for grouping ----
    session_cols = ["family", "session_n"] 
    
    # ---- Ensure numeric ----
    df['normalized_time'] = df.groupby(session_cols)['datetime'].transform(lambda x: (x - x.min()).dt.total_seconds() / 60)
    
    # ---- Session durations (in the same units as normalized_time) ----
    session_durations = (
        df.groupby(session_cols).agg(
            duration_min=("normalized_time", "max"),
            start_time=("datetime", "min"),
            end_time=("datetime", "max"),
            n_events=("datetime", "size")).reset_index())

    # Optional: remove zero/negative durations (e.g., sessions with 1 event)
    session_durations = session_durations[session_durations["duration_min"] > 0]
    # ---- Histogram ----
    plt.figure(figsize=FIGSIZE)
    plt.hist(session_durations["duration_min"], color='grey', bins=20)
    
    # ---- Median (vertical dashed line) ----
    med = np.median(session_durations["duration_min"].to_numpy())
    plt.axvline(med, linestyle="--", linewidth=S["ref_linewidth"], color='orange')
    plt.text(med + 5, plt.gca().get_ylim()[1]*0.95,
             f"median = {med:.1f} min",
             va="top", ha="left")

    plt.xlabel("Session duration (minutes)")
    plt.ylabel("# Sessions")
    # plt.title("Histogram of session duration (session = day per family)")
    
    if SAVE_FIG:
        plt.savefig(OUTDIR / f"{DATESTAMP}_Fig1D_Distribution_of_session_durations.pdf", format='pdf', pad_inches=0)
    else:
        plt.show()
        
    # Session durations varied widely, spanning from short to multi-hour sessions.
    
    
    # %%
    # ================================
    # Figure 1E: Wihtin-session engagement 
    # ================================
    # Distribution of pressed events across sessions as a function of session proportion, so all session are align within an equal axis 
    
    # ----- Keep push-button events only -----
    triggers = df[(df["object"] == "button") & (df["state"] == "pressed")].copy()
    
    # ----- Compute session duration -----
    session_duration = (
    df.assign(normalized_time=pd.to_numeric(df["normalized_time"], errors="coerce"))
      .dropna(subset=["normalized_time"])
      .groupby(session_cols)["normalized_time"]
      .max()
      .rename("session_duration")
      .reset_index())
    
    # ----- Convert each trigger time to session proportion in [0, 1] ------
    triggers = triggers.merge(session_duration, on=session_cols, how="left")
    triggers = triggers.dropna(subset=["session_duration"])
    triggers = triggers[triggers["session_duration"] > 0]
    triggers["session_fraction"] = triggers["normalized_time"] / triggers["session_duration"]
    
    # ----- Per-session median timestamp (in session proportion space) -----
    per_session_median = (
        triggers.groupby(session_cols)["session_fraction"]
              .median()
              .rename("median_timestamp")
              .reset_index())
    
    # ----- Per-session median timestamp in absolute time -----
    per_session_median_abs = (
        triggers.groupby(session_cols)["normalized_time"]
                .median()
                .rename("median_timestamp_abs")
                .reset_index())
    
    # ----- Median of per-session median absolute timestamps -----
    x50_abs = per_session_median_abs["median_timestamp_abs"].median()
    
    # ----- Median of per-session medians -----
    x50 = per_session_median["median_timestamp"].median()

    # ----- Plot distribution + vertical dashed line at x50 -----
    plt.figure(figsize=FIGSIZE)
    plt.hist(per_session_median["median_timestamp"], color='grey', bins=20, range=(0, 1), density=False)
    plt.axvline(x50, linestyle="--", linewidth=S["ref_linewidth"], color="orange")
    
    plt.xlabel("Median trigger timestamp (session proportion)")
    plt.ylabel("# Sessions")
    # plt.title("Distribution of per-session median trigger timestamps")
    
    # ----- Add an annotation like the paper-style caption -----
    plt.text(x50 + 0.02, plt.ylim()[1] * 0.95,
        f"median =  {x50*100:.1f}%",
        ha="left", va="top")
    
    if SAVE_FIG:
        plt.savefig(OUTDIR / f"{DATESTAMP}_Fig1E_Distribution_of_triggers_wihtin_sessions.pdf", format='pdf', pad_inches=0)
    else:
        plt.show()
    
    # Engagement was strongly front-loaded: half of all presses occurred within the first ~23% of the session.
    
   
    # %%
    # ==========================================
    # Figure 1F: inter-press gaps
    # ==========================================
    presses_gap = df[(df["object"] == "button") & (df["state"] == "pressed")].copy()
    presses_gap = presses_gap.sort_values(session_cols + ["datetime"])
    
    presses_gap["gap_min"] = (
        presses_gap.groupby(session_cols)["datetime"]
                   .diff()
                   .dt.total_seconds() / 60
    )
    
    gaps = presses_gap["gap_min"].dropna()
    
    print("=== Inter-press gap statistics (min) ===")
    print(gaps.describe(percentiles=[0.5, 0.75, 0.9, 0.95, 0.99]))
    
    c = 5
    # filter (drop gaps above cutoff so there is no terminal “catch-all” bin)
    g = gaps[(gaps >= 0) & (gaps <= c)]
    
    median = float(np.median(g))
    
    plt.figure(figsize=FIGSIZE)
    plt.hist(g, bins=20, range=(0, c), color='grey')
    plt.xlabel(f"Inter-press gap (minutes, 0–{c})")
    plt.ylabel("Count")
    # plt.title("Inter-press gaps within sessions")
    
    # median line
    plt.axvline(median, linestyle="--", linewidth=S["ref_linewidth"], color="orange")
    
    # median label next to the line (placed near the top of the plot)
    ymax = plt.ylim()[1]
    plt.text(
        median + 0.05, ymax * 0.95,
        f"median = {median:.2f} min",
        ha="left", va="top")
    
    # plt.tight_layout()
    
    if SAVE_FIG:
        plt.savefig(OUTDIR / f"{DATESTAMP}_Fig1F_Interpress_gaps.pdf", format='pdf', pad_inches=0)
    else:
        plt.show()
        
    
    
    # %%
    # ==========================================================
    # PRIMARY METRIC for engagement across sessions:
    # presses in first EARLY_MIN minutes (fixed across sessions)
    # ==========================================================
    session_cols = ["family", "session_n"]  # session = day per family
    EARLY_MIN = 20                          # primary fixed early window (minutes)
    THRESH = 0.05                           # 5% of median presses per session
    
    
    # =========================
    # Table 1: session summary
    # =========================
    df = df.copy()
    df["datetime"] = pd.to_datetime(df["datetime"], errors="coerce")
    df = df.dropna(subset=["datetime"])
    
    # normalized_time in minutes since session start
    df["normalized_time"] = (
        df.groupby(session_cols)["datetime"]
          .transform(lambda x: (x - x.min()).dt.total_seconds() / 60)
    )
    
    session_table = (
        df.groupby(session_cols)
          .agg(
              session_start=("datetime", "min"),
              session_end=("datetime", "max"),
              duration_min=("normalized_time", "max"),
              n_events=("datetime", "size"),
          )
          .reset_index()
    )
    
    if SAVE_TABLE:
        session_table.to_csv(OUTDIR / f"{DATESTAMP}_Table_S2.csv", index=False)
    
    # Report fraction of sessions shorter than EARLY_MIN (for transparency)
    frac_short = (session_table["duration_min"] < EARLY_MIN).mean()
    print(f"Fraction of sessions shorter than {EARLY_MIN} min: {frac_short:.3f}")
    
    duration_summary = (
        session_table
        .groupby("family")
        .agg(
            n_sessions=("duration_min", "count"),
            median_session_duration_min=("duration_min", "median"),
            se_median_session_duration_min=("duration_min", bootstrap_median_se)
        )
        .reset_index()
    )
    
    duration_summary = duration_summary.round({
        "median_session_duration_min": 1,
        "se_median_session_duration_min": 1
    })

    
    
    # ==========================================
    # Table 2: button-press events + per session
    # ==========================================
    presses = df[(df["object"] == "button") & (df["state"] == "pressed")].copy()
    
    # Merge session info
    presses = presses.merge(
        session_table[session_cols + ["duration_min", "session_start"]],
        on=session_cols,
        how="left"
    )
    
    # Keep valid sessions
    presses = presses.dropna(subset=["duration_min", "session_start"])
    presses = presses[presses["duration_min"] > 0]
    
    # Total presses per session (for reference)
    press_count_total = (
        presses.groupby(session_cols)
               .size()
               .rename("n_presses_total")
               .reset_index()
    )
    
    # PRIMARY engagement metric: presses within first EARLY_MIN minutes
    press_count_early_fixed = (
        presses[presses["normalized_time"] <= EARLY_MIN]
               .groupby(session_cols)
               .size()
               .rename("n_presses_early_fixed")
               .reset_index()
    )
    
    # Engagement table: one row per session used for trends
    engagement = (
        session_table[session_cols + ["session_start"]]
          .merge(press_count_early_fixed, on=session_cols, how="left")
          .fillna({"n_presses_early_fixed": 0})
          .sort_values(["family", "session_start"])
    )
    
    # Session index per family
    engagement["session_index"] = engagement.groupby("family").cumcount() + 1
    
    
    # =========================
    # Table 3: trend summary with CI + p-values (per family)
    # =========================
    rows = []
    for fam, g in engagement.groupby("family"):
        g = g.dropna(subset=["session_index", "n_presses_early_fixed"]).copy()
        n = len(g)
        x = g["session_index"].to_numpy(dtype=float)
        y = g["n_presses_early_fixed"].to_numpy(dtype=float)
    
        med = float(np.median(y)) if n > 0 else np.nan
    
        # Default outputs
        slope = np.nan
        r = np.nan
        p = np.nan
        ci_lo = np.nan
        ci_hi = np.nan
    
        if n >= 3 and np.std(x) > 0:
            # OLS slope/intercept
            slope, intercept = np.polyfit(x, y, 1)
    
            # Pearson r (descriptive)
            r = np.corrcoef(x, y)[0, 1]
    
            # Standard error of slope + t-test slope != 0
            y_hat = slope * x + intercept
            resid = y - y_hat
            sse = np.sum(resid**2)
            dfree = n - 2
    
            s2 = sse / dfree
            Sxx = np.sum((x - x.mean())**2)
    
            se_slope = np.sqrt(s2 / Sxx) if Sxx > 0 else np.nan
    
            if np.isfinite(se_slope) and se_slope > 0:
                t_stat = slope / se_slope
                p = 2 * (1 - t.cdf(np.abs(t_stat), df=dfree))
    
                tcrit = t.ppf(0.975, df=dfree)
                ci_lo = slope - tcrit * se_slope
                ci_hi = slope + tcrit * se_slope
    
        rel_slope = slope / med if (np.isfinite(slope) and np.isfinite(med) and med != 0) else np.nan
    
        rows.append({
            "family": fam,
            "n_sessions": n,
            "median_presses": med,
            "slope_per_session": slope,
            "slope_ci_lo": ci_lo,
            "slope_ci_hi": ci_hi,
            "pearson_r": r,
            "p_slope": p,
            "relative_slope": rel_slope,
        })
    
    trend = pd.DataFrame(rows)
    
    # FDR correction across families (only where p exists)
    mask = trend["p_slope"].notna()
    trend["p_slope_fdr"] = np.nan
    if mask.sum() > 0:
        trend.loc[mask, "p_slope_fdr"] = multipletests(trend.loc[mask, "p_slope"], method="fdr_bh")[1]
    
    # Decision rule: effect-size threshold AND CI excludes 0
    trend["ci_excludes_0"] = (trend["slope_ci_lo"] > 0) | (trend["slope_ci_hi"] < 0)
    
    def label_row(row, thresh=THRESH):
        rel = row["relative_slope"]
        if pd.isna(rel) or not row["ci_excludes_0"]:
            return "stable"
        if rel >= thresh:
            return "increasing"
        if rel <= -thresh:
            return "decreasing"
        return "stable"
    
    trend["trend_label"] = trend.apply(label_row, axis=1)
    
    # Print table (paper-ready)
    trend_out = trend.sort_values("relative_slope")[[
        "family", "n_sessions", "median_presses",
        "slope_per_session", "slope_ci_lo", "slope_ci_hi",
        "relative_slope", "pearson_r", "p_slope", "p_slope_fdr",
        "trend_label"
    ]]
    print(trend_out.to_string(index=False))
    
    trend_out_3dp = trend_out.copy()
    num_cols = trend_out_3dp.select_dtypes(include=[np.number]).columns
    trend_out_3dp[num_cols] = trend_out_3dp[num_cols].round(3)
    
    if SAVE_TABLE:
        trend_out_3dp.to_csv(OUTDIR / f"{DATESTAMP}_Table_1.csv", index=False)

    
    # %%
    # ==========================================
    # Figure 1C: presses vs duration
    # ==========================================
    press_counts = (
        df[(df["object"] == "button") & (df["state"] == "pressed")]
          .groupby(session_cols)
          .size()
          .rename("n_presses_total")
          .reset_index()
          .merge(session_table[session_cols + ["duration_min"]], on=session_cols, how="left"))
    
    valid = press_counts.dropna(subset=["duration_min"])
    r = valid["n_presses_total"].corr(valid["duration_min"])
    print(f"Correlation(duration_min, n_presses_total) = {r:.3f}")
    
    plt.figure(figsize=FIGSIZE)
    plt.scatter(valid["duration_min"], valid["n_presses_total"], color='grey', alpha=0.6, s=S["scatter_size"])
    plt.xlabel("Session duration (minutes)")
    plt.ylabel("# button presses in session")
    # plt.title("Press count vs session duration")
    # plt.tight_layout()
    
    if SAVE_FIG:
        plt.savefig(OUTDIR / f"{DATESTAMP}_Fig1C_Presses_vs_duration.pdf", format='pdf', pad_inches=0)
    else:
        plt.show()
   

    # %%
    # =============================================
    # Figure 1G: Engagement trajectories per family
    # (primary metric: first EARLY_MIN minutes)
    # =============================================
    families = engagement["family"].dropna().unique()
    n = len(families)
    
    ncols = 4
    nrows = 2
    # plt.figure(figsize=FIGSIZE)
    plt.figure(figsize=(20., 6))
    # plt.figure(figsize=(4.2, 2.0))
    
    
    # collect axes by row to share y-limits within each row
    row_axes = {0: [], 1: []}
    
    for i, fam in enumerate(families, 1):
        g = engagement[engagement["family"] == fam]
        t = trend[trend["family"] == fam].iloc[0]
    
        ax = plt.subplot(nrows, ncols, i)
        ax.set_title(fam)
        row = (i - 1) // ncols
        row_axes[row].append(ax)
    
        ax.scatter(g["session_index"], g["n_presses_early_fixed"], color='grey', alpha=0.7, s=S["scatter_size"])
    
        # Trend line (same slope used for classification)
        if len(g) >= 2 and not pd.isna(t["slope_per_session"]):
            b = t["slope_per_session"]
            a = g["n_presses_early_fixed"].mean() - b * g["session_index"].mean()
            xs = np.array([g["session_index"].min(), g["session_index"].max()])
            ax.plot(xs, b * xs + a, color='#34383d')
    
        txt = (
            f"n={int(t['n_sessions'])}\n"
            f"r={t['pearson_r']:.2f}\n"
            # f"slope={t['slope_per_session']:.2f}\n"
            # f"CI[{t['slope_ci_lo']:.2f}, {t['slope_ci_hi']:.2f}]\n"
            # f"pFDR={t['p_slope_fdr']:.3g}" if pd.notna(t["p_slope_fdr"]) else f"n={int(t['n_sessions'])}"
        )
        ax.text(0.02, 0.98, txt, transform=ax.transAxes, ha="left", va="top", fontsize=S["fontsize"])
    
        ax.set_xlabel("Session index (day)")
        ax.set_ylabel(f"# presses (first {EARLY_MIN} min)")
    
    # --- enforce shared y-limits across all rows, starting at zero ---
    all_axs = [a for axs in row_axes.values() for a in axs]
    
    if all_axs:
        _, ymaxs = zip(*[a.get_ylim() for a in all_axs])
        ymax = max(ymaxs)
    
        for a in all_axs:
            a.set_ylim(0, 100)
    
    if SAVE_FIG:
        plt.savefig(OUTDIR / f"{DATESTAMP}_Fig1G_Engagement_across_sessions_first{EARLY_MIN}min.pdf", format='pdf')
    else:
        plt.show()


    
    # %%
    # ==========================================
    # FIGURE 1H: Decision statistic per family
    # ==========================================
    plot_df = trend.sort_values("relative_slope")
    
    plt.figure(figsize=(8, max(4, 0.4 * len(plot_df))))
    plt.axvline(0, linestyle="--", linewidth=S["ref_linewidth"], color='grey')
    plt.axvline(THRESH, linestyle="--", linewidth=S["ref_linewidth"], color='grey')
    plt.axvline(-THRESH, linestyle="--", linewidth=S["ref_linewidth"], color='grey')
    
    plt.scatter(plot_df["relative_slope"], plot_df["family"], color='grey', s=S["scatter_size"])
    plt.xlabel("Relative slope (change per session / median presses)")
    plt.ylabel("Family")
    # plt.title("Engagement trend statistic per family")
    
    plt.tight_layout()
    
    if SAVE_FIG:
        plt.savefig(OUTDIR / f"{DATESTAMP}_Fig1H_Trend_statistic_summary.ppdf", format='pdf')
    else:
        plt.show()
        
        
    # %%
    # # SUmplelemntary analysis
    # # check the distribution of time gap between start and first trigger
    # first_trigger_latency = first_trigger_latency_summary(
    #     df,
    #     session_cols=("family", "session_n"),
    #     bins=20,
    #     figsize=FIGSIZE,
    #     per_family_figsize=(14.5, 6),
    #     save_fig=SAVE_FIG,
    #     outdir=OUTDIR,
    #     datestamp=DATESTAMP
    # )
        
    # %%
    # # ==========================================
    # # SUPPLEMENTARY FIG S2: presses vs duration
    # # (colored by stage: Pilot vs nonPilot)
    # # ==========================================
    # import seaborn as sns
    
    # # Build session-level press counts AND bring stage in
    # press_counts = (
    #     df[(df["object"] == "button") & (df["state"] == "pressed")]
    #       .groupby(session_cols, as_index=False)
    #       .agg(
    #           n_presses_total=("state", "size"),
    #           stage=("stage", lambda s: s.dropna().iloc[0] if len(s.dropna()) else np.nan)
    #       )
    #       .merge(session_table[session_cols + ["duration_min"]], on=session_cols, how="left")
    # )
    
    # valid = press_counts.dropna(subset=["duration_min", "n_presses_total"])
    
    # # Correlations
    # r_all = valid["n_presses_total"].corr(valid["duration_min"])
    # print(f"Correlation(duration_min, n_presses_total) [ALL] = {r_all:.3f}")
    
    # for stg, g in valid.groupby("stage"):
    #     if len(g) >= 3:
    #         r = g["n_presses_total"].corr(g["duration_min"])
    #         print(f"Correlation(duration_min, n_presses_total) [{stg}] = {r:.3f} (n_sessions={len(g)})")
    #     else:
    #         print(f"Correlation(duration_min, n_presses_total) [{stg}] = NA (n_sessions={len(g)})")
    
    # # Plot (seaborn hue)
    # plt.figure()
    # sns.scatterplot(
    #     data=valid,
    #     x="duration_min",
    #     y="n_presses_total",
    #     hue="stage",
    #     alpha=0.7
    # )
    # plt.xlabel("Session duration (minutes)")
    # plt.ylabel("# button presses in session")
    # plt.title("Press count vs session duration (colored by stage)")
    # plt.tight_layout()
    # plt.show()
    
    # if SAVE_FIG:
    #     plt.savefig(OUTDIR / "FigS2_Presses_vs_duration_by_stage.png", dpi=300, bbox_inches="tight")



    # # %%
    # # ==========================================================
    # # SUPPLEMENTARY FIG S3: 25% window length vs early-press count
    # # (shows why fixed EARLY_MIN is used as primary)
    # # ==========================================================
    # EARLY_FRAC = 0.25  # only for this diagnostic figure
    
    # presses_frac = df[(df["object"] == "button") & (df["state"] == "pressed")].copy()
    # presses_frac = presses_frac.merge(
    #     session_table[session_cols + ["duration_min"]],
    #     on=session_cols,
    #     how="left"
    # )
    # presses_frac = presses_frac.dropna(subset=["duration_min"])
    # presses_frac = presses_frac[presses_frac["duration_min"] > 0]
    
    # presses_frac["session_fraction"] = presses_frac["normalized_time"] / presses_frac["duration_min"]
    # presses_frac = presses_frac[presses_frac["session_fraction"].between(0, 1)]
    
    # # Early (first 25%) press counts per session
    # eng_frac = (
    #     presses_frac[presses_frac["session_fraction"] <= EARLY_FRAC]
    #       .groupby(session_cols)
    #       .size()
    #       .rename("n_presses_early_frac")
    #       .reset_index()
    #       .merge(session_table[session_cols + ["duration_min"]], on=session_cols, how="left")
    # )
    
    # eng_frac["early_window_min"] = EARLY_FRAC * eng_frac["duration_min"]
    
    # r_global = eng_frac["early_window_min"].corr(eng_frac["n_presses_early_frac"])
    # print(f"[S3] Corr(early_window_min, n_presses_early_frac) = {r_global:.3f}")
    
    # plt.figure()
    # plt.scatter(eng_frac["early_window_min"], eng_frac["n_presses_early_frac"], alpha=0.6)
    # plt.xlabel(f"Early-window length (min) = {EARLY_FRAC:.2f} × session duration")
    # plt.ylabel(f"# presses in first {int(EARLY_FRAC*100)}% of session")
    # plt.title("Robustness: proportional early window can covary with window length")
    # plt.tight_layout()
    # plt.show()
    
    # if SAVE_FIG:
    #     plt.savefig(OUTDIR / "FigS3_Earlywindow_minutes_vs_presses.png", dpi=300, bbox_inches="tight")
        



    