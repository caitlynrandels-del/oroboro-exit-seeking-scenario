#!/usr/bin/env python3
"""Hash protected folders read-only (per file + per folder). Usage: hash_protected.py out.json. Speculative modeling only."""
import os, sys, json, hashlib
DIRS = ["oroboro-metastasis-wall", "inverse-backwards-run", "oroboro-metastasis-ecosystem", "oroboro-metastasis-ecosystem-bio", "oroboro-multidb-sim-v3", "oroboro-multidb-sim-v4",
        "forward-combined-run", "patient-specific-msk-met", "oroboro-launcher"]
def fh(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for ch in iter(lambda: f.read(1 << 20), b""): h.update(ch)
    return h.hexdigest()
out = {}
for d in DIRS:
    root = "/workspace/" + d
    if not os.path.isdir(root): out[d] = dict(missing=True); continue
    files = {}; H = hashlib.sha256()
    for r, ds, fs in os.walk(root):
        ds[:] = sorted(x for x in ds if x != "__pycache__")
        for f in sorted(fs):
            p = os.path.join(r, f)
            if os.path.islink(p) or not os.path.isfile(p): continue
            rel = os.path.relpath(p, root); files[rel] = fh(p); H.update(rel.encode()); H.update(files[rel].encode())
    out[d] = dict(sha256=H.hexdigest(), n_files=len(files), files=files)
json.dump(out, open(sys.argv[1], "w")); print({k: v.get("n_files") for k, v in out.items()})
