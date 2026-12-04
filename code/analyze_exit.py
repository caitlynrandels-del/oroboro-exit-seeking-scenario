#!/usr/bin/env python3
"""Analysis for one stage of the exit-seeking scenario. Usage: analyze_exit.py STAGE. Speculative modeling only; no clinical claims.
Paired on the same tanks (cancer, seed k, sponge). 95% CIs: Wilson for proportions, normal-approx on paired differences. 'stuck' = significant
and the sign agrees (CI excludes 0 on both) in the even-k and odd-k seed halves (same definition as the predator stage). Universal Decomposition:
whole delta = sum of part deltas + R(I) (R(I) is the remainder, per tank); parts-sum check is numerical."""
import os, sys, json, pickle, math
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); STAGE = int(sys.argv[1]); RUNS = os.path.join(HERE, "..", "data", "runs"); OUT = os.path.join(HERE, "..", "data", "analysis"); os.makedirs(OUT, exist_ok=True)
A = pickle.load(open(os.path.join(RUNS, f"EXIT_S{STAGE}.pkl"), "rb")); df = pd.DataFrame(A["rows"]); KEY = ["cancer", "k", "sponge"]; META = {a["name"]: a for a in A["meta"]["arms"]}; ARMS = list(META)
def wilson(x, n, z=1.96):
    p = x / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d; return c - h, c + h
def mci(v):
    v = np.asarray(v, float); m = float(v.mean()); s = float(v.std(ddof=1)) if len(v) > 1 else 0.0; h = 1.96 * s / math.sqrt(len(v)); return m, m - h, m + h
def outc(d):
    o = pd.DataFrame(index=d.index)
    o["overt_any"] = (d.overt > 0).astype(float); o["eliminated"] = ((d.overt == 0) & (d.dorm_alive == 0) & (d.sponge_alive == 0)).astype(float)
    o["reservoir"] = ((d.dorm_alive + d.sponge_alive) > 0).astype(float); o["clear_frac"] = d.cleared / d.shed.clip(lower=1); o["n_dormant"] = d.dorm_alive.astype(float); o["n_overt"] = d.overt.astype(float)
    o["cells_exiting"] = d.ex_exits.astype(float); o["cells_removed_all"] = d.ex_removed_all.astype(float); o["n_mobilised"] = d.n_mobilised.astype(float)
    o["mob_seeded_overt"] = d.mob_seeded_overt.astype(float); o["mob_seeded_any"] = (d.mob_seeded_overt + d.mob_seeded_dorm).astype(float)
    o["cost_collateral"] = d.cost_collateral.astype(float); o["cost_fp"] = d.cost_fp.astype(float)
    o["months_to_last_live"] = np.where(d.live_end == 0, d.t_last_live, 120).astype(float)
    return o
X = {a: df[df.arm == a].set_index(KEY).sort_index() for a in ARMS}; O = {a: outc(X[a]) for a in ARMS}; idx = O["BASE_L"].index; half = (idx.get_level_values("k") % 2 == 0)
OUTS = list(O["BASE_L"].columns); CORE = ["overt_any", "eliminated", "reservoir", "n_dormant", "clear_frac", "n_overt", "cells_exiting", "mob_seeded_overt", "months_to_last_live", "cost_collateral", "cost_fp"]
# ---- per-arm summary
rows = []
for a in ARMS:
    o = O[a]; x = X[a]; n = len(o); r = dict(arm=a, group=META[a]["group"], note=META[a]["note"], n_tanks=n)
    for oc in ("overt_any", "eliminated", "reservoir"):
        s = int(o[oc].sum()); lo, hi = wilson(s, n); r[f"P_{oc}"] = s / n; r[f"P_{oc}_lo"] = lo; r[f"P_{oc}_hi"] = hi
    for oc in OUTS:
        if oc not in ("overt_any", "eliminated", "reservoir"): r[f"mean_{oc}"] = float(o[oc].mean())
    for c in ("n_drive_leave", "n_swab_escape", "n_woken_leave", "n_woken_colonize", "n_lure", "n_vent", "n_meetings", "sab_events", "ghost_n"): r[c] = float(x[c].mean())
    for c in [c for c in x.columns if c.startswith("ex_") and c not in ("ex_exits", "ex_removed_all")]: r[c] = float(x[c].mean())
    r["recon_fail"] = int(x.recon_fail.sum()); r["torch_corr"] = int(x.torch_corr.sum()) if "torch_corr" in x else 0; r["fixsyntax_events"] = int(x.n_fixsyntax.sum()); r["torch_calls"] = int(x.torch_calls.sum())
    rows.append(r)
S = pd.DataFrame(rows); S.to_csv(os.path.join(OUT, f"S{STAGE}_arm_summary.csv"), index=False)
# ---- paired contrasts
def contrast(a, b):
    out = []
    for oc in OUTS:
        d = (O[a][oc] - O[b][oc]); m, lo, hi = mci(d.values); m1, l1, h1 = mci(d[half].values); m2, l2, h2 = mci(d[~half].values); sig = lo > 0 or hi < 0
        out.append(dict(arm=a, vs=b, outcome=oc, diff=m, lo=lo, hi=hi, sig=sig, stuck=bool(sig and ((l1 > 0 and l2 > 0) or (h1 < 0 and h2 < 0))), diff_even=m1, diff_odd=m2, frac_pairs_changed=float((d != 0).mean())))
    return out
pr = []
for a in ARMS:
    if a != "BASE_L": pr += contrast(a, "BASE_L")
    if a not in ("BASE_L", "CTRL_NOEXIT", "SSTAR_L") and META[a]["x"]["frac"] > 0: pr += contrast(a, "CTRL_NOEXIT")
pr += contrast("CTRL_SSTAR", "SSTAR_L") if "CTRL_SSTAR" in ARMS else []
PR = pd.DataFrame(pr); PR.to_csv(os.path.join(OUT, f"S{STAGE}_paired.csv"), index=False)
def cls(a, b):
    g = PR[(PR.arm == a) & (PR.vs == b)].set_index("outcome")
    if g.empty: return "n/a"
    ovd = g.loc["overt_any", "hi"] < 0; ovu = g.loc["overt_any", "lo"] > 0; ad = g.loc["reservoir", "hi"] < 0 or g.loc["n_dormant", "hi"] < 0; au = g.loc["reservoir", "lo"] > 0 or g.loc["n_dormant", "lo"] > 0
    cu = g.loc["eliminated", "lo"] > 0 or g.loc["clear_frac", "lo"] > 0
    if ovd and ad and cu: return "purge: overt down, archive down, clearance up"
    if ovd and ad: return "purge (partial)"
    if ovd and au: return "hide/contain: overt down, archive up"
    if ovd: return "hide: overt down, archive flat"
    if ovu or au: return "expose/feed: overt or archive up"
    if ad or cu: return "purge only: archive down or clearance up, overt n.s."
    return "no detectable effect"
HP = pd.DataFrame([dict(arm=a, vs=b, cls=cls(a, b)) for a in ARMS for b in (["BASE_L"] if a != "BASE_L" else []) + (["CTRL_NOEXIT"] if a not in ("BASE_L", "CTRL_NOEXIT", "SSTAR_L") and META[a]["x"]["frac"] > 0 else [])]); HP.to_csv(os.path.join(OUT, f"S{STAGE}_hide_vs_purge.csv"), index=False)
# ---- Universal Decomposition (reference = CTRL_NOEXIT: the 'cells want out' control; every combined arm and every part has the drive on)
dec = []
for a in ARMS:
    parts = META[a]["parts"]
    if not parts: continue
    ref = "CTRL_NOEXIT"
    for oc in OUTS:
        whole = O[a][oc] - O[ref][oc]; pd_ = {p: (O[p][oc] - O[ref][oc]) for p in parts}; sp = sum(pd_.values()); RI = whole - sp
        m, lo, hi = mci(RI.values); chk = float(np.abs((sp + RI) - whole).max()); mw = float(whole.mean())
        row = dict(arm=a, ref=ref, outcome=oc, whole=mw, sum_parts=float(sp.mean()), R_I=m, R_I_lo=lo, R_I_hi=hi, R_I_sig=bool(lo > 0 or hi < 0), parts_sum_check_maxabs=chk, parts_sum_ok=bool(chk < 1e-9 and abs(float(sp.mean()) + m - mw) < 1e-9))
        for p in parts: row[f"part_{p}"] = float(pd_[p].mean())
        dec.append(row)
DEC = pd.DataFrame(dec); DEC.to_csv(os.path.join(OUT, f"S{STAGE}_decomposition.csv"), index=False)
# ---- integrity: observer arm and f=0 arm must equal reference exactly
integ = {}
for a, b in (("AU_CAMERAS", "CTRL_NOEXIT"), ("FULL_F0", "BASE_L")):
    if a in ARMS: integ[f"{a}_equals_{b}"] = bool((X[a].sig.values == X[b].sig.values).all())
integ["recon_fail_total"] = int(df.recon_fail.sum()); integ["recon_checks_total"] = int(df.recon_checks.sum()) if "recon_checks" in df else None
integ["torch_calls"] = int(df.torch_calls.sum()); integ["torch_corr_wall"] = int(df.torch_corr_wall.sum()); integ["torch_corr_shock"] = int(df.torch_corr_shock.sum()); integ["torch_corr_build"] = int(df.torch_corr_build.sum())
integ["fixsyntax_events_runs"] = int(df.n_fixsyntax.sum()); integ["setup_events"] = len(A["meta"]["setup_events"]); integ["ss_delta_bad"] = int(df.ss_delta_bad.sum()); integ["ss_inv_bad"] = int(df.ss_inv_bad.sum())
integ["tanks"] = int(len(df)); integ["tanks_per_arm"] = int(len(df) // len(ARMS)); integ["seeds_per_type"] = A["meta"]["seeds_per_type"]; integ["stop"] = A["meta"]["stop"]; integ["runtime_s"] = A["meta"]["runtime_s"]; integ["history"] = A["meta"]["history"]
json.dump(dict(integrity=integ), open(os.path.join(OUT, f"S{STAGE}_integrity.json"), "w"), indent=1, default=str)
# by-cancer and sponge breakdown for the main outcomes (vs BASE_L)
bc = []
for a in ARMS:
    if a == "BASE_L": continue
    for cn in sorted(df.cancer.unique()):
        for sp in (False, True):
            m_ = (idx.get_level_values("cancer") == cn) & (idx.get_level_values("sponge") == sp)
            for oc in ("overt_any", "eliminated", "cells_exiting"):
                d = (O[a][oc] - O["BASE_L"][oc])[m_]; mm, lo, hi = mci(d.values); bc.append(dict(arm=a, cancer=cn, sponge=sp, outcome=oc, n=int(m_.sum()), diff=mm, lo=lo, hi=hi))
pd.DataFrame(bc).to_csv(os.path.join(OUT, f"S{STAGE}_by_cancer_sponge.csv"), index=False)
print("S%d analysed: %d arms, %d tanks/arm, integrity %s" % (STAGE, len(ARMS), integ["tanks_per_arm"], {k: v for k, v in integ.items() if k not in ("history",)}))
