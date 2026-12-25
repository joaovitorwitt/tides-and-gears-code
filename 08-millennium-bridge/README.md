# The Bridge That Wobbled Because People Walked

London's Millennium Bridge opened on 10 June 2000 and closed two days later, because it swayed sideways under the crowd. This is a model of the loop the engineers described, with invented sizes: the bridge is one spring that sways about once a second. Each walker pushes sideways once per stride pair, at their own pace. When the deck moves, walkers shift their timing toward it, to keep their balance.

```
python bridge.py
```

No packages needed. It takes a few minutes.

## Results
| Walkers | Sway (invented units) | Share in step |
| --- | --- | --- |
| 50 | 0.0018 | 13% |
| 100 | 0.0061 | 15% |
| 150 | 0.0131 | 25% |
| 200 | 0.0245 | 40% |
| 250 | 0.0464 | 66% |
| 300 | 0.0664 | 81% |
| 350 | 0.0783 | 86% |

From 150 to 300 walkers, the sway grows 5 times, and 4 in 5 walkers end up in step.

**Try it:** change the damping `zeta` (the bridge's dampers) and find how stiff it has to be before the crowd stops mattering.

## What it doesn't prove
The sizes are invented, so it can't say how many people it took on the real bridge. It shows that a loop like this can tip, in the spirit of Strogatz and colleagues' 2005 model, not their numbers. Nor can it say whether falling into step is the whole story.

## Sources
- Wikipedia, Millennium Bridge, London. [Link](https://en.wikipedia.org/wiki/Millennium_Bridge,_London)
