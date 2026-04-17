import pytest
from src.core.systems import apply_hunger_decay, apply_movement_markov

def test_hunger_decay_logic():
    """Valida que el hambre baje más rápido (logísticamente) con niveles bajos."""
    # Agente 1: Hambre alta (100)
    # Agente 2: Hambre baja (10)
    entities = {
        0: {"id": 0, "hunger": 100.0, "state": "VIVO"},
        1: {"id": 1, "hunger": 10.0, "state": "VIVO"}
    }
    
    # Tick 1
    apply_hunger_decay(entities, {})
    
    decay_agent_high = 100.0 - entities[0]["hunger"]
    decay_agent_low = 10.0 - entities[1]["hunger"]
    
    # El decaimiento del agente con hambre baja debe ser mayor debido al factor logístico
    assert decay_agent_low > decay_agent_high
    assert entities[1]["hunger"] < 10.0

def test_agent_death():
    """Valida que el agente pase a estado MUERTO al llegar a 0 de hambre."""
    entities = {0: {"id": 0, "hunger": 0.1, "state": "VIVO"}}
    
    # Forzar decaimiento masivo
    for _ in range(5):
        apply_hunger_decay(entities, {})
        
    assert entities[0]["hunger"] == 0
    assert entities[0]["state"] == "MUERTO"

def test_movement_markov_boundaries(mock_world):
    """Valida que los agentes solo se muevan a nodos conectados en cada salto."""
    entities = {0: {"id": 0, "position": 0, "history": [0], "state": "VIVO"}}
    nodes = mock_world.nodes
    
    # Forzar muchos intentos de movimiento
    found_movement = False
    for _ in range(50):
        prev_pos = entities[0]["position"]
        apply_movement_markov(entities, nodes)
        current_pos = entities[0]["position"]
        
        if current_pos != prev_pos:
            found_movement = True
            # Verificar que el nuevo nodo estaba en las conexiones del nodo previo
            assert current_pos in nodes[prev_pos]["connections"]
            
    assert found_movement, "El agente nunca se movió en 50 intentos"
