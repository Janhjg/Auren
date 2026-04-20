import os
import json
from Game.main import bootstrap_simulation
from Game.core.engine import Engine
from Game.systems.economy import EconomySystem

def run_stress_test_extreme():
    print("--- INICIANDO TEST DE ESTRÉS EXTREMO (10,000 DÍAS) ---")
    engine, metrics = bootstrap_simulation()
    
    # 10,000 Days = 5,500,000 Ticks
    DAYS = 10000
    MAX_TICKS = 550 * DAYS
    
    # Output file
    output_dir = "logs"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    output_file = os.path.join(output_dir, "extreme_test_10000_result.json")
    
    initial_gold = sum([a.wealth + a.investment_wealth for a in engine.agents])
    print(f"Soberanía Monetaria Inicial: {initial_gold:.2f}")

    # Simulation loop
    print(f"Progreso: [", end="", flush=True)
    
    checkpoint_interval = 550 * 500 # Log progress every 500 days
    
    for tick in range(MAX_TICKS):
        engine.step()
        
        # Performance: We don't capture detailed snapshots every tick.
        # The 'metrics' object already captures daily history.
        
        # Visual progress bar and Console Update
        if tick % (MAX_TICKS // 20) == 0:
            print("#", end="", flush=True)
            
        if tick > 0 and tick % checkpoint_interval == 0:
            day = tick // 550
            alive = len([a for a in engine.agents if a.is_alive])
            print(f"] Día {day} | Vivos: {alive}/25 | [", end="", flush=True)

    print("] 100%")
    
    # Final Summary
    final_gold = sum([a.wealth + a.investment_wealth for a in engine.agents])
    alive_agents = [a for a in engine.agents if a.is_alive]
    alive_count = len(alive_agents)
    
    # Create a light-weight report
    report = {
        "summary": {
            "days_simulated": DAYS,
            "final_population": alive_count,
            "initial_gold": initial_gold,
            "final_gold": round(final_gold, 2),
            "gold_integrity": abs(final_gold - initial_gold) < 1.0,
            "average_survival": alive_count / 25.0,
        },
        "final_state": [
            {
                "id": a.id,
                "guild": a.guild,
                "wealth": round(a.wealth, 1),
                "hunger": round(a.hunger, 1),
                "debt": round(a.debt, 1)
            } for a in engine.agents
        ],
        # We only keep a subsample of daily metrics to keep file size small
        "daily_metrics_subsample": metrics.history[::100] # Every 100th day
    }
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2)
        
    print(f"\n--- TEST COMPLETADO ---")
    print(f"Supervivencia Final tras 10,000 días: {alive_count}/25")
    print(f"Integridad Monetaria: {'OK' if abs(final_gold - initial_gold) < 1.0 else 'FALLIDA'}")
    print(f"Resultados guardados en: {output_file}")

if __name__ == "__main__":
    run_stress_test_extreme()
