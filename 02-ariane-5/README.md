# The Number That Destroyed a Rocket

A tiny version of the software failure that destroyed Ariane 5 on its first flight, 4 June 1996. A value related to the rocket's horizontal speed was converted from 64 bits to a 16-bit signed integer, which can't go above 32,767. The conversion failed, and the guidance unit shut down.

```
python overflow.py
```

No packages needed. It prints:

| Test | Guidance unit stops |
| --- | --- |
| Old rocket, checked conversion | Never (the value stays under the limit) |
| New rocket, checked conversion | 30.1 s after lift-off |
| New rocket, clamped conversion | Never |

`checked` refuses a number that doesn't fit and raises an error, as the flight code did. `wrapped` shows what many languages do silently instead. `clamped` is one possible fix: if the number is too big, use the biggest one that fits. On the real flight nothing used the value after lift-off, so the clamped value being wrong wouldn't have mattered.

**Try it:** change the growth rates, or write your own conversion policy and pass it to `flight()`.

## What it doesn't prove
The speeds are invented: the inquiry report doesn't publish the real value. Only the timing follows the report: the value overflows about 30 seconds after lift-off, and the function that held it kept running until about 40 seconds after lift-off.

## Sources
- Ariane 501 Inquiry Board report, 19 July 1996. [ESA's scan](https://esamultimedia.esa.int/docs/esa-x-1819eng.pdf)
- ESA press release 33-1996. [Link](https://www.esa.int/Newsroom/Press_Releases/Ariane_501_-_Presentation_of_Inquiry_Board_report)
