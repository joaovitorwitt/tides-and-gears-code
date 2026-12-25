"""Demo for video 2. The report does not publish the real value of the variable that overflowed
(BH, horizontal bias), so this uses invented speeds only to show the mechanism.
Time t counts from lift-off. The report gives the failure at H0 + 36.7 s, "approx. 30 seconds after lift-off"
(H0 is the start of main engine ignition), and the alignment function running "approx. 40 seconds after lift-off".
Run: python overflow.py"""
import json, os
LOW, HIGH = -32768, 32767
class OperandError(Exception): pass
def checked(x):                 # what the flight code did: the conversion is refused and an exception is raised
    if not LOW <= round(x) <= HIGH: raise OperandError(x)
    return round(x)
def wrapped(x): return (round(x)+32768) % 65536-32768        # what many languages would do silently
def clamped(x): return max(LOW, min(HIGH, round(x)))         # one possible protection
def flight(growth, policy, seconds=60, dt=0.1):
    """Toy rocket: a value grows with horizontal speed; t is seconds after lift-off. Returns the time the guidance unit stops, or None.
    After lift-off nothing uses the value, so a protected conversion changes nothing."""
    for k in range(int(seconds/dt)):
        t = k*dt; bh = growth*t*t
        if t > 40: return None                               # the leftover function finally switches off
        try: policy(bh)
        except OperandError: return round(t, 1)
if __name__ == "__main__":
    print("32767 ->", checked(32767)); print("32768 wraps to", wrapped(32768), "| clamps to", clamped(32768))
    slow, fast = 15, 32767/30**2                             # invented growth rates; 'fast' is set to fail about 30 s after lift-off
    r = {"old rocket, checked": flight(slow, checked), "new rocket, checked": flight(fast, checked), "new rocket, clamped": flight(fast, clamped)}
    print(r); assert r["old rocket, checked"] is None and r["new rocket, clamped"] is None and 29.5 < r["new rocket, checked"] < 30.5
