"""The demo in video 6 (Mariner 1). Run: python smooth.py
Invented numbers, not Mariner's: a guidance loop reads a rocket's sideways speed from a ground tracking signal.
When the signal drops out, the raw reading jumps around. A smoothed reading (an average over recent readings,
what the overbar in the equations stood for) stays calm. We compare how hard the guidance steers."""
import os, json, random
HERE = os.path.dirname(os.path.abspath(__file__))
def run(smooth, seed=1, T=300, dropout=(150, 210), k=.5, win=20):
    rng = random.Random(seed); true = 0.0; hist = []; steer = []; xs = []
    for t in range(T):
        noise = rng.gauss(0, 6 if dropout[0] <= t < dropout[1] else .3)        # bad data while the signal is lost
        reading = true+noise; hist.append(reading)
        used = sum(hist[-win:])/len(hist[-win:]) if smooth else reading
        cmd = -k*used; steer.append(cmd); true += .2*cmd                       # steering changes the real sideways speed
        xs.append(true)
    return steer, xs
if __name__ == "__main__":
    out = {}
    for name, sm in (("smoothed", True), ("raw", False)):
        steer, xs = run(sm); out[name] = {"max_steer": round(max(map(abs, steer)), 2), "max_drift": round(max(map(abs, xs)), 2)}
    out["steer_ratio"] = round(out["raw"]["max_steer"]/out["smoothed"]["max_steer"], 1)
    print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
