import json
with open('logs/stress_test_100_result.json') as f:
    data = json.load(f)

snapshots = data['detailed_snapshots']

# Figure out how much wheat farmers sell per day: wealth delta + bread purchases
print("Day | FARMER-19 W | FARMER-18 W | wheat_global | price_pan")
print("-" * 70)
for i, snap in enumerate(snapshots[:12]):
    day = snap['day']
    f19 = next((a for a in snap['agent_summary'] if a['id']=='FARMER-19'), None)
    f18 = next((a for a in snap['agent_summary'] if a['id']=='FARMER-18'), None)
    dm = data['daily_metrics'][i]
    if f19 and f18:
        print(f"{day} | {f19['wealth']:.0f} | {f18['wealth']:.0f} | {dm['total_wheat_inventory']} | {dm['price_pan']:.1f}")
