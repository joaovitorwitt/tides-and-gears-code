"""Every simulated number in video 12 (a second Sun in the solar system). Run: python sun2.py
The Sun and the eight planets start where JPL Horizons puts them on 1 January 2027 (data/, barycentric, ecliptic),
with NASA's masses. A second star is added in the planets' plane, starting at the far end of its orbit around the Sun.
REBOUND integrates them (the TRACE integrator, which handles close passes). A planet counts as lost when its orbit
around the Sun is no longer bound, or it comes within a quarter of the stars' separation of the second star
(Holman and Wiegert's rule, AJ 117, 1999). Their fit for the farthest stable orbit is checked against the runs."""
import json, math, os, sys, time
import numpy as np, rebound
HERE = os.path.dirname(os.path.abspath(__file__))
# NASA planetary fact sheets, 10^24 kg; Earth's entry includes the Moon (Horizons gives the Earth-Moon barycenter)
MASS = {"Sun": 1988400., "Mercury": .330, "Venus": 4.87, "Earth": 5.97+.073, "Mars": .642,
        "Jupiter": 1898., "Saturn": 568., "Uranus": 86.8, "Neptune": 102.}
IDS = {"Sun": 10, "Mercury": 1, "Venus": 2, "Earth": 3, "Mars": 4, "Jupiter": 5, "Saturn": 6, "Uranus": 7, "Neptune": 8}
PLANETS = list(IDS)[1:]

def state(name):
    r = json.load(open(os.path.join(HERE, "data", f"hz_{IDS[name]}.json")))["result"]
    row = r[r.find("$$SOE")+5:].strip().split("\n")[0].split(",")
    return [float(x) for x in row[2:8]]                         # x, y, z (au), vx, vy, vz (au/day)

def hw(mu, e):
    """Holman and Wiegert (1999), eq. 1: farthest stable orbit around one star, in units of the binary's a."""
    return .464 - .380*mu - .631*e + .586*mu*e + .150*e*e - .198*mu*e*e

def setup(m2, a_b, e_b, start="apo", f_deg=None):
    sim = rebound.Simulation(); sim.units = ("day", "AU", "Msun")
    for n in IDS:
        x, y, z, vx, vy, vz = state(n)
        sim.add(m=MASS[n]/MASS["Sun"], x=x, y=y, z=z, vx=vx, vy=vy, vz=vz, name=n)
    sun = sim.particles["Sun"]
    f = math.pi if start == "apo" else 0.                       # start at the far (apo) or near (peri) end
    if f_deg is not None: f = math.radians(f_deg)               # or anywhere along the orbit
    sim.add(primary=sun, m=m2, a=a_b, e=e_b, f=f, inc=0., name="star")   # in the ecliptic, near the planets' plane
    sim.move_to_com(); sim.integrator = "trace"; sim.dt = 4.0   # 4 days: Mercury's year is 88
    return sim

def run(m2=1.0, a_b=100., e_b=0., years=1e5, checks=400, start="apo", f_deg=None):
    sim = setup(m2, a_b, e_b, start, f_deg); lost = {}; alive = list(PLANETS)
    emax = {p: 0. for p in PLANETS}; amin = {p: 1e9 for p in PLANETS}; amax = {p: 0. for p in PLANETS}
    for T in np.linspace(0, years*365.25, checks+1)[1:]:
        sim.integrate(T, exact_finish_time=0)
        sun, star = sim.particles["Sun"], sim.particles["star"]
        for p in list(alive):
            q = sim.particles[p]; o = q.orbit(primary=sun)
            d2 = math.dist((q.x, q.y, q.z), (star.x, star.y, star.z))
            if o.a < 0 or o.e >= 1 or d2 < .25*a_b:
                ostar = q.orbit(primary=star)
                lost[p] = {"year": round(sim.t/365.25), "now_orbits_second_star": bool(ostar.a > 0 and ostar.e < 1)}
                alive.remove(p); sim.remove(p); continue
            emax[p] = max(emax[p], o.e); amin[p] = min(amin[p], o.a); amax[p] = max(amax[p], o.a)
    mu = m2/(1+m2); ac = hw(mu, e_b)*a_b
    return {"m2_suns": m2, "a_b_au": a_b, "e_b": e_b, "years": years, "start": start if f_deg is None else f"{f_deg} deg",
            "binary_period_years": round(math.sqrt(a_b**3/(1+m2)), 1),
            "hw_critical_a_au": round(ac, 2), "survived": alive, "lost": lost,
            "survivor_max_e": {p: round(emax[p], 3) for p in alive},
            "survivor_a_range_au": {p: [round(amin[p], 3), round(amax[p], 3)] for p in alive}}

# Alpha Centauri A and B (Pourbaix and Boffin 2016, Table 1): a 17.66" at a parallax of 743 mas, e 0.524, masses 1.133 and 0.972
ACEN_STARTS = (0, 45, 90, 135, 180, 225, 270, 315)   # where the second star starts: 0 = nearest the Sun, 180 = farthest
ACEN_A = round(17.66/.743, 1); ACEN_E = .524; ACEN_M2 = round(.972/1.133, 3)    # the second star in Sun masses, same ratio

if __name__ == "__main__":
    t0 = time.time(); out = {"setup": "JPL Horizons 2027-01-01, NASA masses, REBOUND TRACE, dt 4 days; second star in the ecliptic",
                             "sweep_circular_1_sun": {}, "alpha_centauri_orbit": {}}
    for a_b in (30, 50, 75, 100, 125, 150, 200, 300):                     # a second Sun on a circular orbit
        out["sweep_circular_1_sun"][str(a_b)] = {st: run(1.0, float(a_b), 0., years=1e5, checks=400, start=st) for st in ("apo", "peri")}
        r = out["sweep_circular_1_sun"][str(a_b)]["apo"]; print(a_b, r["survived"], round(time.time()-t0), flush=True)
    for deg in ACEN_STARTS:                                                # a second star on Alpha Centauri B's orbit,
        out["alpha_centauri_orbit"][str(deg)] = run(ACEN_M2, ACEN_A, ACEN_E, years=1e6, checks=4000, f_deg=deg)   # 8 starting points
        print("acen", deg, out["alpha_centauri_orbit"][str(deg)]["survived"], round(time.time()-t0), flush=True)
    out["alpha_centauri_orbit"]["inputs"] = {"a_au": ACEN_A, "e": ACEN_E, "m2_suns": ACEN_M2}
    # how bright a second Sun would look from Earth: same light as the Sun, about a_b away (NASA: Sun V = -26.74, full Moon -12.74)
    out["brightness"] = {str(a): {"magnitude": round(-26.74+5*math.log10(a), 2), "times_full_moon": round(10**(.4*(-12.74-(-26.74+5*math.log10(a)))), 1)}
                         for a in (30, 50, 75, 100, 125, 150, 200, 300)}
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
    print("done", round(time.time()-t0), "s")
