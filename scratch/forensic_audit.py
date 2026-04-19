# scratch/forensic_audit.py
import sys
import os
sys.path.append(os.getcwd())

from src.core.engine import SimulationManager

def run_forensic_audit():
    print("--- INICIANDO AUDITORÍA FORENSE (Sujeto: Agente 0) ---")
    manager = SimulationManager(headless=True)
    
    # Asegurar que el Agente 0 esté vivo
    a0 = manager.entities[0]
    print(f"Estado Inicial - Perfil: {a0['perfil']} | Oro: {a0['inventory']['gold']} | Pan: {a0['inventory']['bread']}")
    
    ticks_to_run = 3000
    for tick in range(ticks_to_run):
        manager.run_tick()
        
        # Reporte Tick-by-Tick del Agente 0
        if a0["state"] == "VIVO":
            if tick % 50 == 0 or a0["hunger"] < 80: # Ver más detalle cuando tiene hambre
                print(f"T:{tick:04d} | Hunger: {a0['hunger']:.2f} | Bread: {a0['inventory']['bread']} | HP: {a0['hp']:.2f} | Last: {a0['last_action']}")
        else:
            print(f"!!! AGENTE 0 HA MUERTO EN TICK {tick} !!!")
            print(f"Final Stats: {a0}")
            break

if __name__ == "__main__":
    run_forensic_audit()
