"""Airplane boarding model: one door, one aisle, six seats a row.
People walk row by row, stop to stow bags, and wait while seated neighbors let them in.
Four timing parameters are fitted to the five measured times in Steffen and Hotchkiss (2012)."""
import numpy as np
from numba import njit

@njit(cache=True)
def board(order_row, order_seat, stow, nrows, walk, shuffle, gap, dt=0.25):
    """order_*: passenger rows/seats (0 window,1 middle,2 aisle; +3 = other side) in queue order.
    stow: seconds of bag stowing each. Returns total seconds."""
    n = len(order_row); pos = np.full(n, -1); timer = np.zeros(n); state = np.zeros(n)  # 0 queue 1 walk 2 busy 3 seated
    aisle = np.full(nrows, -1); seated = np.zeros((nrows, 6)); nxt = 0; done = 0; t = 0.0; door = 0.0
    while done < n and t < 20000:
        t += dt
        for r in range(nrows-1, -1, -1):
            i = aisle[r]
            if i < 0: continue
            timer[i] -= dt
            if timer[i] > 0: continue
            if state[i] == 2:
                state[i] = 3; seated[r, order_seat[i]] = 1; aisle[r] = -1; done += 1; continue
            if order_row[i] == r:
                s = order_seat[i]; side = (s//3)*3; k = 0
                for q in range(s % 3+1, 3): k += seated[r, side+q]
                state[i] = 2; timer[i] = stow[i]+shuffle*k
            elif aisle[r+1] < 0:
                aisle[r+1] = i; aisle[r] = -1; timer[i] = walk
        door -= dt
        if nxt < n and aisle[0] < 0 and door <= 0:
            aisle[0] = nxt; state[nxt] = 1; timer[nxt] = walk; nxt += 1; door = gap
    return t

def order(method, nrows, rng, blocks=3):
    R, S = np.meshgrid(np.arange(nrows), np.arange(6), indexing="ij"); R, S = R.ravel(), S.ravel()
    noise = rng.random(len(R))
    if method == "random": key = noise
    elif method == "back to front": key = -R+noise*.99
    elif method == "front to back": key = R+noise*.99
    elif method == "blocks":              # rear, front, middle, as in the experiment
        b = R*blocks//nrows; rank = np.array([1, 2, 0]) if blocks == 3 else np.arange(blocks)[::-1]
        key = rank[b]+noise*.99
    elif method == "window first": key = S % 3+noise*.99
    elif method == "steffen":             # windows first, alternate rows, one side at a time, from the back
        key = (S % 3)*1e4+((nrows-1-R) % 2)*2e3+(S//3)*1e3+(nrows-1-R)
    i = np.argsort(key, kind="stable"); return R[i], S[i]

def disobey(R, S, frac, rng):             # a share of people board at a random moment instead
    n = len(R); m = rng.random(n) < frac; idx = np.arange(n, dtype=float); idx[m] = rng.random(m.sum())*n
    i = np.argsort(idx, kind="stable"); return R[i], S[i]

def times(method, nrows, p, runs=200, seed=0, frac=0.0, bags=1.0):
    walk, stow_mean, shuffle, gap = p; out = []
    for s in range(runs):
        rng = np.random.default_rng((seed, s)); R, S = order(method, nrows, rng)
        if frac: R, S = disobey(R, S, frac, rng)
        st = rng.gamma(2.0, stow_mean/2, len(R))
        if bags < 1: st = np.where(rng.random(len(R)) < bags, st, 0.5)
        out.append(board(R, S, st, nrows, walk, shuffle, gap))
    return np.array(out)
