"""Every computed number in video 14 (Citicorp Center, 1978). Run: python wind.py
Two small pieces, neither a model of the real tower (its wind tunnel data was never made public):
1. gusts(): two gusty face loads that don't peak together. Invented sizes. Compares the worst moment of the
   combined push with the two worst moments added up, as if they always arrived together (the 1978 way of
   adding a corner wind, per Duthinh 2020).
2. odds(): what LeMessurier's own storm estimates (1 in 16, 1 in 55, 1 in 700 a year) mean over several years."""
import json, math, os, random
HERE = os.path.dirname(os.path.abspath(__file__))

def gusts(rho, storms=400, steps=3600, mean=1.0, sd=.35, tau=20, seed=1):
    """Two face loads, each a mean push plus gusts (a smooth random signal, correlation time tau steps).
    rho: how much the two faces' gusts move together (0 = independent, 1 = always together).
    For each 'storm' (one hour, one step a second), take the worst moment of each face and of their sum."""
    rng = random.Random(seed); a = math.exp(-1/tau); s = math.sqrt(1-a*a)
    sum_of_peaks = peak_of_sum = 0.0
    for _ in range(storms):
        x = y = 0.0; px = py = pxy = -1e9
        for _ in range(steps):
            z1, z2 = rng.gauss(0, 1), rng.gauss(0, 1)
            x = a*x+s*z1; y = a*y+s*(rho*z1+math.sqrt(1-rho*rho)*z2)
            fx, fy = mean+sd*x, mean+sd*y
            px, py, pxy = max(px, fx), max(py, fy), max(pxy, fx+fy)
        sum_of_peaks += px+py; peak_of_sum += pxy
    return {"sum_of_peaks": round(sum_of_peaks/storms, 3), "peak_of_sum": round(peak_of_sum/storms, 3),
            "ratio_pct": round(100*peak_of_sum/sum_of_peaks, 1)}

def trace(rho, steps=600, mean=1.0, sd=.35, tau=20, seed=7):
    """One stretch of the two face loads, for the picture (same rules as gusts())."""
    rng = random.Random(seed); a = math.exp(-1/tau); s = math.sqrt(1-a*a); x = y = 0.0; out = []
    for _ in range(steps):
        z1, z2 = rng.gauss(0, 1), rng.gauss(0, 1)
        x = a*x+s*z1; y = a*y+s*(rho*z1+math.sqrt(1-rho*rho)*z2); out.append((mean+sd*x, mean+sd*y))
    return out

def odds(per_year, years):
    """Chance of at least one such storm in that many years, if each year is independent."""
    return round(100*(1-(1-1/per_year)**years), 1)

if __name__ == "__main__":
    out = {"gusts": {str(r): gusts(r) for r in (0.0, 0.3, 0.6, 1.0)},
           "gust_size_check": {str(sd): gusts(0.0, sd=sd)["ratio_pct"] for sd in (.2, .35, .5, .8)},
           "odds_pct": {f"1_in_{T}": {str(n): odds(T, n) for n in (1, 5, 16, 50)} for T in (16, 55, 700)}}
    print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
