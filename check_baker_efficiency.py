import os
import sys
from Game.main import bootstrap_simulation

def run_diagnostic():
    engine, metrics = bootstrap_simulation()
    
    print("Iniciando auditoría de panaderos (1 día)...")
    for _ in range(550):
        engine.step()
        
    bakers = [a for a in engine.agents if a.guild == "PANADERO"]
    
    print("\n--- INFORME DE EFICIENCIA DE PANADEROS ---")
    print(f"{'ID':<12} | {'Work Ticks':<10} | {'Wheat Stock':<12} | {'Bread Produced':<12}")
    print("-" * 55)
    
    for b in bakers:
        log = b.activity_log
        bake_ticks = log.get("BAKE", 0)
        wheat_stock = b.total_wheat
        bread_produced = len(b.investment_bread)
        
        print(f"{b.id:<12} | {bake_ticks:<10} | {wheat_stock:<12} | {bread_produced:<12}")

if __name__ == "__main__":
    run_diagnostic()
