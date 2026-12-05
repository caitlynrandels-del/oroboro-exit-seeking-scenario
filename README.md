# Oroboro exit-seeking scenario

**Scope note: speculative computational modeling only. No clinical claims, no medical advice, and nothing here is about any real person or any treatment.** Every setting in the simulation is an assumed, labelled value (`ASSUMPTIONS.md`). The numbers describe how the model behaves under those assumptions, not how biology behaves.

## What this is, in plain words
A thought experiment run inside an existing 3D metastasis-ecosystem model. We pretend a share of the spreading cells "want out", and give them ways to leave: a collection sink on the bloodstream, lining exit lanes, a lymph-like drain, a decoy niche, a way to wake dormant cells, and a Q-tip-style swab. A second group of arms borrows mechanics from the game Among Us (vents, tasks, a periodic vote, sabotage, locked doors, cameras, ghosts) as a naming and mechanics reference. Every arm is compared with the same baseline on the same random seeds ("paired"), and every difference is reported with a 95% interval.

The original model, its parameters and all earlier results were **never changed**. The work ran in a separate copy of the engine (hash checks are in `provenance/`).

## Start here
1. `CONSOLIDATED_SUMMARY.md` - the checked summary (design, engine checks, key results, decomposition, limitations).
2. `VERIFICATION_LOG.md` - every claim of the earlier draft, checked against these files, with the corrections made and the source file and line.
3. `README_PLAIN.md` - the original plain-language write-up of the run.
4. `RESULTS_SUMMARY.md`, `COMPARISON.md` - headline numbers and every arm (generated from the CSVs).
5. `ASSUMPTIONS.md` - every assumed parameter. `ITERATION_LOG.md` - what was done, in order.

## Folder map
- `code/` - engine copy, the new egress layer (`exitmech.py`), runner (`run_exit.py`), analysis and chart scripts.
- `params/` - parameter files, including `exit_arms.json5` (46 arm definitions).
- `run_all.sh` - the run order used (stage 1 and 2, then analysis).
- `data/analysis/` - paired differences, arm summaries, decomposition, hide-versus-purge tables and integrity files (CSV/JSON). `data/preflight_exit*` - preflight results.
- `charts/` - 19 charts, stored as `.svg` files that wrap the original PNG (GitHub interface used for upload stores text only).
- `logs/` - run, analysis and preflight logs. `provenance/` - code/parameter hashes and the originals-unchanged check. `sources/` - literature and periodic-table lookups used to label assumptions.
- `SKIPPED_FILES.md` - what was not uploaded, and why.

## Caveats in one paragraph
Tanks hold only a few cells, both stages stopped on a time budget before the 0.01 precision target, and many arms are not statistically different from each other. The largest single effect (the swab) rests mostly on one assumption (a swab can dislodge and remove surface-attached cells). Effects of S* containment ("hide") are not clearance. See the limitations in `CONSOLIDATED_SUMMARY.md`.

## Related repositories
- [oroboro-forward-combined-run](https://github.com/caitlynrandels-del/oroboro-forward-combined-run) - the forward run and predator stage this scenario was built on.
- [oroboro-launcher](https://github.com/caitlynrandels-del/oroboro-launcher) - the launcher tool used to run jobs.
- [oroboro-patient-specific-msk-met](https://github.com/caitlynrandels-del/oroboro-patient-specific-msk-met) - companion comparison of the model with public patient-level data.

## License and data
Code and write-ups are shared for review. No third-party patient data are in this repository. Literature metadata under `sources/` are public bibliographic records.

See [ERRATA.md](ERRATA.md) for a wording correction to `RESULTS_SUMMARY.md` ("saturates" should read "levels off, with overlapping intervals").

## Copyright / License
Copyright (c) 2026 Caitlyn Connor Randels. All rights reserved.

Viewing and interacting with the site at https://ccrandels.com/ is permitted. Copying, modifying, redistributing, or reusing the code, design, data, or concepts (including Oroboro, Orb logic, Unified System, and RMF) without written permission is prohibited.
