"""Solo, fully online options: chance of $10K MRR at 3, 6 and 12 months. All rates are assumptions."""
import math, sys, json
import numpy as np
N = 20000
IDEAS = [
 # name, new paying clients/week (median, solo online outreach), K, price, monthly churn, solo capacity, sigma, start week
 ("AI automation agency for one niche (e.g. law firms)", 0.35, 0.05, 1500, 0.04, 12, 0.6, 3),
 ("Online video-editing retainers (coaches, podcasters)", 0.50, 0.08, 800, 0.07, 14, 0.6, 2),
 ("Card value app", None, None, None, None, None, None, None),
 ("Mac rental (11 iMacs)", 1.0, 0.05, 99, 0.10, 10, 0.5, 4),
]
def run(rate, K, price, churn, cap, sigma, start, days, seed):
    rng = np.random.default_rng(seed)
    skill = rng.lognormal(0, sigma, N); c = np.zeros(N); dch = 1-(1-churn)**(1/30); out = {}
    for d in range(days):
        if d >= start*7:
            new = rng.poisson(rate/7*skill) + rng.poisson(K/30*c)
            new = np.minimum(new, np.maximum(cap-c, 0))
            c = c - rng.binomial(c.astype(int), dch) + new
        if d+1 in (90,180,365): out[d+1] = c*price
    return out
card = json.load(open("results3.json"))["Card value app"]["by_day"]
print(f"{'option':55s} {'$10K@3mo':>9s} {'@6mo':>6s} {'@12mo':>6s} {'median@12mo':>12s} need")
rows = []
for name, rate, K, price, churn, cap, sigma, start in IDEAS:
    if rate is None:
        r = {k: (card[str(k)]["p10k"], card[str(k)]["median"]) for k in (90,180,365)}
        print(f"{name:55s} {r[90][0]*100:8.1f}% {r[180][0]*100:5.1f}% {r[365][0]*100:5.1f}% {r[365][1]:11.0f}   ~1,960")
        continue
    o = run(rate, K, price, churn, cap, sigma, start, 365, 11)
    print(f"{name:55s} {np.mean(o[90]>=1e4)*100:8.1f}% {np.mean(o[180]>=1e4)*100:5.1f}% {np.mean(o[365]>=1e4)*100:5.1f}% {np.median(o[365]):11.0f}   {math.ceil(1e4/price)}  (max solo ${cap*price:,})")
