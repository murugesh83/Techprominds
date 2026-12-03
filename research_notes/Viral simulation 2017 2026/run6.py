"""Fiverr text-only gig business, 12 months, 20,000 runs. Anchors (search summaries, unverified where noted):
- 3.1M active buyers x $342/yr (Fiverr FY2025) over ~380K active sellers -> average ~$230/month gross per seller (heavily skewed).
- New sellers: near-zero orders for the first 4-8 weeks (review site claim).
- Fiverr keeps 20%. Assumed: AI/dev gigs average $350-700/order; orders grow as reviews accumulate; capacity ~30 orders/month."""
import numpy as np
N = 20000; rng = np.random.default_rng(7)
skill = rng.lognormal(0, 1.0, N)               # how well gigs rank/convert: most sellers stay small
price = rng.triangular(350, 500, 700, N)
mature = 3.0 * skill                            # orders/month once established (median 3)
out = {}
reviews = np.zeros(N)
for m in range(1, 13):
    ramp = 0.1 if m == 1 else (0.3 if m == 2 else np.minimum(1.0, 0.4 + reviews / 25))
    orders = np.minimum(rng.poisson(mature * ramp), 30)
    reviews += orders
    out[m] = orders * price * 0.8
for m in (3, 6, 12):
    v = out[m]
    print(f"month {m:2d}: median ${np.median(v):,.0f}  top10% ${np.percentile(v,90):,.0f}  top1% ${np.percentile(v,99):,.0f}  P$2K {np.mean(v>=2000)*100:4.1f}%  P$5K {np.mean(v>=5000)*100:4.1f}%  P$10K {np.mean(v>=10000)*100:4.1f}%")
print("year-1 total take-home: median $%.0f, top10%% $%.0f" % (np.median(sum(out.values())), np.percentile(sum(out.values()), 90)))
