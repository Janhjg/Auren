import pytest
import os
import sys

# Inyectar src para los tests
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.core.engine import SimulationManager

def test_global_directed_migration():
    """
    PRUEBA DE RIGOR: ¿Los agentes perdidos encuentran la capital?
    Simulamos agentes en los extremos del mapa y validamos que reducen su distancia a la Capital.
    """
    # Headless para velocidad
    manager = SimulationManager(num_agents=10, headless=True)
    
    # Asegurar que el mundo tiene las distancias
    manager.gen.calculate_distances()
    
    # 1. Colocar todos los agentes en el nodo más lejano (o cualquiera que no sea el 0)
    far_nodes = [node_id for node_id, node in manager.nodes.items() if node["dist_to_capital"] > 2]
    if not far_nodes: far_nodes = [1] # Fallback si el mapa es pequeño
    
    for agent in manager.entities.values():
        agent["position"] = far_nodes[0]
        agent["hunger"] = 15.0 # Forzar pánico para que se muevan
        agent["inventory"]["bread"] = 0
        
    initial_dist_sum = sum(manager.nodes[a["position"]]["dist_to_capital"] for a in manager.entities.values())
    
    # 2. Ejecutar 20 turnos
    for _ in range(20):
        manager.run_tick()
        
    final_dist_sum = sum(manager.nodes[a["position"]]["dist_to_capital"] for a in manager.entities.values() if a["state"] == "VIVO")
    alive_count = len([a for a in manager.entities.values() if a["state"] == "VIVO"])
    
    print(f"\n[RIGOR] Suma Distancia Inicial: {initial_dist_sum}")
    print(f"[RIGOR] Suma Distancia Final (Vivos): {final_dist_sum}")
    print(f"[RIGOR] Agentes que llegaron o se acercaron: {alive_count}/10")
    
    # En un sistema dirigido, la distancia final DEBE ser menor que la inicial tras 20 ticks
    # asumiendo que el mapa tiene ~15 nodos.
    assert final_dist_sum < initial_dist_sum, "Los agentes no están navegando hacia la capital. El gradiente falló."

def test_metabolism_activity_rigor():
    """Valida que el multiplicador de actividad funcione (Músculo 2.0)."""
    manager = SimulationManager(num_agents=2, headless=True)
    
    # Agente 0 quieto, Agente 1 moviéndose
    manager.entities[0]["last_action"] = "IDLE"
    manager.entities[1]["last_action"] = "MOVE"
    manager.entities[0]["hunger"] = 100
    manager.entities[1]["hunger"] = 100
    
    from src.core.systems import apply_hunger_decay
    apply_hunger_decay(manager.entities, manager.nodes)
    
    # El agente 1 debería haber perdido más hambre que el 0
    assert manager.entities[1]["hunger"] < manager.entities[0]["hunger"]
    print(f"\n[RIGOR] Hambre Quieto: {manager.entities[0]['hunger']:.2f}")
    print(f"[RIGOR] Hambre Movimiento: {manager.entities[1]['hunger']:.2f}")
