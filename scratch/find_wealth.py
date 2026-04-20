import json
with open('logs/stress_test_100_result.json') as f:
    s = json.load(f)['detailed_snapshots'][40]['agent_summary']
    for a in sorted(s, key=lambda x: x['economic']['wealth'] + x['economic'].get('investment_wealth', 0), reverse=True):
        e = a['economic']
        print(f"{a['id']}: Wealth={e['wealth']:.1f} Inv={e.get('investment_wealth', 0):.1f} Bread={e['pan_total']} Wheat={e['wheat_total']}")
