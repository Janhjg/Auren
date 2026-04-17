import pytest
import random
from src.core.systems import consume_resources, forage_resources

def test_consume_bread_on_low_hunger():
    """Valida que un agente coma pan si tiene hambre < 50."""
    entities = {
        0: {
            "id": 0, 
            "hunger": 40.0, 
            "inventory": {"bread": 1}, 
            "state": "VIVO"
        }
    }
    
    consume_resources(entities)
    
    # Debe haber comido 1 pan y restaurado 40 de hambre (40 + 40 = 80)
    assert entities[0]["inventory"]["bread"] == 0
    assert entities[0]["hunger"] == 80.0

def test_no_consume_if_full():
    """Valida que un agente NO coma pan si tiene hambre > 50."""
    entities = {
        0: {
            "id": 0, 
            "hunger": 60.0, 
            "inventory": {"bread": 1}, 
            "state": "VIVO"
        }
    }
    
    consume_resources(entities)
    
    assert entities[0]["inventory"]["bread"] == 1
    assert entities[0]["hunger"] == 60.0

def test_foraging_from_node():
    """Valida que un agente recolecte pan si tiene poco (< 2) y el nodo tiene recursos."""
    entities = {
        0: {
            "id": 0, 
            "position": 1, 
            "inventory": {"bread": 0}, 
            "state": "VIVO",
            "last_action": "IDLE"
        }
    }
    nodes = {
        1: {"id": 1, "resources": {"bread": 100}, "capacity": 100, "name": "Zona Test"}
    }
    
    # Con 100/100, la prob es 1.0. Forzamos éxito.
    forage_resources(entities, nodes)
    
    # Debe haber recolectado 1 pan
    assert entities[0]["inventory"]["bread"] == 1
    assert nodes[1]["resources"]["bread"] == 99

def test_no_foraging_if_stocked():
    """Valida que un agente NO recolecte si ya tiene suficiente pan (>= 2)."""
    entities = {
        0: {
            "id": 0, 
            "position": 1, 
            "inventory": {"bread": 5}, 
            "state": "VIVO"
        }
    }
    nodes = {
        1: {"id": 1, "resources": {"bread": 10}, "name": "Zona Test"}
    }
    
    forage_resources(entities, nodes)
    
    assert entities[0]["inventory"]["bread"] == 5
    assert nodes[1]["resources"]["bread"] == 10
