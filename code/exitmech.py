#!/usr/bin/env python3
"""EXIT-SEEKING SCENARIO layer (sandbox copy; the original engine is not modified). Speculative modeling only; no clinical claims.

A fraction f of tumour cells (deterministic per-cell flag, counter-based RNG stream 201, independent of every engine stream) carries an
'egress drive'. Exit routes are separate switchable mechanisms (E1..E7) plus an Among-Us-style analogy set (AU_*). EVERY value is an
ASSUMED analog parameter (see ASSUMPTIONS.md); none is measured biology. The base engine (eco/wall/ledger/sstar/predator) is unchanged:
the mechanics run inside ExitTank.apply AFTER the unchanged simultaneous update, on cells that did not already change state this
month (one transition per cell per month is kept), and every removal / transition is booked in the same stock-flow + Levy ledgers, so the
engine's monthly delta reconciliation (census = previous + flows; whole = sum of K=4 parts; Levy ledger; sponge conservation) still has to
balance. Removed cells (exit, vote-out, detection) are booked as state CLEARED (the engine has no 'exited' state); per-route counters keep
them separable. Cells detached into the blood go to state CIRC and are subject to the normal engine (clearance / re-arrest / sponge).
  drive baseline: driven attached cells (dormant/overt) leave to the blood with p = drive_p0 per month (so 'cells want out' is not inert).
  E1 sink: driven circulating cells are captured with p = cap per pass (month) and removed.
  E2 lanes: driven attached cells detach to the blood with extra p = lane_p (dormant x lane_dorm).
  E3 drain: driven attached cells enter drainage with p = drain_p; trapped (removed) with p = drain_capture, else enter the blood.
  E4 lure niche: driven circulating cells are diverted with p = lure_p for lure_hold months (arrest blocked; normal clearance still acts);
     at the end of the hold they are removed with p = lure_cap if a sink exists, otherwise released back into the blood.
  E5 mobilise archive: driven dormant cells wake with p = mob_p; with p = reawake_risk the woken cell colonises in place (cost), else it leaves.
  E7 swab: n_sweeps per month over organs that hold settled cells; a surface-attached cell (overt, or dormant on the lining / frustrated edge)
     is dislodged per sweep with p = coverage * exp(-adh_k * adhesion) (adhesion = epi, assumption), captured into the sink with p = swab_cap,
     otherwise it escapes into the blood. Cost: collateral lining units + an inflammation pulse (signal field + carpet) per swept organ.
  AU_*: see ASSUMPTIONS.md (vents with cooldown + seen-venting, detection of disguised cells, tasks, meeting/vote with false-positive cost,
     sabotage windows, door locks = S* gating, cameras = read-only observer, ghosts = debris signal).
"""
import os, json, math
import numpy as np
import eco, predator as PD, sstar, fixsyntax as FX
from eco import NO, DORM, OVERT, CLEARED, CIRC, LOST, SPONGE, Uv, VOX, VOXN, SPONGE_CENTER
HERE = os.path.dirname(os.path.abspath(__file__)); PDIR = os.path.join(HERE, "..", "params")
EXIT_EVENTS = []
DEFAULT = dict(
    frac=0.0, start=1, stop=121, drive_p0=0.02, sink=False, cap=0.5,
    lane_p=0.0, lane_dorm=0.5, drain_p=0.0, drain_capture=0.6, lure_p=0.0, lure_hold=2, lure_cap=0.6, mob_p=0.0, reawake_risk=0.25,
    swab=False, swab_n=2, swab_cov=0.5, swab_adh_k=1.5, swab_cap=0.7, swab_lining=0.5, swab_collateral=1.0, swab_inflam=0.02,
    vent_p=0.0, vent_cd=3, vent_seen=0.15, detect_p=0.0, disguise_dorm=0.8, disguise_circ=0.3,
    task_gain=0.0, task_rate=0.02, meeting_period=0, meeting_tp=0.3, meeting_fp=0.02, n_healthy=1000.0, vis_overt=1.0, vis_circ=0.5, vis_dorm=0.2, disguise_meet=0.5,
    sab_rate=0.0, sab_dur=3, sab_imm=0.5, sab_boost=2.0, door_lock=False, cameras=False, ghost_sig=0.0, ghost_imm=0.0)
BOOL = {"sink", "swab", "door_lock", "cameras"}
PROB = {"frac", "drive_p0", "cap", "lane_p", "lane_dorm", "drain_p", "drain_capture", "lure_p", "lure_cap", "mob_p", "reawake_risk", "swab_cov", "swab_cap", "swab_lining",
        "vent_p", "vent_seen", "detect_p", "disguise_dorm", "disguise_circ", "meeting_tp", "meeting_fp", "vis_overt", "vis_circ", "vis_dorm", "disguise_meet", "sab_imm"}
INTK = {"start", "stop", "lure_hold", "swab_n", "vent_cd", "meeting_period", "sab_dur"}
def _load(path, ev):
    txt = open(path).read()
    try: return json.loads(txt)
    except json.JSONDecodeError:
        ev.append(dict(kind="fixSyntax", rule="strict JSON parse failed -> text repair", path=os.path.basename(path))); return json.loads(FX.repair_text(txt, ev, os.path.basename(path)))
def validate(p, ev, where):
    """fixSyntax + redstone torch on one arm's parameter set (same rules as predator.validate)."""
    out = {}
    for k, dflt in DEFAULT.items():
        v = p.get(k, dflt)
        if k in BOOL:
            if not isinstance(v, bool): ev.append(dict(kind="fixSyntax", rule="non-boolean flag -> labelled default", path=f"{where}.{k}", before=str(v), after=dflt)); v = dflt
            out[k] = v; continue
        if isinstance(v, str):
            try: v = float(v); ev.append(dict(kind="fixSyntax", rule="numeric string -> number", path=f"{where}.{k}"))
            except ValueError: ev.append(dict(kind="fixSyntax", rule="invalid -> labelled default", path=f"{where}.{k}", before=v, after=dflt)); v = dflt
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or v < 0:
            ev.append(dict(kind="fixSyntax", rule="invalid/negative/non-finite -> labelled default", path=f"{where}.{k}", before=str(v), after=dflt)); v = dflt
        out[k] = float(v)
    unknown = [k for k in p if k not in DEFAULT and k not in ("name", "note", "sstar", "parts", "stage", "group")]
    if unknown: ev.append(dict(kind="fixSyntax", rule="unknown key dropped", path=where, before=unknown))
    fixed, corr, errs = FX.US4.torch({k: dict(restore_bonus=out[k]) for k in PROB}, context=f"exit {where}", log_path=False)
    for c in corr:
        k = c["path"].split(".")[0]; out[k] = float(c["after"]); ev.append(dict(kind="torch", rule="exit probability clamped to [0,1]", path=f"{where}.{k}", before=c["before"], after=c["after"]))
    for k in INTK: out[k] = int(round(out[k]))
    if out["stop"] < out["start"]: ev.append(dict(kind="fixSyntax", rule="stop < start -> stop = 121", path=where)); out["stop"] = 121
    return out
def load_arms(ev=EXIT_EVENTS):
    d = _load(os.path.join(PDIR, "exit_arms.json5"), ev); arms = []
    for i, a in enumerate(d["arms"]):
        arms.append(dict(name=a["name"], note=a.get("note", ""), stage=a.get("stage", 1), parts=a.get("parts", []), group=a.get("group", ""),
                         x=validate(a, ev, f"arms[{i}]:{a['name']}"), sstar=bool(a.get("sstar", False))))
    return arms

class ExitTank(PD.PredTank):
    def __init__(self, R, lineages, k, sstar_cfg=None, x=None):
        super().__init__(R, lineages, k, sstar_cfg=sstar_cfg, pred=None, coupling_on=True)
        self.x = x; self.mobf = np.zeros(0, bool); self.last_vent = np.zeros(0, np.int16); self.lure_until = np.zeros(0, np.int16)
        self.ex = dict(sink=0, drain=0, lure=0, swab=0, meeting=0, detect=0, seen_venting=0)       # removals by route
        self.n_mob = 0; self.n_swab_escape = 0; self.n_drive_leave = 0; self.n_woken_leave = 0; self.n_woken_colonize = 0; self.n_lure = 0; self.n_vent = 0
        self.cost_collateral = 0.0; self.cost_fp = 0.0; self.n_meetings = 0; self.sab_until = -1; self.sab_events = 0; self.sab_months = 0
        self.ghost_n = 0; self.cam = []; self.rs_exit = eco.rng_run(PD.mdb_seed(lineages, k), 8888); self.exit_ser = np.zeros((self.months, 4), np.float32)  # removed_cum, mobilised_cum, collateral_cum, live_tumour
        self.removed_cum = 0; self.live_last = 0; self.t_last_live = 0
    # ---- per-cell arrays follow the cell arrays
    def add_cells(self, j, ids, m, epi=None, fit=None, pos=None):
        n0 = len(self.a["st"]); super().add_cells(j, ids, m, epi=epi, fit=fit, pos=pos); n1 = len(self.a["st"])
        if n1 > n0:
            self.mobf = np.concatenate([self.mobf, np.zeros(n1 - n0, bool)]); self.last_vent = np.concatenate([self.last_vent, np.full(n1 - n0, -1000, np.int16)])
            self.lure_until = np.concatenate([self.lure_until, np.full(n1 - n0, -1, np.int16)])
    def _driven(self):
        a = self.a
        if self.x["frac"] <= 0: return np.zeros(len(a["st"]), bool)
        return Uv(a["seed"], a["id"], 0, 201) < self.x["frac"]
    def wall_update(self, m):
        super().wall_update(m); x = self.x
        if not (x["start"] <= m < x["stop"]): return
        if x["task_gain"] > 0:      # AU tasks: surveillance (clearance) rises with the 'task progress bar'
            prog = min(1.0, x["task_rate"] * m); g = 1 + x["task_gain"] * prog
            self.par_mult["circ_clear_p"] *= g; self.par_mult["dorm_clear_p"] *= g
        if x["sab_rate"] > 0:       # AU sabotage: Poisson windows that distract surveillance (extra, on top of the engine's own shocks)
            if m > self.sab_until and self.rs_exit.random() < 1 - math.exp(-x["sab_rate"]): self.sab_until = m + x["sab_dur"] - 1; self.sab_events += 1
            if m <= self.sab_until: self.imm_mult *= x["sab_imm"]; self.sab_months += 1
    def decide(self, idx, ctx):
        D = super().decide(idx, ctx)
        if self.x["lure_p"] <= 0 or not len(self.lure_until): return D
        m = ctx["m"]; lured = (self.lure_until[idx] >= m) & (self.a["st"][idx] == CIRC)       # lured cells cannot arrest in an organ while held
        if lured.any():
            q = np.nonzero(lured & (D["st"] == DORM))[0]
            if len(q):
                D["st"][q] = CIRC; D["org"][q] = -1; D["d"][q] = 0.0; D["wasd"][q] = False
                qs = set(q.tolist()); D["ev"] = [e for e in D["ev"] if not (e[0] == "arrest" and e[1] in qs)]
        return D
    # ---- helpers
    def _remove(self, idx, m, route):
        if len(idx) == 0: return
        a = self.a; old = a["st"][idx].astype(int); orgs = a["org"][idx].astype(int)
        a["st"][idx] = CLEARED; np.add.at(self.flow, (old, np.full(len(idx), CLEARED)), 1)
        self._levy("clear", len(idx), a["part"][idx], 1)
        self.edge[idx] = -1; self.ex[route] += len(idx); self.removed_cum += len(idx)
        x = self.x
        if x["ghost_sig"] > 0 or x["ghost_imm"] > 0:       # AU ghosts: removed cells leave debris signal / local immune recruitment
            for o in orgs:
                self.ghost_n += 1
                if o >= 0:
                    self.S[VOX[o]] += x["ghost_sig"] / VOXN[o]; self.I[o] = min(1.5, self.I[o] + x["ghost_imm"])
                else: self.B += x["ghost_sig"]
    def _to_blood(self, idx, m):
        if len(idx) == 0: return
        a = self.a; old = a["st"][idx].astype(int)
        a["st"][idx] = CIRC; a["org"][idx] = -1; a["d"][idx] = 0.0; a["mass"][idx] = 0.0; a["pos"][idx] = SPONGE_CENTER; a["lastev"][idx] = m
        np.add.at(self.flow, (old, np.full(len(idx), CIRC)), 1); self._levy("detach", len(idx), a["part"][idx], 1)
        self.edge[idx] = -1; self.mobf[idx] = True; self.n_mob += len(idx)
    def _U(self, idx, m, stream): a = self.a; return Uv(a["seed"][idx], a["id"][idx], m, stream)
    def _locked(self, idx):
        """door lock: S* containment holds dormant cells that sit on frustrated niche edges -> they cannot leave."""
        if not self.x["door_lock"] or self.ss is None or len(idx) == 0: return np.zeros(len(idx), bool)
        return (self.a["st"][idx] == DORM) & (self.edge[idx] >= 0) & self._frust(self.edge[idx])
    def apply(self, Ds, m):
        old = self.a["st"].copy(); r = super().apply(Ds, m); x = self.x
        n = len(old); a = self.a; st = a["st"]; free = np.zeros(len(st), bool); free[:n] = st[:n] == old
        active = x["start"] <= m < x["stop"]
        if active:
            drv = self._driven(); sabf = (x["sab_boost"] if m <= self.sab_until else 1.0)
            S = lambda s: np.nonzero(free & (st == s))[0]
            # lure expiry (cells lured earlier)
            if x["lure_p"] > 0:
                exp = np.nonzero((self.lure_until == m) & (st == CIRC))[0]
                if len(exp):
                    if x["sink"]:
                        u = self._U(exp, m, 230); self._remove(exp[u < x["lure_cap"]], m, "lure")
                    self.lure_until[exp] = -1
            # AU impostor detection (disguised cells are seen with a small probability)
            if x["detect_p"] > 0 and x["frac"] > 0:
                for s_, dg in ((CIRC, x["disguise_circ"]), (DORM, x["disguise_dorm"]), (OVERT, 0.0)):
                    c = S(s_); c = c[drv[c]]
                    if len(c): u = self._U(c, m, 231); self._remove(c[u < x["detect_p"] * (1 - dg)], m, "detect")
            # AU meeting / vote (periodic checkpoint)
            if x["meeting_period"] > 0 and m % x["meeting_period"] == 0:
                self.n_meetings += 1; self.cost_fp += x["meeting_fp"] * x["n_healthy"]
                for s_, vis in ((CIRC, x["vis_circ"]), (DORM, x["vis_dorm"]), (OVERT, x["vis_overt"])):
                    c = S(s_)
                    if len(c):
                        pv = x["meeting_tp"] * vis * np.where(drv[c], 1 - x["disguise_meet"], 1.0); u = self._U(c, m, 232); self._remove(c[u < pv], m, "meeting")
            # E7 swab
            if x["swab"]:
                att = np.nonzero(free & ((st == OVERT) | (st == DORM)))[0]
                tum = np.zeros(NO, bool)
                if len(att): tum[np.unique(a["org"][att].astype(int))] = True
                if tum.any():
                    amp = x["swab_inflam"] * x["swab_cov"] * x["swab_n"]
                    for o in np.nonzero(tum)[0]:
                        self.cost_collateral += x["swab_collateral"] * x["swab_cov"] * x["swab_n"]
                        if amp > 0:
                            self.S[VOX[o]] += amp / VOXN[o]
                            if self.cil is not None: self.cil.inflame(int(o), amp)
                if len(att):
                    lin_ok = (st[att] == OVERT)
                    dm = st[att] == DORM
                    if dm.any():
                        fr = self._frust(self.edge[att[dm]]) if self.ss is not None else np.zeros(int(dm.sum()), bool)
                        lining = (self._U(att[dm], 0, 210) < x["swab_lining"]) | fr; lin_ok[dm] = lining
                    cand = att[lin_ok]; alive = np.ones(len(cand), bool)
                    adh = a["epi"][cand]
                    for sw in range(x["swab_n"]):
                        pdis = x["swab_cov"] * np.exp(-x["swab_adh_k"] * adh); u = self._U(cand, m, 220 + sw); hit = alive & (u < pdis)
                        alive &= ~hit
                        if hit.any():
                            h = cand[hit]; uc = self._U(h, m, 240 + sw)
                            self._remove(h[uc < x["swab_cap"]], m, "swab"); esc = h[uc >= x["swab_cap"]]; self.n_swab_escape += len(esc); self._to_blood(esc, m)
            # egress routes for attached cells (driven)
            if x["frac"] > 0:
                att = np.nonzero(free & ((st == OVERT) | (st == DORM)))[0]; att = att[drv[att]]
                if len(att):
                    att = att[~self._locked(att)]
                if len(att):
                    dm = (st[att] == DORM)
                    # drive baseline
                    u = self._U(att, m, 202); go = u < x["drive_p0"] * sabf; self.n_drive_leave += int(go.sum()); self._to_blood(att[go], m)
                    att = att[~go]
                if len(att) and x["drain_p"] > 0:
                    u = self._U(att, m, 203); go = att[u < x["drain_p"] * sabf]; uc = self._U(go, m, 233); self._remove(go[uc < x["drain_capture"]], m, "drain"); self._to_blood(go[uc >= x["drain_capture"]], m)
                    att = att[~np.isin(att, go)]
                if len(att) and x["lane_p"] > 0:
                    f = np.where(st[att] == DORM, x["lane_dorm"], 1.0); u = self._U(att, m, 204); go = att[u < np.minimum(1.0, x["lane_p"] * f * sabf)]; self._to_blood(go, m); att = att[~np.isin(att, go)]
                if len(att) and x["vent_p"] > 0:
                    ok = (m - self.last_vent[att]) >= x["vent_cd"]; c = att[ok]
                    if len(c):
                        u = self._U(c, m, 205); go = c[u < min(1.0, x["vent_p"] * sabf)]; self.last_vent[go] = m; self.n_vent += len(go)
                        us = self._U(go, m, 234); self._remove(go[us < x["vent_seen"]], m, "seen_venting"); self._to_blood(go[us >= x["vent_seen"]], m); att = att[~np.isin(att, go)]
                if len(att) and x["mob_p"] > 0:
                    dd = att[st[att] == DORM]
                    if len(dd):
                        u = self._U(dd, m, 206); wk = dd[u < x["mob_p"] * sabf]; ur = self._U(wk, m, 235); col = wk[ur < x["reawake_risk"]]; leave = wk[ur >= x["reawake_risk"]]
                        if len(col):
                            old_ = a["st"][col].astype(int); a["st"][col] = OVERT; a["mass"][col] = 1.0; np.add.at(self.flow, (old_, np.full(len(col), OVERT)), 1)
                            for i in col:
                                j = int(a["lin"][i]); o = int(a["org"][i]); self._levy("colonize", 1, a["part"][i:i + 1], 1); self.col_count[j, o] += 1; self.first_col.setdefault((j, o), m)
                            self.n_woken_colonize += len(col)
                        self.n_woken_leave += len(leave); self._to_blood(leave, m)
            # circulating driven cells: lure, then sink capture
            if x["frac"] > 0:
                cc = np.nonzero(free & (st == CIRC))[0]; cc = cc[drv[cc]]
                if len(cc) and x["lure_p"] > 0:
                    lured_now = self.lure_until[cc] < m
                    c2 = cc[lured_now]; u = self._U(c2, m, 207); go = c2[u < x["lure_p"]]
                    self.lure_until[go] = m + x["lure_hold"]; self.n_lure += len(go)
                    cc = cc[~np.isin(cc, go)]
                if len(cc) and x["sink"]:
                    cc = cc[self.lure_until[cc] < m]
                    u = self._U(cc, m, 208); self._remove(cc[u < x["cap"]], m, "sink")
        # observer (AU cameras / viewer lights): read-only, no RNG, never alters state
        if x["cameras"]:
            tum = (st == DORM) | (st == OVERT); self.cam.append((m, int(tum.sum()), int((st == OVERT).sum())))
        live = int(((st == CIRC) | (st == DORM) | (st == OVERT) | (st == SPONGE)).sum())
        if live > 0: self.t_last_live = m
        self.live_last = live
        self.exit_ser[m - 1] = (self.removed_cum, self.n_mob, self.cost_collateral, live)
        return r
    def exit_summary(self):
        a = self.a; st = a["st"]; mb = self.mobf[:len(st)]
        ex_total = sum(self.ex[k] for k in ("sink", "drain", "lure", "swab"))
        d = dict(ex_exits=ex_total, ex_removed_all=sum(self.ex.values()), n_mobilised=self.n_mob, n_drive_leave=self.n_drive_leave, n_swab_escape=self.n_swab_escape,
                 n_woken_leave=self.n_woken_leave, n_woken_colonize=self.n_woken_colonize, n_lure=self.n_lure, n_vent=self.n_vent,
                 mob_seeded_overt=int(((st == OVERT) & mb).sum()), mob_seeded_dorm=int(((st == DORM) & mb).sum()), mob_circ_end=int(((st == CIRC) & mb).sum()),
                 cost_collateral=self.cost_collateral, cost_fp=self.cost_fp, n_meetings=self.n_meetings, sab_events=self.sab_events, sab_months=self.sab_months,
                 ghost_n=self.ghost_n, t_last_live=self.t_last_live, live_end=self.live_last, cam_frames=len(self.cam))
        d.update({f"ex_{k}": v for k, v in self.ex.items()})
        return d

def run(P, lineages, k, arm, x=None, sstar_cfg=None, record=False):
    import wall, mdb
    H = {}
    class _T(ExitTank):
        def __init__(self, R, lin, kk): super().__init__(R, lin, kk, sstar_cfg=sstar_cfg, x=dict(DEFAULT, **(x or {}))); H["T"] = self
    r = wall.run_wall_tank(P, lineages, k, arm, "none", tank_cls=_T, record=record)
    T = H["T"]; r["ledger"] = T.ledger_stats(); r["sstar"] = T.sstar_summary(); r["exit"] = T.exit_summary()
    return r
