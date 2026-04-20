import json

with open("logs/stress_test_100_result.json", 'r', encoding='utf-8') as f:
    data = json.load(f)

metrics = data["daily_metrics"]
print(f"{'Day':<4} | {'Pop':<4} | {'PanPr':<6} | {'Br_Inv':<6} | {'Wh_Inv':<6}")
print("-" * 40)
for m in metrics[:35]:
    print(f"{m['day']:<4} | {m['population']:<4} | {m['price_pan']:<6.1f} | {m['total_bread_inventory']:<6} | {m['total_wheat_inventory']:<6}")
