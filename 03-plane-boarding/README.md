# The Fastest Way to Board a Plane

A plane with one door, one aisle and six seats a row. Passengers walk in, stop to stow their bags, and wait while seated people let them past. The model's four timing settings (walking speed, time per bag, time to let someone past, gap at the door) are fitted to the five boarding times measured by Steffen and Hotchkiss.

```
pip install -r ../requirements.txt
python experiments.py
```

| File | What it does |
| --- | --- |
| `boarding.py` | The model and the boarding orders |
| `fit.py` | Fits the four settings to the real experiment (12 rows, 72 people) and saves them in `params.json` |
| `experiments.py` | Produces every simulated number in the video, saved in `results.json` |

## Results
30 rows, 180 passengers, average of 500 flights each.

| Order | Minutes |
| --- | --- |
| Front to back | 20.7 |
| Back to front | 16.9 |
| Blocks | 12.0 |
| No order at all | 11.0 |
| Window seats first | 9.8 |
| Steffen's method | 8.0 |

No order at all beat back to front in 100% of the paired flights. `results.json` also has what happens when some people ignore the plan, and when fewer people carry bags.

**Try it:** write your own order in `order()` and see whether it beats Steffen's method.

## What it doesn't prove
It's a model fitted to one real experiment with 72 people, run once per method. Its average error across the five measured times is about 10%, and it swaps the two slowest methods (back to front and blocks). Its minutes are not airline measurements; the ranking is what held up (the same in 60 of 60 runs with each setting).

## Sources
- Steffen and Hotchkiss, Experimental test of airplane boarding methods (2011). [arXiv](https://arxiv.org/abs/1108.5211)
- Jason Steffen's airplane boarding page. [Link](https://www.physics.unlv.edu/~jsteffen/airplanes.html)
