"""Every computed number in video 11 (a tide machine, built one gear at a time). Run: python tides.py
Data: NOAA CO-OPS, The Battery, New York (station 8518750): hourly water level, metres above MLLW, GMT.
Downloaded once into data/ (public domain, US government). Only the constituent *speeds* come from NOAA;
every amplitude and phase here is fitted by this script, by least squares, from one year of water levels.

What a 'gear' is: one tide constituent, a cosine with a fixed speed (degrees per hour, set by the Moon's and
Sun's motions). Kelvin's machine turned one crank per constituent and added them with a chain over pulleys.
Adding cosines is the same sum, so that's what the code does."""
import json, math, os, urllib.request
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, "data"); STATION = "8518750"
API = "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?station=" + STATION + \
      "&datum=MLLW&units=metric&time_zone=gmt&format=json&application=tides_and_gears"

def get(url, path):
    if not os.path.exists(path):
        os.makedirs(DATA, exist_ok=True)
        with urllib.request.urlopen(url, timeout=60) as r: open(path, "wb").write(r.read())
    return json.load(open(path, encoding="utf-8"))

def speeds():
    """NOAA's 37 constituents for this station, biggest first: name -> speed in degrees per hour."""
    url = f"https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/{STATION}/harcon.json?units=metric"
    h = get(url, os.path.join(DATA, "harcon.json"))["HarmonicConstituents"]
    h = sorted(h, key=lambda c: -c["amplitude"])
    return {c["name"]: c["speed"] for c in h}, {c["name"]: c["amplitude"] for c in h}

def year(y, product="hourly_height"):
    """Hours since 2000-01-01 00:00 GMT, and water level (m). Missing hours are left out."""
    name = {"hourly_height": "level", "predictions": "noaa"}[product]
    extra = "&interval=h" if product == "predictions" else ""
    d = get(API + f"&product={product}&begin_date={y}0101&end_date={y}1231 23:00".replace(" ", "%20") + extra,
            os.path.join(DATA, f"{name}_{y}.json"))
    rows = d["data"] if "data" in d else d["predictions"]
    t0 = np.datetime64("2000-01-01T00:00")
    t = np.array([(np.datetime64(r["t"].replace(" ", "T")) - t0)/np.timedelta64(1, "h") for r in rows if r["v"] != ""])
    v = np.array([float(r["v"]) for r in rows if r["v"] != ""])
    return t, v

def design(t, names, spd):
    cols = [np.ones_like(t)]
    for n in names:
        w = math.radians(spd[n]); cols += [np.cos(w*t), np.sin(w*t)]
    return np.column_stack(cols)

def fit(t, v, names, spd):
    """Least squares: mean level plus one cosine per gear. Returns the coefficients."""
    return np.linalg.lstsq(design(t, names, spd), v, rcond=None)[0]

def predict(coef, t, names, spd): return design(t, names, spd) @ coef

def amps(coef, names):
    return {n: round(float(math.hypot(coef[1+2*i], coef[2+2*i])), 3) for i, n in enumerate(names)}

def rms(a): return round(float(np.sqrt(np.mean(a**2)))*100, 1)       # centimetres

def ratio(speed, base=15.0, lo=10, hi=120):
    """Kelvin's cranks were geared off one drive shaft. Best train of two gear pairs, (a/b)*(c/d), every gear with
    lo..hi teeth, for speed/base; and how far that crank drifts from the true constituent in a year, in degrees."""
    r = speed/base; best = None
    for b in range(lo, hi+1):
        for d in range(b, hi+1):
            n = round(r*b*d)
            for a in range(lo, hi+1):
                if n % a == 0 and lo <= n//a <= hi:
                    err = abs(n/(b*d) - r)
                    if best is None or err < best[0]: best = (err, a, b, n//a, d)
                    break
    err, a, b, c, d = best
    return {"train": f"{a}/{b} x {c}/{d}", "drift_deg_per_year": round(err*base*24*365.25, 2)}

def smooth(x, n=25):
    """Running mean over n hours: removes the tide itself, keeps anything slower than a day."""
    return np.convolve(x, np.ones(n)/n, mode="same")

if __name__ == "__main__":
    spd, noaa_amp = speeds(); order = list(spd)
    t1, v1 = year(2011); t2, v2 = year(2012); t3, v3 = year(2021)
    sandy = (t2 >= (np.datetime64("2012-10-26") - np.datetime64("2000-01-01"))/np.timedelta64(1, "h")) & \
            (t2 < (np.datetime64("2012-11-03") - np.datetime64("2000-01-01"))/np.timedelta64(1, "h"))
    calm = ~sandy
    out = {"station": "The Battery, New York (NOAA 8518750)", "hours_fitted_2011": int(len(t1))}

    # 1. one gear at a time: fit on 2011, test on 2012 (Sandy's week left out of the test)
    steps = [1, 2, 3, 5, 8, 12, 20, 37]; build = {}
    for k in steps:
        names = order[:k]; c = fit(t1, v1, names, spd)
        build[str(k)] = {"gears": names[-(k - ([0] + steps)[steps.index(k)]):],
                         "rms_fit_2011_cm": rms(v1 - predict(c, t1, names, spd)),
                         "rms_test_2012_cm": rms((v2 - predict(c, t2, names, spd))[calm])}
    out["build"] = build
    out["spread_2011_cm"] = rms(v1 - v1.mean())                      # error of a flat line at the mean

    # 2. my amplitudes vs NOAA's published ones (theirs are averaged over 2018-2022 with nodal corrections)
    c8 = fit(t1, v1, order[:8], spd); mine = amps(c8, order[:8])
    out["amplitudes_m"] = {n: {"mine_2011": mine[n], "noaa": noaa_amp[n]} for n in order[:8]}

    # 3. where it goes wrong, 1: Hurricane Sandy. Observed minus my 37-gear prediction.
    c37 = fit(t1, v1, order, spd); p2 = predict(c37, t2, order, spd)
    i = int(np.argmax(v2 - p2)); t0 = np.datetime64("2000-01-01T00:00")
    out["sandy"] = {"peak_observed_m": round(float(v2[i]), 2), "my_prediction_then_m": round(float(p2[i]), 2),
                    "surge_m": round(float(v2[i] - p2[i]), 2),
                    "when_gmt": str(t0 + np.timedelta64(int(t2[i]), "h")),
                    "highest_2011_m": round(float(v1.max()), 2),
                    "highest_2011_gmt": str(t0 + np.timedelta64(int(t1[int(np.argmax(v1))]), "h"))}
    six = get(API + "&product=water_level&begin_date=20121029&end_date=20121031", os.path.join(DATA, "sandy_6min.json"))["data"]
    top = max((r for r in six if r["v"] != ""), key=lambda r: float(r["v"]))
    out["sandy"]["peak_6min_m"] = float(top["v"]); out["sandy"]["peak_6min_gmt"] = top["t"]
    tn, vn = year(2012, "predictions")                                 # NOAA's own published predictions
    j = np.searchsorted(tn, t2[i]); out["sandy"]["noaa_prediction_then_m"] = round(float(vn[j]), 2)
    common = np.isin(t2, tn); pn = dict(zip(tn, vn))
    out["vs_noaa_2012_cm"] = {"noaa_vs_observed": rms((v2 - np.array([pn.get(x, np.nan) for x in t2]))[calm & common]),
                              "mine_vs_observed": rms((v2 - p2)[calm & common]),
                              "mine_vs_noaa": rms(p2[common] - np.array([pn[x] for x in t2[common]]))}

    # 4. where it goes wrong, 2: too little data. Two gears close in speed (K2 next to S2, P1 next to K1) need
    # about half a year of record to tell apart. Short-period gears only, fitted on the first days of 2011.
    five = ["M2", "N2", "S2", "K1", "O1"]; seven = five + ["K2", "P1"]; short = {}
    for days in (15, 30, 91, 182, 365):
        m = t1 < t1[0] + 24*days
        for lab, g in (("5", five), ("7", seven)):
            c = fit(t1[m], v1[m], g, spd)
            short[f"{days}d_{lab}gears"] = rms((v2 - predict(c, t2, g, spd))[calm])
            if lab == "7": short[f"{days}d_7gears_K2_m"] = amps(c, g)["K2"]
    out["short_record_test_2012_cm"] = short
    out["days_to_split_m"] = {"S2_K2": round(360/abs(spd["K2"]-spd["S2"])/24, 1), "K1_P1": round(360/abs(spd["K1"]-spd["P1"])/24, 1)}

    # the floor: what's left after 37 gears, split into slow (over a day: weather) and fast
    res = (v2 - p2)[calm]; slow = smooth(v2 - p2)[calm]
    out["floor_2012_cm"] = {"all": rms(res), "slower_than_a_day": rms(slow), "faster": rms(res - slow)}
    out["noaa_mean_offset_2012_cm"] = round(float(np.nanmean((v2 - np.array([pn.get(x, np.nan) for x in t2]))[calm & common]))*100, 1)
    out["my_mean_offset_2012_cm"] = round(float(np.mean(res))*100, 1)

    # 5. where it goes wrong, 3: the Moon's 18.6-year cycle. The 2011 fit, ten years on.
    r3 = v3 - predict(c37, t3, order, spd)
    out["ten_years_on_2021_cm"] = rms(r3); out["ten_years_on_mean_offset_cm"] = round(float(r3.mean())*100, 1)
    out["ten_years_on_offset_removed_cm"] = rms(r3 - r3.mean())
    out["refit_2021_cm"] = rms(v3 - predict(fit(t3, v3, order, spd), t3, order, spd))
    out["m2_amp_m"] = {"2011": amps(c37, order)["M2"], "2021": amps(fit(t3, v3, order, spd), order)["M2"]}

    # 6. the gears themselves: best gear pair per crank, and its drift in a year
    out["gear_trains"] = {n: ratio(spd[n]) for n in five}
    out["speeds_deg_per_h"] = {n: spd[n] for n in order[:8]}
    out["spring_neap_days"] = round(360/(spd["S2"]-spd["M2"])/24, 2)       # M2 and S2 back in step
    out["periods_h"] = {n: round(360/spd[n], 2) for n in five}
    print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
