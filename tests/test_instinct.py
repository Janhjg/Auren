import math
import random
from src.core.systems import apply_instinctive_movement

def test_instinct_towards_bread():
    """Valida que un agente hambriento prefiera el nodo con más pan."""
    entities = {
        0: {
            "id": 0, 
            "hunger": 10.0, # Estado de pánico
            "position": 0, 
            "inventory": {"bread": 0}, 
            "state": "VIVO",
            "history": [0]
        }
    }
    
    # Nodo 0 está conectado a 1 (pobre) y 2 (rico)
    world_nodes = {
        0: {"connections": [1, 2]},
        1: {"resources": {"bread": 0}},
        2: {"resources": {"bread": 1000}}
    }
    
    spatial_grid = {} # Mundo vacío de gente
    
    # Ejecutamos 10 veces para asegurar consistencia estadística
    choices = []
    for _ in range(20):
        # Reset position
        entities[0]["position"] = 0
        apply_instinctive_movement(entities, world_nodes, spatial_grid)
        choices.append(entities[0]["position"])
        
    # El nodo 2 (rico) debe haber sido elegido la gran mayoría de las veces
    count_rich = choices.count(2)
    print(f"Instinto: El agente eligió el nodo rico {count_rich}/20 veces.")
    # El peso base del pan + la distancia debe ganar abrumadoramente
    assert count_rich >= 11, "El instinto no está priorizando el pan correctamente."

def test_crowd_avoidance():
    """Valida que los agentes prefieran nodos menos saturados si el pan es igual."""
    entities = {
        0: {
            "id": 0, 
            "hunger": 10.0, # Pánico para forzar movimiento
            "position": 0, 
            "inventory": {"bread": 0}, 
            "state": "VIVO",
            "history": [0]
        }
    }
    
    world_nodes = {
        0: {"connections": [1, 2]},
        1: {"resources": {"bread": 100}},
        2: {"resources": {"bread": 100}}
    }
    
    # El nodo 1 está lleno de gente, el 2 está vacío
    spatial_grid = {
        1: [10, 11, 12, 13, 14, 15], # 6 personas
        2: [] # 0 personas
    }
    
    choices = []
    for _ in range(20):
        entities[0]["position"] = 0
        apply_instinctive_movement(entities, world_nodes, spatial_grid)
        choices.append(entities[0]["position"])
        
    count_empty = choices.count(2)
    print(f"Evasión: El agente eligió el nodo vacío {count_empty}/20 veces.")
    # Debe preferir el nodo 2 la mayoría de las veces por la penalización de multitud
    assert count_empty >= 8, "El instinto no está evitando las multitudes correctamente."
