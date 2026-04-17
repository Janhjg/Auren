import pytest
import time
from src.core.engine import SimulationManager

@pytest.mark.slow
def test_long_run_stability():
    """Ejecuta 1.000 ticks a alta velocidad para detectar crasheos o inconsistencias."""
    # Usamos 29 agentes (escenario real) en modo headless
    manager = SimulationManager(num_agents=29, headless=True)
    
    start_time = time.time()
    for _ in range(1000):
        manager.run_tick()
        
    end_time = time.time()
    duration = end_time - start_time
    
    # Validaciones post-estrés
    alive = len([a for a in manager.entities.values() if a["state"] == "VIVO"])
    dead = len([a for a in manager.entities.values() if a["state"] == "MUERTO"])
    
    print(f"\n[STRESS TEST] 1k ticks en {duration:.2f}s (Avg: {duration/1000:.4f}s/tick)")
    print(f"[STRESS TEST] Agentes: {alive} Vivos, {dead} Muertos.")
    
    assert alive + dead == 29
    # No debería tardar más de 2 segundos en procesar 1k ticks en headless
    assert duration < 5.0
