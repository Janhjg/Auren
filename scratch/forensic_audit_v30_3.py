import sys
import os
sys.path.append(os.getcwd())

from src.core.engine import SimulationManager
import logging

def run_stress_test():
    print("--- Auditoría Forense Auren v30.3 (100 Días) ---")
    manager = SimulationManager(num_agents=25)
    
    # Simular 100 días (550 ticks * 100 = 55000 ticks)
    total_ticks = 550 * 100
    
    for i in range(total_ticks):
        manager.run_tick()
        
        if i % 5500 == 0:
            vivos = len([a for a in manager.entities.values() if a["state"] == "VIVO"])
            print(f"Día {i//550}: {vivos}/25 ciudadanos vivos. IPR: {getattr(manager, 'current_ipr', 0):.3f}")

    vivos_final = len([a for a in manager.entities.values() if a["state"] == "VIVO"])
    print(f"\nResultado Final: {vivos_final}/25 vivos.")
    
    if vivos_final == 25:
        print("ESTADO: HOMEOSTASIS TOTAL (25/25) - RESTAURACIÓN v30.3 VALIDADA.")
    else:
        print(f"ESTADO: FALLO CRÍTICO ({vivos_final}/25).")

if __name__ == "__main__":
    run_stress_test()
