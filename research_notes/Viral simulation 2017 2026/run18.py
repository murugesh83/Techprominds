"""Push the best no-call idea (A2: one-vertical AI intake assistant, self-serve trial, AI-written cold email) toward 70%.
New benchmarks: safe send 20-30 cold emails/inbox/day (Instantly, SmartReach, Expandi); typical reply 0.74% (Smartlead)
to 3.4% (Instantly) of which a minority are positive; WordPress freemium free->paid ~1-2%, up to 3.6% (Freemius, WPMUDEV).
Levers tested: more inboxes after month 6, free WordPress.org listing (inbound), annual plans (lower churn), 36 months."""
import numpy as np
N=20000
def t(r,a,b,c): return r.triangular(a,b,c,N)
def run(name, months=36, scale=False, wporg=False, annual=False, seed=11):
    r=np.random.default_rng(seed)
    V=t(r,4000,8000,12000); I=t(r,.002,.005,.010); TP=t(r,.06,.14,.22); P=t(r,79,129,199)
    CH=t(r,.025,.045,.07)*(t(r,.55,.7,.85) if annual else 1)
    SC=t(r,1.3,1.8,2.5)                       # inbox scale-up factor after month 6 (some lose deliverability)
    FREE=t(r,20,120,400); FC=t(r,.008,.015,.036)  # WP.org new free installs/month (after month 3), lifetime free->paid
    cust=np.zeros(N); prev=np.zeros(N); free=np.zeros(N); res={}
    for m in range(months):
        ramp=[0.15,0.5][m] if m<2 else 1.0
        vol=V*ramp*(SC if (scale and m>=6) else 1)
        trials=r.poisson(vol*I)
        won=r.binomial(prev.astype(int),TP) if m else np.zeros(N)
        if wporg and m>=3:
            free+=r.poisson(FREE*min(1,(m-2)/6))          # directory ranking builds slowly
            won=won+r.binomial(free.astype(int), FC/12)    # spread lifetime conversion over ~a year
        cust=cust-r.binomial(cust.astype(int),CH)+won; prev=trials
        res[m+1]=cust*P
    s=" ".join(f"@{k}: {np.mean(res[k]>=1e4)*100:4.1f}%" for k in (12,24,36))
    print(f"{name:44s} {s}   median@24 ${np.median(res[24]):>7,.0f}  @36 ${np.median(res[36]):>7,.0f}")
print("Chance of >= $10K/month (no calls; AI-written email)")
run("1. Baseline A2")
run("2. + more inboxes after month 6", scale=True)
run("3. + free WordPress.org listing", wporg=True)
run("4. + annual plans (lower churn)", annual=True)
run("5. All three", scale=True, wporg=True, annual=True)
