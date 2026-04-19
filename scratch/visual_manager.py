import sys
import os

# Asegurar que el path incluya el src
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.core.engine import SimulationManager

def run_visual_simulation():
    """Ejecuta la simulación con el Dashboard visual completo (v29.3)."""
    print("--- Iniciando Gestor Visual de Auren (v29.3) ---")
    
    # headless=False para activar el Dashboard de Rich
    manager = SimulationManager(headless=False)
    
    # Iniciar con un delay de 0.1s para que sea visualmente placentero
    # auto_tick=True para que avance solo
    manager.start(auto_tick=True, delay=0.1)

if __name__ == "__main__":
    run_visual_simulation()
