"""run24: 2027 income from the run23 plan 'new app every 2 weeks, half casual games' (start Dec 2026, month 1 = Jan 2027)."""
import numpy as np
N=20000; rng=np.random.default_rng(7)
z1,z10=0.954,1.685; sig=np.log(10)/(z10-z1); mu=np.log(1000)-z1*sig
shared=1.5; idio=np.sqrt(sig**2-shared**2)
F=np.exp(rng.normal(0,shared,N)); PEN=rng.triangular(.25,.4,.6,N)
months=np.arange(1,13); rev=np.zeros((N,12)); busy=np.zeros(N); t=np.zeros(N)
for i in range(40):
    start=t.copy(); isg=rng.random(N)<.5
    R=np.exp(rng.normal(np.where(isg,mu+.55,mu),idio))*F*PEN; ramp=rng.uniform(6,12,N)
    for j,h in enumerate(months): rev[:,j]+=np.where(h>start,R*np.minimum(1,np.maximum(h-start,0)/ramp),0)
    busy+=(R>1000); t=t+2/4.33*(1+0.35*busy)
year=rev.sum(1); dec=rev[:,-1]
for nm,x in [("Total 2027",year),("December 2027 month",dec)]:
    q=np.percentile(x,[10,25,50,75,90])
    print(f"{nm:22s} worst10% ${q[0]:>9,.0f} | 25% ${q[1]:>9,.0f} | median ${q[2]:>9,.0f} | 75% ${q[3]:>9,.0f} | best10% ${q[4]:>11,.0f}")
for k in (1000,10000,50000,120000): print(f"P(2027 total >= ${k:,}) = {np.mean(year>=k)*100:.0f}%")
for m in (3,6,9,12): print(f"median {['','','','Mar','','','Jun','','','Sep','','','Dec'][m]} 2027 month: ${np.median(rev[:,m-1]):,.0f}")
