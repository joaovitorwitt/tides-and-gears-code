# I Built a Machine That Predicts the Tides

In the 1870s, William Thomson (later Lord Kelvin) built a brass machine that added up the parts of the tide with cranks, pulleys and a chain. This is the same idea in code: each "gear" is one tide constituent, a wave at a fixed speed set by the Earth, the Moon and the Sun. The code fits how big each gear is, and when it peaks, to one year of real water levels at The Battery, New York (NOAA station 8518750). Then it predicts the next year without looking at it.

```
python tides.py
```

Needs `numpy`. The NOAA data is already in `data/`, so it runs without the internet; delete a file there and it downloads it again from NOAA. Takes a few seconds.

## Results
Fitted on 2011, tested on 2012 (with Hurricane Sandy's week, 26 October – 2 November, left out of the test). Errors are root mean square.

| Gears | Error on 2012 |
| --- | --- |
| None (always the average level) | 53.8 cm (on 2011) |
| M2 | 24.0 cm |
| + N2 | 21.4 cm |
| + S2 | 19.4 cm |
| + K1, SA | 17.6 cm |
| + O1, K2, P1 (8 gears) | 16.9 cm |
| All 37 that NOAA lists | 16.6 cm |

- **My gear sizes against NOAA's:** M2 67.4 cm against NOAA's 67.1 cm; S2 13.1 against 12.8; K1 10.1 against 10.3.
- **The floor:** of the 16.6 cm left, 14.4 cm changes over days rather than hours.
- **NOAA's own predictions** for 2012 were off by 17.9 cm, with the water sitting 8.7 cm above them on average.
- **Hurricane Sandy:** at 01:24 GMT on 30 October 2012 the water reached 4.284 m above MLLW. My machine expected about 1.6 m at that hour.
- **Ten years on:** the 2011 machine is off by 19.0 cm on 2021; a machine fitted on 2021 itself gets 16.5 cm.
- **Gears in brass:** with the drive shaft turning once a day, the gear train 59/37 × 103/85 gives the M2 crank, drifting 0.02° a year (my choice of teeth, not Kelvin's).

**Try it:** beat 16.6 cm on 2012 without using a single hour of 2012. It can be done.

## What it doesn't prove
It fits one station; other harbors need their own sizes, and some need other gears. The gear speeds come from NOAA, not from my own astronomy. The floor is called weather because it changes over days, but the code knows nothing about wind or air pressure, so it can't prove that. The 2021 test gets worse; the Moon's 18.6-year cycle is one known reason, but the code doesn't separate it from anything else that changed.

## Data and sources
- NOAA CO-OPS, The Battery (8518750): hourly water levels 2011, 2012 and 2021; 6-minute water levels 29–31 October 2012; NOAA's 2012 predictions; harmonic constituents. Public domain. [API](https://api.tidesandcurrents.noaa.gov/api/prod/)
- NOAA, *Water Level and Meteorological Data Report: Hurricane Sandy*, 2013. [PDF](https://tidesandcurrents.noaa.gov/publications/Hurricane_Sandy_2012_Water_Level_and_Meteorological_Data_Report.pdf)
- NOAA, Tide Predicting Machine. [Link](https://tidesandcurrents.noaa.gov/predmach.html)
- Wikipedia, Tide-predicting machine. [Link](https://en.wikipedia.org/wiki/Tide-predicting_machine)
