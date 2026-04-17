import pytest
import sys
import os

# Asegurar que el src sea importable
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.core.engine import SimulationManager
from src.world.generator import WorldGenerator

@pytest.fixture
def mock_world():
    """Fixture que genera un mundo de prueba controlado con la semilla 42."""
    gen = WorldGenerator(seed=42)
    gen.generate_realm(num_nodes=5)
    return gen

@pytest.fixture
def manager_headless():
    """Fixture que inicializa el manager en modo headless para pruebas rápidas."""
    # Usamos menos agentes para tests unitarios rápidos
    return SimulationManager(num_agents=5, headless=True)

@pytest.fixture
def entities_sample():
    """Fixture con un set de entidades predefinido para testear sistemas."""
    return {
        0: {"id": 0, "hunger": 100.0, "position": 0, "state": "VIVO", "history": [0]},
        1: {"id": 1, "hunger": 10.0, "position": 1, "state": "VIVO", "history": [0]}
    }
