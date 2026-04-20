import os
from Game.main import bootstrap_simulation
from Game.core.engine import Engine
from Game.systems.economy import EconomySystem
import json

def run_stress_test_100_days():
    print("--- INICIANDO TEST DE ESTRÉS DE 100 DÍAS ---")
    engine, metrics = bootstrap_simulation()
    
    # 100 Days = 100 * 550 Ticks = 55,000 Ticks
    MAX_TICKS = 550 * 100
    
    # Output file
    output_dir = "logs"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    output_file = os.path.join(output_dir, "stress_test_100_result.json")
    
    # Setup state for logging "absolutely everything" at key intervals
    detailed_history = []
    
    initial_gold = sum([a.wealth + a.investment_wealth for a in engine.agents])
    print(f"Soberanía Monetaria Inicial: {initial_gold:.2f}")

    def capture_snapshot(eng, d_hist):
        economy_sys = next(s for s in eng.systems if isinstance(s, EconomySystem))
        alive_agents = [a for a in eng.agents if a.is_alive]
        
        snapshot = {
            "day": eng.time.day,
            "tick": eng.time.tick,
            "phase": eng.time.get_phase(),
            "population": len(alive_agents),
            "prices": {
                "trigo": round(economy_sys.p_trigo, 2),
                "pan": round(economy_sys.p_pan_retail, 2)
            },
            "monetary": {
                "total_gold": round(sum(a.wealth + a.investment_wealth for a in eng.agents), 2),
                "delta": round(sum(a.wealth + a.investment_wealth for a in eng.agents) - initial_gold, 2)
            },
            "agent_summary": [
                {
                    "guild": a.guild,
                    "id": a.id,
                    "wealth": round(a.wealth, 1),
                    "inv_wealth": round(a.investment_wealth, 1),
                    "hunger": round(a.hunger, 1),
                    "alive": a.is_alive
                } for a in eng.agents
            ]
        }
        d_hist.append(snapshot)

    # Simulation loop
    print(f"Progreso: [", end="", flush=True)
    for tick in range(MAX_TICKS):
        engine.step()
        
        # Log 5 times per day (every 110 ticks)
        if tick % 110 == 0:
            capture_snapshot(engine, detailed_history)
            
        # Visual progress bar
        if tick % (MAX_TICKS // 20) == 0:
            print("#", end="", flush=True)
            
    print("] 100%")
    
    # Final Summary
    final_gold = sum([a.wealth + a.investment_wealth for a in engine.agents])
    alive_count = len([a for a in engine.agents if a.is_alive])
    
    report = {
        "summary": {
            "days_simulated": 100,
            "final_population": alive_count,
            "initial_gold": initial_gold,
            "final_gold": final_gold,
            "gold_integrity": abs(final_gold - initial_gold) < 1.0,
            "average_survival": alive_count / 25.0
        },
        "daily_metrics": metrics.history,
        "detailed_snapshots": detailed_history
    }
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2)
        
    print(f"\n--- TEST COMPLETADO ---")
    print(f"Supervivencia Final: {alive_count}/25")
    print(f"Integridad Monetaria: {'OK' if abs(final_gold - initial_gold) < 1.0 else 'FALLIDA'}")
    print(f"Resultados guardados en: {output_file}")

if __name__ == "__main__":
    run_stress_test_100_days()
