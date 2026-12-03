"""Search for any option with >=45% chance of $10K/month. Real-world parameters from earlier runs:
agency funnel (run5), Fiverr (run6), card app (run3, calibrated to RevenueCat), Mac rental (capped)."""
import numpy as np, json
N = 20000

def agency(months, price=(1100,1400,1800), close_mult=0.7, prospects=1500, cap=10, effort=1.0, seed=1):
    rng = np.random.default_rng(seed)
    t = lambda a,b,c: rng.triangular(a,b,c,N)
    meet, li, show = t(.001,.0025,.01), t(.5,1.5,3), t(.65,.72,.8)
    close, churn, p = t(.05,.10,.20)*close_mult, t(.025,.06,.116), t(*price)
    ramp = lambda m: [0.25,0.6][m] if m < 2 else 1.0
    c = np.zeros(N); pipe = np.zeros(N); out = {}
    for m in range(months):
        held = rng.poisson((prospects*meet + li)*ramp(m)*show*effort)
        won = rng.binomial(pipe.astype(int), close) if m else np.zeros(N)
        won = np.minimum(won, np.maximum(cap-c, 0))
        c = c - rng.binomial(c.astype(int), churn) + won; pipe = held
        out[m+1] = c*p
    return out

def fiverr(months, effort=1.0, seed=2):
    rng = np.random.default_rng(seed)
    skill = rng.lognormal(0,1.0,N); price = rng.triangular(350,500,700,N); rev = np.zeros(N); out = {}
    for m in range(1, months+1):
        ramp = 0.1 if m==1 else (0.3 if m==2 else np.minimum(1.0, 0.4+rev/25))
        o = np.minimum(rng.poisson(3.0*skill*ramp*effort), 30); rev += o; out[m] = o*price*0.8
    return out

def card(months):  # from calibrated 730-day run; beyond 24 months assume flat
    r = json.load(open("results3.json"))["Card value app"]["by_day"]
    d = {12: r["365"], 24: r["730"], 36: r["730"]}[months]
    return d["p10k"]

def p(v, x=10000): return float(np.mean(v >= x))
rows = []
for M in (12, 24, 36):
    a = agency(M)[M]; a_typ = agency(M, price=(600,850,1100), close_mult=1.0)[M]
    f = fiverr(M)[M]
    a_hi = agency(M, prospects=3000)[M]                       # double outreach volume (2 sending setups)
    rows += [
      (M, "Card value app (no calls)", card(M)),
      (M, "Fiverr gigs (text only)", p(f)),
      (M, "Mac rental (no calls)", 0.0),
      (M, "AI agency, typical firms (needs calls)", p(a_typ)),
      (M, "AI agency, premium niche (needs calls)", p(a)),
      (M, "AI agency, premium, 2x outreach volume (needs calls)", p(a_hi)),
      (M, "Combo: Fiverr + Mac rental + app (no calls)", None),
    ]
    # combo: half effort on Fiverr, Mac rental ~$700 profit, app chance treated as independent bonus
    fh = fiverr(M, effort=0.6, seed=9)[M] + 700
    combo = 1 - (1 - p(fh)) * (1 - card(M) * 0.6)
    rows[-1] = (M, "Combo: Fiverr + Mac rental + app (no calls)", combo)
print(f"{'option':58s} {'12 mo':>7s} {'24 mo':>7s} {'36 mo':>7s}")
names = [r[1] for r in rows[:7]]
for n in names:
    vals = [r[2] for r in rows if r[1] == n]
    print(f"{n:58s} " + " ".join(f"{v*100:6.1f}%" for v in vals))

print("\nNo-calls version of the agency: sales by email + recorded demo videos only (close rate assumed halved)")
for vol in (1500, 3000, 4500):
    vals = [p(agency(M, prospects=vol, close_mult=0.35)[M]) for M in (12, 24, 36)]
    print(f"  {vol} prospects/month: " + "  ".join(f"{M}mo {v*100:5.1f}%" for M, v in zip((12,24,36), vals)))
print("\nWith calls, by outreach volume:")
for vol in (1500, 3000, 4500):
    vals = [p(agency(M, prospects=vol)[M]) for M in (12, 24, 36)]
    print(f"  {vol} prospects/month: " + "  ".join(f"{M}mo {v*100:5.1f}%" for M, v in zip((12,24,36), vals)))
