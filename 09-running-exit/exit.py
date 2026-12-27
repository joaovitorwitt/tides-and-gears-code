"""Every simulated number in video 9 (why running makes an exit slower). Run: python exit.py
The social force model of Helbing, Farkas and Vicsek (Nature 407, 2000), with their published parameters:
mass 80 kg, diameters 0.5-0.7 m, tau 0.5 s, A 2000 N, B 0.08 m, k 1.2e5 kg/s^2, kappa 2.4e5 kg/(m s),
a 15 m x 15 m room with one 1 m door, 200 people. Each person wants to reach the door at a desired speed v0,
pushes back when squeezed, and rubs against others when in contact (the friction that makes arches).
A model of a model: their own paper says it could not be tested against real escape panics."""
import json, math, os
import numpy as np
from numba import njit
HERE = os.path.dirname(os.path.abspath(__file__))
M, TAU, A, B, K, KAPPA = 80.0, 0.5, 2000.0, 0.08, 1.2e5, 2.4e5
L, DOOR = 15.0, 1.0

@njit(cache=True)
def wall_points(x, y, yc, door, pillar):
    """Closest point on each wall to (x, y). Walls: left, bottom, top, and the right wall with a door gap.
    The door's two edges are walls too. pillar: (px, py, pr), pr = 0 for none."""
    pts = np.empty((7, 2))
    pts[0, 0], pts[0, 1] = 0.0, min(max(y, 0.0), L)
    pts[1, 0], pts[1, 1] = min(max(x, 0.0), L), 0.0
    pts[2, 0], pts[2, 1] = min(max(x, 0.0), L), L
    lo, hi = yc - door/2, yc + door/2
    pts[3, 0], pts[3, 1] = L, min(max(y, 0.0), lo)           # right wall below the door
    pts[4, 0], pts[4, 1] = L, min(max(y, hi), L)             # right wall above the door
    pts[5, 0], pts[5, 1] = 1e9, 1e9
    pts[6, 0], pts[6, 1] = 1e9, 1e9
    if pillar[2] > 0:
        dx, dy = x - pillar[0], y - pillar[1]; d = math.sqrt(dx*dx + dy*dy) + 1e-9
        pts[5, 0], pts[5, 1] = pillar[0] + dx/d*pillar[2], pillar[1] + dy/d*pillar[2]
    return pts

@njit
def run(v0, n=200, seed=1, dt=0.002, tmax=600.0, door=DOOR, pillar=np.zeros(3), log_every=0, kappa=KAPPA):
    """Returns exit times (s) of everyone who got out, in order; plus snapshots if log_every > 0."""
    np.random.seed(seed)
    r = np.random.uniform(0.25, 0.35, n)
    pos = np.empty((n, 2)); k = 0
    while k < n:                                            # random non-overlapping start
        p = np.random.uniform(0.5, L - 0.5, 2)
        if pillar[2] > 0 and (p[0]-pillar[0])**2 + (p[1]-pillar[1])**2 < (pillar[2]+0.4)**2: continue
        ok = True
        for j in range(k):
            if (p[0]-pos[j, 0])**2 + (p[1]-pos[j, 1])**2 < (r[k]+r[j])**2: ok = False; break
        if ok: pos[k] = p; k += 1
    vel = np.zeros((n, 2)); inside = np.ones(n, np.bool_); yc = L/2
    out = np.zeros(n); nout = 0; t = 0.0; step = 0
    nsnap = int(tmax/dt/log_every)+2 if log_every > 0 else 1
    snaps = np.full((nsnap, n, 2), np.nan); si = 0
    G = 15; cell = L/G
    while t < tmax and nout < n:
        f = np.zeros((n, 2))
        # cell list
        head = -np.ones(G*G, np.int64); nxt = -np.ones(n, np.int64)
        for i in range(n):
            if not inside[i]: continue
            cx = min(max(int(pos[i, 0]/cell), 0), G-1); cy = min(max(int(pos[i, 1]/cell), 0), G-1)
            c = cx*G + cy; nxt[i] = head[c]; head[c] = i
        for i in range(n):
            if not inside[i]: continue
            # driving force toward the middle of the door, then straight out
            tx, ty = L + 1.0, yc
            if pos[i, 0] > L: tx, ty = L + 5.0, pos[i, 1]              # through the door: straight out
            ex, ey = tx - pos[i, 0], ty - pos[i, 1]; d = math.sqrt(ex*ex + ey*ey) + 1e-9
            f[i, 0] += M*(v0*ex/d - vel[i, 0])/TAU; f[i, 1] += M*(v0*ey/d - vel[i, 1])/TAU
            cx = min(max(int(pos[i, 0]/cell), 0), G-1); cy = min(max(int(pos[i, 1]/cell), 0), G-1)
            for ax in range(max(cx-1, 0), min(cx+2, G)):
                for ay in range(max(cy-1, 0), min(cy+2, G)):
                    j = head[ax*G + ay]
                    while j >= 0:
                        if j > i:
                            dx, dy = pos[i, 0]-pos[j, 0], pos[i, 1]-pos[j, 1]; dd = math.sqrt(dx*dx+dy*dy) + 1e-9
                            rij = r[i] + r[j]; nx, ny = dx/dd, dy/dd
                            fn = A*math.exp((rij-dd)/B); ft = 0.0
                            if dd < rij:
                                fn += K*(rij-dd)
                                tx_, ty_ = -ny, nx
                                dvt = (vel[j, 0]-vel[i, 0])*tx_ + (vel[j, 1]-vel[i, 1])*ty_
                                ft = kappa*(rij-dd)*dvt
                                f[i, 0] += ft*tx_; f[i, 1] += ft*ty_; f[j, 0] -= ft*tx_; f[j, 1] -= ft*ty_
                            f[i, 0] += fn*nx; f[i, 1] += fn*ny; f[j, 0] -= fn*nx; f[j, 1] -= fn*ny
                        j = nxt[j]
            if pos[i, 0] < L + 0.3:                          # walls only matter inside the room
                W = wall_points(pos[i, 0], pos[i, 1], yc, door, pillar)
                for w in range(7):
                    dx, dy = pos[i, 0]-W[w, 0], pos[i, 1]-W[w, 1]; dd = math.sqrt(dx*dx+dy*dy) + 1e-9
                    if dd > 2.0: continue
                    nx, ny = dx/dd, dy/dd; fn = A*math.exp((r[i]-dd)/B)
                    if dd < r[i]:
                        fn += K*(r[i]-dd); tx_, ty_ = -ny, nx
                        vt = vel[i, 0]*tx_ + vel[i, 1]*ty_
                        f[i, 0] -= kappa*(r[i]-dd)*vt*tx_; f[i, 1] -= kappa*(r[i]-dd)*vt*ty_
                    f[i, 0] += fn*nx; f[i, 1] += fn*ny
        for i in range(n):
            if not inside[i]: continue
            vel[i, 0] += f[i, 0]/M*dt; vel[i, 1] += f[i, 1]/M*dt
            sp = math.sqrt(vel[i, 0]**2 + vel[i, 1]**2)
            if sp > 2*max(v0, 1.0): vel[i, 0] *= 2*max(v0, 1.0)/sp; vel[i, 1] *= 2*max(v0, 1.0)/sp   # numerical guard
            pos[i, 0] += vel[i, 0]*dt; pos[i, 1] += vel[i, 1]*dt
            if pos[i, 0] > L + 0.5: inside[i] = False; out[nout] = t; nout += 1
        if log_every > 0 and step % log_every == 0 and si < nsnap:
            for i in range(n):
                if inside[i]: snaps[si, i, 0] = pos[i, 0]; snaps[si, i, 1] = pos[i, 1]
            si += 1
        t += dt; step += 1
    return out[:nout], snaps[:si], r

def summary(times, n=200):
    gaps = np.diff(times)
    return {"out": int(len(times)), "time_all_s": round(float(times[-1]), 1) if len(times) == n else None,
            "time_first_150_s": round(float(times[149]), 1) if len(times) >= 150 else None,
            "time_first_190_s": round(float(times[189]), 1) if len(times) >= 190 else None,
            "rate_per_s": round(float((len(times)-1)/(times[-1]-times[0])), 2) if len(times) > 1 else None,
            "rate_first_150_per_s": round(float(149/(times[149]-times[0])), 3) if len(times) >= 150 else None,
            "longest_gap_s": round(float(gaps.max()), 1) if len(gaps) else None,
            "gaps_over_2s": int((gaps > 2).sum())}

def sweep(label, seeds=range(1, 6), **kw):
    runs = [summary(run(seed=sd, **kw)[0]) for sd in seeds]
    t150 = [x["time_first_150_s"] for x in runs]; t190 = [x["time_first_190_s"] for x in runs]
    ok = [x for x in t150 if x is not None]
    r = {"t150_each_s": t150, "t150_mean_s": round(float(np.mean(ok)), 1) if ok else None,
         "runs_under_150_out": sum(x is None for x in t150), "out_each": [x["out"] for x in runs],
         "t190_mean_s": round(float(np.mean([x for x in t190 if x is not None])), 1),
         "rate_first_150_mean_per_s": round(float(np.mean([x["rate_first_150_per_s"] for x in runs if x["rate_first_150_per_s"]])), 2),
         "gaps_over_2s_mean": round(float(np.mean([x["gaps_over_2s"] for x in runs])), 1),
         "longest_gap_s_max": max(x["longest_gap_s"] for x in runs), "all_out_runs": sum(x["out"] == 200 for x in runs)}
    print(label, r["t150_mean_s"], t150, r["out_each"], r["gaps_over_2s_mean"], flush=True); return r

if __name__ == "__main__":
    speeds = [0.6, 0.8, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0]
    out = {"model": "Helbing, Farkas and Vicsek 2000, their parameters; 15 m room, 1 m door, 200 people; 5 crowds per setting",
           "by_desired_speed": {str(v): sweep(f"v0={v}", v0=v) for v in speeds},
           "no_friction": {str(v): sweep(f"kappa=0 v0={v}", v0=v, kappa=0.0) for v in (0.8, 1.5, 3.0, 5.0)},
           "pillar_at_5ms": {f"{p[0]},{p[1]},r{p[2]}": sweep(f"pillar {p}", v0=5.0, pillar=np.array(p))
                             for p in ((14.0, 7.0, 0.3), (13.8, 7.2, 0.4), (13.5, 6.9, 0.5))},
           "wider_door_1.2m": {str(v): sweep(f"door 1.2 v0={v}", v0=v, door=1.2) for v in (1.0, 1.5, 5.0)}}
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
