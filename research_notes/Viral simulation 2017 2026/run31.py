"""run31: 'group tribute' product with a built-in viral loop (Hotmail/Calendly/Wordle pattern):
one person starts a tribute for someone (birthday, farewell, retirement, sympathy); 6-25 friends/coworkers add memories;
AI turns them into a personalized song + keepsake page that the recipient shares. Every contributor sees the product.
Benchmarks: Kudoboard (group cards) ~10M users by 2023, est. ~$2M/yr revenue on ~960K visits/mo (third-party estimate);
Dropbox referrals +60% signups; Calendly near-zero marketing via invite loop.
Assumptions (mine): contributors per tribute 6-25; share of contributors who start their own within 12 months 1-6%;
paid share of started tributes 25-60%; price $12-29; creators make 1-3 tributes/yr; search-ad cost per new paying creator $20-60
(rising with spend); ad budget $3K then reinvest 50% of profit; organic search grows from 0 to 50-400 new creators/mo by month 18;
AI/music cost ~$1.50 per tribute; seasonality +-25%."""
import numpy as np
N=20000; rng=np.random.default_rng(21)
def t(a,b,c): return rng.triangular(a,b,c,N)
def sim(budget, months=24):
    n=t(6,12,25); k=t(.01,.03,.06); paid=t(.25,.4,.6); price=t(12,19,29); rep=t(1,1.6,3); cac=t(20,35,60)
    seo=t(50,150,400); cash=np.full(N,float(budget)); creators=np.zeros(N); out={}
    viral_pipe=np.zeros((N,12))
    for m in range(months):
        season=1+0.25*np.sin(2*np.pi*(m-2)/12)
        spend=np.maximum(cash,0)*0.5; c=cac*np.maximum(spend/1000,1)**0.35
        new_ad=spend/c/paid                                    # creators (paying and free) from ads
        new_seo=seo*min(1,m/18)
        new_viral=viral_pipe[:,0]; viral_pipe=np.roll(viral_pipe,-1,1); viral_pipe[:,-1]=0
        new=(new_ad+new_seo+new_viral)*season
        creators=creators*(1-1/24)+new                         # creators stay ~2 years
        tributes=creators*rep/12*season
        contributors=tributes*n; viral_pipe+=(contributors*k/12)[:,None]
        rev=tributes*paid*price; prof=rev-tributes*paid*1.5-spend-80
        cash+=prof; out[m+1]=(rev,prof)
    for h in (6,12,18,24):
        rev,prof=out[h]
        print(f"  @{h:>2}: P(revenue>=$10K/mo) {np.mean(rev>=1e4)*100:4.1f}%  P(profit>=$5K) {np.mean(prof>=5e3)*100:4.1f}%  median revenue ${np.median(rev):>7,.0f}  median profit ${np.median(prof):>6,.0f}")
for b in (1500,3000): print(f"Ad budget ${b:,}"); sim(b)
