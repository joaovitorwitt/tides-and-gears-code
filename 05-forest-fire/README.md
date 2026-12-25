# The One Tree That Burns the Forest

A square forest, 150 by 150. Each spot holds a tree with some chance p. A fire starts along the left edge and spreads to the four neighbors that hold trees: no wind, no sparks. Then we plant trees one at a time and watch the burned share jump.

```
python fire.py
```

No packages needed. It takes a minute or two.

## Results
| Trees (share of spots) | Burned, average of 40 forests | Fire crossed the forest |
| --- | --- | --- |
| 40% | 1.9% | 0% |
| 55% | 8.4% | 0% |
| 58% | 29.4% | 22% |
| 60% | 63.9% | 78% |
| 62% | 85.4% | 100% |
| 70% | 98.0% | 100% |

**One tree:** starting at 57% and adding trees at random, the 550th tree took the burned share from 17.3% to 67.5%. The same tree in another empty spot let the fire cross only 0.2% of the time. It isn't a special tree: it's a forest sitting at the edge.

**Try it:** change the grid size, or let fire jump diagonally, and see where the threshold moves.

## What it doesn't prove
This is a toy model of a pattern, not a guide to real fires. Real fires have wind, slopes, dry and wet patches and people fighting them. Real fires are dangerous, and dealing with them is a job for trained people.

## Sources
- Wikipedia, Percolation theory (threshold about 59.3% on a square grid). [Link](https://en.wikipedia.org/wiki/Percolation_theory)
