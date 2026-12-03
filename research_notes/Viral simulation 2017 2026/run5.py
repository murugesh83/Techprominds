"""Real-world-grounded simulation of a solo AI intake agency for law firms (12 months, 20,000 runs).
Inputs come from realworld_sales_benchmarks.md and realworld_lawfirm_market.md (ranges low/typical/high)."""
import numpy as np, json, sys
N, M = 20000, 12
rng = np.random.default_rng(2026)

def tri(low, mode, high, n=N):  # triangular draw per run = our uncertainty about the true rate
    return rng.triangular(low, mode, high, n)

def run(name, price_lo, price_mode, price_hi, close_mult, prospects=1500):
    meet_rate = tri(0.10, 0.25, 1.00) / 100          # meetings booked per prospect (cold email)
    li_meet = tri(0.5, 1.5, 3.0)                      # LinkedIn meetings/month (100 invites/week cap)
    show = tri(0.65, 0.72, 0.80)                      # 20-35% no-shows
    close = tri(0.05, 0.10, 0.20) * close_mult        # held meeting -> paying client (proposal close ~20%, ~half get proposals)
    churn = tri(0.025, 0.06, 0.116)                   # monthly churn, 40-month to 8.6-month lifetimes
    price = tri(price_lo, price_mode, price_hi)       # realized monthly price
    cap = 10                                          # solo capacity 8-10 clients
    ramp = [0.25, 0.6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]  # inbox warm-up + building a list in month 1-2
    lag = 1                                           # ~30-60 day sales cycle: deals close a month after the meeting
    clients = np.zeros(N); pipeline = np.zeros(N); out = {}; setup_cash = np.zeros(N)
    for m in range(M):
        held = rng.poisson((prospects * ramp[m] * meet_rate + li_meet * ramp[m]) * show)
        won = rng.binomial(pipeline.astype(int), close) if m >= lag else np.zeros(N)
        won = np.minimum(won, np.maximum(cap - clients, 0))
        lost = rng.binomial(clients.astype(int), churn)
        clients = clients - lost + won
        setup_cash += won * 2000
        pipeline = held
        out[m + 1] = clients * price
    res = {"name": name}
    for k in (3, 6, 12):
        v = out[k]
        res[k] = dict(p5k=float(np.mean(v >= 5000)), p10k=float(np.mean(v >= 10000)), p15k=float(np.mean(v >= 15000)),
                      median=float(np.median(v)), p90=float(np.percentile(v, 90)))
    res["clients12_median"] = float(np.median(out[12] / price)); res["setup_cash_median"] = float(np.median(setup_cash))
    res["max_possible"] = cap * price_hi
    return res

A = run("Typical small law firms (realized ~$750-1,000/mo)", 600, 850, 1100, 1.0)
B = run("Premium niche: injury/criminal/immigration ($1,200-1,800/mo)", 1100, 1400, 1800, 0.7)
for r in (A, B):
    print("\n==", r["name"], f"| max possible solo ~${r['max_possible']:,.0f}/mo")
    for k in (3, 6, 12):
        x = r[k]
        print(f" month {k:2d}: P$5K {x['p5k']*100:5.1f}%  P$10K {x['p10k']*100:5.1f}%  P$15K {x['p15k']*100:5.1f}%  median ${x['median']:,.0f}  top10% ${x['p90']:,.0f}")
    print(f" clients at month 12 (median) {r['clients12_median']:.1f}; one-off setup fees collected (median) ${r['setup_cash_median']:,.0f}")
json.dump([A, B], open("results5.json", "w"), indent=1)
