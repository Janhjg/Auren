import json
with open('logs/stress_test_100_result.json') as f:
    data = json.load(f)

# Find first agent who dies
dead_id = None
dead_day = None

# Search day by day
for day_idx in range(len(data['daily_metrics'])):
    m = data['daily_metrics'][day_idx]
    if m['population'] < 25:
        dead_day = m['day']
        break

if dead_day:
    print(f"First deaths occurred on Day {dead_day}")
    # Find the snapshot just before death
    # Snapshots are every 110 ticks
    # Let's find Day dead_day - 1 and Day dead_day
    prev_day_snapshots = [s for s in data['detailed_snapshots'] if s['day'] == dead_day - 1]
    dead_day_snapshots = [s for s in data['detailed_snapshots'] if s['day'] == dead_day]
    
    print("\nStatus before Day of death:")
    for a in prev_day_snapshots[-1]['agent_summary']:
        if not a['alive']:
             print(f"FAILED: Agent {a['id']} died already on Day {dead_day-1}")
    
    # Check hunger/health in the snapshots
    # Wait, stress test doesn't log HP or Thirst in agent_summary...
    # I should modify stress_test.py to log more info or check the code.
    
    for s in dead_day_snapshots:
         dead_now = [a for a in s['agent_summary'] if not a['alive']]
         if dead_now:
              print(f"At Tick {s['tick']}, {len(dead_now)} agents are dead.")
              for d in dead_now[:5]:
                   print(f"  Dead: {d['id']} | Hunger: {d['hunger']}")
              break
else:
    print("Nobody died in the metrics? Check logic.")
