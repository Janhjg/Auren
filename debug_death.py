import json
import os
from Game.main import bootstrap_simulation

def run_diagnostic():
    print("--- INICIANDO DIAGNÓSTICO DE MORTALIDAD ---")
    engine, metrics = bootstrap_simulation()
    
    death_logs = []
    
    # Run for 1000 days or until deaths occur
    for tick in range(1000 * 550):
        # Capture state of everyone before the step
        for agent in engine.agents:
            if agent.is_alive:
                # We monitor them
                pass
        
        engine.step()
        
        # Check if anyone died this tick
        for agent in engine.agents:
            if not agent.is_alive and not hasattr(agent, 'death_recorded'):
                agent.death_recorded = True
                log_entry = {
                    "day": engine.time.day,
                    "tick": engine.time.tick,
                    "id": agent.id,
                    "guild": agent.guild,
                    "pos": agent.pos,
                    "wealth": agent.wealth,
                    "inv_wealth": agent.investment_wealth,
                    "hunger": agent.hunger,
                    "thirst": agent.thirst,
                    "hp": agent.hp,
                    "intention": agent.current_intention,
                    "inventory": [item.__class__.__name__ for item in agent.consumption_items],
                    "wheat": agent.total_wheat,
                    "bread": agent.total_investment_bread
                }
                death_logs.append(log_entry)
                print(f"!!! MUERTE DETECTADA: {agent.id} en Día {engine.time.day} | Motivo probable: {'HAMBRE' if agent.hunger <= 0 else 'SED' if agent.thirst <= 0 else 'OTRO'}")

        if len(death_logs) >= 25: # Everyone died
            break

    with open("logs/death_diagnostic.json", "w") as f:
        json.dump(death_logs, f, indent=2)
    
    print(f"--- DIAGNÓSTICO FINALIZADO: {len(death_logs)} muertes registradas ---")

if __name__ == "__main__":
    run_diagnostic()
