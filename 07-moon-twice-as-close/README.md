# What If the Moon Were Twice as Close?

Simple physics on NASA's numbers: tides go with the cube of the distance, Kepler's third law sets the month, and angles set the size in the sky.

```
python moon.py
```

No packages needed. It prints:

| | Today | Twice as close |
| --- | --- | --- |
| Distance | 384,400 km | 192,200 km |
| Size in the sky | 0.52° | 1.04° (4× the area) |
| One orbit | 27.32 days | 9.66 days |
| New moon to new moon | 29.53 days | 9.92 days |
| Moon's ocean tide, on paper | 54 cm | 432 cm (8×) |
| Sun's tide, as a share of the Moon's | 46% | 5.8% |
| Spring tide ÷ neap tide | 2.7 | 1.12 |

Roche limit (where Earth's pull would tear the Moon apart): about 9,500 km for a rigid Moon, 18,400 km for a fluid one. Twice as close is far outside it.

**Try it:** call `at(k)` with another number: `at(3)` is a third of the distance.

## What it doesn't prove
The tide numbers are for an ocean covering the whole planet, on paper. Real tides depend on coastlines and the sea floor. A Moon this close for a long time would also change Earth's day and the Moon's orbit, which this leaves out.

## Sources
- NASA Moon fact sheet. [Link](https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html)
- NASA Earth fact sheet. [Link](https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html)
- Wikipedia: [Tide](https://en.wikipedia.org/wiki/Tide), [Solar eclipse](https://en.wikipedia.org/wiki/Solar_eclipse), [Roche limit](https://en.wikipedia.org/wiki/Roche_limit)
