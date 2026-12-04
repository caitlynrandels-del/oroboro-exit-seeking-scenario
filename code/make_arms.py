#!/usr/bin/env python3
"""Writes params/exit_arms.json5 (arm definitions). ALL parameter values are ASSUMED analog values (see ASSUMPTIONS.md). Speculative modeling only."""
import json, os
F = 0.5
E1 = dict(sink=True, cap=0.5); E2 = dict(lane_p=0.15); E3 = dict(drain_p=0.10); E4 = dict(lure_p=0.4, lure_hold=2, lure_cap=0.6); E5 = dict(mob_p=0.10, reawake_risk=0.25)
E7 = dict(swab=True, swab_n=2, swab_cov=0.5)
AUV = dict(vent_p=0.15, vent_cd=3, vent_seen=0.15); AUD = dict(detect_p=0.10); AUT = dict(task_gain=1.0, task_rate=0.02); AUM = dict(meeting_period=12, meeting_tp=0.3, meeting_fp=0.02)
AUS = dict(sab_rate=1 / 24, sab_dur=3, sab_imm=0.5, sab_boost=2.0); AUG = dict(ghost_sig=0.1, ghost_imm=0.05)
def u(*ds):
    o = {}
    for d in ds: o.update(d)
    return o
arms = []
def add(name, note, stage, x, parts=(), group="", sstar=False): arms.append(dict(name=name, note=note, stage=stage, parts=list(parts), group=group, sstar=sstar, **x))
D = dict(frac=F)
# ---- stage 1: core exit arms
add("BASE_L", "baseline (ledger on, no drive, no exits)", "1,2", {})
add("SSTAR_L", "S* containment only, no drive", "1,2", {}, sstar=True)
add("CTRL_NOEXIT", "control: cells want out (drive on), NO exit provided", "1,2", D, group="ref")
add("CTRL_SSTAR", "S* containment + door lock, drive on, no exits", "1,2", u(D, dict(door_lock=True)), sstar=True)
add("WRONGWAY", "wrong-way control: E1+E2+E3 open but S* door lock holds dormant cells on frustrated edges", 1, u(D, E1, E2, E3, dict(door_lock=True)), ["E1", "E2", "E3", "CTRL_SSTAR"], sstar=True)
add("E1", "E1 collection sink on the blood", "1,2", u(D, E1), group="single"); add("E2", "E2 lining exit lanes (detach boost, no sink)", "1,2", u(D, E2), group="single")
add("E3", "E3 lymph-like drainage to sink", 1, u(D, E3), group="single"); add("E4", "E4 decoy/lure niche (no sink: hold then release)", "1,2", u(D, E4), group="single")
add("E5", "E5 mobilise the archive (wake dormant, leave or reawaken)", 1, u(D, E5), group="single")
add("E1E2", "E1 + E2", 1, u(D, E1, E2), ["E1", "E2"], group="combo"); add("E1E3E4", "E1 + E3 + E4", 1, u(D, E1, E3, E4), ["E1", "E3", "E4"], group="combo")
add("E1E5", "E1 + E5 (sink + mobilise archive)", 1, u(D, E1, E5), ["E1", "E5"], group="combo")
add("FULL", "E1+E2+E3+E4+E5", 1, u(D, E1, E2, E3, E4, E5), ["E1", "E2", "E3", "E4", "E5"], group="combo")
for f, tag in ((0.1, "F10"), (1.0, "F100")): add(f"CTRL_{tag}", f"drive only, egress fraction {f}", 1, dict(frac=f), group="sweep_f")
for f, tag in ((0.1, "F10"), (1.0, "F100")): add(f"E1E2_{tag}", f"E1+E2, egress fraction {f}", 1, u(dict(frac=f), E1, E2), group="sweep_f")
for f, tag in ((0.0, "F0"), (0.1, "F10"), (1.0, "F100")): add(f"FULL_{tag}", f"FULL, egress fraction {f}", 1, u(dict(frac=f), E1, E2, E3, E4, E5), group="sweep_f")
for c, tag in ((0.1, "C10"), (0.3, "C30"), (0.9, "C90")): add(f"E1E2_{tag}", f"E1+E2, sink capture per pass {c}", 1, u(D, E1, E2, dict(cap=c)), group="sweep_cap")
# ---- stage 2: E7 swab + Among Us analogy arms
add("E7", "E7 swab (2 sweeps/month, coverage 0.5)", 2, u(D, E7), group="single")
for n, c in ((1, 0.5), (4, 0.5), (2, 0.25), (2, 1.0), (4, 1.0)): add(f"E7_N{n}_C{int(c*100)}", f"E7 swab, {n} sweeps/month, coverage {c}", 2, u(D, E7, dict(swab_n=n, swab_cov=c)), group="sweep_swab")
add("E7_E2", "swab + sink + lanes", 2, u(D, E7, E1, E2), ["E7", "E1", "E2"], group="combo"); add("E7_E4", "swab + sink + lure", 2, u(D, E7, E1, E4), ["E7", "E1", "E4"], group="combo")
add("E7_E2E4", "swab + sink + lanes + lure", 2, u(D, E7, E1, E2, E4), ["E7", "E1", "E2", "E4"], group="combo")
add("AU_VENT", "AU vents: hidden fast route organ->blood for driven cells, cooldown, seen-venting exposure", 2, u(D, AUV), group="au_single")
add("AU_DETECT", "AU impostor detection: disguised driven cells seen with small probability", 2, u(D, AUD), group="au_single")
add("AU_TASKS", "AU tasks: routine upkeep raises clearance as progress bar fills", 2, u(D, AUT), group="au_single")
add("AU_MEETING", "AU emergency meeting + vote every 12 months, false-positive cost", 2, u(D, AUM), group="au_single")
add("AU_SABOTAGE", "AU sabotage: Poisson surveillance-distraction windows (drive baseline only)", 2, u(D, AUS), group="au_single")
add("AU_GHOST", "AU ghosts: removed cells leave debris signal (no removals -> no effect)", 2, u(D, AUG), group="au_single")
add("AU_CAMERAS", "AU cameras/admin map: read-only observer (must equal CTRL_NOEXIT exactly)", 2, u(D, dict(cameras=True)), group="au_single")
add("AU_VENT_E1", "vents + sink", 2, u(D, E1, AUV), ["E1", "AU_VENT"], group="au_combo"); add("AU_GHOST_E1", "sink + ghosts", 2, u(D, E1, AUG), ["E1", "AU_GHOST"], group="au_combo")
add("AU_CREW", "detection + tasks + meeting (crew side)", 2, u(D, AUD, AUT, AUM), ["AU_DETECT", "AU_TASKS", "AU_MEETING"], group="au_combo")
AUP = ["E1", "AU_VENT", "AU_DETECT", "AU_TASKS", "AU_MEETING", "AU_SABOTAGE", "AU_GHOST"]
add("AU_ALL", "sink + vents + detection + tasks + meeting + sabotage + ghosts", 2, u(D, E1, AUV, AUD, AUT, AUM, AUS, AUG), AUP, group="au_combo")
add("AU_ALL_DOORS", "AU_ALL plus doors (S* door lock)", 2, u(D, E1, AUV, AUD, AUT, AUM, AUS, AUG, dict(door_lock=True)), AUP + ["CTRL_SSTAR"], group="au_combo", sstar=True)
add("E7_AU_ALL", "swab + AU_ALL", 2, u(D, E7, E1, AUV, AUD, AUT, AUM, AUS, AUG), ["E7", "AU_ALL"], group="au_combo")
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "params", "exit_arms.json5")
json.dump(dict(note="ALL values ASSUMED analog parameters. Speculative modeling only; no clinical claims.", arms=arms), open(out, "w"), indent=1)
print(len(arms), "arms")
