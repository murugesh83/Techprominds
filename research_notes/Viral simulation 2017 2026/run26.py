"""run26: niche job boards (moat = the audience of job seekers and employers, which AI cannot copy).
Evidence is founder anecdotes (survivorship-biased): guide trajectory $0 for ~6 mo, $500-2K/mo by month 12, $5-15K by year 2-3;
examples $5K MRR after 3 yrs, $62K/mo ultra-niche board. Assumption (mine, discounted for survivorship): a board in a well-picked niche
settles at P(>$1K)=30%, P(>$10K)=6%; ramp 12-24 months (audience compounds); new board every ~4 months; shared skill factor log-sd 1.0."""
import numpy as np; from statistics import NormalDist as ND
N=20000; rng=np.random.default_rng(9)
def fit(p1,p10):
    z1,z10=ND().inv_cdf(1-p1),ND().inv_cdf(1-p10); s=np.log(10)/(z10-z1); return np.log(1000)-z1*s, s
def run(name,p1,p10,gap_m,maxb,boost=(1,1,1.0001)):
    mu,sig=fit(p1,p10); idio=np.sqrt(sig**2-1.0); F=np.exp(rng.normal(0,1.0,N)); B=rng.triangular(*boost,N)
    tot={h:np.zeros(N) for h in (12,24,36)}
    for i in range(maxb):
        s=i*gap_m; R=np.exp(rng.normal(mu,idio,N))*F*B; rp=rng.uniform(12,24,N)
        for h in tot: tot[h]+=np.where(h>s,R*np.minimum(1,np.maximum(h-s,0)/rp),0)
    print(f"{name:52s} "+" ".join(f"@{h}: {np.mean(tot[h]>=1e4)*100:4.1f}%" for h in tot)+f"  median@24 ${np.median(tot[24]):,.0f}")
run("1 job board",.30,.06,99,1)
run("New board every 4 months (max 6)",.30,.06,4,6)
run("Same + AI emails to employers to seed posts",.30,.06,4,6,boost=(1.1,1.3,1.6))
run("Pessimistic (P>1K 15%, >10K 3%)",.15,.03,4,6,boost=(1.1,1.3,1.6))
