"""Calibrated ad-funnel simulation. Same funnel as run13, plus three real-world effects, then one 'reality factor'
tuned so a typical new paid app has ~10% chance of $1K/month at 12 months (RevenueCat: ~17% EVER reach $1K, 2 years):
 - ads get more expensive as you spend more (CPM rises with monthly spend; creatives wear out)
 - paid-ad users convert worse than the benchmark apps' average users
 - organic installs are usually tiny for a brand-new app with no ratings."""
import numpy as np
N=20000; t=lambda r,a,b,c: r.triangular(a,b,c,N)

def run(reality, conv=(0.04,0.107,0.25), arppu=(4,6,10), churn=(.12,.18,.25), organic=(0,3,40), K=(.03,.10,.25), seed=1, months=12):
    rng=np.random.default_rng(seed)
    cpm, ctr, store = t(rng,6,10,16), t(rng,.006,.011,.019), t(rng,.20,.30,.40)
    cv, ar, ch, org, k = t(rng,*conv)*reality, t(rng,*arppu), t(rng,*churn), t(rng,*organic), t(rng,*K)
    payers=np.zeros(N); budget=np.full(N,1000.0); last=np.zeros(N); out={}
    for m in range(months):
        cpm_eff = cpm*(1+budget/5000)**0.5               # diminishing returns as spend grows
        paid = budget/cpm_eff*1000*ctr*store
        installs = (paid + org*30*rng.lognormal(0,0.5,N))*(1+k)
        payers = payers*(1-ch) + installs*cv
        rev = payers*ar; budget = 0.6*last; last = rev; out[m+1]=rev
    return out

lo,hi=0.05,1.0
for _ in range(16):
    mid=(lo+hi)/2
    if np.mean(run(mid)[12]>=1000)>0.10: hi=mid
    else: lo=mid
R=(lo+hi)/2
print(f"Reality factor (conversion vs benchmark apps): {R:.2f}\n")
rows=[("Typical paid daily app", {}),
      ("Strong app: top-quartile conversion, sticky", dict(conv=(.10,.20,.39), churn=(.08,.12,.18), organic=(0,8,80))),
      ("Card value app (collectors)", dict(conv=(.06,.10,.20), arppu=(4,6,9), churn=(.10,.15,.22), organic=(1,10,80), K=(.05,.15,.30))),
      ("Calorie / meal photo app (crowded)", dict(conv=(.03,.08,.18), arppu=(4,6,9), churn=(.15,.22,.30)))]
for name,kw in rows:
    o=run(R,**kw)
    print(f"{name:45s} P$1K@12 {np.mean(o[12]>=1e3)*100:5.1f}%  P$10K@12 {np.mean(o[12]>=1e4)*100:5.1f}%  median ${np.median(o[12]):,.0f}  top10% ${np.percentile(o[12],90):,.0f}")
o=run(R,months=24)
print(f"\nTypical app at 24 months: P$1K {np.mean(o[24]>=1e3)*100:.1f}%  P$10K {np.mean(o[24]>=1e4)*100:.1f}%  (RevenueCat: ~17% / ~4.6% ever)")
