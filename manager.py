import sys
import os

# Asegurar que el directorio src es visible
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from src.core.engine import SimulationManager

if __name__ == "__main__":
    # Configuración de inicio profesional
    # num_agents=29 por la lore del proyecto
    manager = SimulationManager(num_agents=29)
    
    # Iniciar simulación con auto-tick activado (1 seg por tick)
    manager.start(auto_tick=True, delay=1.0)
