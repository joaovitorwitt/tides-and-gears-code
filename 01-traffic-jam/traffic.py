"""Ring-road traffic model.

Human drivers follow the Intelligent Driver Model (Treiber, Hennecke and Helbing, 2000) plus
small random errors. A 'calm' driver follows a rule based on the published ring-road controller
(Stern et al., 2018, experiment C): drive at your own recent average speed, creep up to 1 m/s
faster when the gap is long, and yield when it closes.
"""
import numpy as np
from numba import njit

L, CAR = 230.0, 4.5                       # track (m) and car length (m), as in Sugiyama et al. 2008
V0, T, A_MAX, B, S0 = 30/3.6, 0.6, 0.8, 2.0, 1.9
DT, REC = 0.05, 2                         # step (s); store every 2nd step = 10 Hz
FPS_DATA = 1/(DT*REC)

@njit(cache=True)
def _idm(v, gap, dv):
    s = S0 + max(0.0, v*T + v*dv/(2*np.sqrt(A_MAX*B)))
    return A_MAX*(1-(v/V0)**4-(s/max(gap, .1))**2)

@njit(cache=True)
def _run(n, steps, calm, k_on, noise, window, seed):
    np.random.seed(seed)
    x = np.arange(n)*L/n
    g0 = L/n-CAR; lo, hi = 0.0, V0
    for _ in range(60):
        m = (lo+hi)/2
        if _idm(m, g0, 0.0) > 0: lo = m
        else: hi = m
    v = np.full(n, lo)
    nr = steps//REC+1
    X, V, A = np.zeros((nr, n)), np.zeros((nr, n)), np.zeros((nr, n))
    buf = np.zeros((window, n)); tot = np.zeros(n); mingap = 1e9
    acc = np.zeros(n)
    for k in range(steps+1):
        if k % REC == 0: X[k//REC] = x; V[k//REC] = v
        for i in range(n):
            tot[i] += v[i]-buf[k % window, i]; buf[k % window, i] = v[i]
            j = (i+1) % n
            gap = x[j]-x[i]-CAR + (L if j == 0 else 0.0)
            mingap = min(mingap, gap)
            if calm[i] and k >= k_on:
                u = tot[i]/min(k+1, window); U = u+min(max((gap-7)/23, 0), 1)
                d = min(v[j]-v[i], 0)**2/2
                d1, d2, d3 = 2.5+d/1.5, 3.5+d, 4.5+d/0.5
                vl = min(max(v[j], 0), U)
                if gap <= d1: c = 0.0
                elif gap <= d2: c = vl*(gap-d1)/(d2-d1)
                elif gap <= d3: c = vl+(U-vl)*(gap-d2)/(d3-d2)
                else: c = U
                acc[i] = min(max((c-v[i])/0.6, -4.0), 1.0)
            else:
                acc[i] = _idm(v[i], gap, v[i]-v[j])+noise*2*np.random.randn()
        for i in range(n):
            nv = max(0.0, v[i]+acc[i]*DT)
            if k % REC == 0: A[k//REC, i] = (nv-v[i])/DT
            x[i] += (v[i]+nv)/2*DT; v[i] = nv
    return X, V, A, mingap

def simulate(n=22, seconds=600, calm=(), calm_from=0.0, noise=0.15, seed=1, window=40.0):
    c = np.zeros(n, np.bool_); c[list(calm)] = True
    X, V, A, g = _run(n, int(seconds/DT), c, int(calm_from/DT), noise, int(window/DT), seed)
    assert g > 0, "cars overlapped"
    return np.arange(len(X))/FPS_DATA, X, V, A

def spread(calm_n, n):                    # evenly spaced calm drivers
    return tuple(int(round(i*n/calm_n)) % n for i in range(calm_n)) if calm_n else ()

def tap(n=22, dip=3.0, seconds=60.0):
    """No randomness: the front car taps the brake once (slows by `dip` km/h for 2 s) on an open
    line of evenly spaced cars. Returns times and speeds, front car first."""
    g0 = L/22-CAR; lo, hi = 0.0, V0
    for _ in range(60):
        m = (lo+hi)/2; lo, hi = (m, hi) if _idm(m, g0, 0.0) > 0 else (lo, m)
    v = np.full(n, lo); x = -np.arange(n)*L/22; out = []
    for k in range(int(seconds/DT)):
        t = k*DT; out.append(v.copy()); a = np.zeros(n)
        for i in range(1, n): a[i] = _idm(v[i], x[i-1]-x[i]-CAR, v[i]-v[i-1])
        nv = np.maximum(0, v+a*DT)
        nv[0] = lo-dip/3.6*np.clip(min(t-3, 6-t)+1, 0, 1) if 2 < t < 7 else lo
        x = x+(v+nv)/2*DT; v = nv
    return np.arange(len(out))*DT, np.array(out)
