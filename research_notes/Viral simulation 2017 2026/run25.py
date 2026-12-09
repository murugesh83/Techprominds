"""run25: businesses that need no videos. Buyers find you by searching inside a marketplace.
Benchmarks: Shopify App Store median listed app < $1K/mo, top 10% of a category ~$5-50K, 40-90 new apps/week,
median new app $0 in first quarter (Barn2, AdsX, RevenueHunt); Shopify keeps 0% of first $1M.
Etsy digital: most shops < $500/mo, ~4.5M+ digital listings. SEO/ads sites: AI Overviews cut clicks ~38-58% (SSRN 2026, Ahrefs).
Assumptions (mine): mature-app chance P(>$1K)=22%, P(>$10K)=6% for Shopify apps; ramp 9-18 months as reviews build;
founder-skill shared factor log-sd 1.0; one new app every 6-8 weeks (Shopify review + Built for Shopify work);
optional: same app also listed on Wix/WooCommerce/BigCommerce (+15-40%); AI-written emails to merchants to seed reviews (x1.1-1.5)."""
import numpy as np
N=20000; rng=np.random.default_rng(5); from statistics import NormalDist as ND
def fit(p1,p10):
    z1,z10=ND().inv_cdf(1-p1),ND().inv_cdf(1-p10); s=np.log(10)/(z10-z1); return np.log(1000)-z1*s, s
def portfolio(name,p1,p10,gap_weeks,ramp=(9,18),shared=1.0,boost=(1,1,1.0001),months=(12,24,36),napps=40):
    mu,sig=fit(p1,p10); idio=np.sqrt(max(sig**2-shared**2,0.01))
    F=np.exp(rng.normal(0,shared,N)); B=rng.triangular(*boost,N)
    tot={h:np.zeros(N) for h in months}; t=np.zeros(N); busy=np.zeros(N)
    for i in range(napps):
        s=t.copy(); R=np.exp(rng.normal(mu,idio,N))*F*B; rp=rng.uniform(*ramp,N)
        for h in months: tot[h]+=np.where(h>s,R*np.minimum(1,np.maximum(h-s,0)/rp),0)
        busy+=(R>1000); t=t+gap_weeks/4.33*(1+0.3*busy)
    out=" ".join(f"@{h}: {np.mean(tot[h]>=1e4)*100:4.1f}%" for h in months)
    print(f"{name:60s} {out}  median@24 ${np.median(tot[24]):>6,.0f}")
print("Chance of >= $10K/month total -- no videos needed")
portfolio("A. One Shopify app only",.22,.06,1e9)
portfolio("B. Shopify apps, new one every 8 weeks",.22,.06,8)
portfolio("C. B + same apps on Wix/Woo/BigCommerce",.22,.06,8,boost=(1.15,1.25,1.4))
portfolio("D. C + AI emails to merchants to seed first reviews",.22,.06,8,boost=(1.25,1.6,2.1))
portfolio("E. D but Shopify is harder than I assume (P>1K 12%, >10K 3%)",.12,.03,8,boost=(1.25,1.6,2.1))
portfolio("F. Etsy digital products, new shop line every 4 weeks",.10,.01,4,ramp=(3,9))
portfolio("G. SEO tool/content sites with ads (AI Overviews era)",.10,.015,6,ramp=(9,18))
