import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from boarding import *
HERE = os.path.dirname(os.path.abspath(__file__))
REAL = {"back to front": 371, "blocks": 414, "window first": 253, "random": 284, "steffen": 216}
rng = np.random.default_rng(0); best = (9, None)
for k in range(1500):
    p = (rng.uniform(.4, 1.6), rng.uniform(4, 18), rng.uniform(0, 9), rng.uniform(.5, 3.2)) if k < 900 else tuple(np.maximum(.2, np.array(best[1])*rng.normal(1, .06, 4)))
    e = np.sqrt(np.mean([(times(m, 12, p, 12).mean()/r-1)**2 for m, r in REAL.items()]))
    if e < best[0]: best = (e, p)
p = best[1]; print("rms error", best[0], "walk/row, stow, shuffle, gap:", np.round(p, 2))
for m, r in REAL.items():
    t = times(m, 12, p, 400); print(f"{m:14s} real {r}  model {t.mean():.0f} (90% {np.percentile(t,5):.0f}-{np.percentile(t,95):.0f})")
json.dump([float(x) for x in p], open(os.path.join(HERE, "params.json"), "w", encoding="utf-8"))
