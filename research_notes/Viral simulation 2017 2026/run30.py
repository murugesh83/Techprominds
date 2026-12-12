"""run30: two non-software ideas.
(1) Online arbitrage: buy discounted items online, a prep center ships them to Amazon FBA (no box handling).
 Benchmarks (vendor blogs, weak): net ROI per turn targets 10-40%; margins tighter than before; many beginners quit within 6 months.
 Assumptions (mine): founder net ROI per turn median 20% (sd 10 pts; first 3 months x0.5); 0.7-1.3 turns/month; sale = cost x (1+r+.08)/(1-.35);
 3%/month of inventory lost to returns/stranded; $150/mo tools; solo sourcing cap $8-15K cost/month; 1%/month chance of an account
 suspension that freezes half the capital for 3 months.
(2) Paid deal-alert newsletter (Going model). Benchmarks: Beehiiv 2026 median free->paid 0.62%, top 10% finance 18-20%; realistic 3-5%
 (Alex Berman); Going ~600K paid, $4M/yr (2020). Assumptions: $2 per free subscriber via ads (range $1-4, rising with spend),
 referrals 15-40% extra, free churn 3%/mo, lifetime free->paid median 2% (0.5-8%), $8/mo, paid churn 5%/mo,
 sponsors $25 CPM x 8 sends x 40% fill once list > 5K; profits reinvested in ads."""
import numpy as np
N=20000; rng=np.random.default_rng(13)
def arbitrage(K0, months=24):
    r=rng.normal(.20,.10,N); T=rng.uniform(.7,1.3,N); cap=rng.uniform(8000,15000,N)
    K=np.full(N,K0-100.); frozen=np.zeros(N); out={}
    for m in range(months):
        rr=r*(0.5 if m<3 else 1); active=frozen<=0
        cogs=np.where(active,np.minimum(np.maximum(K,0)*T,cap),0)
        rev=cogs*(1+rr+.08)/(1-.35); prof=cogs*rr-0.03*np.minimum(np.maximum(K,0),cogs/np.maximum(T,.01))-150   # loss only on inventory in use
        K+=prof; frozen-=1
        hit=active&(rng.random(N)<.01); frozen=np.where(hit,3,frozen); K=np.where(hit,K*0.75,K)
        out[m+1]=(rev,prof)
    for h in (6,12,24):
        rev,prof=out[h]
        print(f"  start ${K0:,} @{h:>2}: P(sales>=$10K/mo) {np.mean(rev>=1e4)*100:4.1f}%  P(profit>=$3K/mo) {np.mean(prof>=3e3)*100:4.1f}%  median sales ${np.median(rev):>7,.0f}  median profit ${np.median(prof):>6,.0f}")
    print(f"  start ${K0:,}: lost money by month 24: {np.mean(K<K0)*100:.0f}%\n")
def newsletter(B, months=24):
    cps=np.exp(rng.normal(np.log(2),.35,N)); ref=rng.uniform(.15,.4,N); conv=np.exp(rng.normal(np.log(.02),.7,N))
    cash=np.full(N,float(B)); free=np.zeros(N); paid=np.zeros(N); out={}
    for m in range(months):
        spend=np.maximum(cash,0)*0.5; c=cps*np.maximum(spend/1000,1)**.3
        new=spend/c*(1+ref); free=free*.97+new
        paid=paid*.95+free*conv/12
        spons=np.where(free>5000,free*8*25/1000*.4,0); rev=paid*8+spons
        cash+=rev-spend-60; out[m+1]=(rev,rev-spend-60)
    for h in (6,12,24):
        rev,prof=out[h]
        print(f"  ad budget ${B:,} @{h:>2}: P(revenue>=$10K/mo) {np.mean(rev>=1e4)*100:4.1f}%  median revenue ${np.median(rev):>7,.0f}  median profit ${np.median(prof):>6,.0f}")
    print()
print("(1) ONLINE ARBITRAGE via prep center"); arbitrage(1500); arbitrage(3000)

