"""Personalized-demo outreach for a done-for-you AI front desk (chat + intake), no calls, AI-written emails and replies.
Calibration: ~1 client per ~4,000 cold prospects WITH calls (earlier sales research); no-call penalty x0.4-0.7 (my assumption);
personalized demo/video lift 2-4x vendor-reported (Sendspark, FirstSales/Loom, Vidyard) -> discounted to 1.2-3x.
Market: ~181K dental offices (IBISWorld), ~157K law firms and ~107K HVAC/plumbing (VerticalIQ) -> pool not binding at this volume.
Send limit 20-30/inbox/day (Instantly, SmartReach): 6-12K/month = ~10-20 inboxes."""
import numpy as np
N=20000
def t(r,a,b,c): return r.triangular(a,b,c,N)
def run(name, price, lift=(1.2,2.0,3.0), setup=0, cap=150, months=36, wporg=False, seed=31):
    r=np.random.default_rng(seed)
    V=t(r,6000,9000,12000); base=t(r,1/6000,1/4000,1/2500); nc=t(r,.4,.55,.7); L=t(r,*lift)
    p=base*nc*L; P=t(r,*price); CH=t(r,.03,.05,.07)
    FREE=t(r,10,60,250); FC=t(r,.005,.012,.03); unconv=np.zeros(N)
    cust=np.zeros(N); res={}
    for m in range(months):
        ramp=[0.15,0.5][m] if m<2 else 1.0
        won=r.poisson(V*ramp*p) if m else np.zeros(N)
        if wporg and m>=3:
            unconv+=r.poisson(FREE*min(1,(m-2)/9)); c=r.binomial(unconv.astype(int),FC/12)
            unconv=unconv-c-r.binomial((unconv-c).astype(int),.04); won=won+c
        won=np.minimum(won,np.maximum(cap-cust,0))
        cust=cust-r.binomial(cust.astype(int),CH)+won
        res[m+1]=cust*P+won*setup
    s=" ".join(f"@{k}: {np.mean(res[k]>=1e4)*100:4.1f}%" for k in (12,18,24,36))
    print(f"{name:52s} {s}  median@24 ${np.median(res[24]):>7,.0f}")
print("Chance of >= $10K/month -- done-for-you AI front desk, no calls\n")
run("A. $129/mo, no personalized demo", (79,129,199), lift=(1,1,1.0001))
run("B. $129/mo + personalized demo per prospect", (79,129,199))
run("C. $297/mo + personalized demo", (199,297,399))
run("D. $297/mo + demo + $300 setup fee", (199,297,399), setup=300)
run("E. D + free WordPress.org listing", (199,297,399), setup=300, wporg=True)
run("F. E but demo lift only 1.0-1.5x (pessimistic)", (199,297,399), lift=(1,1.2,1.5), setup=300, wporg=True)
