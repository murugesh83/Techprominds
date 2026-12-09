"""Best idea per motive (money / usefulness / entertainment), 20,000 runs, 12 and 24 months.
Anchors from research_notes/Everyday motives (search summaries): Going $49-199/yr, solo flight-deal product needs
~1,000-2,500 paid members; daily games earn ~$0.30-0.40 per daily player per month, most stall at 1K-10K players;
a solo paid niche converter reports ~$40K MRR on ~40K visits/month (outlier) while most solo tool sites earn ~$0.
All growth rates and conversion rates below are my assumptions."""
import numpy as np
N=20000; rng=np.random.default_rng(16); t=lambda a,b,c: rng.triangular(a,b,c,N)
def ln(med, s): return rng.lognormal(np.log(med), s, N)
res={}

# 1) MONEY: paid deal alerts for one home airport (free email list -> paid tier ~$99/yr)
def flights(M):
    grow=ln(250,1.0); K=t(.02,.08,.20); conv=t(.002,.005,.010); price=t(4.1,7.8,10.5); pch=t(.02,.035,.06)
    free=np.zeros(N); paid=np.zeros(N); out={}
    for m in range(M):
        new = grow*rng.lognormal(0,.4,N) + K*free/12
        free = free*0.97 + new; up = free*conv; paid = paid*(1-pch) + up; out[m+1]=paid*price*0.97
    return out
# 2) MONEY: class-action settlement finder (free newsletter; ads/sponsors + small paid tier)
def settlements(M):
    grow=ln(500,1.1); K=t(.05,.12,.30); arpu=t(.15,.40,.90)
    subs=np.zeros(N); out={}
    for m in range(M):
        subs = subs*0.96 + grow*rng.lognormal(0,.4,N) + K*subs/12; out[m+1]=subs*arpu
    return out
# 3) USEFUL: paid niche tool site for one profession (SEO tool pages -> subscription)
def worktool(M):
    final=ln(4000,1.3); rpv=t(.03,.15,1.0)       # monthly visits at maturity; revenue per monthly visit
    out={}
    for m in range(M):
        ramp=min(1,(m+1)/18)**1.5                 # SEO takes ~12-18 months
        out[m+1]=final*ramp*rpv
    return out
# 4) ENTERTAINMENT: niche daily web game (ads), most stall at 1K-10K daily players
def dailygame(M):
    dau=ln(3000,1.5); rev=t(.25,.35,.45); out={}
    for m in range(M):
        ramp=min(1,(m+1)/9)
        out[m+1]=dau*ramp*rev
    return out
for name,f in [("Money: paid flight-deal alerts (one airport)",flights),("Money: class-action settlement finder",settlements),
               ("Useful: paid niche work tool (SEO)",worktool),("Entertainment: niche daily web game (ads)",dailygame)]:
    o=f(24); a,b=o[12],o[24]
    print(f"{name:46s} $10K@12mo {np.mean(a>=1e4)*100:5.1f}%  @24mo {np.mean(b>=1e4)*100:5.1f}%  $7K@24 {np.mean(b>=7e3)*100:5.1f}%  median@24 ${np.median(b):,.0f}")
