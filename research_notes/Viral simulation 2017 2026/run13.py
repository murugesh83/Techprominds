"""Ad-funnel simulation for a daily-use consumer app (US, iPhone first), 20,000 runs x 12 months.
Benchmarks (search summaries, 2025-2026): Meta CTR ~1.0-1.9%, TikTok CTR ~0.6-0.84%; CPI ~$1.75-4 (TikTok), Apple Ads
median $1.33-26.70 by category; hard paywall: 10.7% of downloads pay by day 35 (top 10%: 38.7%) (RevenueCat 2026).
Assumptions (mine): CPM $6-10-16; store page click->install 20-30-40%; revenue per payer $4-6-10/mo after Apple's cut;
monthly churn of payers 12-18-25%; organic installs from free TikTok posting 0-15-80/day; word of mouth K 0.05-0.15-0.30.
Money: start with $1,000 for ads, then reinvest 60% of last month's revenue (app store pays ~1 month late)."""
import numpy as np
N=20000; rng=np.random.default_rng(13); t=lambda a,b,c: rng.triangular(a,b,c,N)

def run(name, conv=(0.04,0.107,0.25), arppu=(4,6,10), churn=(.12,.18,.25), organic=(0,15,80), K=(.05,.15,.30)):
    cpm, ctr, store = t(6,10,16), t(.006,.011,.019), t(.20,.30,.40)
    cv, ar, ch, org, k = t(*conv), t(*arppu), t(*churn), t(*organic), t(*K)
    payers=np.zeros(N); budget=np.full(N,1000.0); last_rev=np.zeros(N); out={}; spent=np.zeros(N); inst_tot=np.zeros(N)
    for m in range(12):
        impressions = budget/cpm*1000
        clicks = impressions*ctr
        paid_inst = clicks*store
        org_inst = org*30*rng.lognormal(0,0.4,N)
        installs = (paid_inst+org_inst)*(1+k)
        new_payers = installs*cv
        payers = payers*(1-ch) + new_payers
        rev = payers*ar
        spent += budget; inst_tot += installs
        budget = 0.6*last_rev; last_rev = rev
        out[m+1]=rev
    v=out[12]
    print(f"{name:42s} P$1K {np.mean(out[12]>=1e3)*100:5.1f}%  P$10K@6mo {np.mean(out[6]>=1e4)*100:4.1f}%  P$10K@12mo {np.mean(v>=1e4)*100:5.1f}%  median ${np.median(v):,.0f}  top10% ${np.percentile(v,90):,.0f}")
    return cpm, ctr, store, cv

# Funnel per $1,000 at typical values
cpm, ctr, store, cv = 10, 0.011, 0.30, 0.107
imp = 1000/cpm*1000; clk = imp*ctr; ins = clk*store; pay = ins*cv
print(f"Per $1,000 of ads (typical): {imp:,.0f} people see it -> {clk:,.0f} click -> {ins:,.0f} install -> {pay:.0f} pay  (cost per install ${1000/ins:.2f}, cost per payer ${1000/pay:.0f})")
print(f"Typical payer is worth ~${6/0.18:.0f} over their lifetime ($6/month / 18% monthly churn)\n")

run("Typical paid daily app")
run("Strong app (top-quartile conversion, stickier)", conv=(.10,.20,.39), churn=(.08,.12,.18))
run("Card value app (collectors)", conv=(.06,.10,.20), arppu=(4,6,9), churn=(.10,.15,.22), organic=(5,30,120), K=(.08,.15,.30))
run("Calorie / meal photo app (crowded)", conv=(.03,.08,.18), arppu=(4,6,9), churn=(.15,.22,.30), organic=(0,10,60))
