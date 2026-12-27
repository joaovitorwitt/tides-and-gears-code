# I Added a Second Sun to the Solar System

The Sun and the eight planets start where NASA JPL's Horizons puts them on 1 January 2027 (`data/`), with NASA's masses. Then a second star is added, in the planets' plane, and [REBOUND](https://github.com/hannorein/rebound) runs everything: every planet pulls on every other planet and on both stars. A planet is lost when its orbit around the Sun is no longer bound, or it comes within a quarter of the stars' separation of the second star (Holman and Wiegert's rule).

```
pip install numpy rebound
python sun2.py
```

It writes `results.json`. It takes about two hours: sixteen runs of 100,000 years and eight of 1,000,000 years.

## 1. A twin Sun on a circular orbit
Each distance is run twice (the twin starting on opposite sides), 100,000 years each. Holman and Wiegert's formula (AJ 117, 1999) says planets are safe out to 0.274 of the distance between two equal stars.

| Twin's distance | Formula's safe limit | Lost |
| --- | --- | --- |
| 30 au | 8.2 au | Saturn, Uranus, Neptune |
| 50 au | 13.7 au | Uranus, Neptune |
| 75 au | 20.6 au | Neptune; Uranus in one run of two |
| 100 au | 27.4 au | Neptune in one run of two |
| 125, 150, 200, 300 au | 34 to 82 au | none |

Uranus (19.2 au) is just inside the limit at 75 au and was still lost once; Neptune (30.2 au) is just outside it at 100 au and survived once. The formula's authors give its accuracy as about 4%, typically.

## 2. A second star on Alpha Centauri's orbit
Alpha Centauri A and B (Pourbaix and Boffin 2016): 23.8 au apart on average, eccentricity 0.524, masses 1.133 and 0.972 Suns. Here the second star has 0.858 Suns, the same ratio, and starts at eight points along that orbit; 1,000,000 years each. The formula's safe limit: 2.75 au.

- In all eight runs, Jupiter, Saturn, Uranus and Neptune are lost within 1,500 years; Mercury, Venus, Earth and Mars stay for the million years.
- Earth's highest eccentricity (today 0.017): 0.07 to 0.11 in seven runs, 0.42 in the run that starts at 180 degrees, where Venus reaches 0.48 too and their paths could cross. There are no collisions in this code.
- In the 0-degree run the second star starts about 2.5 au from Saturn, so Saturn is lost at the first check.

**Try it:** change the second star's mass, distance or eccentricity in `run()`, or tilt it out of the planets' plane in `setup()`.

## What it doesn't prove
A million years is short next to the age of the solar system, and the circular cases ran only 100,000 years; longer runs might lose more. The second star lies flat in the planets' plane. Nothing here says how planets would form around a pair of stars, or what any of this would do to Earth's climate.

## Sources
- NASA JPL Horizons: https://ssd.jpl.nasa.gov/horizons/
- NASA planetary fact sheets: https://nssdc.gsfc.nasa.gov/planetary/factsheet/
- Holman and Wiegert, "Long-Term Stability of Planets in Binary Systems", *Astronomical Journal* 117, 621 (1999). [Free copy](https://arxiv.org/abs/astro-ph/9809315)
- Pourbaix and Boffin, "Parallax and masses of α Centauri revisited", *Astronomy & Astrophysics* 586, A90 (2016). [Free copy](https://arxiv.org/abs/1601.01636)
