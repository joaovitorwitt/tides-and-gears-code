"""Every simulated number in video 5 (forest fire). Run: python fire.py
A square grid. Each cell holds a tree with chance p. Fire starts along the left edge and spreads to the four
neighbors that hold trees; no wind, no jumping sparks. We measure the share of trees that burn."""
import os, json, random
from collections import deque
HERE = os.path.dirname(os.path.abspath(__file__))
N = 150
def forest(p, seed, n=N):
    rng = random.Random(seed); return [[rng.random() < p for _ in range(n)] for _ in range(n)]
def burn(g, log=None):
    n = len(g); fire = deque((r, 0) for r in range(n) if g[r][0]); seen = set(fire); step = 0
    while fire:
        nxt = deque()
        for r, c in fire:
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                a, b = r+dr, c+dc
                if 0 <= a < n and 0 <= b < n and g[a][b] and (a, b) not in seen: seen.add((a, b)); nxt.append((a, b))
        if log is not None: log.append(list(fire))
        fire = nxt; step += 1
    return seen
def share(p, seed):
    g = forest(p, seed); trees = sum(map(sum, g)); s = burn(g); return len(s)/trees, any(c == N-1 for _, c in s)
def sweep(ps=(.40, .50, .55, .58, .60, .62, .65, .70, .80), runs=40):
    out = {}
    for p in ps:
        r = [share(p, s) for s in range(runs)]; out[f"{p:.2f}"] = {"burned_pct": round(100*sum(a for a, _ in r)/runs, 1), "crossed_pct": round(100*sum(b for _, b in r)/runs)}
    return out
def one_tree(p=.57, seed=11):
    """Start just below the threshold, then add trees in random empty spots, one at a time, until fire crosses.
    Report the burned share just before and just after the last tree."""
    g = forest(p, seed); rng = random.Random(seed+1); empty = [(r, c) for r in range(N) for c in range(N) if not g[r][c]]; rng.shuffle(empty)
    before = len(burn(g)); added = 0
    for (r, c) in empty:
        g[r][c] = True; added += 1
        if added % 25: continue                       # check every 25 trees, then step back to find the exact tree
        s = burn(g)
        if any(cc == N-1 for _, cc in s):
            # undo the last 25 and add them back one by one, to find the exact tree
            last = empty[added-25:added]
            for (a, b) in last: g[a][b] = False
            for i, (a, b) in enumerate(last):
                prev = len(burn(g)); g[a][b] = True; now = burn(g)
                if any(cc == N-1 for _, cc in now):
                    trees = sum(map(sum, g)); return {"start_density": p, "trees_added": added-25+i+1, "density_at_cross": round(trees/N/N, 3),
                                                      "burned_before_pct": round(100*prev/(trees-1), 1), "burned_after_pct": round(100*len(now)/trees, 1), "tree": [a, b]}
    return None
def elsewhere(res, spots=400, seed=5):
    """The same forest just before the last tree, with that tree put in other random empty spots instead.
    How often does the fire still cross?"""
    p, s0, k = res["start_density"], 11, res["trees_added"]
    g = forest(p, s0); rng = random.Random(s0+1); empty = [(r, c) for r in range(N) for c in range(N) if not g[r][c]]; rng.shuffle(empty)
    for (a, b) in empty[:k-1]: g[a][b] = True
    rest = [q for q in empty[k-1:]]; pick = random.Random(seed).sample(rest, spots); hits = 0
    for (a, b) in pick:
        g[a][b] = True; hits += any(c == N-1 for _, c in burn(g)); g[a][b] = False
    return round(100*hits/spots, 1)

if __name__ == "__main__":
    out = {"grid": N, "sweep": sweep(), "one_tree": one_tree()}; out["elsewhere_cross_pct"] = elsewhere(out["one_tree"])
    print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
