# ITERATION LOG (exit-seeking scenario)

Speculative modeling only. No clinical claims. Times are America/Denver unless noted (box log lines are in the box clock).

1. Read the forward-combined-run code and the three launcher knowledge files (state archive, predator/carpet, Universal Decomposition). Confirmed the engine's per-month order and ledgers.
2. Hashed the protected trees before any work (`provenance/protected_hash_before.json`).
3. Copied the engine to `code/` as a sandbox. Wrote `exitmech.py`: an `ExitTank` subclass of the predator-stage tank; the engine files are untouched byte-copies.
4. First smoke test: default settings reproduce the engine's state signature exactly (15 of 15 tanks). Mechanics ran with zero reconciliation failures.
5. Bug found and fixed during testing: the sabotage random generator was created lazily, so the first monthly call failed. It is now created in the constructor. (No results had been produced yet.)
6. Meeting cost was first booked into both the collateral and the false-positive counters; the double count was removed so each cost counter has one meaning.
7. Parent steering 1 (Among Us as a mechanics reference): added the analogy arms (vents, detection, tasks, meeting, sabotage, doors, cameras, ghosts) as switchable options.
8. Parent steering 2 (Q-tip, E7): added the swab mechanic with sweep-count and coverage sweeps, collateral and inflammation cost, and combinations with E2, E4 and the Among Us arms.
9. Preflight (46 arm definitions): fixSyntax and torch exercised on a malformed spec (7 events), JSON text repair, probabilities in range, default = engine, FULL at f = 0 = engine, observer (cameras) read-only, all arms reconcile (368 runs, 0 failures), deterministic repeat (368 runs).
10. Stage 1 (core arms) ran at 2 niced workers in batches of 8 seeds per cancer type, stopping on the time budget (24 seeds per type, 240 paired tanks per arm). The 0.01 precision target was not reached (worst paired half-width on P(overt) 0.047), so CIs are wide.
11. Stage 2 (E7 swab and Among Us arms) ran the same way.
12. Analysis, charts, documents generated from the CSVs by script (no hand-typed numbers in tables). Protected trees re-hashed after.

What was NOT done: no parameter was tuned to produce an effect, no arm was dropped after seeing results, no more seeds were added after peeking beyond the batch rule.
13. Doc check against the analysis CSVs (no rerun): one typo fixed in RESULTS_SUMMARY.md (swab coverage figures had been labelled vs the drive-only control but were vs BASE_L). Outcomes wording for re-seeding risk aligned with the overt-only counter. Universal Decomposition tables were already present in COMPARISON.md (196 of 196 parts-sum checks pass). Protected trees re-hashed after the typo fix; summary zip built (no pkl).
