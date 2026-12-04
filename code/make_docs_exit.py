#!/usr/bin/env python3
"""Generates COMPARISON.md and the numeric parts of RESULTS_SUMMARY.md from data/analysis/*.csv (no hand-typed numbers). Speculative modeling only; no clinical claims."""
import os, json, numpy as np, pandas as pd
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); AN = os.path.join(H, "data", "analysis")
def f(x, d=3): return "" if pd.isna(x) else f"{x:.{d}f}"
def ci(r, d=3): return f"{r['diff']:+.{d}f} [{r['lo']:+.{d}f}, {r['hi']:+.{d}f}]" + ("*" if r["sig"] else "")
ST = [s for s in (1, 2) if os.path.exists(os.path.join(AN, f"S{s}_paired.csv"))]
C = ["# COMPARISON (every arm vs BASE_L on paired seeds)", "", "Speculative modeling only. No clinical claims. All parameters are assumed analog values (ASSUMPTIONS.md). `*` = 95% CI excludes 0. `stuck` = significant with the same sign in both seed halves (even-k and odd-k). Paired contrasts use the same tanks (cancer x seed x sponge OFF/ON).", ""]
KEYS = {}
for s in ST:
    PR = pd.read_csv(os.path.join(AN, f"S{s}_paired.csv")); SM = pd.read_csv(os.path.join(AN, f"S{s}_arm_summary.csv")); HP = pd.read_csv(os.path.join(AN, f"S{s}_hide_vs_purge.csv")); DEC = pd.read_csv(os.path.join(AN, f"S{s}_decomposition.csv"))
    integ = json.load(open(os.path.join(AN, f"S{s}_integrity.json")))["integrity"]; n = integ["tanks_per_arm"]
    C += [f"## Stage {s}: {'core exit arms (E1 to E5, controls, sweeps)' if s == 1 else 'E7 swab and Among-Us analogy arms'}", "", f"{n} paired tanks per arm ({integ['seeds_per_type']} seeds per cancer type x 5 cancer types x sponge OFF/ON). Stop rule: {integ['stop']}.", "",
          "| arm | P(overt) [95% CI] | d overt vs BASE_L | P(fully cleared) | d cleared vs BASE_L | d dormant per tank | cells exiting per tank | mobilised cells that became overt (risk) | months to last live cell | class vs BASE_L | stuck outcomes |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for _, r in SM.iterrows():
        a = r.arm; g = PR[(PR.arm == a) & (PR.vs == "BASE_L")].set_index("outcome"); h = HP[(HP.arm == a) & (HP.vs == "BASE_L")]
        if a == "BASE_L":
            C.append(f"| BASE_L | {f(r.P_overt_any)} [{f(r.P_overt_any_lo)}, {f(r.P_overt_any_hi)}] | ref | {f(r.P_eliminated)} | ref | ref ({f(r.mean_n_dormant)}) | 0 | 0 | {f(r.mean_months_to_last_live,1)} | ref | |"); continue
        stuck = ", ".join(o for o in ("overt_any", "eliminated", "n_dormant", "reservoir") if o in g.index and g.loc[o, "stuck"]) or "none"
        C.append(f"| {a} | {f(r.P_overt_any)} [{f(r.P_overt_any_lo)}, {f(r.P_overt_any_hi)}] | {ci(g.loc['overt_any'])} | {f(r.P_eliminated)} | {ci(g.loc['eliminated'])} | {ci(g.loc['n_dormant'])} | {f(r.mean_cells_exiting)} | {f(r.mean_mob_seeded_overt)} | {f(r.mean_months_to_last_live,1)} | {h.cls.iloc[0] if len(h) else ''} | {stuck} |")
    C += ["", f"### Stage {s}: arms read against the drive-only control (CTRL_NOEXIT), where the arm has the drive on", "", "| arm | d overt | d fully cleared | d dormant | d cells exiting | d seeding risk | class vs control |", "|---|---|---|---|---|---|---|"]
    for a in SM.arm:
        g = PR[(PR.arm == a) & (PR.vs == "CTRL_NOEXIT")].set_index("outcome"); h = HP[(HP.arm == a) & (HP.vs == "CTRL_NOEXIT")]
        if len(g): C.append(f"| {a} | {ci(g.loc['overt_any'])} | {ci(g.loc['eliminated'])} | {ci(g.loc['n_dormant'])} | {ci(g.loc['cells_exiting'])} | {ci(g.loc['mob_seeded_overt'])} | {h.cls.iloc[0] if len(h) else ''} |")
    C += ["", f"### Stage {s}: Universal Decomposition (R(C) = sum R(Ci) + R(I)); reference = CTRL_NOEXIT", "",
          "Parts are each single component's change versus the reference; the whole is the combined arm's change; R(I) is the remainder (all cross-component effects) with its paired 95% CI. The parts-sum check compares sum of parts + R(I) with the whole (max absolute difference over tanks).", ""]
    for oc in ("eliminated", "overt_any", "n_dormant", "cells_exiting", "mob_seeded_overt"):
        D = DEC[DEC.outcome == oc]
        if D.empty: continue
        C += [f"**Outcome: {oc}**", "", "| combined arm | parts (change vs control) | sum of parts | R(I) [95% CI] | whole | parts-sum check |", "|---|---|---|---|---|---|"]
        for _, r in D.iterrows():
            pc = [c for c in D.columns if c.startswith("part_") and not pd.isna(r[c])]; ps = "; ".join(f"{c[5:]} {r[c]:+.3f}" for c in pc)
            C.append(f"| {r.arm} | {ps} | {r.sum_parts:+.3f} | {r.R_I:+.3f} [{r.R_I_lo:+.3f}, {r.R_I_hi:+.3f}]{'*' if r.R_I_sig else ''} | {r.whole:+.3f} | {'OK' if r.parts_sum_ok else 'FAIL'} (max diff {r.parts_sum_check_maxabs:.1e}) |")
        C.append("")
    KEYS[s] = (PR, SM, HP, DEC, integ)
    C += ["### Per-arm route counts (mean per tank)", "", "| arm | sink | drain | lure | swab | meeting | detect | seen venting | drive leaves | swab escapes | woken leave | woken colonise | vents | sab windows |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for _, r in SM.iterrows():
        g_ = lambda c: f(r[c]) if c in r else ""
        C.append(f"| {r.arm} | {g_('ex_sink')} | {g_('ex_drain')} | {g_('ex_lure')} | {g_('ex_swab')} | {g_('ex_meeting')} | {g_('ex_detect')} | {g_('ex_seen_venting')} | {g_('n_drive_leave')} | {g_('n_swab_escape')} | {g_('n_woken_leave')} | {g_('n_woken_colonize')} | {g_('n_vent')} | {g_('sab_events')} |")
    C.append("")
open(os.path.join(H, "COMPARISON.md"), "w").write("\n".join(C) + "\n")
# ---- best / worst summary for RESULTS_SUMMARY
out = ["", "## Best and worst arms (auto-generated from the CSVs)", ""]
for s, (PR, SM, HP, DEC, integ) in KEYS.items():
    for oc, better, lab in (("overt_any", "low", "overt colonization at month 120"), ("eliminated", "high", "fully cleared share"), ("n_dormant", "low", "dormant archive per tank"), ("mob_seeded_overt", "low", "seeding risk: mobilised cells that became overt per tank")):
        main = set(SM[~SM.group.fillna("").str.startswith("sweep") & ~SM.arm.isin(["BASE_L", "SSTAR_L", "CTRL_SSTAR", "CTRL_NOEXIT"])].arm)
        g = PR[(PR.vs == "BASE_L") & (PR.outcome == oc) & PR.arm.isin(main)].sort_values("diff")
        if g.empty: continue
        best = g.iloc[0] if better == "low" else g.iloc[-1]; worst = g.iloc[-1] if better == "low" else g.iloc[0]
        out.append(f"- Stage {s}, {lab}: best {best.arm} {ci(best)}; worst {worst.arm} {ci(worst)}.")
    sig = PR[(PR.vs == "BASE_L") & (PR.stuck) & (PR.outcome.isin(["overt_any", "eliminated", "n_dormant"])) & PR.arm.isin(main)]
    out.append(f"- Stage {s} (default-setting exit arms, sweeps and controls excluded): arms with a 'stuck' (significant, same sign in both seed halves) change on overt, fully cleared or dormant archive vs BASE_L: " + (", ".join(sorted(set(f"{r.arm} ({r.outcome})" for _, r in sig.iterrows()))) or "none") + ".")
open(os.path.join(H, "data", "analysis", "best_worst.md"), "w").write("\n".join(out) + "\n"); print("\n".join(out))
