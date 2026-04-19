import os
import sys
from Game.main import bootstrap_simulation

def run_precision_audit():
    # Simulate 5 days (5 x 550 = 2750 ticks)
    total_ticks = 2750
    engine, metrics = bootstrap_simulation()
    
    print(f"Iniciando auditoría de precisión (5 días / {total_ticks} ticks)...")
    for _ in range(total_ticks):
        engine.step()
        
    farmers = [a for a in engine.agents if a.guild.startswith("CAMPESINO")]
    bakers = [a for a in engine.agents if a.guild == "PANADERO"]
    
    print("\n--- INFORME DE ACAPARAMIENTO (CAMPESINOS) ---")
    print(f"{'ID':<12} | {'Bread Stock':<12} | {'Wealth':<10}")
    print("-" * 40)
    for f in farmers[:5]: # Solo los primeros 5 para brevedad
        print(f"{f.id:<12} | {len(f.consumption_items):<12} | {f.wealth:<10.2f}")
    
    print("\n--- INFORME DE CONVERSIÓN (PANADEROS) ---")
    print(f"{'ID':<12} | {'Wheat Stock':<12} | {'Total Bread Baked':<15}")
    print("-" * 45)
    for b in bakers:
        # Sumamos el inventario actual + lo que haya vendido
        total_baked = b.activity_log.get("BAKE", 0) * 0.15 # Tasa aproximada
        print(f"{b.id:<12} | {b.total_wheat:<12} | ~{total_baked:<15.0f}")

    total_wheat_in_system = sum(a.total_wheat for a in engine.agents)
    print(f"\nTRIGO TOTAL EN CIRCULACIÓN: {total_wheat_in_system}")

if __name__ == "__main__":
    run_precision_audit()
