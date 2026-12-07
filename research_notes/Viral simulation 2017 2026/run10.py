"""Niche sweep: same real-world funnel as the law-firm runs (cold email + LinkedIn, no-shows, close rates, churn),
with each niche's researched price range, a competition multiplier on close rate (my judgment from the research),
and a cap on monthly outreach = reachable decision-makers / 12 (you can't email more unique prospects than exist)."""
import numpy as np
N = 20000
NICHES = {
 # name: (reachable decision-makers, price low/mode/high per month, close multiplier vs baseline, churn low/mode/high)
 "Senior living (independent communities)": (7000,  (900, 1200, 2000), 0.9, (.02, .04, .08)),
 "Private K-12 schools":                    (20800, (600, 900, 1200),  0.8, (.02, .04, .08)),
 "Wedding venues":                          (18000, (400, 600, 1500),  0.7, (.04, .08, .14)),
 "Vacation rental managers (homeowner leads)": (3000, (600, 1000, 2000), 0.8, (.03, .06, .10)),
 "Boat dealers":                            (3000,  (700, 1000, 1500), 0.6, (.03, .06, .10)),
 "RV dealers":                              (2000,  (800, 1100, 1500), 0.5, (.03, .06, .10)),
 "Funeral homes":                           (8000,  (250, 400, 1200),  0.6, (.02, .05, .10)),
 "Child care groups (5-30 sites)":          (2000,  (1000, 1600, 2500), 0.6, (.03, .06, .10)),
}
def sim(reach, price, cmult, churn, months, target_vol=4500, calls=True, cap=15, seed=1):
    rng = np.random.default_rng(seed); t = lambda a,b,c: rng.triangular(a,b,c,N)
    vol = min(target_vol, reach / 12)
    meet, li, show = t(.001,.0025,.01), t(.5,1.5,3), t(.65,.72,.8)
    close = t(.05,.10,.20) * cmult * (1.0 if calls else 0.5)
    ch, p = t(*churn), t(*price)
    c = np.zeros(N); pipe = np.zeros(N); out = {}
    for m in range(months):
        ramp = [0.25, 0.6][m] if m < 2 else 1.0
        held = rng.poisson((vol*meet + li) * ramp * show)
        won = rng.binomial(pipe.astype(int), close) if m else np.zeros(N)
        won = np.minimum(won, np.maximum(cap - c, 0))
        c = c - rng.binomial(c.astype(int), ch) + won; pipe = held
        out[m+1] = c * p
    return out
print(f"{'niche':46s} {'emails/mo':>9s} {'$10K@12mo':>10s} {'@24mo':>7s} {'median@24':>10s}")
for name, (reach, price, cm, churn) in NICHES.items():
    o = sim(reach, price, cm, churn, 24)
    print(f"{name:46s} {min(4500, reach/12):9.0f} {np.mean(o[12]>=1e4)*100:9.1f}% {np.mean(o[24]>=1e4)*100:6.1f}% {np.median(o[24]):10,.0f}")

# Combine the best niches into one service for 'high-value inquiry businesses' to reach 4,500 emails/month
print("\nCombined: senior living + private schools + wedding venues + vacation rental managers (4,500 emails/month)")
mix = [("Senior living (independent communities)", 580), ("Private K-12 schools", 1700), ("Wedding venues", 1500), ("Vacation rental managers (homeowner leads)", 250)]
for calls in (True, False):
    tot12 = np.zeros(N); tot24 = np.zeros(N)
    for i, (name, vol) in enumerate(mix):
        reach, price, cm, churn = NICHES[name]
        o = sim(vol * 12, price, cm, churn, 24, calls=calls, cap=15 * vol / 4030, seed=10 + i)
        tot12 += o[12]; tot24 += o[24]
    print(f"  {'with short calls' if calls else 'NO calls (email + video only)':32s} $10K@12mo {np.mean(tot12>=1e4)*100:5.1f}%   @24mo {np.mean(tot24>=1e4)*100:5.1f}%   median@24 ${np.median(tot24):,.0f}")
