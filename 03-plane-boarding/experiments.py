"""Every simulated number in video 3. Run: python experiments.py"""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from boarding import *
HERE = os.path.dirname(os.path.abspath(__file__))
p = tuple(json.load(open(os.path.join(HERE, "params.json"), encoding="utf-8"))); N, RUNS = 30, 500; out = {}
M = ["front to back", "back to front", "blocks", "random", "window first", "steffen"]
out["methods_min"] = {m: round(times(m, N, p, RUNS).mean()/60, 1) for m in M}
out["steffen_disobey_min"] = {f: round(times("steffen", N, p, RUNS, frac=f).mean()/60, 1) for f in (0, .05, .1, .2, .3, .5, 1)}
out["window_disobey_min"] = {f: round(times("window first", N, p, RUNS, frac=f).mean()/60, 1) for f in (0, .1, .2, .3, .5)}
out["random_bags_min"] = {b: round(times("random", N, p, RUNS, bags=b).mean()/60, 1) for b in (1, .75, .5, .25, 0)}
out["steffen_bags_min"] = {b: round(times("steffen", N, p, RUNS, bags=b).mean()/60, 1) for b in (1, .5, 0)}
a, b = times("random", N, p, RUNS), times("back to front", N, p, RUNS); out["random_beats_b2f_pct"] = float((a < b).mean()*100)
print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "results.json"), "w", encoding="utf-8"), indent=1)
