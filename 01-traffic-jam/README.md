# I Added One Calm Driver to a Traffic Jam

Twenty-two simulated cars on a 230 m circular track. A jam appears without any obstacle, then we change how one or two drivers drive.

```
pip install -r ../requirements.txt
python try_it.py --calm 1
python try_it.py --calm 2
```

| File | What it does |
| --- | --- |
| `traffic.py` | The simulation |
| `try_it.py` | Change the number of calm drivers, or test your own rule |
| `experiments.py` | Produces every simulated number in the video, saved in `results.json` |

## Results
| Test, 100 runs each | Result |
| --- | --- |
| 21 cars | 0 runs jammed |
| 22 cars | 100 runs jammed |
| Jams cleared, nobody changes | 0 of 91 |
| Jams cleared, one calm driver | 56 of 91 |
| Jams cleared, two calm drivers | 91 of 91 |

It's 91 because in the other nine runs no car was standing still just before the calm drivers took over.

**Can you beat two?** Find a rule that lets a single driver clear all 91.

## What it doesn't prove
This is one lane in a circle, with simplified drivers. The exact number of cars that jams depends on the driver settings.

## Sources
- Sugiyama et al. (2008), *Traffic jams without bottlenecks*, New Journal of Physics 10, 033001. [News release](https://www.eurekalert.org/news-releases/677375)
- Stern et al. (2018), *Dissipation of stop-and-go waves via control of autonomous vehicles*. [Paper](https://arxiv.org/abs/1705.01693). The calm driver's rule is based on this work
- Treiber, Hennecke and Helbing (2000), *Congested traffic states in empirical observations and microscopic simulations*, Physical Review E 62, 1805. The driver model
