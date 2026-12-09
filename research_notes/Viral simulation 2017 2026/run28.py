"""run28 (corrected run27): CPI elasticity 0.6; per-app keyword-volume cap (median $1.5K/mo spend); test read noise log-sd 0.6;
Apple pays ~1-2 months after sale (2-month cash lag); revenue/install median $2.0.
run27: app studio that buys downloads with Apple Search Ads (no videos; ads show the App Store page). Longer horizon allowed.
Benchmarks: RevenueCat 2026 hard-paywall download->paid median 10.7% (top decile 38.7%), revenue per install by day 60 median $3.09
(hard paywall); Apple Ads US cost per install ~$2.5 (Adapty) to $4.63 games (AppTweak), wide spread by niche ($0.34-$26.70).
Assumptions (mine): 12-month net revenue per install for a new solo-built app = RevenueCat median x1.4 (renewals) x0.85 (Apple fee)
x0.4-0.8 (quality) -> median ~$2.2, log-sd 1.0 across apps, shared founder factor log-sd 0.5; non-brand CPI median $3.5, log-sd 0.6;
CPI rises with spend (elasticity 0.35); organic bonus 10-40% of paid installs; each new app tested with $300 (noisy ROAS read);
scale apps whose measured return >= 1.1 toward the spend where average return = 1.3; cash: 60% of revenue arrives in the month of
install (weekly + annual plans), rest over 12 months; budget limited by cash on hand; one new app per month; $100/mo fixed costs."""
import numpy as np
N=6000; rng=np.random.default_rng(3)
def sim(budget, months=24):
    F=np.exp(rng.normal(0,0.5,N)); cash=np.full(N,budget-150.); A=24
    L=np.exp(rng.normal(np.log(2.0),1.0,(N,A)))*F[:,None]; C=np.exp(rng.normal(np.log(3.5),0.6,(N,A)))
    K=rng.uniform(.1,.4,(N,A)); obs=(L/C)*np.exp(rng.normal(0,.6,(N,A)))
    spend=np.zeros((N,A)); state=np.zeros((N,A))   # 0 untested,1 scaling,2 dropped
    tail=np.zeros((N,13)); CAP=np.exp(rng.normal(np.log(1500),0.8,(N,A))); lag=[np.zeros(N),np.zeros(N)]; rev={}; prof={}; broke=np.zeros(N,bool)
    for m in range(months):
        S=np.zeros((N,A))
        for a in range(min(m,A)):                     # app a launched month a, tested month a+1
            if a==m-1: S[:,a]=np.where(cash>300,300,0); continue
            go=(state[:,a]==0)&(obs[:,a]>=1.1); state[:,a]=np.where(state[:,a]==0, np.where(go,1,2), state[:,a])
            tgt=np.minimum(CAP[:,a],500*np.maximum(L[:,a]/C[:,a]/1.3,1e-9)**(1/0.6))
            S[:,a]=np.where(state[:,a]==1, np.minimum(np.maximum(spend[:,a]*1.6,500),tgt), 0)
        tot=S.sum(1); scale=np.where(tot>0, np.minimum(1, np.maximum(cash-100,0)/np.maximum(tot,1)),0); S*=scale[:,None]
        cpi=C*np.maximum(S/500,1)**0.6; inst=np.where(S>0,S/cpi,0)*(1+K)
        newrev=(inst*L).sum(1)
        tail=np.roll(tail,-1,1); tail[:,-1]=0; tail+= (0.4*newrev/12)[:,None]
        earned=0.6*newrev+tail[:,0]; cashin=lag.pop(0); lag.append(earned)
        cash+=cashin-S.sum(1)-100; spend=S
        rev[m+1]=earned; prof[m+1]=earned-S.sum(1)-100
    for h in (12,18,24):
        print(f"  budget ${budget:>6,} @{h}: P(revenue>=$10K/mo) {np.mean(rev[h]>=1e4)*100:4.1f}%  P(profit>=$5K/mo) {np.mean(prof[h]>=5e3)*100:4.1f}%"
              f"  median revenue ${np.median(rev[h]):>7,.0f}  median profit ${np.median(prof[h]):>7,.0f}")
    print(f"  budget ${budget:>6,}: cash at month 24 below starting budget (net loss so far): {np.mean(cash<budget)*100:.0f}%; median cash ${np.median(cash):,.0f}")
    print(f"  budget ${budget:>6,}: chance the ad money is mostly lost by month 24 (cash < $300 and profit < $500/mo): "
          f"{np.mean((cash<300)&(prof[24]<500))*100:.0f}%\n")
for b in (3000,5000,10000): sim(b)
