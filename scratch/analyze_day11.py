import json
with open('logs/stress_test_100_result.json') as f:
    data = json.load(f)

snapshots = data['detailed_snapshots']
# Find last snapshot with 25 people
day11 = [s for s in snapshots if s['day'] == 11][-1]

print(f"Day 11 Stats:")
print(f"  Bread Stock in Warehouse: {day11['metrics'].get('bread_stock')}")
print(f"  Wheat Stock globally: {day11['metrics'].get('wheat_stock')}")
print(f"  Price Pan: {day11['metrics'].get('price_pan')}")

for agent in day11['agent_summary']:
    if agent['guild'] == 'PANADERO':
        print(f"Panadero {agent['id']}: Gold={agent['wealth']:.1f}, Wheat={agent['wheat']}, BreadStock={agent['bread']}")
