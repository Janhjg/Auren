import json
with open('logs/stress_test_100_result.json') as f:
    data = json.load(f)

ds = data['detailed_snapshots'][7]['agent_summary']  # Day 8 snapshot
dead = [a for a in ds if not a['alive']]
print(f"Day 8 dead count: {len(dead)}")
for d in dead:
    print(" Dead:", d)

print("\nPoorest alive farmers at Day 8:")
farmers = sorted([a for a in ds if a['alive'] and a['guild']=='CAMPESINO'], key=lambda x: x['wealth'])
for f in farmers[:5]:
    print(" ", f)

# Check Day 7 metrics - were they already starving?
dm = data['daily_metrics'][6]
print(f"\nDay 7 metrics: pop={dm['population']}, price_pan={dm['price_pan']:.1f}, bread_stock={dm['total_bread_inventory']}, wheat_stock={dm['total_wheat_inventory']}")
