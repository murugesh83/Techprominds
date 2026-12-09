"""run23: corrected run22. Changes: (1) a large shared 'can this founder get downloads' factor (log-sd 1.5) carved out of the
RevenueCat spread so total spread is unchanged; (2) speed/quality penalty for fast, no-ad-budget launches
(every 2 wks x0.25-0.6, every 4 wks x0.5-0.9; my assumption); (3) only distinct apps (4.3 spam rule) -> at most ~1 launch/2 wks;
(4) an app launched late has less time to reach its level."""
import numpy as np
N=20000; rng=np.random.default_rng(7)
z1,z10=0.954,1.685; sig=np.log(10)/(z10-z1); mu=np.log(1000)-z1*sig
def portfolio(name, gap_weeks, pen, months=36, game_share=0.0, shared_sd=1.5, horizon=(12,24,36)):
    idio=np.sqrt(sig**2-shared_sd**2)
    F=np.exp(rng.normal(0,shared_sd,N)); PEN=rng.triangular(*pen,N)
    total={h:np.zeros(N) for h in horizon}; busy=np.zeros(N); t=np.zeros(N); n=np.zeros(N)
    for i in range(60):
        start=t.copy(); isg=rng.random(N)<game_share
        R=np.exp(rng.normal(np.where(isg,mu+0.55,mu), idio))*F*PEN
        ramp=rng.uniform(6,12,N)
        for h in horizon: total[h]+=np.where(h>start, R*np.minimum(1,np.maximum(h-start,0)/ramp),0)
        busy+=(R>1000); n+=(start<24); t=t+gap_weeks/4.33*(1+0.35*busy)
    s=" ".join(f"@{h}: {np.mean(total[h]>=1e4)*100:4.1f}%" for h in horizon)
    print(f"{name:50s} {s}  median@24 ${np.median(total[24]):>6,.0f}  apps by m24 ~{np.median(n):.0f}")
print("Chance total >= $10K/month (corrected)")
portfolio("1 careful app (no penalty)", 1e9, (0.99,1,1.01))
portfolio("App every 4 weeks", 4, (.5,.7,.9))
portfolio("App every 2 weeks", 2, (.25,.4,.6))
portfolio("Every 2 weeks, half casual games", 2, (.25,.4,.6), game_share=.5)
portfolio("Every 3 weeks, half games, mid quality", 3, (.4,.6,.8), game_share=.5)
