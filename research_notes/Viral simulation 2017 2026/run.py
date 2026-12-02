"""Backtest the success pattern on 2017-2026 cases, then Monte Carlo the candidate apps."""
import csv, json, math, sys
import numpy as np

here = sys.argv[1]
FEATS = ["repeat", "instant", "charges", "nosubsidy", "notadjacent", "lowtrust", "stored", "organizer", "nohardware"]
LABELS = {
    "repeat": "Job repeats on its own",
    "instant": "Value in the first minute",
    "charges": "Charges users early",
    "nosubsidy": "No subsidy (not selling below cost)",
    "notadjacent": "Not a feature a bigger app can add",
    "lowtrust": "No trust bomb (fraud, minors, unverifiable)",
    "stored": "Stores history or data people keep",
    "organizer": "One person brings many (network)",
    "nohardware": "No hardware or heavy capital",
}

rows = list(csv.DictReader(open(f"{here}/cases.csv")))
X = np.array([[int(r[f]) for f in FEATS] for r in rows], float)
y = np.array([int(r["outcome"]) for r in rows], float)
names = [r["name"] for r in rows]

def fit(X, y, lam=1.0, iters=4000, lr=0.1):
    Xb = np.hstack([np.ones((len(X), 1)), X])
    w = np.zeros(Xb.shape[1])
    for _ in range(iters):
        p = 1 / (1 + np.exp(-Xb @ w))
        g = Xb.T @ (p - y) / len(y)
        g[1:] += lam * w[1:] / len(y)
        w -= lr * g * 10
    return w

def predict(w, X):
    Xb = np.hstack([np.ones((len(X), 1)), X])
    return 1 / (1 + np.exp(-Xb @ w))

def auc(scores, y):
    pos = scores[y == 1]; neg = scores[y == 0]
    s = 0.0
    for a in pos:
        s += np.sum(a > neg) + 0.5 * np.sum(a == neg)
    return s / (len(pos) * len(neg))

# simple sum score
sumscore = X.sum(1)
auc_sum = auc(sumscore, y)
# leave-one-out logistic regression
loo = np.zeros(len(y))
for i in range(len(y)):
    m = np.ones(len(y), bool); m[i] = False
    w = fit(X[m], y[m])
    loo[i] = predict(w, X[i:i+1])[0]
auc_loo = auc(loo, y)
acc_loo = float(np.mean((loo >= 0.5) == (y == 1)))
w_all = fit(X, y)

# threshold on sum score
best = None
for t in range(0, 10):
    acc = float(np.mean((sumscore >= t) == (y == 1)))
    if best is None or acc > best[1]:
        best = (t, acc)

feat_stats = []
for j, f in enumerate(FEATS):
    feat_stats.append({
        "key": f, "label": LABELS[f],
        "winners": float(X[y == 1, j].mean()), "losers": float(X[y == 0, j].mean()),
    })

misses = [names[i] for i in range(len(y)) if (loo[i] >= 0.5) != (y[i] == 1)]

# candidates (my scoring, same features)
cands = {
    "Card scanner (collection value)": [1,1,1,1,0,1,1,0,1],
    "Driver Net (gig earnings, Mexico)": [1,1,1,1,1,1,1,1,1],
    "Get Paid (invoice nudges)": [1,1,1,1,0,1,1,0,1],
    "I'm OK (daily check-in)": [1,1,1,1,0,0,0,1,1],
    "Room Reset (tidy plan)": [0,1,1,1,0,1,0,0,1],
}
cand_out = []
for n, v in cands.items():
    v = np.array([v], float)
    cand_out.append({"name": n, "score": int(v.sum()), "prob": float(predict(w_all, v)[0])})

# Monte Carlo: 90 days, assumption-driven
rng = np.random.default_rng(2026)
apps = {
    # base installs/day, K (organic per install), mean conversion, price $/mo, monthly churn, weekly spike prob, guaranteed installs/day
    "Typical new app (baseline)":       dict(base=15, K=0.10, conv=0.06, price=6.0, churn=0.25, spike=0.02, sure=0.0),
    "Card scanner (collection value)":  dict(base=40, K=0.15, conv=0.09, price=6.0, churn=0.15, spike=0.05, sure=0.0),
    "Driver Net (gig earnings, Mexico)":dict(base=25, K=0.30, conv=0.05, price=2.5, churn=0.18, spike=0.03, sure=0.0),
    "Get Paid (invoice nudges)":        dict(base=6,  K=0.05, conv=0.12, price=15.0, churn=0.08, spike=0.01, sure=0.5),
    "I'm OK (daily check-in)":          dict(base=30, K=0.25, conv=0.05, price=3.0, churn=0.22, spike=0.05, sure=0.0),
    "Room Reset (tidy plan)":           dict(base=35, K=0.12, conv=0.04, price=5.0, churn=0.40, spike=0.04, sure=0.0),
}
N, D = 10000, 90

def simulate(p, scale, seed):
    rng = np.random.default_rng(seed)
    quality = rng.lognormal(math.log(p["base"] * scale), 1.0, N)
    conv = rng.beta(p["conv"] * 20, (1 - p["conv"]) * 20, N)
    daily_churn = 1 - (1 - p["churn"]) ** (1 / 30)
    payers = np.zeros(N); hist = np.zeros((N, 3)); spike_left = np.zeros(N); spike_mult = np.ones(N)
    for d in range(D):
        start = rng.random(N) < p["spike"] / 7
        spike_left = np.where(start, 5, spike_left)
        spike_mult = np.where(start, rng.lognormal(math.log(15), 0.8, N), spike_mult)
        mult = np.where(spike_left > 0, spike_mult, 1.0)
        spike_left = np.maximum(spike_left - 1, 0)
        installs = quality * rng.lognormal(0, 0.5, N) * mult + p["K"] * hist.mean(1) + p["sure"]
        hist = np.roll(hist, 1, axis=1); hist[:, 0] = installs
        payers = payers * (1 - daily_churn) + installs * conv
    return payers * p["price"] * 0.85

# Calibrate: scale everyone's install volume so the typical new app has a ~5% chance of
# $1K MRR by day 90 (RevenueCat: ~17% of new apps EVER reach $1K, within 2 years).
lo, hi = 0.01, 2.0
for _ in range(18):
    mid = (lo + hi) / 2
    if np.mean(simulate(apps["Typical new app (baseline)"], mid, 7) >= 1000) > 0.05: hi = mid
    else: lo = mid
SCALE = (lo + hi) / 2
print("calibration scale", round(SCALE, 3))

mc = []
for name, p in apps.items():
    mrr = simulate(p, SCALE, 2026)
    mc.append({
        "name": name, **p, "base_cal": p["base"] * SCALE,
        "p1k": float(np.mean(mrr >= 1000)), "p10k": float(np.mean(mrr >= 10000)),
        "median": float(np.median(mrr)), "p90": float(np.percentile(mrr, 90)),
    })

if False:
    quality = rng.lognormal(math.log(p["base"]), 1.0, N)          # unused legacy block
    conv = rng.beta(p["conv"] * 20, (1 - p["conv"]) * 20, N)       # run-level conversion
    daily_churn = 1 - (1 - p["churn"]) ** (1 / 30)
    payers = np.zeros(N); hist = np.zeros((N, 3)); spike_left = np.zeros(N); spike_mult = np.ones(N)
    for d in range(D):
        start = rng.random(N) < p["spike"] / 7
        spike_left = np.where(start, 5, spike_left)
        spike_mult = np.where(start, rng.lognormal(math.log(15), 0.8, N), spike_mult)
        mult = np.where(spike_left > 0, spike_mult, 1.0)
        spike_left = np.maximum(spike_left - 1, 0)
        paid = quality * rng.lognormal(0, 0.5, N) * mult
        organic = p["K"] * hist.mean(1)
        installs = paid + organic + p["sure"]
        hist = np.roll(hist, 1, axis=1); hist[:, 0] = installs
        payers = payers * (1 - daily_churn) + installs * conv
    mrr = payers * p["price"] * 0.85
    mc.append({
        "name": name, **p,
        "p1k": float(np.mean(mrr >= 1000)), "p10k": float(np.mean(mrr >= 10000)),
        "median": float(np.median(mrr)), "p90": float(np.percentile(mrr, 90)),
    })

out = {
    "n": len(y), "n_win": int(y.sum()), "n_loss": int(len(y) - y.sum()),
    "auc_sum": auc_sum, "auc_loo": auc_loo, "acc_loo": acc_loo,
    "best_threshold": best[0], "best_threshold_acc": best[1],
    "features": feat_stats, "misses": misses,
    "cases": [{"name": names[i], "score": int(sumscore[i]), "win": int(y[i])} for i in range(len(y))],
    "candidates": cand_out, "montecarlo": mc,
}
json.dump(out, open(f"{here}/results.json", "w"), indent=1)
print(json.dumps({k: out[k] for k in ["n","n_win","n_loss","auc_sum","auc_loo","acc_loo","best_threshold","best_threshold_acc","misses"]}, indent=1))
for f in feat_stats: print(f"{f['label']:45s} win {f['winners']:.2f} loss {f['losers']:.2f}")
for c in cand_out: print(c)
for m in mc: print(f"{m['name']:36s} P>=1k {m['p1k']:.2f} P>=10k {m['p10k']:.3f} median ${m['median']:.0f} p90 ${m['p90']:.0f}")
