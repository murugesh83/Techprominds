"""Skeptical partner-channel run: per-partner selling rate is heavily skewed (most partners resell ~nothing),
lower interest, slower ramp. Still assumptions, not data."""
import numpy as np
N=20000; M=24; rng=np.random.default_rng(8); t=lambda a,b,c: rng.triangular(a,b,c,N)
interest, sign = t(.005,.02,.04), t(.10,.25,.40)
price, churn, pchurn = t(120,180,300), t(.02,.05,.08), t(.04,.08,.12)
# each new partner gets its own selling rate: lognormal, median 0.08 clients/month, mean ~0.25
P=200  # max partners tracked per run
rates=np.zeros((N,P)); active=np.zeros((N,P),bool); n=np.zeros(N,int); clients=np.zeros(N); out={}
for m in range(M):
    ramp=[0.3,0.7][m] if m<2 else 1.0
    new_p=rng.binomial(rng.poisson(300*ramp*interest),sign)
    for k in range(new_p.max()+1):
        idx=np.where((new_p>k)&(n<P))[0]
        rates[idx,n[idx]]=rng.lognormal(np.log(0.08),1.5,len(idx)); active[idx,n[idx]]=True; n[idx]+=1
    active &= ~(rng.random((N,P))<pchurn[:,None])
    new_c=rng.poisson((rates*active).sum(1))
    clients=clients-rng.binomial(clients.astype(int),churn)+new_c
    out[m+1]=clients*price
for k in (6,12,18,24):
    v=out[k]; print(f"month {k:2d}: P$10K {np.mean(v>=1e4)*100:5.1f}%  P$5K {np.mean(v>=5e3)*100:5.1f}%  median ${np.median(v):,.0f}  top10% ${np.percentile(v,90):,.0f}")
