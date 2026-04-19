import sys
import os
import time

# Ensure root is in path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.core.engine import SimulationManager

def debug_hang():
    print("--- Iniciando Depuracion de Hang (Tick 89) ---")
    manager = SimulationManager(headless=True)
    
    for i in range(200):
        start_time = time.time()
        print(f"Tick {i:04d}...", end="", flush=True)
        manager.run_tick()
        end_time = time.time()
        print(f" OK ({end_time - start_time:.4f}s)")
        
        if vivos := len([a for a in manager.entities.values() if a["state"] == "VIVO"]) == 0:
            print("Extincion")
            break

if __name__ == "__main__":
    debug_hang()
