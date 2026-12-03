"""Year-1 money for the 60% option: premium-niche AI intake agency, 4,500 prospects/month, short sales calls.
Same real-world funnel as run7; adds $2,000 setup fees, tool costs (~$250/mo) and per-client service costs (~$100/mo)."""
import numpy as np
N = 20000; rng = np.random.default_rng(1)
t = lambda a,b,c: rng.triangular(a,b,c,N)
meet, li, show = t(.001,.0025,.01), t(.5,1.5,3), t(.65,.72,.8)
close, churn, price = t(.05,.10,.20)*0.7, t(.025,.06,.116), t(1100,1400,1800)
c = np.zeros(N); pipe = np.zeros(N); revenue = np.zeros(N); setup = np.zeros(N); costs = np.zeros(N); mrr12 = None
for m in range(12):
    ramp = [0.25, 0.6][m] if m < 2 else 1.0
    held = rng.poisson((4500*meet + li)*ramp*show)
    won = rng.binomial(pipe.astype(int), close) if m else np.zeros(N)
    won = np.minimum(won, np.maximum(10-c, 0))
    c = c - rng.binomial(c.astype(int), churn) + won; pipe = held
    revenue += c*price; setup += won*2000; costs += 250 + c*100
mrr12 = c*price
total = revenue + setup; profit = total - costs - 125
q = lambda v: (np.percentile(v,10), np.median(v), np.percentile(v,90))
for name, v in (("Monthly fees collected", revenue), ("Setup fees", setup), ("Total money in", total), ("Costs", costs+125), ("Profit (before tax)", profit), ("Monthly income at month 12", mrr12)):
    lo, mid, hi = q(v); print(f"{name:28s} bad year ${lo:>8,.0f}   typical ${mid:>8,.0f}   good year ${hi:>8,.0f}")
print(f"Chance year-1 profit is over $50K: {np.mean(profit>50000)*100:.0f}%   over $100K: {np.mean(profit>100000)*100:.0f}%")
