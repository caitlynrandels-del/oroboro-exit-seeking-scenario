# Consolidated Summary: Exit-Seeking Scenario Simulation Results

**Scope note.** Exploratory, speculative in-silico modeling only. No clinical claims and no medical advice. Every parameter is an assumed analog value (see `ASSUMPTIONS.md`); every effect below is driven by those assumptions. Confidence intervals are wide because both stages stopped on a time budget before reaching the 0.01 precision target. This version was checked line by line against the files in this repository; see `VERIFICATION_LOG.md` for each check and the corrections made to the earlier draft.

## Study design

- **Engine.** A sandbox copy of the forward-combined-run engine: 24^3 grid, 7 organs, shared blood, cilia carpet, niche ledger, sponge OFF/ON, optional S* door lock, 5 cancer types, outcomes read at month 120. The original engine, parameters and earlier results were not changed.
- **New layer.** `code/exitmech.py` adds an egress layer. A deterministic egress fraction **f** (default 0.5; swept at 0, 0.1, 0.5, 1.0) of tumour cells "want out". Routes: sink (E1), exit lanes (E2), drain (E3), lure niche (E4), mobilise the archive (E5), swab (E7). Controls: CTRL_NOEXIT (drive on, no exit), CTRL_SSTAR, and WRONGWAY (E1+E2+E3 open with the S* door lock holding dormant cells). A set of "Among Us"-style analogy mechanics (AU_*: vents, detection, tasks, meeting/vote, sabotage, doors, cameras, ghosts) is included as a naming and mechanics reference.
- **Arms.** 46 arm definitions in `params/exit_arms.json5` (24 run in Stage 1, 29 in Stage 2, 7 in both).
- **Pairing.** All arms are paired on identical seeds (cancer seed x 1000 + k, sponge OFF and ON) against **BASE_L** (ledger on, no egress drive).
- **Stage 1** (core arms): 24 seeds per cancer type = 240 paired tanks per arm; worst paired half-width on P(overt) 0.047.
- **Stage 2** (E7 swab and AU_* arms): 16 seeds per cancer type = 160 paired tanks per arm; worst half-width 0.061. The 16 seeds (k = 0 to 15) are the first 16 of Stage 1's 24; BASE_L differs between stages only because of the smaller seed count.
- **Intervals.** Wilson for proportions; normal approximation on paired differences. "Stuck" = CI excludes 0 and both seed halves agree in sign.

## Verification of engine plumbing

- Monthly delta reconciliation (census = previous + flows; whole = sum of parts): **691,200 checks in Stage 1 and 556,800 in Stage 2 (tanks x 120 months), 0 failures.**
- S* mesh delta checks bad: 0; inversion checks bad: 0 (both stages).
- **FULL at f = 0 is identical to BASE_L** (Stage 1 integrity flag true; preflight 15 of 15 tanks).
- **AU_CAMERAS is identical to CTRL_NOEXIT** (Stage 2 integrity flag true; all paired differences are exactly 0).
- Preflight: 9 of 9 checks passed (arm file loads 46 arms, fixSyntax/torch repair test, reconciliation on 368 runs, deterministic repeat on 368 runs).

## Key outcomes (paired differences; 95% CI in brackets; * = CI excludes 0)

Stage 1, versus BASE_L (P(overt) 0.167, P(fully cleared) 0.567, dormant 0.721 per tank; 240 tanks per arm):

| Arm | Overt colonization, change in P | Fully cleared, change in P | Dormant archive, change per tank | Notes |
|---|---|---|---|---|
| CTRL_NOEXIT (drive, no exit) | -0.017 [-0.040, +0.006] | +0.025 [+0.005, +0.045]* | -0.062 [-0.138, +0.013] | 0.10 mobilised cells per tank re-seeded as overt |
| E1 (sink) | -0.029 [-0.056, -0.002]* | +0.071 [+0.038, +0.103]* | -0.279 [-0.402, -0.156]* | 1.71 cells exiting per tank |
| E1+E3+E4 | -0.058 [-0.090, -0.026]* | +0.104 [+0.065, +0.143]* | -0.425 [-0.582, -0.268]* | re-seeding 0.000 |
| FULL (E1 to E5) | -0.050 [-0.080, -0.020]* | +0.104 [+0.065, +0.143]* | -0.471 [-0.641, -0.301]* | largest fully-cleared change among default-setting arms (tied with E1+E3+E4) and largest dormant reduction; fraction-sweep arms excluded |
| E5 alone (mobilise archive) | +0.033 [-0.001, +0.068] | +0.025 [+0.002, +0.048]* | -0.225 [-0.337, -0.113]* | worst re-seeding: +0.188 [+0.112, +0.263]* mobilised cells per tank became overt; 0.046 in E1+E5 |
| WRONGWAY (S* door lock) | -0.167 [-0.214, -0.119]* | +0.029 [-0.002, +0.061] | -0.025 [-0.168, +0.118] | contains (hide), does not clear; re-seeding 0.000 |

Stage 1 fraction sweep, FULL arm, each row versus BASE_L (not versus each other):

| f | Overt | Fully cleared | Dormant per tank |
|---|---|---|---|
| 0 | +0.000 (identical to BASE_L) | +0.000 | +0.000 |
| 0.1 | -0.004 [-0.018, +0.010] | +0.033 [+0.011, +0.056]* | -0.154 [-0.228, -0.080]* |
| 0.5 (default FULL) | -0.050 [-0.080, -0.020]* | +0.104 [+0.065, +0.143]* | -0.471 [-0.641, -0.301]* |
| 1.0 | -0.167 [-0.214, -0.119]* | +0.312 [+0.254, +0.371]* | -0.713 [-0.958, -0.467]* |

Stage 1 sink-capture sweep, E1+E2, fully cleared versus BASE_L: capture 0.1: +0.067 [+0.035, +0.098]*; 0.3: +0.087 [+0.052, +0.123]*; 0.5 (default): +0.087 [+0.052, +0.123]*; 0.9: +0.096 [+0.059, +0.133]*. The gain levels off across the range (about +0.03 from 0.1 to 0.9; intervals overlap).

Stage 2, versus BASE_L (P(overt) 0.181, P(fully cleared) 0.544, dormant 0.875 per tank; 160 tanks per arm):

| Arm | Overt | Fully cleared | Dormant per tank | Notes |
|---|---|---|---|---|
| E7 swab (2 sweeps per month, coverage 0.5) | -0.175 [-0.234, -0.116]* | +0.119 [+0.068, +0.169]* | -0.469 [-0.688, -0.250]* | 0.71 cells exiting, 0.43 dislodged cells escaped to the blood (0.425 exact), 17.6 collateral lining units per tank |
| E7 + AU_ALL | -0.181 [-0.241, -0.121]* | +0.219 [+0.154, +0.283]* | -0.756 [-1.080, -0.433]* | largest Stage 2 fully-cleared change and dormant reduction |

Among Us analogy arms, Stage 2, each **versus the drive-only control CTRL_NOEXIT** (the same arms versus BASE_L are shown for reference):

| Arm | Overt vs CTRL_NOEXIT | Fully cleared vs CTRL_NOEXIT | Dormant per tank vs CTRL_NOEXIT | Fully cleared vs BASE_L |
|---|---|---|---|---|
| AU_MEETING | -0.056 [-0.092, -0.020]* | +0.037 [+0.008, +0.067]* | -0.156 [-0.277, -0.035]* | +0.056 [+0.020, +0.092]* (overt vs BASE_L -0.075 [-0.119, -0.031]*) |
| AU_DETECT | -0.025 [-0.055, +0.005] | +0.050 [+0.012, +0.088]* | -0.237 [-0.375, -0.100]* | +0.069 [+0.026, +0.112]* |
| AU_TASKS | +0.006 [-0.006, +0.018] | +0.056 [+0.020, +0.092]* | -0.231 [-0.390, -0.073]* | +0.075 [+0.034, +0.116]* |
| AU_VENT | +0.000 [-0.030, +0.030] | +0.025 [+0.001, +0.049]* | -0.194 [-0.334, -0.053]* | +0.044 [+0.012, +0.076]* |

AU_MEETING also carries 200 assumed healthy-cell false-positive units per tank (0.02 x an assumed pool of 1000 healthy cells x 10 meetings). AU_SABOTAGE and AU_GHOST (alone) show no detectable effect; AU_CAMERAS is identical to the control by design.

## Decomposition and swab-sweep notes

- **Universal Decomposition** (reference = CTRL_NOEXIT; whole = sum of parts + R(I)). The parts-sum check passes on 70 of 70 Stage 1 rows and 126 of 126 Stage 2 rows (largest absolute difference 5.6e-17); the identity holds by construction, so the informative quantity is R(I) with its 95% CI.
- **Cells exiting.** R(I) is negative and significant for WRONGWAY (-0.654), E1E3E4 (-0.321), FULL (-0.304), E7_E2 (-0.237), E7_E4 (-0.450), E7_E2E4 (-0.419), AU_ALL_DOORS (-0.506) and E7_AU_ALL (-0.438): routes compete for the same cells. R(I) is positive and significant for E1E2 (+0.167), E1E5 (+0.204) and AU_VENT_E1 (+0.237): the second route feeds the sink.
- **Overt colonization.** For E1E5 the overt R(I) is negative: -0.054 [-0.085, -0.023]* (the sink absorbs the re-seeding that E5 adds). Also negative: AU_VENT_E1 -0.044 [-0.080, -0.008]*. Positive: E7_AU_ALL +0.131 [+0.079, +0.184]* (both parts already remove overt cells).
- **Swab sweeps (Stage 2, versus BASE_L).** Fully cleared ranges from +0.100 to +0.131 across the six settings run, with overlapping intervals. Collateral lining units per tank: 9.6 (2 per month, coverage 0.25), 10.1 (1 per month, 0.5), 17.6 (2, 0.5), 34.0 (4, 0.5), 34.9 (2, 1.0), 66.8 (4, 1.0). From the lightest settings to the heaviest (about 10 to 66.8) the cost rises roughly 6.6 to 6.9 fold; changing sweep count alone (1 to 4 per month at coverage 0.5) raises it about 3.4 fold, and changing coverage alone (0.25 to 1.0 at 2 per month) about 3.6 fold. The grid is partial (see `COMPARISON.md`).

## Limitations

1. **Assumed parameters.** The E7 swab dislodges an overt or surface-attached cell per sweep with probability coverage x exp(-1.5 x adhesion), where adhesion is the cell's epithelial-ness (an assumption); a dislodged cell is captured into the sink with probability 0.7, otherwise it escapes into the blood. The AU_MEETING false-positive cost uses an assumed healthy-cell pool.
2. **Small counts, wide intervals.** Tanks hold few cells, so absolute shifts are modest and the 0.01 precision target was not reached.
3. **Accounting.** "Exited" cells are booked as cleared in the engine; exits are separated by route counters. Vote-outs, detections and seen-venting removals are tracked separately and are not counted as exits.
4. **Pooling and resolution.** Headline numbers pool sponge OFF/ON and the five cancer types (per-cancer and per-sponge tables are in `data/analysis/S*_by_cancer_sponge.csv` and are noisier). Resolution is organ-level; there is no voxel-level lining or lane geometry.
5. **Stages.** Stage 2 reuses Stage 1's first 16 seeds per cancer type (k = 0 to 15) but has fewer tanks per arm and its own BASE_L; do not subtract numbers across stages.
