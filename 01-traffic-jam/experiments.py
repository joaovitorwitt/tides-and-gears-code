"""Every number quoted in the narration comes from here. Run: python experiments.py (from this folder)"""
import json
from traffic import *
SEEDS = range(1, 101)
out = {}
# 1. How many cars before a jam forms by itself? (within 10 minutes)
out["density"] = {}
for n in range(14, 26):
    jam = 0; sp = []
    for s in SEEDS:
        t, X, V, A = simulate(n=n, seconds=600, seed=s)
        jam += int((V[t > 60] < .5).any()); sp.append(V[t > 480].mean()*3.6)
    out["density"][n] = dict(jam_pct=jam, speed=float(np.mean(sp)))
    print(n, out["density"][n], flush=True)
# 2. Let the jam form, then make k drivers calm at t=400 s. Is it gone 10 minutes later?
out["calm"] = {}
for k in (0, 1, 2, 3, 4):
    ok = 0; sp = []; tt = []; had = 0
    for s in SEEDS:
        t, X, V, A = simulate(seconds=1100, seed=s, calm=spread(k, 22), calm_from=400)
        if V[(t > 340) & (t < 400)].min() > .5: continue
        had += 1
        gone = (V[(t > 1000)].min() > 2.0)
        ok += gone; sp.append(V[t > 1000].mean()*3.6)
        if gone:
            bad = np.where(V.min(axis=1) < 2.0)[0]; tt.append(t[bad[-1]]-400)
    out["calm"][k] = dict(jams=had, cleared=int(ok), speed=float(np.mean(sp)), median_clear_s=float(np.median(tt)) if tt else None)
    print(k, out["calm"][k], flush=True)
json.dump(out, open("results.json", "w", encoding="utf-8"), indent=1)
