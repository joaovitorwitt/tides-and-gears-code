# 45 Minutes, $460 Million (Knight Capital)

On 1 August 2012, Knight Capital's order router received 212 small customer orders and, in about 45 minutes, sent millions of orders into the market: over 4 million executions in 154 stocks, more than 397 million shares. Knight lost more than $460 million. The SEC's order on the case explains why: an old feature called Power Peg, unused since 2003, was still on the servers; in 2005 its counter of filled shares had been moved out of its reach; in 2012 a flag that used to switch it on was reused for new code, and one of eight servers never got the new code.

```
python knight.py
```

No packages needed. It writes `results.json` in a moment.

## 1. A toy router
A loop sends child orders of 100 shares to fill a parent order of 500 shares; every child order fills in full. This is my code, not Knight's: only the logic comes from the SEC's order. The sizes and the cap are invented.

| Version | Child orders sent | Shares filled |
| --- | --- | --- |
| Counter inside the loop (before 2005) | 5 | 500 |
| Counter moved out of the loop's reach (after 2005) | 10,000 (stopped only by my cap) | 1,000,000 |
| Counter moved, plus a check that compares orders out with orders in | 5 | 500 |

Eight servers, the new code on seven: one runs away. Remove the new code from all eight, as Knight did while trying to fix it: all eight run away.

**Try it:** change the cap, or move the `filled_seen` line back into the loop.

## 2. The SEC's numbers, spread evenly over 45 minutes
| | |
| --- | --- |
| Executions per second | about 1,481 |
| Shares per execution | about 99.2 |
| Executions per parent order | about 18,868 |
| Positions (net long $3.5 billion + net short $3.15 billion), per second | about $2.46 million |
| Time to $2 million of positions (one account's limit) | 0.81 s |
| Time to an automatic stop at $10 million / $100 million / $1 billion | 4.1 s / 40.6 s / 406 s |

The order gives no number for a firm-wide stop; these are only what such stops would mean at the average pace.

## What it doesn't prove
The toy isn't Knight's code. The rates are averages: the order doesn't say how fast the orders went minute by minute. Nothing here says how prices moved or how the loss built up. Every fact about that morning is from the SEC's order, which Knight settled without admitting or denying the findings.

## Source
- U.S. Securities and Exchange Commission, *In the Matter of Knight Capital Americas LLC*, Release No. 34-70694, 16 October 2013. [PDF](https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf)
