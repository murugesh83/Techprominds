"""Realistic 24-month simulation of a new paid consumer app, calibrated to real base rates.

Calibration targets (RevenueCat State of Subscription Apps 2026, via secondary summaries):
  - ~17% of new apps reach $1K MRR within 2 years
  - ~4.6% reach $10K MRR within 2 years
Category anchor for trading-card scanners (Appaloma niche data, via search summaries):
  - ~100 apps in the niche, ~4 earning over $50K/month  -> ~4% reach $50K

Model, per run, per day:
  installs = marketing_reach * content_quality * daily_noise * viral_burst + word_of_mouth
  word_of_mouth = K * mean(installs over last 3 days)
  payers grow by installs * conversion, shrink by churn; MRR = payers * price * 0.85 (Apple 15%)
  content_quality is drawn once per run (lognormal): some teams find a TikTok format that works, most don't.
  A 'format found' event can happen in months 1-6 and multiplies reach (Umax took ~6 weeks to find one).
"""
import json, math, sys
import numpy as np

here = sys.argv[1]
N, D = 20000, 730

def sim(p, seed, scale=1.0, sigma=None):
    rng = np.random.default_rng(seed)
    sg = p["sigma"] if sigma is None else sigma
    quality = rng.lognormal(math.log(p["reach"] * scale), sg, N)
    conv = rng.beta(p["conv"] * 30, (1 - p["conv"]) * 30, N)
    K = np.clip(rng.normal(p["K"], p["K"] * 0.5, N), 0, 0.9)
    dch = 1 - (1 - p["churn"]) ** (1 / 30)
    # month (1-6) when a winning content format is found, if ever
    found_day = np.where(rng.random(N) < p["p_format"], rng.integers(14, 180, N), 10**9)
    payers = np.zeros(N); hist = np.zeros((N, 3)); sl = np.zeros(N); sm = np.ones(N)
    maxmrr = np.zeros(N); dl_total = np.zeros(N); best_month = np.zeros(N); month_dl = np.zeros(N)
    mrr_at = {}
    for d in range(D):
        start = rng.random(N) < p["spike"] / 7
        sl = np.where(start, 5, sl); sm = np.where(start, rng.lognormal(math.log(12), 0.9, N), sm)
        mult = np.where(sl > 0, sm, 1.0); sl = np.maximum(sl - 1, 0)
        boost = np.where(d >= found_day, p["format_mult"], 1.0)
        fatigue = 1.0 / (1 + d / p["fatigue_days"])          # audiences tire of the same videos
        inst = quality * boost * fatigue * rng.lognormal(0, 0.6, N) * mult + K * hist.mean(1)
        hist = np.roll(hist, 1, 1); hist[:, 0] = inst
        payers = payers * (1 - dch) + inst * conv
        mrr = payers * p["price"] * 0.85
        maxmrr = np.maximum(maxmrr, mrr)
        dl_total += inst; month_dl += inst
        if d % 30 == 29:
            best_month = np.maximum(best_month, month_dl); month_dl[:] = 0
        if d + 1 in (90, 180, 365, 730):
            mrr_at[d + 1] = mrr.copy()
    return dict(maxmrr=maxmrr, dl=dl_total, best_month=best_month, mrr_at=mrr_at)

GENERIC = dict(reach=10.0, sigma=1.3, conv=0.08, K=0.10, churn=0.25, spike=0.01, price=6.0,
               p_format=0.15, format_mult=4.0, fatigue_days=240)

# Calibrate reach and spread so a generic app matches RevenueCat's 17% / 4.6%
best = None
for sigma in (1.1, 1.3, 1.5, 1.7, 1.9):
    lo, hi = 0.05, 50.0
    for _ in range(14):
        mid = (lo + hi) / 2
        r = sim(GENERIC, 3, scale=mid / GENERIC["reach"], sigma=sigma)
        if np.mean(r["maxmrr"] >= 1000) > 0.17: hi = mid
        else: lo = mid
    reach = (lo + hi) / 2
    r = sim(GENERIC, 3, scale=reach / GENERIC["reach"], sigma=sigma)
    p1, p10 = np.mean(r["maxmrr"] >= 1000), np.mean(r["maxmrr"] >= 10000)
    err = abs(p10 - 0.046)
    print(f"sigma {sigma}: reach {reach:.2f}/day  P1k {p1:.3f}  P10k {p10:.3f}")
    if best is None or err < best[0]:
        best = (err, sigma, reach)
_, SIG, REACH = best
GENERIC.update(sigma=SIG, reach=REACH)
print("calibrated generic:", round(REACH, 2), "installs/day median, sigma", SIG)

# Card scanner: category evidence says buyers exist and pay (4 of ~100 apps > $50K/mo).
# Differences vs generic (our assumptions): better conversion (proven intent), lower churn (collection history),
# higher viral odds ("my card is worth $240" clips), price $6/mo. Reach scaled so P(>$50K) ~ 4% like the category.
CARD = dict(GENERIC, conv=0.10, churn=0.15, K=0.15, spike=0.03, p_format=0.20)
lo, hi = 0.2, 20.0
for _ in range(14):
    mid = (lo + hi) / 2
    r = sim(CARD, 5, scale=mid)
    if np.mean(r["maxmrr"] >= 50000) > 0.04: hi = mid
    else: lo = mid
CARD["reach"] = GENERIC["reach"] * (lo + hi) / 2
print("card reach multiplier vs generic:", round((lo + hi) / 2, 2))

res = {}
for name, p in (("Typical new paid app", GENERIC), ("Card value app", CARD)):
    r = sim(p, 2026)
    m = {str(k): {"p1k": float(np.mean(v >= 1000)), "p10k": float(np.mean(v >= 10000)), "p15k": float(np.mean(v >= 15000)),
                  "median": float(np.median(v)), "p90": float(np.percentile(v, 90)), "p99": float(np.percentile(v, 99))}
         for k, v in r["mrr_at"].items()}
    res[name] = {
        "params": {k: (round(v, 3) if isinstance(v, float) else v) for k, v in p.items()},
        "by_day": m,
        "ever_10k": float(np.mean(r["maxmrr"] >= 10000)), "ever_15k": float(np.mean(r["maxmrr"] >= 15000)),
        "ever_50k": float(np.mean(r["maxmrr"] >= 50000)),
        "viral_100k_month": float(np.mean(r["best_month"] >= 100000)),
        "viral_1m_month": float(np.mean(r["best_month"] >= 1_000_000)),
        "dl_median_2y": float(np.median(r["dl"])), "dl_p90_2y": float(np.percentile(r["dl"], 90)),
    }
json.dump(res, open(f"{here}/results3.json", "w"), indent=1)
for n, x in res.items():
    print("\n==", n)
    for k, v in x["by_day"].items():
        print(f" day {k:>3}: P$1K {v['p1k']*100:5.1f}%  P$10K {v['p10k']*100:5.2f}%  P$15K {v['p15k']*100:5.2f}%  median ${v['median']:.0f}  p90 ${v['p90']:.0f}  p99 ${v['p99']:.0f}")
    print(f" ever $10K {x['ever_10k']*100:.1f}%  ever $15K {x['ever_15k']*100:.1f}%  ever $50K {x['ever_50k']*100:.1f}%")
    print(f" viral: a month with 100K+ downloads {x['viral_100k_month']*100:.1f}%, 1M+ {x['viral_1m_month']*100:.2f}%")
    print(f" downloads over 2 years: median {x['dl_median_2y']:.0f}, top 10% {x['dl_p90_2y']:.0f}")
