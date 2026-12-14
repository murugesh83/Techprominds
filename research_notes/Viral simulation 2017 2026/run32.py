"""run32: Discord community bot (MEE6 pattern: rides a big platform, every member of a server sees it, holds the server's data;
MEE6 is bootstrapped and profitable, ~21M servers, premium ~$11.95/mo or $89.90/yr per server per competitor PeakBot).
Assumptions (mine): founder DMs server owners in one niche (no calls) -> 30-120 new servers/mo for the first 12 months;
bot-directory listing brings 20-200/mo growing over 12 months; each active server brings 0.01-0.05 new servers/mo
(members and admins see it elsewhere); 4-8%/mo of servers remove it; 1-4% of active servers pay $6-12/mo."""
import numpy as np
N=20000; rng=np.random.default_rng(5)
def t(a,b,c): return rng.triangular(a,b,c,N)
dm=t(30,60,120); lst=t(20,60,200); v=t(.01,.025,.05); ch=t(.04,.06,.08); conv=t(.01,.02,.04); price=t(6,8,12)
S=np.zeros(N); out={}
for m in range(36):
    new=(dm if m<12 else 0)+lst*min(1,(m+1)/12)+S*v
    S=S*(1-ch)+new; out[m+1]=S*conv*price
for h in (12,24,36):
    r=out[h]; print(f"@{h}: P(>= $10K/mo) {np.mean(r>=1e4)*100:4.1f}%  median ${np.median(r):,.0f}/mo  median servers {np.median(out[h]/(conv*price)):,.0f}")
