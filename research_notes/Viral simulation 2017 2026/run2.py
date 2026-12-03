"""Monte Carlo: which business using 11 people + 11 iMacs has the best odds of $10K MRR?
Every parameter is an assumption (printed in results). 10,000 runs per idea, 90 and 180 days."""
import json, math, sys
import numpy as np

here = sys.argv[1]
N = 10000

IDEAS = [
  # rate: median new customers per week from our own effort (content/outreach), K: extra customers per customer per month (word of mouth / visible output),
  # spike: chance per week of a viral burst (x15 for 5 days), conv: n/a (rate is already paying customers), price $/mo, churn monthly, cap: max customers we can serve,
  # fee: platform cut, start_week: when selling starts
  dict(key="card", name="Card scanner app", kind="Consumer app", sigma=1.0, rate="x4.0", K=0.10, spike=0.05, price=6.0, churn=0.15, cap=10**9, fee=0.15, start=2, ramp=1.0,
       why="Collectors already pay; low price means you need ~2,000 payers for $10K"),
  dict(key="studio", name="App studio (6 apps, 1 every 2 weeks)", kind="Consumer apps", rate=None, K=None, spike=None, price=None, churn=None, cap=None, fee=0.15, start=2, ramp=1.0,
       why="Six shots at a hit; each app like a typical marketed app"),
  dict(key="getpaid", name="Get Paid app (own clients first)", kind="Business app", sigma=1.0, rate="x1.0", K=0.05, spike=0.01, price=15.0, churn=0.08, cap=10**9, fee=0.15, start=2, ramp=1.0,
       why="Your clients are a ready channel; ~780 payers needed"),
  dict(key="gym", name="Gym growth service (martial arts)", kind="Done-for-you service", sigma=0.6, rate=0.75, K=0.08, spike=0.0, price=450.0, churn=0.05, cap=60, fee=0.0, start=2, ramp=1.0,
       why="Member progress clips as local ads + trial follow-up; ~23 gyms for $10K"),
  dict(key="video", name="Short-video studio for local businesses", kind="Done-for-you service", sigma=0.6, rate=0.75, K=0.10, spike=0.0, price=600.0, churn=0.08, cap=55, fee=0.0, start=1, ramp=1.0,
       why="iMacs as editing desks; every video posted carries your credit; ~17 clients for $10K"),
  dict(key="books", name="White-label bookkeeping for accounting firms", kind="Done-for-you service", sigma=0.6, rate=0.3, K=0.05, spike=0.0, price=1500.0, churn=0.03, cap=20, fee=0.0, start=3, ramp=1.0,
       why="High price, slow sales, sticky; ~7 firms for $10K"),
  dict(key="clip", name="ClipForge (subtitles + Shorts for creators)", kind="Self-serve software", sigma=1.0, rate="x1.2", K=0.25, spike=0.04, price=29.0, churn=0.12, cap=10**9, fee=0.0, start=3, ramp=1.0,
       why="Watermark on every clip spreads it; iMacs do the processing; ~345 payers"),
  dict(key="techcare", name="Restaurant Tech Care", kind="Service", sigma=0.6, rate=1.0, K=0.03, spike=0.0, price=99.0, churn=0.06, cap=300, fee=0.0, start=1, ramp=1.0,
       why="Sold to own clients; low urgency; ~101 restaurants for $10K"),
  dict(key="lab", name="AI workstation lab (rent the 11 iMacs)", kind="Physical", sigma=0.6, rate=3.0, K=0.10, spike=0.0, price=150.0, churn=0.15, cap=33, fee=0.0, start=1, ramp=1.0,
       why="11 seats x 3 shifts caps it at ~33 members = ~$5K/month"),
]

def run_idea(p, days, seed):
    rng = np.random.default_rng(seed)
    skill = rng.lognormal(0, p.get("sigma", 0.8), N)                 # how well our selling/content lands
    cust = np.zeros(N); hist = np.zeros((N, 30)); spike_left = np.zeros(N); spike_mult = np.ones(N)
    viral_from = np.zeros(N); total_new = np.zeros(N)
    daily_churn = 1 - (1 - p["churn"]) ** (1 / 30)
    for d in range(days):
        if d < p["start"] * 7:
            hist = np.roll(hist, 1, 1); hist[:, 0] = 0; continue
        start = rng.random(N) < p["spike"] / 7
        spike_left = np.where(start, 5, spike_left)
        spike_mult = np.where(start, rng.lognormal(math.log(15), 0.8, N), spike_mult)
        mult = np.where(spike_left > 0, spike_mult, 1.0); spike_left = np.maximum(spike_left - 1, 0)
        base = rng.poisson(p["rate"] / 7 * skill)
        burst = rng.poisson(p["rate"] / 7 * skill * np.maximum(mult - 1, 0))
        wom = rng.poisson(p["K"] / 30 * cust)
        new = base + burst + wom
        room = np.maximum(p["cap"] - cust, 0)
        new = np.minimum(new, room)
        cust = cust - rng.binomial(cust.astype(int), daily_churn) + new
        viral_from += np.minimum(burst + wom, new); total_new += new
    mrr = cust * p["price"] * (1 - p["fee"])
    share_viral = np.divide(viral_from, total_new, out=np.zeros(N), where=total_new > 0)
    return mrr, share_viral

def run_studio(days, seed):
    rng = np.random.default_rng(seed)
    total = np.zeros(N); best = np.zeros(N); shares = []
    generic = dict(GENERIC)
    for i in range(6):
        launch = 2 + 2 * i
        if launch * 7 >= days: continue
        p = dict(generic, start=launch)
        mrr, sv = run_idea(p, days, seed + 17 * (i + 1))
        total += mrr; best = np.maximum(best, mrr); shares.append(sv.mean())
    return total, best, float(np.mean(shares)) if shares else 0.0

# Calibrate a generic marketed app: ~5% chance of $1K MRR within 90 days of launch,
# matching the first simulation (anchored to RevenueCat: ~17% of apps EVER reach $1K).
GENERIC = dict(rate=1.0, K=0.10, spike=0.04, price=6.0, churn=0.25, cap=10**9, fee=0.15, sigma=1.0, start=0)
lo, hi = 0.1, 40.0
for _ in range(16):
    mid = (lo + hi) / 2
    m, _ = run_idea(dict(GENERIC, rate=mid), 90, 7)
    if np.mean(m >= 1000) > 0.05: hi = mid
    else: lo = mid
GENERIC["rate"] = (lo + hi) / 2
print("generic paying customers/week:", round(GENERIC["rate"], 2))
for p in IDEAS:
    if isinstance(p.get("rate"), str):
        p["rate"] = GENERIC["rate"] * float(p["rate"][1:])

out = []
for p in IDEAS:
    row = {"key": p["key"], "name": p["name"], "kind": p["kind"], "why": p["why"]}
    for days in (90, 180):
        if p["key"] == "studio":
            total, best, sv = run_studio(days, 99)
            mrr = total
            row[f"p10k_{days}"] = float(np.mean(total >= 10000)); row[f"p1k_{days}"] = float(np.mean(total >= 1000))
            row[f"pbest10k_{days}"] = float(np.mean(best >= 10000)); row[f"viral_{days}"] = sv
        else:
            mrr, sv = run_idea(p, days, 2026 + days)
            row[f"p10k_{days}"] = float(np.mean(mrr >= 10000)); row[f"p1k_{days}"] = float(np.mean(mrr >= 1000))
            row[f"viral_{days}"] = float(sv.mean())
        row[f"median_{days}"] = float(np.median(mrr)); row[f"p90_{days}"] = float(np.percentile(mrr, 90))
    if p["key"] != "studio":
        row["assume"] = {k: (round(p[k], 2) if isinstance(p[k], float) else p[k]) for k in ("rate", "K", "spike", "price", "churn", "cap", "fee", "start")}
        row["need"] = math.ceil(10000 / (p["price"] * (1 - p["fee"])))
    else:
        row["assume"] = {"rate": round(GENERIC["rate"], 2), "K": 0.10, "spike": 0.04, "price": 6.0, "churn": 0.25, "cap": None, "fee": 0.15, "start": "2,4,6,8,10,12"}
        row["need"] = math.ceil(10000 / (6 * 0.85))
    out.append(row)

out.sort(key=lambda r: -r["p10k_180"])
json.dump(out, open(f"{here}/results2.json", "w"), indent=1)
print(f"{'idea':48s} {'$10K@90':>8s} {'$10K@180':>9s} {'$1K@90':>7s} {'med180':>8s} {'viral%':>7s} need")
for r in out:
    print(f"{r['name']:48s} {r['p10k_90']*100:7.1f}% {r['p10k_180']*100:8.1f}% {r['p1k_90']*100:6.0f}% {r['median_180']:8.0f} {r['viral_180']*100:6.0f}% {r['need']}")
