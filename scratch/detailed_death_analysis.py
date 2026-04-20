import json

def analyze_deaths():
    try:
        with open('logs/stress_test_100_result.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        print("Log file not found.")
        return

    snapshots = data.get('detailed_snapshots', [])
    if not snapshots:
        print("No detailed snapshots found.")
        return

    # Tracking when they died
    already_dead = set()
    death_report = []

    for s in snapshots:
        day = s['day']
        tick = s['tick']
        for agent in s['agent_summary']:
            aid = agent['id']
            if not agent['alive'] and aid not in already_dead:
                already_dead.add(aid)
                death_report.append({
                    "id": aid,
                    "guild": agent['guild'],
                    "day": day,
                    "tick": tick,
                    "hunger": agent['hunger'],
                    "wealth": agent['wealth']
                })

    print(f"Total deaths: {len(death_report)}")
    for d in death_report:
        print(f"Agent {d['id']} ({d['guild']}) died on Day {d['day']} at Tick {d['tick']}. Hunger: {d['hunger']}, Wealth: {d['wealth']}")

analyze_deaths()
