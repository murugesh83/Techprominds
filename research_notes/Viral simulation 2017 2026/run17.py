"""No-calls businesses sold with AI-written cold email (no live calls). 20,000 runs, 12 and 24 months.
Benchmarks: positive reply ~0.2-1.0% of prospects (earlier sales research); opt-in no-card trial->paid ~8-18%
(First Page Sage 2025 ~18.2%, ChartMogul median 8%); SMB SaaS monthly churn ~3-7%.
Assumptions (mine): AI email volume 4,000-12,000 prospects/month after 2 months of inbox warm-up
(needs ~10-20 inboxes; deliverability limits), solo support capacity, per-idea interest rates and prices."""
import numpy as np
N=20000
def t(r,a,b,c): return r.triangular(a,b,c,N)
def saas(name, interest, trialpaid, price, churn, cap=300, vol=(4000,8000,12000), months=24, seed=1, onetime=None):
    r=np.random.default_rng(seed)
    V,I,TP,P,CH = t(r,*vol), t(r,*interest), t(r,*trialpaid), t(r,*price), t(r,*churn)
    cust=np.zeros(N); trials_prev=np.zeros(N); out={}
    for m in range(months):
        ramp=[0.15,0.5][m] if m<2 else 1.0
        trials=r.poisson(V*ramp*I)
        won=r.binomial(trials_prev.astype(int), TP) if m else np.zeros(N)   # 14-30 day trials
        won=np.minimum(won, np.maximum(cap-cust,0))
        cust=cust-r.binomial(cust.astype(int),CH)+won; trials_prev=trials
        mrr=cust*P
        if onetime: mrr = mrr + won*onetime/1.0 * 0  # recurring only below; one-time handled separately
        out[m+1]=mrr
    a,b=out[12],out[24]
    print(f"{name:58s} $10K@12 {np.mean(a>=1e4)*100:5.1f}%  @24 {np.mean(b>=1e4)*100:5.1f}%  median@24 ${np.median(b):,.0f}")
    return out
def onetime(name, buy, price, attach, care, vol=(4000,8000,12000), months=24, seed=2):
    r=np.random.default_rng(seed)
    V,B,P,A,C = t(r,*vol), t(r,*buy), t(r,*price), t(r,*attach), t(r,*care)
    carecust=np.zeros(N); out={}
    for m in range(months):
        ramp=[0.15,0.5][m] if m<2 else 1.0
        sales=r.poisson(V*ramp*B)
        carecust=carecust*0.95 + r.binomial(sales, A)
        out[m+1]=sales*P + carecust*C
    a,b=out[12],out[24]
    print(f"{name:58s} $10K@12 {np.mean(a>=1e4)*100:5.1f}%  @24 {np.mean(b>=1e4)*100:5.1f}%  median@24 ${np.median(b):,.0f}")

print("A/B/F use AI cold email, no calls.\n")
saas("A. Self-serve AI intake assistant (any small business)", (.001,.0035,.008), (.05,.12,.20), (49,99,149), (.03,.05,.07))
saas("A2. Same, but one vertical with a tailored version",      (.002,.005,.010), (.06,.14,.22), (79,129,199), (.025,.045,.07))
onetime("B. One-time 'AI chat installed in 48h' + care plan",    (.0002,.0006,.0015), (299,499,799), (.2,.35,.5), (39,59,99))
saas("F. Niche lead-data feed (e.g., new businesses/homeowners)",(.002,.005,.010), (.08,.15,.25), (49,99,199), (.05,.08,.12))
print("\nCombine A2 + F (two products, same email engine; volume split):")
r1=saas("  A2 half volume", (.002,.005,.010), (.06,.14,.22), (79,129,199), (.025,.045,.07), vol=(2000,4000,6000), seed=7)
r2=saas("  F half volume",  (.002,.005,.010), (.08,.15,.25), (49,99,199), (.05,.08,.12), vol=(2000,4000,6000), seed=8)
for k in (12,24):
    tot=r1[k]+r2[k]; print(f"  combined: $10K@{k} {np.mean(tot>=1e4)*100:5.1f}%  median ${np.median(tot):,.0f}")
