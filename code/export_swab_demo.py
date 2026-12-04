#!/usr/bin/env python3
"""Small read-only export for the viewer helper: a few E7 swab tanks with final cell positions and the monthly removed/mobilised/collateral series.
Speculative modeling only; no clinical claims. Output: data/viewer_swab_demo.json (< 1 MB)."""
import os, json, numpy as np
import eco, exitmech as X, run_wall as RW, mdb, wall
P = eco.load_base(); arms = {a["name"]: a for a in X.load_arms()}; x = arms["E7"]["x"]; out = []
for cn in ("Lung", "ER+ Breast"):
    for k in (0, 1, 2):
        H = {}
        class _T(X.ExitTank):
            def __init__(self, R, lin, kk): super().__init__(R, lin, kk, sstar_cfg=None, x=dict(X.DEFAULT, **x)); H["T"] = self
        r = wall.run_wall_tank(P, [cn], k, RW.ARMS["OFF"], "none", tank_cls=_T, record=False); T = H["T"]; c = r["cells"]
        out.append(dict(cancer=cn, k=k, swab=dict(sweeps_per_month=x["swab_n"], coverage=x["swab_cov"]), months=T.months, series_cols=["removed_cum", "mobilised_cum", "collateral_cum", "live_tumour"],
                        series=np.round(T.exit_ser, 3).tolist(), final_cells=dict(pos=np.round(c["pos"], 4).tolist(), org=c["org"].tolist(), state=c["st"].tolist()), exit_summary={k_: float(v) for k_, v in T.exit_summary().items()}))
json.dump(dict(note="ASSUMED analog swab parameters; speculative modeling only; read-only demo export", organs=eco.ORG, state_codes=dict(dormant=eco.DORM, overt=eco.OVERT), tanks=out), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "viewer_swab_demo.json"), "w"))
print("ok", len(out))
