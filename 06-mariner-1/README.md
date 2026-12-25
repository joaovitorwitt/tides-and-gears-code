# The Most Expensive Hyphen That Wasn't

Mariner 1 was destroyed on 22 July 1962, 293 seconds after launch. The story says a hyphen did it. NASA's page says "The omission was not a hyphen": a bar over a symbol in the handwritten equations meant "smoothed", and it was left out of the code. That only mattered because the tracking beacon also failed.

This is a tiny version, with invented numbers: a guidance loop reads a sideways speed from a tracking signal. When the signal drops out, the raw reading jumps around; a smoothed reading (an average over recent readings) stays calm.

```
python smooth.py
```

No packages needed. It prints:

| Reading used | Hardest steer |
| --- | --- |
| Smoothed (the bar) | 1.87 |
| Raw (no bar) | 7.87 |

Without the bar, it steers 4.2 times harder while the signal is bad. With clean data, the two match.

**Try it:** change how long the signal drops out, or the averaging window `win`.

## What it doesn't prove
The numbers are invented, not Mariner's. It shows why a missing smoothing step matters on bad data, not what Mariner's guidance actually did.

## Sources
- NASA Science, Mariner 1. [Link](https://science.nasa.gov/mission/mariner-1/)
- NASA NSSDC, Mariner 1. [Link](https://nssdc.gsfc.nasa.gov/nmc/spacecraft/display.action?id=MARIN1)
- Wikipedia, Mariner 1. [Link](https://en.wikipedia.org/wiki/Mariner_1)
