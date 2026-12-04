#!/usr/bin/env python3
"""Exit-seeking scenario runner (sandbox). Paired arms on the same seeds (cancer seed x 1000 + k), sponge OFF and ON, vs BASE_L.
Precision-based stopping with a wall-clock budget: batches of BATCH seeds per cancer type; after each batch stop when the paired 95% CI
half-width of dP(overt_any) vs BASE_L is <= HW for every arm, or the budget / cap is reached. At most 2 worker processes, niced.
Speculative modeling only; no clinical claims."""
import os, sys, time, json, pickle
import numpy as np, pandas as pd
from multiprocessing import Pool
import eco, mdb, sstar, run_wall as RW, exitmech as X, run_forward as F
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "data", "runs"); os.makedirs(OUT, exist_ok=True)
P = eco.load_base(); ARMS_ALL = X.load_arms(); SETUP_EVENTS = list(X.EXIT_EVENTS)
STAGE = int(sys.argv[1]) if len(sys.argv) > 1 else 1
ARMS = [a for a in ARMS_ALL if str(STAGE) in str(a["stage"]).split(",")]
BATCH = int(os.environ.get("EXIT_BATCH", 8)); CAP = int(os.environ.get("EXIT_CAP", 60)); HW = 0.01; BUDGET = float(os.environ.get("EXIT_BUDGET_S", 1200)); WORKERS = int(os.environ.get("EXIT_WORKERS", 2))
def flat(r):
    d = F.flat(r); d.update(r["exit"]); d["sig"] = r["run"]["sig"]; return d
def task(args):
    cancer, k0, k1 = args; rows = []
    for k in range(k0, k1):
        for sp in ("OFF", "ON"):
            for arm in ARMS:
                r = X.run(P, [cancer], k, RW.ARMS[sp], x=arm["x"], sstar_cfg=(dict(sstar.BASE_SSTAR) if arm["sstar"] else None))
                row = dict(cancer=cancer, k=k, sponge=sp == "ON", arm=arm["name"]); row.update(flat(r)); rows.append(row)
    return rows
def hw_check(rows):
    df = pd.DataFrame(rows); b = df[df.arm == "BASE_L"].set_index(["cancer", "k", "sponge"]).sort_index(); worst = 0.0
    for a in ARMS:
        if a["name"] == "BASE_L": continue
        x = df[df.arm == a["name"]].set_index(["cancer", "k", "sponge"]).sort_index(); d = (x.overt > 0).astype(float) - (b.overt > 0).astype(float)
        worst = max(worst, 1.96 * float(d.std(ddof=1)) / np.sqrt(len(d)))
    return worst
if __name__ == "__main__":
    f = os.path.join(OUT, f"EXIT_S{STAGE}.pkl")
    if os.path.exists(f): print("checkpoint exists, skip"); sys.exit(0)
    os.nice(10); t0 = time.time(); rows = []; k = 0; hist = []; stop = None
    with Pool(WORKERS) as pool:
        while True:
            tasks = [(c, s, s + 2) for s in range(k, k + BATCH, 2) for c in mdb.CAN]
            for res in pool.imap_unordered(task, tasks): rows += res
            k += BATCH; w = hw_check(rows); el = time.time() - t0
            hist.append(dict(seeds_per_type=k, tanks_per_arm=len(rows) // len(ARMS), worst_hw_overt_any=w, t=el))
            print(f"[EXIT S{STAGE}] seeds/type={k} rows={len(rows)} worst paired hw(overt_any)={w:.4f} t={el:.0f}s", flush=True)
            if w <= HW: stop = "precision"; break
            if k >= CAP: stop = "cap"; break
            if el + el / (len(hist)) > BUDGET: stop = "budget"; break
    acc = dict(rows=rows, meta=dict(stage=STAGE, seeds_per_type=k, stop=stop, runtime_s=time.time() - t0, history=hist, hw_target=HW, budget_s=BUDGET, workers=WORKERS,
               arms=[dict(name=a["name"], x=a["x"], sstar=a["sstar"], note=a["note"], parts=a["parts"], group=a["group"]) for a in ARMS], setup_events=SETUP_EVENTS))
    pickle.dump(acc, open(f + ".tmp", "wb")); os.replace(f + ".tmp", f)
    df = pd.DataFrame(rows); print(f"[EXIT S{STAGE}] DONE stop={stop} seeds/type={k} rows={len(df)} recon_fail={int(df.recon_fail.sum())} runtime={time.time()-t0:.0f}s", flush=True)
