"""run29: online brand selling a physical, re-orderable product (not code -> cannot be vibe-coded). Supplier/3PL ships; Meta image ads.
Benchmarks: Meta ecommerce median cost per purchase ~$20-50, ROAS ~1.9-3.0 (Triple Whale, Top Growth Marketing, Agrowth, Eightx);
consumables repeat 35-55%/yr, subscription churn 8-14%/mo (Rivo, Eightx, Darkroom); ~14% of active Shopify stores >$10K/mo,
1 in 10 new stores still active after 90 days (DemandSage, Zik). Assumptions (mine): AOV $30-45; gross margin after product+shipping
40-55%; new-brand CAC median $40 (log-sd 0.55 across products) x shared founder factor (log-sd 0.35); 12-mo repeat orders per buyer
0.6-1.6; new product tested every 2 months with $600 ads + $400 stock; scale if first-test LTV/CAC >= 1.2; CAC rises with spend
(elasticity 0.4); payouts fast (Shopify ~2-3 days) but stock must be bought ~1 month ahead; $150/mo fixed costs."""
import numpy as np
N=6000; rng=np.random.default_rng(11)
def sim(budget, months=24):
    P=12; F=np.exp(rng.normal(0,.35,N)); cash=np.full(N,budget-300.)
    AOV=rng.uniform(30,45,(N,P)); GM=rng.uniform(.40,.55,(N,P)); CAC=np.exp(rng.normal(np.log(40),.55,(N,P)))*F[:,None]
    REP=rng.uniform(.6,1.6,(N,P)); ltv=AOV*GM*(1+REP); obs=ltv/CAC*np.exp(rng.normal(0,.35,(N,P)))
    state=np.zeros((N,P)); spend=np.zeros((N,P)); reptail=np.zeros((N,13)); rev={}; prof={}
    for m in range(months):
        S=np.zeros((N,P))
        for p in range(min(m//2+1,P)):
            if m==2*p: S[:,p]=np.where(cash>1000,600,0); cash-=np.where(cash>1000,400,0); continue
            go=(state[:,p]==0)&(obs[:,p]>=1.2); state[:,p]=np.where(state[:,p]==0,np.where(go,1,2),state[:,p])
            tgt=1000*np.maximum(ltv[:,p]/CAC[:,p]/1.15,1e-9)**(1/.4)
            S[:,p]=np.where(state[:,p]==1,np.minimum(np.maximum(spend[:,p]*1.5,1000),tgt),0)
        avail=np.maximum(cash-150,0)/1.5            # keep ~1/3 for stock bought ahead
        tot=S.sum(1); S*=np.where(tot>0,np.minimum(1,avail/np.maximum(tot,1)),0)[:,None]
        cac=CAC*np.maximum(S/1000,1)**.4; buyers=np.where(S>0,S/cac,0)
        first=(buyers*AOV).sum(1); reprev=(buyers*AOV*REP).sum(1)
        reptail=np.roll(reptail,-1,1); reptail[:,-1]=0; reptail+=(reprev/12)[:,None]
        R=first+reptail[:,0]; gp=first*0+ (buyers*AOV*GM).sum(1) + reptail[:,0]*GM.mean(1)
        cash+=gp-S.sum(1)-150; spend=S; rev[m+1]=R; prof[m+1]=gp-S.sum(1)-150
    for h in (12,18,24):
        print(f"  budget ${budget:>6,} @{h}: P(sales>=$10K/mo) {np.mean(rev[h]>=1e4)*100:4.1f}%  P(profit>=$3K/mo) {np.mean(prof[h]>=3e3)*100:4.1f}%  median sales ${np.median(rev[h]):>7,.0f}  median profit ${np.median(prof[h]):>6,.0f}")
    print(f"  budget ${budget:>6,}: ends month 24 with less cash than started: {np.mean(cash<budget)*100:.0f}%\n")
for b in (3000,5000,10000): sim(b)
