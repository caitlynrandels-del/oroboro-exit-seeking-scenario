#!/usr/bin/env python3
"""Charts for the exit-seeking scenario (reads data/analysis/*.csv). Speculative modeling only; no clinical claims."""
import os, sys, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); AN = os.path.join(HERE, "..", "data", "analysis"); CH = os.path.join(HERE, "..", "charts"); os.makedirs(CH, exist_ok=True)
ST = [s for s in (1, 2) if os.path.exists(os.path.join(AN, f"S{s}_paired.csv"))]
def load(s): return pd.read_csv(os.path.join(AN, f"S{s}_paired.csv")), pd.read_csv(os.path.join(AN, f"S{s}_arm_summary.csv")), pd.read_csv(os.path.join(AN, f"S{s}_decomposition.csv"))
def bars(PR, outcome, vs, title, fn, arms=None, xlabel=None):
    g = PR[(PR.outcome == outcome) & (PR.vs == vs)]
    if arms is not None: g = g[g.arm.isin(arms)]
    g = g.sort_values("diff"); 
    if g.empty: return
    fig, ax = plt.subplots(figsize=(7, max(3, 0.28 * len(g) + 1.2))); y = np.arange(len(g)); c = np.where(g["sig"], np.where(g["diff"] < 0, "#2a7", "#c44"), "#999")
    ax.barh(y, g["diff"], color=c); ax.errorbar(g["diff"], y, xerr=[g["diff"] - g["lo"], g["hi"] - g["diff"]], fmt="none", ecolor="k", lw=0.8, capsize=2)
    ax.set_yticks(y); ax.set_yticklabels(g.arm, fontsize=7); ax.axvline(0, color="k", lw=0.8); ax.set_xlabel(xlabel or f"paired difference in {outcome} vs {vs} (95% CI)"); ax.set_title(title, fontsize=9)
    fig.text(0.01, 0.005, "Speculative modeling only. Assumed analog parameters. Grey = CI includes 0.", fontsize=6); fig.tight_layout(); fig.savefig(os.path.join(CH, fn), dpi=130); plt.close(fig)
n = 1
for s in ST:
    PR, SM, DEC = load(s)
    arms = list(SM.arm)
    bars(PR, "overt_any", "BASE_L", f"Stage {s}: overt colonization at month 120 (lower is better)", f"{n:02d}_s{s}_overt_vs_base.png", [a for a in arms if a != "BASE_L"]); n += 1
    bars(PR, "eliminated", "BASE_L", f"Stage {s}: fully cleared share (higher is better)", f"{n:02d}_s{s}_cleared_vs_base.png", [a for a in arms if a != "BASE_L"]); n += 1
    bars(PR, "n_dormant", "BASE_L", f"Stage {s}: dormant archive per tank (lower is better)", f"{n:02d}_s{s}_dormant_vs_base.png", [a for a in arms if a != "BASE_L"]); n += 1
    bars(PR, "cells_exiting", "BASE_L", f"Stage {s}: cells exiting through a route, per tank", f"{n:02d}_s{s}_exits.png", [a for a in arms if a != "BASE_L"]); n += 1
    bars(PR, "mob_seeded_overt", "BASE_L", f"Stage {s}: risk, mobilised cells that became overt, per tank", f"{n:02d}_s{s}_seeding_risk.png", [a for a in arms if a != "BASE_L"]); n += 1
    # trade-off scatter: exits vs seeding risk
    g1 = SM[SM.arm != "BASE_L"]; fig, ax = plt.subplots(figsize=(6, 4.5)); ax.scatter(g1.mean_cells_exiting, g1.mean_mob_seeded_overt, c=g1.P_eliminated, cmap="viridis")
    for _, r in g1.iterrows(): ax.annotate(r.arm, (r.mean_cells_exiting, r.mean_mob_seeded_overt), fontsize=5)
    ax.set_xlabel("cells exiting per tank"); ax.set_ylabel("mobilised cells that became overt per tank"); ax.set_title(f"Stage {s}: benefit (exits) vs risk (colour = P fully cleared)", fontsize=9); fig.tight_layout(); fig.savefig(os.path.join(CH, f"{n:02d}_s{s}_tradeoff.png"), dpi=130); plt.close(fig); n += 1
    # decomposition chart
    D = DEC[DEC.outcome == "eliminated"]
    if len(D):
        fig, ax = plt.subplots(figsize=(7, 0.6 * len(D) + 1.5)); ylab = []
        for i, (_, r) in enumerate(D.iterrows()):
            pc = [c for c in D.columns if c.startswith("part_") and not pd.isna(r[c])]; left = 0
            for c in pc: ax.barh(i, r[c], left=left if r[c] >= 0 else left, color="#58a", edgecolor="w"); left += r[c]
            ax.errorbar([left + r.R_I], [i], xerr=[[r.R_I - r.R_I_lo], [r.R_I_hi - r.R_I]], fmt="o", color="#c60", capsize=3); ax.plot([r.whole], [i], "k|", ms=14); ylab.append(r.arm)
        ax.set_yticks(range(len(D))); ax.set_yticklabels(ylab, fontsize=7); ax.axvline(0, color="k", lw=0.6); ax.set_xlabel("change in P(fully cleared) vs the drive-only control\nblue = sum of parts, orange = parts + R(I) with 95% CI, black tick = whole")
        ax.set_title(f"Stage {s}: Universal Decomposition, fully cleared", fontsize=9); fig.tight_layout(); fig.savefig(os.path.join(CH, f"{n:02d}_s{s}_decomposition.png"), dpi=130); plt.close(fig); n += 1
    # sweeps
    sw = {"fraction": [("CTRL_F10", .1), ("CTRL_NOEXIT", .5), ("CTRL_F100", 1.0)], "E1E2 fraction": [("E1E2_F10", .1), ("E1E2", .5), ("E1E2_F100", 1.0)],
          "FULL fraction": [("FULL_F0", 0.0), ("FULL_F10", .1), ("FULL", .5), ("FULL_F100", 1.0)]}
    if s == 1:
        fig, axs = plt.subplots(1, 2, figsize=(9, 3.6))
        for nm, lst in sw.items():
            for ax, oc in zip(axs, ("overt_any", "eliminated")):
                pts = []
                for a, f in lst:
                    q = PR[(PR.arm == a) & (PR.vs == "BASE_L") & (PR.outcome == oc)] if a != "FULL_F0" else None
                    if q is not None and len(q): pts.append((f, q.iloc[0]["diff"], q.iloc[0]["lo"], q.iloc[0]["hi"]))
                    elif a == "FULL_F0": pts.append((0.0, 0.0, 0.0, 0.0))
                if pts:
                    p = np.array(pts); ax.errorbar(p[:, 0], p[:, 1], yerr=[p[:, 1] - p[:, 2], p[:, 3] - p[:, 1]], marker="o", capsize=3, label=nm)
        for ax, oc in zip(axs, ("overt_any", "eliminated")): ax.set_xlabel("egress-driven fraction"); ax.set_ylabel(f"change in {oc} vs BASE_L"); ax.axhline(0, color="k", lw=.6)
        axs[0].legend(fontsize=6); fig.suptitle("Egress-fraction sweep (FULL at 0 equals baseline by construction)", fontsize=9); fig.tight_layout(); fig.savefig(os.path.join(CH, f"{n:02d}_s1_fraction_sweep.png"), dpi=130); plt.close(fig); n += 1
        fig, axs = plt.subplots(1, 3, figsize=(11, 3.4)); lst = [("E1E2_C10", .1), ("E1E2_C30", .3), ("E1E2", .5), ("E1E2_C90", .9)]
        for ax, oc in zip(axs, ("overt_any", "eliminated", "cells_exiting")):
            p = np.array([(c, *PR[(PR.arm == a) & (PR.vs == "BASE_L") & (PR.outcome == oc)].iloc[0][["diff", "lo", "hi"]].astype(float)) for a, c in lst]); ax.errorbar(p[:, 0], p[:, 1], yerr=[p[:, 1] - p[:, 2], p[:, 3] - p[:, 1]], marker="o", capsize=3)
            ax.set_xlabel("sink capture probability per pass"); ax.set_ylabel(f"change in {oc}"); ax.axhline(0, color="k", lw=.6)
        fig.suptitle("E1+E2: capture sweep vs BASE_L (95% CI)", fontsize=9); fig.tight_layout(); fig.savefig(os.path.join(CH, f"{n:02d}_s1_capture_sweep.png"), dpi=130); plt.close(fig); n += 1
    else:
        fig, axs = plt.subplots(1, 3, figsize=(11, 3.6)); names = {"E7_N1_C50": (1, .5), "E7": (2, .5), "E7_N4_C50": (4, .5), "E7_N2_C25": (2, .25), "E7_N2_C100": (2, 1.0), "E7_N4_C100": (4, 1.0)}
        for ax, oc in zip(axs, ("overt_any", "eliminated", "mob_seeded_overt")):
            for cov in (.25, .5, 1.0):
                pts = [(nn, PR[(PR.arm == a) & (PR.vs == "CTRL_NOEXIT") & (PR.outcome == oc)].iloc[0][["diff", "lo", "hi"]].astype(float)) for a, (nn, c) in names.items() if c == cov and a in set(PR.arm)]
                if len(pts) > 1:
                    pts.sort(key=lambda t: t[0]); p = np.array([(a, *b) for a, b in pts]); ax.errorbar(p[:, 0], p[:, 1], yerr=[p[:, 1] - p[:, 2], p[:, 3] - p[:, 1]], marker="o", capsize=3, label=f"coverage {cov}")
            ax.set_xlabel("sweeps per month"); ax.set_ylabel(f"change in {oc} vs drive-only"); ax.axhline(0, color="k", lw=.6)
        axs[0].legend(fontsize=6); fig.suptitle("E7 swab: sweep-count and coverage sweeps (95% CI)", fontsize=9); fig.tight_layout(); fig.savefig(os.path.join(CH, f"{n:02d}_s2_swab_sweeps.png"), dpi=130); plt.close(fig); n += 1
        au = [a for a in SM.arm if a.startswith("AU_")]; bars(PR, "eliminated", "CTRL_NOEXIT", "Among-Us analogy mechanics: fully cleared vs drive-only control", f"{n:02d}_s2_au_cleared.png", au); n += 1
        bars(PR, "overt_any", "CTRL_NOEXIT", "Among-Us analogy mechanics: overt colonization vs drive-only control", f"{n:02d}_s2_au_overt.png", au); n += 1
print("charts done", len(os.listdir(CH)))
