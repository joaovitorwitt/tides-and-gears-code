"""Change some drivers and see how many jams clear.

python try_it.py              one calm driver, 100 runs
python try_it.py --calm 2     two calm drivers, evenly spaced

To test your own idea, edit the calm driver's rule in traffic.py (the `if calm[i]` part).
"""
import argparse
from traffic import simulate, spread
p = argparse.ArgumentParser()
p.add_argument("--calm", type=int, default=1, help="how many calm drivers, out of 22")
p.add_argument("--runs", type=int, default=100)
a = p.parse_args()
jams = cleared = 0
for seed in range(1, a.runs+1):
    # The jam forms first; the calm drivers take over at 400 s. We look again after 1,000 s.
    t, X, V, A = simulate(seconds=1100, seed=seed, calm=spread(a.calm, 22), calm_from=400)
    if V[(t > 340) & (t < 400)].min() > .5: continue
    jams += 1; cleared += V[t > 1000].min() > 2.0
print(f"{a.calm} calm of 22: cleared {cleared} of {jams} jams")
