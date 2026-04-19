import sys
import os

# Asegurar que el directorio de la aplicación es visible
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from src.core.engine import SimulationManager
from src.ui.dashboard import SimulationDashboard

if __name__ == "__main__":
    # 1. Inicializar Motor v30.3 (25 Agentes)
    manager = SimulationManager(num_agents=25)
    
    # 2. Inicializar Dashboard Visual
    dashboard = SimulationDashboard(manager)
    
    # 3. Lanzar con Contexto Live
    with dashboard.live_context():
        # Ejecutamos ticks infinitos operando el dashboard en cada uno
        while True:
            manager.run_tick()
            dashboard.update()
            import time
            time.sleep(0.1)
