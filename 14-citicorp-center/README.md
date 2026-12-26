# The Skyscraper That Could Have Fallen (Citicorp Center, 1978)

In 1978, the Citicorp Center's engineer worked out that a wind hitting two faces of the tower at once could tear apart its bolted joints. The method of the time added that wind up as two full straight-on winds, one on each face, pushing at full strength at the same moment. This code looks at two small questions around that story. Neither is a model of the real tower, whose wind tunnel data has never been made public.

```
python wind.py
```

No packages needed. It takes a few minutes.

## 1. Do the worst gusts on two faces arrive together?
Two faces, each pushed by a steady wind plus random gusts. Each storm runs for an hour, one step a second, 400 storms. The script compares the worst moment of the combined push with the two worst moments added up, as if they always arrived together. The gust sizes are invented.

| How much the two faces' gusts move together | Worst combined push, as a share of the two worst added up |
| --- | --- |
| Not at all (independent) | 84.2% |
| A little (0.3) | 89.4% |
| More (0.6) | 94.2% |
| In perfect lockstep (1.0) | 100.0% |

With independent gusts, making the gusts smaller or bigger moves the share between 78.6% and 88.3%. Today's American standard (ASCE 7-16), as Duthinh (2020) cites it, takes 75% of each face's load when wind acts on two faces at once.

**Try it:** change `tau`, how long a gust lasts, and see how the share moves.

## 2. What does "1 in 16 a year" mean?
The engineer estimated that, with the tower's damper off, the storm that could break a key joint had a 1 in 16 chance each year. After the repair, he put it at 1 in 700. If each year is independent:

| Chance each year | 1 year | 5 years | 16 years | 50 years |
| --- | --- | --- | --- | --- |
| 1 in 16 | 6.2% | 27.6% | 64.4% | 96.0% |
| 1 in 55 | 1.8% | 8.8% | 25.4% | 60.0% |
| 1 in 700 | 0.1% | 0.7% | 2.3% | 6.9% |

## What it doesn't prove
The gust model isn't the Citicorp tower. It knows nothing about the real braces, joints or neighboring buildings, and its gust sizes are invented. It shows why adding two worst moments overstates the combined load; it can't say whether the real tower was ever in danger. The odds table only does the arithmetic on the engineer's own estimates; it doesn't check them.

## Sources
- Park, Duthinh, Simiu and Yeo, "Wind Effects on a Tall Building with Square Cross-Section and Mid-Side Base Columns: Database-Assisted Design Approach", *Journal of Structural Engineering* 145(5), 2019. [Free copy](https://pmc.ncbi.nlm.nih.gov/articles/PMC7909585)
- Duthinh, "Modern reassessment of the Citicorp building design wind loads", Engineers Journal (Engineers Ireland), 15 June 2020. [Link](https://www.engineersireland.ie/Engineers-Journal/Civil/modern-reassessment-of-the-citicorp-building-design-wind-loads)
- William LeMessurier, MIT lecture, 1995. [Video](https://www.youtube.com/watch?v=um-7IlAdAtg)
- Wikipedia, Citicorp Center engineering crisis. [Link](https://en.wikipedia.org/wiki/Citicorp_Center_engineering_crisis)
