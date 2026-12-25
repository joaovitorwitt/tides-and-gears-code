"""Every simulated number in video 8 (the wobbling bridge). Run: python bridge.py
A model, with invented sizes: the bridge is one spring that can sway sideways (about 1 swing a second).
Each walker pushes sideways once per stride pair, at their own pace (near 1 a second, give or take 7%).
When the deck moves, a walker drifts its timing toward the deck's motion, as people do to keep balance.
We add walkers and watch the sway. In the spirit of Strogatz and colleagues' 2005 model; not their numbers."""
import os, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
def walk(n, T=300, dt=.02, seed=1, k=12, log=None, every=50):
    rng = random.Random(seed); w0 = 2*math.pi
    om = [w0*(1+rng.gauss(0, .07)) for _ in range(n)]; ph = [rng.uniform(0, 2*math.pi) for _ in range(n)]
    x = v = 0.0; zeta, f = .01, .0006                   # bridge damping; sideways push per walker (invented)
    sway = []; order = []
    for i in range(int(T/dt)):
        force = f*sum(math.sin(p) for p in ph)
        a = -w0**2*x-2*zeta*w0*v+force; v += a*dt; x += v*dt
        amp = math.hypot(x, v/w0); psi = math.atan2(x, v/w0)  # bridge phase
        ph = [p+dt*(o+k*amp*math.sin(psi-p+.0)) for p, o in zip(ph, om)]
        if log is not None and i % every == 0: log.append((x, amp, list(ph)))
        if i % 50 == 0:
            sway.append(amp); order.append(abs(sum(complex(math.cos(p), math.sin(p)) for p in ph))/n)
    tail = len(sway)//4
    return sum(sway[-tail:])/tail, sum(order[-tail:])/tail
if __name__ == "__main__":
    out = {}
    for n in (50, 100, 150, 200, 250, 300, 350):
        s, r = walk(n); out[str(n)] = {"sway": round(s, 4), "in_step": round(r, 2)}; print(n, out[str(n)], flush=True)
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
