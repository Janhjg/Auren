import sys
import os

# Añadir la raíz del proyecto al path
sys.path.append(os.getcwd())

from src.core.engine import SimulationManager

def quick_test():
    print("--- INICIANDO TEST DE MOTOR (HEADLESS) ---")
    manager = SimulationManager(num_agents=5, headless=True)
    manager.initialize_agents()
    
    for i in range(1, 11):
        try:
            manager.run_tick()
            print(f"Tick {manager.tick_count} completado. IS: {getattr(manager, 'stability_index', 'N/A')}")
        except Exception as e:
            print(f"FALLO EN TICK {i}: {e}")
            import traceback
            traceback.print_exc()
            break
    print("--- TEST FINALIZADO ---")

if __name__ == "__main__":
    quick_test()
