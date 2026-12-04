# Verification log: consolidated exit-seeking summary

Speculative modeling only. No clinical claims. Each claim in the earlier draft of the consolidated summary was checked against the files in this repository (nothing was re-run; the stored analysis CSVs and logs were read, and the stored run table `data/runs/EXIT_S*.pkl`, which is not in this repository, was read once for the seed-overlap check). "RS" = `RESULTS_SUMMARY.md`; "P1/P2" = `data/analysis/S1_paired.csv` / `S2_paired.csv`; "A1/A2" = `S1_arm_summary.csv` / `S2_arm_summary.csv`; "D1/D2" = `S1_decomposition.csv` / `S2_decomposition.csv`; "I1/I2" = `S1_integrity.json` / `S2_integrity.json`. Result: PASS = matches the files; FIX = corrected or reworded; ADDED = a value from the files was added where the draft had a dash.

## A. Design

| # | Claim | Result | Source |
|---|---|---|---|
| 1 | 7 organs, 24^3 grid, shared blood, cilia carpet, niche ledger, sponge OFF/ON, S*, 5 types | PASS | RS line 6 |
| 2 | Outcomes at 120 months | PASS | RS line 10 and 35 to 46 ("at month 120") |
| 3 | 46 arms in `params/exit_arms.json5` | PASS (46 names; 24 in Stage 1, 29 in Stage 2, 7 in both; stage tags 17 / 22 / 7) | `params/exit_arms.json5`; A1 (24 rows), A2 (29 rows) |
| 4 | f default 0.5, swept 0, 0.1, 0.5, 1.0 | PASS (FULL_F0, FULL_F10, FULL, FULL_F100; CTRL and E1E2 swept at 0.1, 0.5, 1.0) | `params/exit_arms.json5`; RS line 7 |
| 5 | Routes E1 sink, E2 lanes, E3 drain, E4 lure, E5 mobilise, E7 swab; controls CTRL_NOEXIT, S* wrong-way | PASS | RS line 7; `ASSUMPTIONS.md` lines 73 to 78 |
| 6 | Paired on identical seeds against BASE_L | PASS | `code/run_exit.py` line 2; P1/P2 `vs` column |
| 7 | Stage 1: 24 seeds/type, 240 tanks/arm, worst half-width 0.047 | PASS (0.0472) | RS line 9; I1 `history` |
| 8 | Stage 2: 16 seeds/type, 160 tanks/arm, worst half-width 0.061 | PASS (0.0608) | RS line 9; I2 `history` |
| 9 | Both stopped on time budget, 0.01 target not reached | PASS (`stop: budget`) | I1, I2; RS line 9 and 58 |
| 10 | "Stage 1 and Stage 2 use distinct baseline seed sets" | **FIX.** Stage 2 uses seeds k = 0 to 15 per type, the first 16 of Stage 1's 24 (both stages start at k = 0). Checked on the stored runs: the 160 BASE_L tanks (and CTRL_NOEXIT, E1) have identical state signatures in both stages. BASE_L P(overt) on Stage 1's k < 16 is 0.18125 = Stage 2's value. Reworded to "first 16 of the 24; BASE_L differs only because of the smaller seed count; do not subtract across stages". | `code/run_exit.py` lines 19 and 38 (`range(k0, k1)`, `range(k, k + BATCH, 2)`, k starts at 0); stored `EXIT_S1.pkl`, `EXIT_S2.pkl` (not uploaded) |

## B. Engine checks

| # | Claim | Result | Source |
|---|---|---|---|
| 11 | 691,200 Stage 1 and 556,800 Stage 2 monthly delta checks, no failures | PASS (`recon_checks_total` 691200 / 556800, `recon_fail_total` 0; equals 5,760 and 4,640 tanks x 120 months) | I1, I2; RS line 52 |
| 12 | Zero S* mesh/inversion errors | PASS (`ss_delta_bad` 0, `ss_inv_bad` 0, both stages) | I1, I2; RS line 52 |
| 13 | Exact baseline equivalence at f = 0 | PASS, wording made precise: the FULL arm at f = 0 equals BASE_L (`FULL_F0_equals_BASE_L` true; preflight 15 of 15 tanks; P1 FULL_F0 rows all exactly 0) | I1; `data/preflight_exit_status.txt`; P1 lines 451 onward; RS line 54 |
| 14 | AU_CAMERAS equals CTRL_NOEXIT | PASS (`AU_CAMERAS_equals_CTRL_NOEXIT` true; all paired differences exactly 0) | I2; P2 line 576 |
| 15 | Preflight (added) | ADDED: 9 of 9 checks passed | `data/preflight_exit_status.txt` |

## C. Stage 1 results (versus BASE_L; BASE_L = 0.167 overt, 0.567 cleared, 0.721 dormant)

| # | Claim | Result | Source |
|---|---|---|---|
| 16 | BASE_L 0.167 / 0.567 / 0.721 | PASS (0.1667, 0.5667, 0.7208) | A1 line 2 |
| 17 | CTRL_NOEXIT overt -0.017 [-0.040, +0.006]; cleared +0.025 [+0.005, +0.045]*; 0.10 re-seeded as overt | PASS (re-seeding 0.100) | P1 lines 16, 17, 25 |
| 18 | CTRL_NOEXIT dormant (draft: dash) | ADDED: -0.062 [-0.138, +0.013], not significant | P1 line 19 |
| 19 | E1: overt -0.029 [-0.056, -0.002]*; cleared +0.071 [+0.038, +0.103]*; dormant -0.279 [-0.402, -0.156]*; 1.71 exiting | PASS | P1 lines 86, 87, 90, 92 |
| 20 | E1+E3+E4: -0.058 [-0.090, -0.026]*; +0.104 [+0.065, +0.143]*; -0.425 [-0.582, -0.268]*; re-seeding 0.000 | PASS | P1 lines 254, 255, 258, 263 |
| 21 | FULL: -0.050 [-0.080, -0.020]*; +0.104 [+0.065, +0.143]*; -0.471 [-0.641, -0.301]* | PASS | P1 lines 310, 311, 314 |
| 22 | FULL "best full clearance and dormant reduction in Stage 1" | **FIX.** Cleared +0.104 is tied with E1+E3+E4, and "best" holds only among default-setting arms (the f = 1.0 sweep arm FULL_F100 reaches +0.312 and -0.713). Reworded. | RS lines 38, 39, 41; `data/analysis/best_worst.md`; P1 lines 493, 496 |
| 23 | E5 alone: overt +0.033 [-0.001, +0.068]; cleared +0.025 [+0.002, +0.048]*; dormant -0.225 [-0.337, -0.113]*; seeding +0.188* | PASS (E5 cleared CI is [+0.002, +0.048]; the similar CTRL_NOEXIT value +0.025 has CI [+0.005, +0.045], so the two rows are not interchangeable) | P1 lines 198, 199, 202, 207; RS lines 17, 38 |
| 24 | Seeding risk 0.046 in E1+E5 | PASS (0.0458) | P1 line 291; RS line 17 |
| 25 | WRONGWAY: -0.167 [-0.214, -0.119]*; +0.029 [-0.002, +0.061]; -0.025 [-0.168, +0.118]; re-seeding 0.000; contain (hide) | PASS (class "hide: overt down, archive flat") | P1 lines 58, 59, 62, 67; `S1_hide_vs_purge.csv` |
| 26 | Sweep row "f = 1.0 vs f = 0.1" with -0.167 / -0.004, +0.312 / +0.033, -0.713 | **FIX.** Values are correct but both are versus BASE_L, not against each other. Split into one row per f; added f = 0 (exactly 0) and the f = 0.1 dormant value -0.154 [-0.228, -0.080]*. The draft labelled the row "FULL / E1+E2"; these numbers are the FULL arm (E1E2 at f = 1.0 gives +0.308). | P1 lines 451, 464 to 468, 492 to 496; RS line 19 |
| 27 | E1+E2 capture "saturates" +0.067 to +0.096* (0.1 to 0.9) | **FIX (wording).** Numbers correct: +0.067 [+0.035, +0.098]*, +0.087 (0.3), +0.087 (0.5), +0.096 [+0.059, +0.133]*. "Saturates" is not tested; reworded to "levels off, about +0.03 across the range, intervals overlap". | P1 lines 521, 549, 227, 577; RS line 20 |

## D. Stage 2 results (versus BASE_L; BASE_L = 0.181 overt, 0.544 cleared, 0.875 dormant)

| # | Claim | Result | Source |
|---|---|---|---|
| 28 | BASE_L 0.181 / 0.544 / 0.875 | PASS (0.18125, 0.54375, 0.875) | A2 line 2 |
| 29 | E7: -0.175 [-0.234, -0.116]*; +0.119 [+0.068, +0.169]*; dormant -0.469 [-0.688, -0.250]* | PASS | P2 lines 142, 143, 146 |
| 30 | Swab numbers 0.71 / 0.43 / 17.6 | PASS: exiting 0.713; dislodged-and-escaped 0.425 exactly (0.43 as rounded in RS); collateral 17.631 | A2 line 9 (`mean_cells_exiting`, `n_swab_escape`, `mean_cost_collateral`); P2 line 153; RS line 22 |
| 31 | E7 + AU_ALL: cleared +0.219 [+0.154, +0.283]*; dormant -0.756 [-1.080, -0.433]*; strongest in Stage 2 | PASS | P2 lines 731, 734; `best_worst.md` |
| 32 | E7 + AU_ALL overt (draft: dash) | ADDED: -0.181 [-0.241, -0.121]* (same value as the best overt arm E7_E2) | P2 line 730 |
| 33 | AU_MEETING / DETECT / TASKS / VENT deltas, "versus control" | **FIX (clarified).** The draft's numbers (MEETING overt -0.056; cleared +0.037, +0.050, +0.056, +0.025; VENT dormant -0.194) are all **versus the drive-only control CTRL_NOEXIT**, so "control" is correct, but BASE_L is the baseline everywhere else, so the reference is now named in the heading and the same arms **versus BASE_L** are listed: MEETING overt -0.075 [-0.119, -0.031]*, cleared +0.056; DETECT +0.069; TASKS +0.075; VENT +0.044. Note: `README_PLAIN.md` quotes AU_MEETING overt -0.075 (versus BASE_L) while `RESULTS_SUMMARY.md` quotes -0.056 (versus control); both are right for their own reference. | P2 lines 492, 493, 437, 465, 409, 412 (vs CTRL_NOEXIT) and 478, 479, 423, 451, 395, 398 (vs BASE_L); RS line 25 |
| 34 | MEETING cost: 200 assumed healthy-cell false-positive units per tank | PASS; derived as 0.02 x pool 1000 x 10 meetings (`n_meetings` 10.0, `mean_cost_fp` 200.0) | `ASSUMPTIONS.md` lines 53, 54; A2 AU_MEETING row |
| 35 | SABOTAGE, GHOST alone: no detectable effect; CAMERAS identical to control | PASS (all CIs include 0 versus CTRL_NOEXIT; CAMERAS exactly 0) | P2 (AU_SABOTAGE, AU_GHOST, AU_CAMERAS vs CTRL_NOEXIT); RS line 25 |

## E. Swab sweeps and formula

| # | Claim | Result | Source |
|---|---|---|---|
| 36 | Collateral 66.8 at 4 per month, coverage 1.0 | PASS (66.775) | P2 line 293; RS line 23 |
| 37 | Clearance gains overlap across settings | PASS: cleared +0.100 (2/mo, 0.25), +0.106 (1/mo, 0.5), +0.119 (2, 0.5), +0.131 (4, 0.5), +0.106 (2, 1.0), +0.131 (4, 1.0); all CIs overlap | P2 (E7_* rows); RS line 23 |
| 38 | "Raising collateral roughly sevenfold" when frequency (1 to 4) or coverage (0.25 to 1.0) increases | **FIX.** Sevenfold holds only from the lightest settings to the heaviest together: 9.6 to 66.8 (6.9x) or 10.1 to 66.8 (6.6x). Frequency alone (1 to 4 per month at coverage 0.5): 10.1 to 34.0 (3.4x). Coverage alone (0.25 to 1.0 at 2 per month): 9.6 to 34.9 (3.6x). | P2 lines 181, 209, 237, 265, 293; RS line 23 |
| 39 | Swab formula: dislodge = coverage x exp(-1.5 x adhesion); capture 0.7 | PASS; detail added: per sweep, adhesion = epithelial-ness (assumed), a dislodged cell is captured into the sink with 0.7 and otherwise escapes into the blood | `ASSUMPTIONS.md` lines 38, 39, 77; `code/exitmech.py` lines 20 and 186 to 190; RS line 57 |

## F. Decomposition

| # | Claim | Result | Source |
|---|---|---|---|
| 40 | Parts-sum identity holds on all rows | PASS: 70 of 70 (Stage 1) and 126 of 126 (Stage 2); largest difference 5.6e-17 (RS says below 1e-9) | D1, D2 (`parts_sum_ok`, `parts_sum_check_maxabs`); RS line 28 |
| 41 | Reference = drive-only control | PASS (`ref` = CTRL_NOEXIT on every row) | D1, D2 |
| 42 | "Multi-route combinations frequently show negative R(I) for exiting cells (route competition)" | **FIX (made specific).** Negative and significant: WRONGWAY -0.654, E1E3E4 -0.321, FULL -0.304, E7_E2 -0.237, E7_E4 -0.450, E7_E2E4 -0.419, AU_ALL_DOORS -0.506, E7_AU_ALL -0.438. Not all multi-route arms: E1E2 is positive (+0.167), and AU_ALL is negative but not significant. "Route competition" is the interpretation given in RS, not a separate test. | D1, D2 (`cells_exiting` rows); RS lines 28 to 31 |
| 43 | "Sink-coupled pairs such as E1E5 show positive interaction/overt mitigation" | **FIX.** Two different quantities. Cells exiting: R(I) positive for E1E5 (+0.204 [+0.079, +0.329]*), E1E2 (+0.167*), AU_VENT_E1 (+0.237*). Overt: R(I) for E1E5 is **negative**, -0.054 [-0.085, -0.023]* (overt is lower than the sum of parts because the sink absorbs the re-seeding E5 adds). | D1 (E1E5 rows); D2 (AU_VENT_E1); RS lines 30, 31 |

## G. Limitations in the draft

| # | Claim | Result | Source |
|---|---|---|---|
| 44 | Exited cells credited as cleared; votes, detections, seen-venting tracked separately | PASS | RS line 59; `ASSUMPTIONS.md` line 12 |
| 45 | Sponge OFF/ON and cancer types pooled in headline | PASS | RS line 62 |
| 46 | Organ-level resolution, no voxel geometry | PASS | RS line 60; `ASSUMPTIONS.md` line 14 |
| 47 | Few cells per tank, wide CIs, precision not reached | PASS | RS lines 9, 58 |

## H. Observations not in the draft

- `provenance/originals_unchanged_check.json`: eight protected simulation folders are byte-for-byte unchanged (same file lists and hashes). In `oroboro-launcher` one file differs, `jobs/viewer/job.json` (a job-registration file for the separate tank-viewer work; its own note says it is a new-file-only registration). No engine, parameter or result file differs. The exit-seeking provenance does not record when or by what that file was edited.
- The two 536 KB hash lists (`protected_hash_before.json`, `protected_hash_after.json`) and the stored run tables are not in this repository; `provenance/code_params_sha256.txt` (hashes of the code and parameter files) is.
- Nothing from any private conversation file is used or reproduced in this repository.
