import json
from Game.main import bootstrap_simulation

def audit_debt_trend():
    print("--- AUDITORÍA DE REPAYO DE DEUDA (10,000 DÍAS) ---")
    engine, metrics = bootstrap_simulation()
    
    checkpoints = [1, 10, 50, 100, 500, 1000, 5000, 10000]
    results = {}

    for tick in range(10000 * 550):
        engine.step()
        
        day = engine.time.day
        if engine.time.tick == 0 and day in checkpoints:
            total_debt = sum(a.debt for a in engine.agents)
            total_wealth = sum(a.investment_wealth for a in engine.agents if a.guild in ["PANADERO", "ALMACENERO"])
            results[day] = {
                "total_debt": round(total_debt, 2),
                "industrial_wealth": round(total_wealth, 2),
                "population": len([a for a in engine.agents if a.is_alive])
            }
            print(f"Día {day}: Deuda Total = {total_debt:.2f} | Riqueza Industrial = {total_wealth:.2f}")

    print("\n--- RESULTADOS FINALES ---")
    day_100 = results.get(100, {}).get("total_debt", 0)
    day_10000 = results.get(10000, {}).get("total_debt", 0)
    
    if day_10000 < day_100:
        print("ESTADO: DEUDA EN DESCENSO / SANEADA ✓")
    elif day_10000 == day_100:
        print("ESTADO: DEUDA ESTABILIZADA (BALANCE CERO) ✓")
    else:
        print("ESTADO: DEUDA ACUMULATIVA (CRÍTICO) ✗")

if __name__ == "__main__":
    audit_debt_trend()
