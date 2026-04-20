import json
with open('logs/stress_test_100_result.json') as f:
    data = json.load(f)

snapshots = data['detailed_snapshots']
targets = ['FARMER-16', 'FARMER-17', 'FARMER-18', 'FARMER-19']

print("Day | " + " | ".join(f"{t[:9]} W/H" for t in targets))
print("-" * 100)

# Show every other snapshot for days 4-15 (they die around day 9)
for snap in snapshots[15:35]:
    day = snap['day']
    row = [str(day)]
    for tid in targets:
        agent = next((a for a in snap['agent_summary'] if a['id'] == tid), None)
        if agent:
            alive = "+" if agent['alive'] else "DEAD"
            row.append(f"{agent['wealth']:.0f}/{agent['hunger']:.0f}({alive})")
        else:
            row.append("N/A")
    print(" | ".join(row))
