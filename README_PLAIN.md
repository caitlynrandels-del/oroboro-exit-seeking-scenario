# Exit-seeking scenario: plain-language summary

Speculative modeling only. No clinical claims. Every number below comes from a computer model with assumed (made-up, labelled) settings, not from measured biology.

## What this is
A thought experiment inside the existing metastasis ecosystem model. We pretend that some of the spreading cells "want out", and we give them ways to leave: a collection sink on the bloodstream, lining exit lanes, a lymph-like drain, a decoy niche, a way to wake dormant cells, and a Q-tip-style swab that sweeps the lining. We also tried a set of ideas borrowed from the game Among Us as a naming and mechanics reference (vents, tasks, a periodic vote, sabotage, locked doors, cameras, ghosts). The original model, parameters and earlier results were not changed. Everything runs in a separate copy.

## What the model says (paired on the same random tanks, 95% ranges in COMPARISON.md)
- **Cells that want out but have no exit** do a little better than baseline, not worse overall. They leave the tissue on their own and get cleared in the blood, but a few of them re-seed (about 0.08 to 0.10 mobilised cells per tank became visible tumours).
- **A collection sink alone (E1)** raised the fully cleared share by about 0.07 and lowered the dormant archive by about 0.28 cells per tank, with about 1.7 cells per tank exiting.
- **Sink + lanes (E1+E2)** and **sink + drain + decoy (E1+E3+E4)** did better: fully cleared up about 0.09 to 0.10, overt colonization down about 0.05 to 0.06, dormant archive down about 0.38 to 0.43 per tank.
- **Waking the archive (E5) without a sink backfired:** it made the most re-seeding (0.19 mobilised cells per tank became visible tumours) and overt colonization went slightly up (not statistically clear). With a sink (E1+E5) the risk fell to 0.05.
- **The "wrong way" control:** with the S* hold in place, overt colonization stays at 0% but the archive is not cleared. Containment holds the cells; it does not remove them.
- **More cells wanting out means more benefit:** with every cell wanting out and the full set of routes, fully cleared rose by about 0.31 and overt colonization went to 0%. With only 10% wanting out the effect was small. The benefit depends on the assumed fraction.
- **Sink capture strength:** going from 10% to 90% capture per pass moved fully cleared from about +0.07 to +0.10, so most of the gain is already there at a low capture rate.
- **Q-tip swab (E7):** the largest single effect in the whole study, and it comes mostly from one assumption (a swab can dislodge and remove overt lesions): overt colonization fell from 0.18 to about 0.01 and fully cleared rose by about 0.12. More sweeps or more coverage added almost no benefit but cost much more (collateral lining units per tank rose from about 10 to about 67 between the lightest and heaviest settings). About 0.4 dislodged cells per tank escaped into the blood instead of being captured.
- **Among Us mechanics that changed outcomes:** the periodic vote (AU_MEETING) lowered overt colonization (-0.075) and the dormant archive, at a false-positive cost (200 healthy-cell units per tank in the assumed pool). Detection of disguised cells, routine upkeep (tasks) and vents each cleared some of the archive. Sabotage windows, ghosts alone and cameras had no detectable effect; cameras (read-only) matched the control exactly, as designed.

## How to read the "interaction" numbers
Using the Universal Decomposition definition, each combined arm's change equals the sum of its parts plus an interaction term R(I). The check that parts + R(I) equals the whole passed for all 196 rows. Mostly R(I) is small or negative: routes share the same cells, so they add up to less than the sum of their parts. The clearest exceptions are listed in COMPARISON.md.

## Honest limits
- Small samples: 240 paired tanks per arm in stage 1 and 160 in stage 2. The precision target was not reached, so ranges are wide, and many arms are not statistically different from each other.
- Tanks hold only a handful of cells, so most tanks give an exit nothing to act on.
- Every parameter is assumed. The ranking of arms depends on those assumptions.
- Results are not advice and say nothing about any treatment.

## Where things are
RESULTS_SUMMARY.md (headline numbers, best and worst arms, integrity checks), COMPARISON.md (every arm), ASSUMPTIONS.md (every assumed parameter), ITERATION_LOG.md, charts/, data/analysis/*.csv, code/, provenance/.
