import os
import sys
from Game.main import bootstrap_simulation

def run_diagnostic():
    engine, metrics = bootstrap_simulation()
    
    # Run for 1 full day (550 ticks)
    print("Iniciando simulación de diagnóstico (1 día)...")
    for _ in range(550):
        engine.step()
        
    # Analyze Farmers
    farmers = [a for a in engine.agents if a.guild == "CAMPESINO"]
    
    print("\n--- INFORME DE EFICIENCIA DE CAMPESINOS ---")
    print(f"{'ID':<12} | {'Harvest':<8} | {'Travel':<8} | {'Sleep':<8} | {'Wheat':<8}")
    print("-" * 55)
    
    for f in farmers:
        log = f.activity_log
        # Approximate time spent in fields (assuming any movement or harvest is for wheat)
        harvest_ticks = log.get("HARVEST", 0)
        travel_ticks = log.get("SELL_WHEAT", 0) + log.get("COLLECT_WATER", 0) + log.get("BUY_BREAD", 0)
        sleep_ticks = log.get("SLEEP", 0)
        
        # Calculate theoretical yield based on ProductionSystem rate
        # rate = 25 / 200 = 0.125
        wheat_produced = len(f.investment_wheat)
        
        print(f"{f.id:<12} | {harvest_ticks:<8} | {travel_ticks:<8} | {sleep_ticks:<8} | {wheat_produced:<8}")

if __name__ == "__main__":
    run_diagnostic()
