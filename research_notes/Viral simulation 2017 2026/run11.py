"""Partner channel: white-label the AI intake assistant to web-design / marketing agencies that already serve
small businesses. Few emails, no calls (deals by email + demo video). ALL parameters are assumptions (no data found):
agencies emailed/month 300; interested 1-3-6%; of interested, sign as partner 15-30-45% (no calls);
each active partner adds 0.1-0.5-1.5 end clients/month; wholesale $120-200-300/client/month;
client churn 2-4-7%/month; partner goes inactive 3-6-10%/month."""
import numpy as np
N=20000; rng=np.random.default_rng(5); t=lambda a,b,c: rng.triangular(a,b,c,N)
interest, sign, rate = t(.01,.03,.06), t(.15,.30,.45), t(.1,.5,1.5)
price, churn, pchurn = t(120,200,300), t(.02,.04,.07), t(.03,.06,.10)
partners=np.zeros(N); clients=np.zeros(N); out={}
for m in range(24):
    ramp=[0.3,0.7][m] if m<2 else 1.0
    new_p = rng.binomial(rng.binomial(int(300*ramp), interest), sign) if False else rng.binomial(rng.poisson(300*ramp*interest), sign)
    partners = partners - rng.binomial(partners.astype(int), pchurn) + new_p
    new_c = rng.poisson(partners*rate)
    clients = clients - rng.binomial(clients.astype(int), churn) + new_c
    out[m+1]=clients*price
for k in (6,12,18,24):
    v=out[k]; print(f"month {k:2d}: P$10K {np.mean(v>=1e4)*100:5.1f}%  P$5K {np.mean(v>=5e3)*100:5.1f}%  median ${np.median(v):,.0f}  top10% ${np.percentile(v,90):,.0f}")
