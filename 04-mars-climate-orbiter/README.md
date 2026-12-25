# The Unit Mistake That Lost a Mars Mission

Mars Climate Orbiter was lost at Mars on 23 September 1999. A file on the ground gave thruster pushes in pound-force seconds; the navigation software read them as newton-seconds. This file does the arithmetic behind the video: how much of each push the navigators saw, and how far that moves the aim at Mars.

```
python units.py
```

No packages needed. It prints:

| Number | Value |
| --- | --- |
| Share of each push the navigators saw (1 / 4.45) | 22.5% |
| Share they missed | 77.5% |
| Planned pass 226 km up, estimated pass 57 km up: the drop | 169 km |
| Aim shift that makes that drop, arriving at 2 / 3 / 4 / 5 km/s | 256 / 206 / 187 / 179 km |

The aim shift uses Mars's real gravity: the closest approach for an aim distance B is set by B = rp·√(1 + 2μ/(rp·v²)).

## What it doesn't prove
This is arithmetic on the investigation board's numbers, not a model of the real navigation. The arrival speed is a range, not the real value, so the aim shift is a range too. The heights in the video's picture are exaggerated.

## Sources
- Mars Climate Orbiter Mishap Investigation Board, Phase I Report, 10 November 1999. [NASA](https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf)
- NASA Mars fact sheet (gravity and radius). [Link](https://nssdc.gsfc.nasa.gov/planetary/factsheet/marsfact.html)
- Wikipedia, Mars Climate Orbiter. [Link](https://en.wikipedia.org/wiki/Mars_Climate_Orbiter)
