import json
with open('logs/stress_test_100_result.json') as f:
    data = json.load(f)

snapshots = data['detailed_snapshots']

# Track wealth/hunger of the 3 poorest farmers over first 15 days
targets = ['FARMER-19', 'FARMER-18', 'FARMER-01']

print("Day | ", " | ".join(f"{t} W/H" for t in targets))
print("-" * 80)
for snap in snapshots[:20]:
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
