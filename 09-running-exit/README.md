# Why Running Makes an Exit Slower

Two hundred people in a 15 m room with one door, 1 m wide. When everyone wants to go faster, the room empties faster, up to a point. Past that point, it empties slower. This is a rebuild of the social force model of Helbing, Farkas and Vicsek (*Nature*, 2000), with their published parameters, which they used to show the effect they called "faster is slower".

```
pip install numpy numba
python exit.py
```

It writes `results.json`. It takes several minutes: 90 crowds, up to 10 simulated minutes each.

## The model
Each person is a circle, 80 kg, 0.5 to 0.7 m wide. Each wants to reach the door at a desired speed, keeps a little distance from others and from the walls, and, when bodies touch, pushes back against being squeezed and rubs against the other body (friction). The numbers are the paper's: τ 0.5 s, A 2000 N, B 0.08 m, k 1.2×10⁵ kg/s², κ 2.4×10⁵ kg/(m s).

One honest difference: the paper's model lets about 0.73 people a second through a 1 m door at 0.8 m/s. Mine lets about 1.04 through. So the door flows faster here than in the paper, and what this code tests is the shape of the result, not the paper's exact numbers.

## Results
Five crowds for each setting (seeds 1 to 5). Time until the first 150 people are out, averaged over the five.

| Desired speed | Time for 150 out | Door idle for over 2 s, times per crowd |
| --- | --- | --- |
| 0.6 m/s | 192.9 s | 47.2 |
| 0.8 m/s | 145.6 s | 28.0 |
| 1.0 m/s | 118.0 s | 19.4 |
| 1.5 m/s | 93.4 s | 8.4 |
| 2.0 m/s | 102.6 s | 7.6 |
| 3.0 m/s | 127.6 s | 14.2 |
| 4.0 m/s | 141.0 s | 17.4 |
| 5.0 m/s | 164.0 s | 23.2 |

At slow speeds an idle door mostly means the next person hasn't arrived yet, not a jam.

**Friction off** (κ = 0), everything else the same: 141.9 s at 0.8 m/s, 75.3 s at 1.5, 43.9 s at 3, 28.1 s at 5. Without the rubbing, faster is just faster.

**A wider door** (1.2 m): 84.3 s at 1 m/s, 66.1 s at 1.5, 99.9 s at 5. Same shape, best still at 1.5 m/s.

**A column in front of the door**, everyone at 5 m/s (164.0 s without one):

| Column (x, y, radius in m) | Time for 150 out |
| --- | --- |
| 14.0, 7.0, 0.3 | 129.5 s (one crowd of five never reached 150: only 69 out in 10 minutes) |
| 13.8, 7.2, 0.4 | 126.9 s |
| 13.5, 6.9, 0.5 | 152.1 s |

The average for the first column leaves out the crowd that jammed.

**Try it:** change `KAPPA`, the friction, and see where the best speed moves. Or move the column with `pillar=np.array([x, y, r])`.

## What it doesn't prove
It's a model of a model. Its people are circles that push and rub; they don't fall, help each other or make decisions. The paper's own authors wrote that they could not find suitable data on escape panics to test it. In a 2015 experiment with about 95 volunteers at a 69 cm door, the effect was there but small: the average time between people "is only mildly altered", while long jams got more common as people pushed harder. This code shows that friction can turn speed into jams. It can't tell you how real people behave in a real emergency.

## Sources
- Helbing, Farkas and Vicsek, "Simulating dynamical features of escape panic", *Nature* 407, 487–490 (2000), doi:10.1038/35035023. [Free copy](https://arxiv.org/abs/cond-mat/0009448)
- Pastor et al., "Experimental proof of faster-is-slower in systems of frictional particles flowing through constrictions", *Physical Review E* 92, 062817 (2015), doi:10.1103/PhysRevE.92.062817. [Free copy](https://arxiv.org/abs/1507.05110)
