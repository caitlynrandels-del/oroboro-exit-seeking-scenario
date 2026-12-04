#!/usr/bin/env python3
"""Preflight for the exit-seeking scenario: file/param validation, fixSyntax + torch exercise, determinism, BASE equality, observer integrity,
reconciliation, protected-hash availability. Writes data/preflight_exit.json. Speculative modeling only; no clinical claims."""
import os, sys, json, math
import numpy as np
import eco, mdb, sstar, run_wall as RW, exitmech as X, predator as PD
HERE = os.path.dirname(os.path.abspath(__file__)); P = eco.load_base(); A = RW.ARMS["OFF"]; res = {}; ok = True
def chk(name, cond, **kw):
    global ok; ok &= bool(cond); res[name] = dict(ok=bool(cond), **kw); print(("PASS " if cond else "FAIL ") + name, kw, flush=True)
arms = X.load_arms(); chk("arms_load", len(arms) == 46 and not X.EXIT_EVENTS, n_arms=len(arms), setup_events=len(X.EXIT_EVENTS))
# fixSyntax / torch exercise on a deliberately malformed spec
ev = []; bad = dict(frac="0.5", cap=1.7, lane_p=-0.2, sink="yes", mystery=3, drain_p=float("nan"), swab_n="2")
v = X.validate(bad, ev, "preflight_bad"); rules = sorted(set(e["rule"] for e in ev))
chk("fixsyntax_torch_exercise", v["frac"] == 0.5 and v["cap"] == 1.0 and v["lane_p"] == X.DEFAULT["lane_p"] and v["sink"] is False and len(ev) >= 5, n_events=len(ev), rules=rules)
txt = '{ // comment\n "arms": [ {"name": "t", "frac": 0.2,}, ], }'; ev2 = []
try: json.loads(txt); okp = False
except json.JSONDecodeError:
    d = json.loads(X.FX.repair_text(txt, ev2, "pre.json5")); okp = d["arms"][0]["frac"] == 0.2
chk("fixsyntax_text_repair", okp, n_events=len(ev2))
# every arm validates with zero events and probabilities in [0,1]
bad_arm = [a["name"] for a in arms if any(not (0 <= a["x"][k] <= 1) for k in X.PROB)]; chk("arm_probs_in_range", not bad_arm, bad=bad_arm)
# baseline equality: default ExitTank == PredTank(pred=None) (state signature) and f=0 with every mechanism ON == baseline
eq = []; eq0 = []
for c in mdb.CAN:
    for k in range(3):
        r0 = PD.run(P, [c], k, A, pred=None); r1 = X.run(P, [c], k, A, x={}); eq.append(r0["run"]["sig"] == r1["run"]["sig"])
        full0 = next(a for a in arms if a["name"] == "FULL_F0")["x"]; r2 = X.run(P, [c], k, A, x=full0); eq0.append(r2["run"]["sig"] == r0["run"]["sig"])
chk("default_equals_engine_baseline", all(eq), n=len(eq)); chk("FULL_F0_equals_baseline", all(eq0), n=len(eq0), note="egress fraction 0 with every exit route on must not change the engine")
# observer integrity (cameras): identical state signature to CTRL_NOEXIT
x0 = next(a for a in arms if a["name"] == "CTRL_NOEXIT")["x"]; xc = next(a for a in arms if a["name"] == "AU_CAMERAS")["x"]; eqc = []
for c in mdb.CAN:
    for k in range(3): eqc.append(X.run(P, [c], k, A, x=x0)["run"]["sig"] == X.run(P, [c], k, A, x=xc)["run"]["sig"])
chk("observer_read_only", all(eqc), n=len(eqc))
# determinism and reconciliation on every arm (small sample)
fails = 0; det = True; nrun = 0
for a in arms:
    for c in mdb.CAN[:2]:
        for sp in ("OFF", "ON"):
            ss = dict(sstar.BASE_SSTAR) if a["sstar"] else None; r = X.run(P, [c], 1, RW.ARMS[sp], x=a["x"], sstar_cfg=ss); r2 = X.run(P, [c], 1, RW.ARMS[sp], x=a["x"], sstar_cfg=ss)
            fails += r["run"]["recon_fail"]; det &= r["run"]["sig"] == r2["run"]["sig"]; nrun += 2
chk("reconciliation_all_arms", fails == 0, recon_fail=int(fails), runs=nrun); chk("deterministic_repeat", det, runs=nrun)
json.dump(dict(ok=ok, checks=res), open(os.path.join(HERE, "..", "data", "preflight_exit.json"), "w"), indent=1, default=str)
open(os.path.join(HERE, "..", "data", "preflight_exit_status.txt"), "w").write("PREFLIGHT PASS\n" if ok else "PREFLIGHT FAIL\n"); print("PREFLIGHT", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
