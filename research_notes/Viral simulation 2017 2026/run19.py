"""Corrected version of run18 (fixes: capped lifetime free->paid; finite prospect pool per vertical;
cold-email trial signups recalibrated to Smartlead's typical 0.74% total reply rate -> ~0.1-0.6% sign up without a call;
cold-sourced trials convert below organic 18%). Adds a 2nd vertical when the first pool runs low."""
import numpy as np
N=20000
def t(r,a,b,c): return r.triangular(a,b,c,N)
def run(name, months=36, scale=False, wporg=False, annual=False, second=False, seed=21):
    r=np.random.default_rng(seed)
    V=t(r,4000,7000,10000); I=t(r,.001,.0025,.006); TP=t(r,.05,.10,.18); P=t(r,79,129,199)
    CH=t(r,.03,.05,.08)*(t(r,.55,.7,.85) if annual else 1)
    POOL=t(r,40000,80000,150000)                   # reachable firms in one vertical (each emailed once)
    SC=t(r,1.2,1.6,2.2)
    FREE=t(r,10,60,250); FC=t(r,.005,.012,.03)     # WP.org new free installs/mo; lifetime free->paid
    cust=np.zeros(N); prev=np.zeros(N); unconv=np.zeros(N); used=np.zeros(N); pool=POOL.copy(); res={}
    for m in range(months):
        ramp=[0.15,0.5][m] if m<2 else 1.0
        vol=np.minimum(V*ramp*(SC if (scale and m>=6) else 1), np.maximum(pool-used,0))
        if second and m>=6: pool=np.where(used>0.7*pool, POOL+POOL*t(r,.6,.9,1.1), pool) if m==6 else pool
        used+=vol
        trials=r.poisson(vol*I)
        won=r.binomial(prev.astype(int),TP) if m else np.zeros(N)
        if wporg and m>=3:
            unconv+=r.poisson(FREE*min(1,(m-2)/9))
            c=r.binomial(unconv.astype(int), FC/12); won=won+c
            unconv=unconv-c-r.binomial((unconv-c).astype(int),0.04)   # uninstall/abandon 4%/mo
        cust=cust-r.binomial(cust.astype(int),CH)+won; prev=trials
        res[m+1]=cust*P
    s=" ".join(f"@{k}: {np.mean(res[k]>=1e4)*100:4.1f}%" for k in (12,24,36))
    print(f"{name:46s} {s}   median@24 ${np.median(res[24]):>7,.0f}  @36 ${np.median(res[36]):>7,.0f}")
print("Chance of >= $10K/month (no calls; AI-written email) -- corrected")
run("1. Baseline (one vertical)")
run("2. + more inboxes after month 6", scale=True)
run("3. + free WordPress.org listing", wporg=True)
run("4. + annual plans", annual=True)
run("5. + 2nd vertical when 1st is 70% used", second=True)
run("6. All four", scale=True, wporg=True, annual=True, second=True)
