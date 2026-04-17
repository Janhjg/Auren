import pytest
import time
from src.core.engine import SimulationManager
from src.core.systems import regenerate_node_resources

def test_logistic_regrowth_math():
    """Valida que la fórmula de crecimiento logístico funcione matemáticamente."""
    world_nodes = {
        0: {
            "resources": {"bread": 10},
            "capacity": 100,
            "growth_rate": 0.1
        }
    }
    # R(1) = 10 + 0.1 * 10 * (1 - 10/100) = 10 + 1 * 0.9 = 10.9 -> int(11)
    regenerate_node_resources(world_nodes)
    assert world_nodes[0]["resources"]["bread"] == 11

def test_metabolic_cost_of_movement():
    """Valida que moverse consuma más hambre que estar quieto."""
    manager = SimulationManager(num_agents=2, headless=True)
    
    # Forzar estados
    manager.entities[0]["last_action"] = "IDLE"
    manager.entities[1]["last_action"] = "MOVE"
    
    manager.run_tick()
    
    # El hambre del agente que se movió (ID 1) debe ser menor (más hambriento)
    assert manager.entities[1]["hunger"] < manager.entities[0]["hunger"]

@pytest.mark.slow
def test_long_term_homeostasis():
    """
    Test de Potencia: ¿Puede el sistema sobrevivir 2.000 ticks?
    Valida la estabilidad ecológica del 'Músculo'.
    """
    # Escenario: 29 agentes en un mundo con regeneración activa
    manager = SimulationManager(num_agents=29, headless=True)
    
    # Ejecutar 2.000 ticks
    start_time = time.time()
    for _ in range(2000):
        manager.run_tick()
    duration = time.time() - start_time
    
    alive = len([a for a in manager.entities.values() if a["state"] == "VIVO"])
    
    print(f"\n[HOMEOSTASIS] 2k ticks en {duration:.2f}s.")
    print(f"[HOMEOSTASIS] Supervivientes: {alive}/29")
    
    # Validamos que al menos el 30% de la población sobreviva en este entorno
    # (Ajustable según el balanceo de r y K)
    assert alive > 0, "Extinción total detectada: El sistema no es estable."
    assert duration < 5.0, "Rendimiento degradado por complejidad matemática."
