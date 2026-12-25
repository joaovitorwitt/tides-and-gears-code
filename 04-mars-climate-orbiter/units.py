"""Every worked-out number in video 4 (Mars Climate Orbiter). Run: python units.py
Facts come from the Mishap Investigation Board's Phase I report (see README.md); this file only does arithmetic on them."""
import os, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
LBF = 4.448222                       # newtons in one pound-force (the report rounds it to 4.45)
MU, R = 42828.0, 3389.5              # Mars GM in km^3/s^2 and mean radius in km, NASA Mars fact sheet
PLAN, END, LOW, SAFE = 226, 57, 110, 80   # km: aimed at, after-the-fact estimate, last estimate before arrival, survivable minimum

def seen_share():
    """A push written in pound-force seconds and read as newton-seconds looks 4.45 times smaller."""
    return 1/LBF
def aim(rp, vinf):
    """Aim distance (B-plane miss distance) that gives closest approach rp, for arrival speed vinf: B = rp*sqrt(1+2*mu/(rp*vinf^2))."""
    return rp*math.sqrt(1+2*MU/(rp*vinf**2))
def aim_shift(vinf): return aim(R+PLAN, vinf)-aim(R+END, vinf)

if __name__ == "__main__":
    out = {"seen_pct": round(seen_share()*100, 1), "missed_pct": round((1-seen_share())*100, 1), "drop_km": PLAN-END,
           "aim_shift_km": {f"{v}": round(aim_shift(v)) for v in (2.0, 3.0, 4.0, 5.0)}}
    out["aim_km_at_3"] = round(aim(R+PLAN, 3.0))
    print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
    assert out["seen_pct"] == 22.5 and out["drop_km"] == 169
