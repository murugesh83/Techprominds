"""Compare daily-use consumer app ideas with the calibrated viral model from run3
(generic app calibrated to RevenueCat: ~17% reach $1K within 2 years; reach 3.19 installs/day median, spread 1.9).
Per-idea differences are my assumptions from earlier research (audience size, conversion, price, churn, sharing)."""
import math, numpy as np
from importlib.machinery import SourceFileLoader
N, D = 20000, 365
def sim(p, seed):
    rng = np.random.default_rng(seed)
    q = rng.lognormal(math.log(p["reach"]), 1.9, N); conv = rng.beta(p["conv"]*30, (1-p["conv"])*30, N)
    K = np.clip(rng.normal(p["K"], p["K"]*.5, N), 0, .9); dch = 1-(1-p["churn"])**(1/30)
    found = np.where(rng.random(N) < p["p_format"], rng.integers(14,180,N), 10**9)
    pay = np.zeros(N); hist = np.zeros((N,3)); sl = np.zeros(N); sm = np.ones(N)
    for d in range(D):
        s = rng.random(N) < p["spike"]/7; sl = np.where(s,5,sl); sm = np.where(s, rng.lognormal(math.log(12),.9,N), sm)
        mult = np.where(sl>0, sm, 1.); sl = np.maximum(sl-1, 0)
        inst = q*np.where(d>=found, 4., 1.)/(1+d/240)*rng.lognormal(0,.6,N)*mult + K*hist.mean(1)
        hist = np.roll(hist,1,1); hist[:,0] = inst; pay = pay*(1-dch) + inst*conv
    return pay*p["price"]*.85
base = dict(reach=3.19, conv=.08, K=.10, churn=.25, spike=.01, price=6.0, p_format=.15)
ideas = {
 "Typical new paid app (calibrated)": {},
 "Card value app": dict(reach=3.19*3.47, conv=.10, churn=.15, K=.15, spike=.03, p_format=.20),
 "Reseller 'flip' scanner (thrift -> profit)": dict(reach=3.19*2.5, conv=.07, price=12.0, churn=.12, K=.15, spike=.03, p_format=.25),
 "Scan-anything 'what's it worth' (casual)": dict(reach=3.19*5, conv=.03, price=5.0, churn=.30, K=.20, spike=.05, p_format=.25),
 "Fridge photo -> dinner + grocery list": dict(reach=3.19*2.5, conv=.05, price=6.0, churn=.20, K=.10, spike=.02, p_format=.15),
}
print(f"{'idea':45s} {'P$1K':>6s} {'P$7K':>6s} {'P$10K':>6s} {'median':>8s} {'top10%':>8s}   (12 months)")
for i,(n,kw) in enumerate(ideas.items()):
    v = sim(dict(base, **kw), 40+i)
    print(f"{n:45s} {np.mean(v>=1e3)*100:5.1f}% {np.mean(v>=7e3)*100:5.1f}% {np.mean(v>=1e4)*100:5.1f}% {np.median(v):8,.0f} {np.percentile(v,90):8,.0f}")
