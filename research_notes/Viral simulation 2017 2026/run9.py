"""Conservative 'realistic' 2027 for the law-firm intake agency. Changes vs run8 (all assumptions):
- first-time seller with no track record: close rate x0.7 on top of the premium-niche x0.7
- price: mix of firms paying $600-1,800 (mode $1,100) instead of $1,100-1,800
- volume: 2,000-4,500 emails/month (mode 3,000): some weeks get skipped, deliverability issues
- 15% chance the founder stops sending for 2+ months at some point (burnout, life)
- plus 3-5 solo one-time setups at ~$1,000-1,500"""
import numpy as np
N=20000; rng=np.random.default_rng(3)
t=lambda a,b,c: rng.triangular(a,b,c,N)
meet,li,show=t(.001,.0025,.01),t(.5,1.5,3),t(.65,.72,.8)
close=t(.05,.10,.20)*0.7*0.7; churn=t(.025,.06,.116); price=t(600,1100,1800); vol=t(2000,3000,4500)
pause_start=np.where(rng.random(N)<0.15, rng.integers(2,10,N), 99)
c=np.zeros(N); pipe=np.zeros(N); money=np.zeros(N); costs=np.zeros(N)
for m in range(13):                      # m=0 Dec 2026, 1..12 = 2027
    ramp=[0.25,0.6][m] if m<2 else 1.0
    active=~((m>=pause_start)&(m<pause_start+2))
    held=rng.poisson((vol*meet+li)*ramp*show*active)
    won=rng.binomial(pipe.astype(int),close) if m else np.zeros(N)
    won=np.minimum(won,np.maximum(10-c,0))
    c=c-rng.binomial(c.astype(int),churn)+won; pipe=held
    if m>=1: money+=c*price+won*2000; costs+=250+c*100
solo=rng.integers(2,6,N)*rng.triangular(800,1200,1500,N)
profit=money+solo-costs
q=lambda v:(np.percentile(v,10),np.median(v),np.percentile(v,90))
a,b,d=q(profit); print(f"2027 profit before tax: bad ${a:,.0f}  typical ${b:,.0f}  good ${d:,.0f}")
a,b,d=q(c*price); print(f"Monthly income Dec 2027: bad ${a:,.0f}  typical ${b:,.0f}  good ${d:,.0f}")
print(f"P(monthly >= $10K by Dec 2027): {np.mean(c*price>=10000)*100:.0f}%   P(2027 profit > $50K): {np.mean(profit>50000)*100:.0f}%  P(<$20K): {np.mean(profit<20000)*100:.0f}%")
print(f"Clients in Dec 2027 (median): {np.median(c):.0f}")
