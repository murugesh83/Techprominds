"""Consumer portfolio: many people paying small subscriptions or watching ads; no clients.
Calibration (RevenueCat State of Subscription Apps 2026): of new apps, 17% reach $1K MRR and 4.6% reach $10K within 2 years;
games 9% reach $10K. Fit a lognormal to the app's 'settled' monthly revenue: P(>1K)=.17, P(>10K)=.046 -> sigma~3.15, median~$49.
Each app ramps to its settled revenue over ~6-12 months. A shared founder factor (marketing skill, luck of timing) correlates apps.
Capacity: a solo founder with AI can ship a new app every gap weeks; each app that earns >$1K slows later launches (support)."""
import numpy as np
N=20000; rng=np.random.default_rng(42)
z1,z10=0.954,1.685; sig=np.log(10)/(z10-z1); mu=np.log(1000)-z1*sig
def portfolio(name, gap_weeks, months=36, game_share=0.0, learn=1.0, corr_sd=0.7, horizon=(12,24,36)):
    F=np.exp(rng.normal(np.log(learn),corr_sd,N))            # common founder/timing factor
    total={h:np.zeros(N) for h in horizon}; t=np.zeros(N); launched=np.zeros(N); busy=np.zeros(N)
    t=np.zeros(N)
    for i in range(60):
        start=t.copy()
        isgame=rng.random(N)<game_share
        s=np.where(isgame, sig*0.97, sig); m=np.where(isgame, mu+0.55, mu)   # games: ~9% reach $10K
        R=np.exp(rng.normal(m,s))*F
        ramp=rng.uniform(6,12,N)
        for h in horizon:
            age=h-start; ok=age>0
            total[h]+=np.where(ok, R*np.minimum(1,np.maximum(age,0)/ramp), 0)
        busy+= (R>1000)                                        # each winner eats time
        t=t+gap_weeks/4.33*(1+0.35*busy)
        launched+= start<months
    s=" ".join(f"@{h}: {np.mean(total[h]>=1e4)*100:4.1f}%" for h in horizon)
    print(f"{name:54s} {s}  median@24 ${np.median(total[24]):>6,.0f}  apps by m24 ~{np.median(np.sum([1],0)*0+launched):.0f}")
print("Chance total portfolio >= $10K/month")
portfolio("1 app only (reference)", gap_weeks=1e9)
portfolio("New app every 4 weeks", 4)
portfolio("New app every 2 weeks (AI + iMacs)", 2)
portfolio("Every 2 weeks, half are casual games", 2, game_share=0.5)
portfolio("Every 2 weeks, half games, founder learns (x1.5)", 2, game_share=0.5, learn=1.5)
portfolio("Same, pessimistic founder factor (x0.7)", 2, game_share=0.5, learn=0.7)
