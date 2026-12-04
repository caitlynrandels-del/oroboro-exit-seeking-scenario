# RESULTS SUMMARY (exit-seeking scenario)

Speculative modeling only. No clinical claims. Science-only. All parameters are assumed analog values (ASSUMPTIONS.md); results are driven by them.

## Design
- Sandbox copy of the forward-combined-run engine (24^3 grid, 7 organs, shared blood, cilia carpet, niche ledger, sponge OFF/ON, S* option). The engine files are byte-identical copies; the new layer is `code/exitmech.py`.
- 'Egress-driven' = deterministic fraction f of tumour cells (default 0.5; sweep 0, 0.1, 0.5, 1.0). Routes E1 sink, E2 lanes, E3 drain, E4 lure, E5 mobilise-archive, E7 swab, controls (drive with no exit; wrong-way with S* door lock), and Among-Us analogy arms. 46 arm definitions in `params/exit_arms.json5`.
- Paired on the same seeds against BASE_L (ledger on, no drive). Sponge OFF and ON, 5 cancer types.
- Stage 1 (core arms): 24 seeds per cancer type, 240 paired tanks per arm, stop = budget (time budget; the 0.01 precision target was not reached, worst paired half-width on P(overt) 0.047). Stage 2 (E7 swab + Among Us arms): 16 seeds per type, 160 paired tanks per arm, stop = budget (worst half-width 0.061). Runtime 19 and 15 minutes at 2 niced workers (plus preflight).
- Outcomes: overt colonization at month 120, fully cleared share (no overt, dormant or sponge-held cells), dormant archive per tank, P(reservoir), cells exiting (sink + drain + lure + swab routes), re-seeding risk (mobilised cells that became overt), months to last live cell (capped at 120), collateral cost counters. 95% CIs: Wilson (proportions), normal approximation on paired differences. 'Stuck' = significant with the same sign in both seed halves (predator-stage definition).

## Headline results (versus BASE_L; 95% CI in brackets; * = CI excludes 0)
Stage 1 (240 tanks per arm). BASE_L: P(overt) 0.167, P(fully cleared) 0.567, dormant 0.721 per tank.
- Drive only, no exit (CTRL_NOEXIT): overt -0.017 [-0.040, +0.006], cleared +0.025 [+0.005, +0.045]*; 0.10 mobilised cells per tank re-seeded as overt.
- E1 sink: cleared +0.071 [+0.038, +0.103]*, dormant -0.279 [-0.402, -0.156]*, 1.71 cells exiting per tank, overt -0.029 [-0.056, -0.002]*.
- E1+E3+E4: overt -0.058 [-0.090, -0.026]*, cleared +0.104 [+0.065, +0.143]*, dormant -0.425 [-0.582, -0.268]*, re-seeding risk 0.000. FULL (E1 to E5): overt -0.050 [-0.080, -0.020]*, cleared +0.104 [+0.065, +0.143]*, dormant -0.471 [-0.641, -0.301]*.
- E5 mobilise alone: worst arm on risk: re-seeding 0.188 per tank [CI excludes 0 versus BASE_L], overt +0.033 [-0.001, +0.068] (not significant), dormant -0.225 [-0.337, -0.113]*. With a sink (E1+E5) the risk was 0.046.
- Wrong-way control (E1+E2+E3 open, S* door lock): overt -0.167 [-0.214, -0.119]* but cleared +0.029 [-0.002, +0.061] and dormant -0.025 [-0.168, +0.118], both not significant: containment, not clearance (class: hide).
- Fraction sweep: FULL at f = 0 equals BASE_L exactly (state signature identical, a built-in check); f = 0.1 cleared +0.033 [+0.011, +0.056]*, overt -0.004 [-0.018, +0.010]; f = 1.0 overt -0.167 [-0.214, -0.119]*, cleared +0.312 [+0.254, +0.371]*, dormant -0.713 [-0.958, -0.467]*.
- Capture sweep (E1+E2): cleared +0.067 [+0.035, +0.098]* at 0.1, +0.087 at 0.3, +0.087 at 0.5, +0.096 [+0.059, +0.133]* at 0.9: it saturates.
Stage 2 (160 tanks per arm). BASE_L: P(overt) 0.181, P(fully cleared) 0.544, dormant 0.875.
- E7 swab (2 sweeps per month, coverage 0.5): overt -0.175 [-0.234, -0.116]*, cleared +0.119 [+0.068, +0.169]*, dormant -0.469 [-0.688, -0.250]*, 0.71 cells exiting per tank, 0.43 dislodged cells escaped into the blood per tank, collateral 17.6 lining units per tank. Class: purge.
- Swab sweeps: 1 sweep per month cleared +0.106 [+0.058, +0.154]*; 4 sweeps +0.131 [+0.079, +0.184]*; coverage 0.25 +0.100 [+0.053, +0.147]*; coverage 1.0 +0.106 [+0.058, +0.154]* (all versus BASE_L, same as the sweep-count numbers); 4 sweeps at coverage 1.0 collateral 66.8 units for cleared +0.131: the confidence ranges overlap across all settings, while collateral cost rises about 7-fold.
- E7 + E2 (swab + sink + lanes): cleared +0.175 [+0.116, +0.234]*; E7 + E4 +0.169; E7 + E2 + E4 +0.181 [+0.121, +0.241]*. E7 + all Among-Us mechanics: cleared +0.219 [+0.154, +0.283]*, dormant -0.756 [-1.080, -0.433]*.
- Among-Us mechanics (each versus the drive-only control): MEETING overt -0.056 [-0.092, -0.020]*, cleared +0.037*, with 200 healthy-cell false-positive units per tank (assumed pool); DETECT cleared +0.050 [+0.012, +0.088]*; TASKS cleared +0.056*; VENT cleared +0.025*, dormant -0.194*; SABOTAGE, GHOST (alone) and CAMERAS: no detectable effect (CAMERAS identical to control, as designed). Doors (S* hold) raised the dormant archive and cut overt to 0, the same contain-not-clear pattern.

## Universal Decomposition (reference = drive-only control; whole = sum of parts + R(I))
Parts-sum check: 70 of 70 stage-1 rows and 126 of 126 stage-2 rows pass (max absolute difference below 1e-9; the identity holds by construction, the informative quantity is R(I)).
- Fully cleared: E1E2 R(I) +0.012 [-0.002, +0.027]; E1E3E4 +0.000 [-0.023, +0.023]; FULL -0.004 [-0.036, +0.028]; WRONGWAY -0.046 [-0.083, -0.009]* (S* hold removes the archive-clearing the routes would otherwise add). E7+E2 -0.012 [-0.047, +0.022]; E7+E4 -0.012; E7+E2+E4 -0.006 [-0.043, +0.031]; AU_ALL -0.088 [-0.162, -0.013]*; AU_ALL_DOORS -0.106 [-0.198, -0.015]*; E7_AU_ALL -0.038 [-0.076, +0.001].
- Overt: E7_AU_ALL +0.131 [+0.079, +0.184]* (ceiling: both parts already remove overt cells); E1E5 -0.054 [-0.085, -0.023]* (the sink absorbs the re-seeding the wake step adds); AU_VENT_E1 -0.044 [-0.080, -0.008]*.
- Cells exiting: R(I) negative and significant for WRONGWAY, E1E3E4, FULL, AU_ALL_DOORS, E7 combos (routes compete for the same cells); positive for E1E2, E1E5, AU_VENT_E1 (the second route feeds the sink).
- Full tables for every arm and outcome: COMPARISON.md and data/analysis/S*_decomposition.csv.


## Best and worst arms (auto-generated from the CSVs)

- Stage 1, overt colonization at month 120: best WRONGWAY -0.167 [-0.214, -0.119]*; worst E5 +0.033 [-0.001, +0.068].
- Stage 1, fully cleared share: best FULL +0.104 [+0.065, +0.143]*; worst E5 +0.025 [+0.002, +0.048]*.
- Stage 1, dormant archive per tank: best FULL -0.471 [-0.641, -0.301]*; worst WRONGWAY -0.025 [-0.168, +0.118].
- Stage 1, seeding risk: mobilised cells that became overt per tank: best WRONGWAY +0.000 [+0.000, +0.000]; worst E5 +0.188 [+0.112, +0.263]*.
- Stage 1 (default-setting exit arms, sweeps and controls excluded): arms with a 'stuck' (significant, same sign in both seed halves) change on overt, fully cleared or dormant archive vs BASE_L: E1 (eliminated), E1 (n_dormant), E1E2 (eliminated), E1E2 (n_dormant), E1E2 (overt_any), E1E3E4 (eliminated), E1E3E4 (n_dormant), E1E3E4 (overt_any), E1E5 (eliminated), E1E5 (n_dormant), E3 (eliminated), E3 (n_dormant), E5 (n_dormant), FULL (eliminated), FULL (n_dormant), FULL (overt_any), WRONGWAY (overt_any).
- Stage 2, overt colonization at month 120: best E7_E2 -0.181 [-0.241, -0.121]*; worst AU_TASKS -0.013 [-0.043, +0.018].
- Stage 2, fully cleared share: best E7_AU_ALL +0.219 [+0.154, +0.283]*; worst AU_SABOTAGE +0.013 [-0.012, +0.037].
- Stage 2, dormant archive per tank: best E7_AU_ALL -0.756 [-1.080, -0.433]*; worst AU_SABOTAGE -0.075 [-0.173, +0.023].
- Stage 2, seeding risk: mobilised cells that became overt per tank: best E7 +0.000 [+0.000, +0.000]; worst E4 +0.081 [+0.016, +0.146]*.
- Stage 2 (default-setting exit arms, sweeps and controls excluded): arms with a 'stuck' (significant, same sign in both seed halves) change on overt, fully cleared or dormant archive vs BASE_L: AU_ALL (eliminated), AU_ALL (n_dormant), AU_ALL (overt_any), AU_ALL_DOORS (eliminated), AU_ALL_DOORS (n_dormant), AU_ALL_DOORS (overt_any), AU_CREW (eliminated), AU_CREW (n_dormant), AU_CREW (overt_any), AU_DETECT (eliminated), AU_DETECT (n_dormant), AU_GHOST_E1 (eliminated), AU_GHOST_E1 (n_dormant), AU_MEETING (eliminated), AU_MEETING (n_dormant), AU_TASKS (eliminated), AU_TASKS (n_dormant), AU_VENT (n_dormant), AU_VENT_E1 (eliminated), AU_VENT_E1 (n_dormant), AU_VENT_E1 (overt_any), E1 (eliminated), E1 (n_dormant), E7 (eliminated), E7 (n_dormant), E7 (overt_any), E7_AU_ALL (eliminated), E7_AU_ALL (n_dormant), E7_AU_ALL (overt_any), E7_E2 (eliminated), E7_E2 (n_dormant), E7_E2 (overt_any), E7_E2E4 (eliminated), E7_E2E4 (n_dormant), E7_E2E4 (overt_any), E7_E4 (eliminated), E7_E4 (n_dormant), E7_E4 (overt_any).

Caveat on the lists above: the automatic hide-versus-purge labels are looser than the 'stuck' test (see predator stage). Labels for S* arms ('purge' for AU_ALL_DOORS) mix a contained archive with real removals; read the numbers, not only the label.

## Engine checks (same machinery as the main engine)
- Preflight: 9 of 9 checks passed: arm file loads (46 arms), fixSyntax and torch exercised on a deliberately malformed spec (7 events: numeric string, out-of-range probability, negative value, non-boolean flag, unknown key) and a JSON text repair (2 events), default layer equals the engine, f = 0 equals baseline, observer is read-only, reconciliation on all arms (368 runs, 0 failures), deterministic repeat (368 runs).
- Monthly delta reconciliation (census = previous + flows; whole = sum of K=4 parts; Levy ledger; sponge conservation): stage 1 691,200 checks, 0 failures; stage 2 556,800 checks, 0 failures. S* mesh delta checks bad: 0; inversion checks bad: 0.
- Redstone torch: probability validation on every arm (46 arms, no clamps needed in the shipped arm file), per-run parameter torch (build corrections: 0), engine shock parameter-jump torch corrections: 138 (stage 1) and 110 (stage 2), reconciliation-mismatch torch calls: 0. fixSyntax events inside runs: 0; setup events: 0.
- Integrity: AU_CAMERAS state signature identical to CTRL_NOEXIT: True; FULL_F0 identical to BASE_L: True. CTRL_SSTAR is identical to SSTAR_L (the door lock holds every dormant cell and S* leaves no overt cells for the drive to move).

## Caveats
1. Everything is driven by assumed parameters (ASSUMPTIONS.md); the swab result in particular rests on the assumption that a swab can dislodge overt lesions with probability coverage x exp(-1.5 x adhesion) and capture them with probability 0.7.
2. Few cells per tank: effects are small in absolute terms and CIs are wide. The 0.01 precision target was not reached; the budget rule stopped both stages.
3. 'Exited' cells are booked as cleared in the engine; exits are separated by route counters. Vote-outs, detections and seen-venting removals are not counted as exits.
4. Organ-level resolution only; no voxel-level lining or lane geometry.
5. Stage-2 arms are compared with stage-2 BASE_L on their own seeds (16 per type); stage-1 arms use 24 per type. Do not subtract numbers across stages.
6. The sponge OFF/ON split is pooled in the headline numbers; per-cancer and per-sponge differences are in data/analysis/S*_by_cancer_sponge.csv and are noisier.
