"""run21: price-adjusted WP.org conversion. Personalized-demo outreach for a done-for-you AI front desk (chat + intake), no calls, AI-written emails and replies.
Calibration: ~1 client per ~4,000 cold prospects WITH calls (earlier sales research); no-call penalty x0.4-0.7 (my assumption);
personalized demo/video lift 2-4x vendor-reported (Sendspark, FirstSales/Loom, Vidyard) -> discounted to 1.2-3x.
Market: ~181K dental offices (IBISWorld), ~157K law firms and ~107K HVAC/plumbing (VerticalIQ) -> pool not binding at this volume.
Send limit 20-30/inbox/day (Instantly, SmartReach): 6-12K/month = ~10-20 inboxes."""
import numpy as np
N=20000
def t(r,a,b,c): return r.triangular(a,b,c,N)
def run(name, price, lift=(1.2,2.0,3.0), setup=0, cap=150, months=36, wporg=False, fc=(.005,.012,.03), seed=31):
    r=np.random.default_rng(seed)
    V=t(r,6000,9000,12000); base=t(r,1/6000,1/4000,1/2500); nc=t(r,.4,.55,.7); L=t(r,*lift)
    p=base*nc*L; P=t(r,*price); CH=t(r,.03,.05,.07)
    FREE=t(r,10,60,250); FC=t(r,*fc); unconv=np.zeros(N)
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
print("Re-check with free->paid scaled down for a $297/mo price")
for nm,kw in [("E2. D + WP.org, free->paid 0.2-1% (price-adjusted)",dict(fc=(.002,.004,.01))),
              ("F2. E2 with pessimistic demo lift 1.0-1.5x",dict(fc=(.002,.004,.01),lift=(1,1.2,1.5))),
              ("G. E2 with $397/mo tier, churn same",dict(fc=(.002,.004,.01))),]:
    price=(299,397,499) if nm.startswith("G") else (199,297,399)
    run(nm,price,setup=300,wporg=True,**kw)
