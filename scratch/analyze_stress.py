import json

with open("logs/stress_test_100_result.json", 'r', encoding='utf-8') as f:
    data = json.load(f)

metrics = data["daily_metrics"]
print(f"{'Day':<5} | {'Pop':<5} | {'Hunger':<8} | {'Gold':<12} | {'Trigo':<6} | {'Pan':<6}")
print("-" * 55)

for m in metrics[::10]: # Every 10 days
    print(f"{m['day']:<5} | {m['population']:<5} | {m['avg_hunger']:<8.2f} | {m['total_gold_circulation']:<12.2f} | {m['price_trigo']:<6.1f} | {m['price_pan']:<6.1f}")

# Last day
m = metrics[-1]
print(f"{m['day']:<5} | {m['population']:<5} | {m['avg_hunger']:<8.2f} | {m['total_gold_circulation']:<12.2f} | {m['price_trigo']:<6.1f} | {m['price_pan']:<6.1f}")

# Death audit
snapshots = data["detailed_snapshots"]
initial_alive = [a["id"] for a in snapshots[0]["agent_summary"] if a["alive"]]
final_alive = [a["id"] for a in snapshots[-1]["agent_summary"] if a["alive"]]

dead = set(initial_alive) - set(final_alive)
print(f"\nAgents who DIED ({len(dead)}):")
for d in sorted(list(dead)):
    # Find when they died
    death_day = "Unknown"
    for s in snapshots:
        # If not alive in this snapshot, they died between previous and this
        agent_st = next((a for a in s["agent_summary"] if a["id"] == d), None)
        if agent_st and not agent_st["alive"]:
            death_day = s["day"]
            break
    print(f" - {d} (Died around Day {death_day})")
