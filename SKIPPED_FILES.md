# Files not uploaded

Nothing was altered locally. Speculative modeling only; no clinical claims.

| path (local folder `exit-seeking-scenario`) | size | reason |
|---|---|---|
| `data/runs/EXIT_S1.pkl` | 8,589,319 bytes | binary pickle (raw per-tank run table); text-only upload. Regenerate with `run_all.sh` |
| `data/runs/EXIT_S2.pkl` | 6,895,989 bytes | same |
| `charts/*.png` (19 files) | about 1.1 MB total | uploaded as `.svg` wrappers with the PNG embedded as base64 (text-only upload) |
| `provenance/protected_hash_before.json`, `provenance/protected_hash_after.json` | 535,959 bytes each | large machine-generated hash lists; the summary result is in `provenance/originals_unchanged_check.json`, and `provenance/code_params_sha256.txt` is included |
| `sources/abstracts_selected.txt` | 49,362 bytes | full-text copies of publisher abstracts; not redistributed. Bibliographic metadata is in `sources/selected_meta.json` and `sources/pubmed_search_raw.json` |
| `code/__pycache__/` | about 400 KB | compiled bytecode |
| the private conversation transcript and any private notes | - | never part of this repository |

Not part of this repository by design: the tank viewer (`oroboro-launcher-viewer`) and the speed audit (`speed-audit`); they are listed as not pushed.
