# ASSUMPTIONS (every assumed parameter)

Speculative modeling only. No clinical claims. Science-only.

Everything below is an ASSUMED analog value chosen for a thought experiment. None is measured biology, and none was fitted to data. The engine's own coupling values are unchanged and are documented in the forward-combined-run folder.

## How the scenario is built

- A sandbox copy of the forward-combined-run engine code is in `code/`. The engine files (eco, wall, ledger, sstar, predator, bio, cilia, fixsyntax) are byte-copies. New code: `exitmech.py` (mechanics), `make_arms.py`, `run_exit.py`, `analyze_exit.py`, `charts_exit.py`, `preflight_exit.py`.
- The mechanics run after the engine's unchanged simultaneous monthly update, on cells that did not already change state that month. All removals and transitions go through the same stock-flow and Levy ledgers, so the monthly delta reconciliation still has to balance (it did: see RESULTS_SUMMARY.md).
- 'Cell wants out' = a deterministic per-cell flag (counter-based RNG stream 201, independent of every engine stream), so f = 0 reproduces the engine exactly (checked: state signature identical).
- The engine has no 'exited' state. Removed cells are booked as CLEARED, with per-route counters (`ex_sink`, `ex_drain`, `ex_lure`, `ex_swab`, `ex_meeting`, `ex_detect`, `ex_seen_venting`). 'Cells exiting' = sink + drain + lure + swab routes. Vote-outs, detections and seen-venting removals are reported separately and are not called exits.
- Cells detached into the blood become circulating cells again, so they can be cleared, caught by the sink, absorbed by the sponge, or re-arrest in an organ (the seeding risk, counted as `mob_seeded_overt`).
- Resolution: organ-level, not voxel-level. Spatial ideas (lining, lanes, vents, swab coverage) are scalar fractions per organ.

## Parameter table (all assumed)

| parameter | default | role | what it means |
|---|---|---|---|
| `frac` | 0.0 | all | egress-driven fraction f of tumour cells (circulating, dormant, overt); sweep 0, 0.1, 0.5 (default), 1.0 |
| `start` | 1 | all | first month the layer acts |
| `stop` | 121 | all | month (exclusive) the layer stops |
| `drive_p0` | 0.02 | drive | monthly chance a driven attached cell leaves to the blood on its own (so 'wants out' is not inert; the no-exit control) |
| `sink` | False | E1 | a collection sink compartment is attached to the blood |
| `cap` | 0.5 | E1 | sink capture probability per pass (per month); sweep 0.1, 0.3, 0.5, 0.9 |
| `lane_p` | 0.0 | E2 | extra monthly detach probability of a driven attached cell on an exit lane (reduced adhesion) |
| `lane_dorm` | 0.5 | E2 | lane effect multiplier for dormant cells |
| `drain_p` | 0.0 | E3 | monthly chance a driven attached cell enters the lymph-like drainage path |
| `drain_capture` | 0.6 | E3 | chance a drained cell is trapped at the sink (else it enters the blood) |
| `lure_p` | 0.0 | E4 | monthly chance a driven circulating cell is diverted into the lure niche |
| `lure_hold` | 2 | E4 | months a lured cell is held (cannot arrest in an organ; normal clearance still acts) |
| `lure_cap` | 0.6 | E4 | chance a lured cell is removed at hold end if a sink exists (else released) |
| `mob_p` | 0.0 | E5 | monthly chance a driven dormant cell is woken |
| `reawake_risk` | 0.25 | E5 | chance a woken cell colonises in place instead of leaving (cost of waking) |
| `swab` | False | E7 | a swab sweeps organ linings that hold settled cells |
| `swab_n` | 2 | E7 | sweeps per month; sweep: 1, 2, 4 |
| `swab_cov` | 0.5 | E7 | coverage fraction of the lining per sweep; sweep: 0.25, 0.5, 1.0 |
| `swab_adh_k` | 1.5 | E7 | adhesion sensitivity: dislodge probability per sweep = coverage * exp(-k * adhesion) |
| `swab_cap` | 0.7 | E7 | chance a dislodged cell is captured into the sink (else it escapes into the blood) |
| `swab_lining` | 0.5 | E7 | fraction of dormant cells that sit on the swept lining surface (cells on frustrated S* edges always count) |
| `swab_collateral` | 1.0 | E7 | collateral healthy-lining removal units per coverage-sweep per swept organ (cost counter only) |
| `swab_inflam` | 0.02 | E7 | inflammation pulse per coverage-sweep, added to the organ signal field and carpet (injury response) |
| `vent_p` | 0.0 | AU vents | monthly chance a driven attached cell uses a vent (fast hidden route organ -> blood) |
| `vent_cd` | 3 | AU vents | vent cooldown in months |
| `vent_seen` | 0.15 | AU vents | chance a vent use is 'seen' and the cell is removed (exposure, not an exit) |
| `detect_p` | 0.0 | AU impostors | monthly detection chance of a driven cell before disguise |
| `disguise_dorm` | 0.8 | AU impostors | disguise of dormant cells (detection x (1 - disguise)) |
| `disguise_circ` | 0.3 | AU impostors | disguise of circulating cells |
| `task_gain` | 0.0 | AU tasks | clearance multiplier gain: 1 + gain * progress |
| `task_rate` | 0.02 | AU tasks | task progress per month (progress = min(1, rate * month)) |
| `meeting_period` | 0 | AU meeting | months between emergency meetings (0 = none) |
| `meeting_tp` | 0.3 | AU meeting | true-positive vote strength on a visible tumour cell |
| `meeting_fp` | 0.02 | AU meeting | false-positive fraction of healthy cells voted out per meeting (cost) |
| `n_healthy` | 1000.0 | AU meeting | assumed healthy-cell pool for the false-positive cost counter |
| `vis_overt` | 1.0 | AU meeting | visibility of overt cells at a meeting |
| `vis_circ` | 0.5 | AU meeting | visibility of circulating cells |
| `vis_dorm` | 0.2 | AU meeting | visibility of dormant cells |
| `disguise_meet` | 0.5 | AU meeting | extra disguise of driven cells at a meeting |
| `sab_rate` | 0.0 | AU sabotage | Poisson rate per month of a sabotage (surveillance distraction) window |
| `sab_dur` | 3 | AU sabotage | window length in months |
| `sab_imm` | 0.5 | AU sabotage | immune multiplier during a window |
| `sab_boost` | 2.0 | AU sabotage | multiplier on driven egress rates during a window |
| `door_lock` | False | AU doors / wrong-way | S* containment gating: dormant cells on frustrated niche edges cannot leave |
| `cameras` | False | AU cameras | read-only observer (viewer lights/layers); never changes state |
| `ghost_sig` | 0.0 | AU ghosts | debris signal deposited where a removed cell was |
| `ghost_imm` | 0.0 | AU ghosts | local immune recruitment (field increment, capped 1.5) where a cell was removed |

Arm-level settings (which values each arm uses) are in `params/exit_arms.json5`, written by `code/make_arms.py`. Sweeps: fraction {0, 0.1, 0.5, 1.0}; sink capture {0.1, 0.3, 0.5, 0.9}; swab sweeps/month {1, 2, 4} x coverage {0.25, 0.5, 1.0} (partial grid, see COMPARISON.md).

## Mechanisms (E1 to E7)

- **E1 collection sink.** Driven circulating cells are captured with probability `cap` each month and removed.
- **E2 lining exit lanes.** Reduced adhesion, i.e. a detach-rate boost on the driven fraction only; the cell goes to the blood (no sink unless E1 is on).
- **E3 lymph-like drainage.** Driven attached cells enter drainage; a fraction is trapped at the sink, the rest enter the blood.
- **E4 decoy / lure niche.** Driven circulating cells are diverted for `lure_hold` months, cannot arrest in an organ, and are still subject to normal clearance (assumption). At hold end they are removed (sink present) or released.
- **E5 mobilise the archive.** Wakes driven dormant cells; with `reawake_risk` the woken cell colonises in place (the cost term), otherwise it leaves to the blood.
- **E7 swab (Q-tip analog, analogy only).** Sweeps organ linings that hold settled cells. Per-sweep dislodge probability = coverage x exp(-k x adhesion), where adhesion is the cell's epithelial-ness (assumption). A dislodged cell is captured into the sink with `swab_cap`, otherwise it escapes into the blood. Cost terms: collateral lining units and an inflammation pulse that feeds the organ signal field and the cilia carpet (the engine then raises arrival, wake and colonisation pressure there). Surface-attached = overt cells, dormant cells on the lining (`swab_lining`) and dormant cells on frustrated S* niche edges.
- **Controls.** CTRL_NOEXIT: drive on, no route. WRONGWAY: E1+E2+E3 open but S* door lock holds dormant cells on frustrated edges. CTRL_SSTAR: S* + door lock + drive, no routes.

## Among Us analogy mapping (analogy, not biology)

Used only as a naming and mechanics reference. Every mapped mechanic is a switchable arm with assumed parameters.

| Among Us idea | model counterpart | arm |
|---|---|---|
| hidden impostors | exit-seeking tumour cells hiding among normal cells; dormant cells are most disguised; detection chance per month x (1 - disguise) | AU_DETECT |
| rooms and corridors | organs and the shared bloodstream graph | engine (unchanged) |
| vents | hidden fast routes (organ to blood) usable only by driven cells; cooldown; chance of being seen venting | AU_VENT |
| tasks | routine upkeep: clearance multiplier rises with a progress bar | AU_TASKS |
| emergency meeting and vote | periodic checkpoint: visible tumour cells voted out; false-positive cost counter for healthy cells | AU_MEETING |
| ejection / airlock | the collection sink (E1) | E1 |
| sabotage | Poisson windows with reduced surveillance and boosted egress | AU_SABOTAGE |
| doors lock | S* containment gating (door lock) | CTRL_SSTAR, AU_ALL_DOORS, WRONGWAY |
| admin map / cameras | the viewer's observer lights and layers, read-only | AU_CAMERAS (state signature must equal the control) |
| ghosts | removed cells leave debris signal and local immune recruitment | AU_GHOST |

## Honest limits

- With few cells per tank (a tank typically sheds a handful of cells), most tanks have nothing for an exit route to act on. Effects are therefore small and driven by the assumed parameters.
- Results are conditional on every value above. Changing them changes the answer; the sweeps show some of that dependence, not all.
- Decomposition reference: for combined arms the reference is CTRL_NOEXIT (drive on, no route), so the drive itself is not double counted; the drive's own effect versus BASE_L is reported separately.
- No measured biology was used, and no number here is an efficacy or safety claim.
