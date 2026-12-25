"""Every worked-out number in video 7 (the Moon twice as close). Run: python moon.py
Inputs from NASA's fact sheets and Wikipedia (see README.md). Simple physics: tides, Kepler's third law, angles."""
import os, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
D = 384400.0; YEAR = 365.256; SID = 27.3217           # km; days; days
TIDE_MOON_CM, SUN_SHARE = 54, .46                    # Moon's theoretical ocean tide; Sun's tide as a share of the Moon's
MOON_DEG = .518                                       # average apparent size of the Moon, degrees (Moon 0.4905-0.5583)
RE, RHO_E, RHO_M = 6371.0, 5514, 3344                 # Earth radius km, densities kg/m^3
def at(k):
    """The Moon at distance D/k."""
    tide = k**3; sid = SID/k**1.5; syn = 1/(1/sid-1/YEAR)
    return {"distance_km": round(D/k), "tide_x": round(tide, 1), "moon_tide_cm": round(TIDE_MOON_CM*tide), "sun_share_pct": round(100*SUN_SHARE/tide, 1),
            "sidereal_days": round(sid, 2), "synodic_days": round(syn, 2), "size_deg": round(MOON_DEG*k, 2), "area_x": round(k**2, 1)}
if __name__ == "__main__":
    roche_fluid = 2.44*RE*(RHO_E/RHO_M)**(1/3); roche_rigid = RE*(2*RHO_E/RHO_M)**(1/3)
    out = {"now": at(1), "twice_as_close": at(2), "roche_fluid_km": round(roche_fluid, -2), "roche_rigid_km": round(roche_rigid, -2),
           "spring_neap_now": round((1+SUN_SHARE)/(1-SUN_SHARE), 2), "spring_neap_twice": round((8+SUN_SHARE)/(8-SUN_SHARE), 2)}
    print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
