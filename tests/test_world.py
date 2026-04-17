import os
import json
from src.world.generator import WorldGenerator

def test_world_generation_connectivity():
    """Valida que todos los nodos sean alcanzables desde el nodo capital (BFS)."""
    gen = WorldGenerator(seed=42)
    nodes = gen.generate_realm(num_nodes=10)
    
    visited = set()
    queue = [0]
    
    while queue:
        current = queue.pop(0)
        if current not in visited:
            visited.add(current)
            queue.extend(nodes[current]["connections"])
            
    assert len(visited) == 10, f"Grafo desconectado. Visitados: {visited}"

def test_world_persistence(tmp_path):
    """Valida que el guardado y carga de mundo funcione correctamente."""
    file_path = tmp_path / "test_world.json"
    gen = WorldGenerator(seed=123)
    gen.generate_realm(5)
    gen.save_to_file(str(file_path))
    
    assert os.path.exists(file_path)
    
    new_gen = WorldGenerator()
    assert new_gen.load_from_file(str(file_path))
    assert new_gen.seed == 123
    assert len(new_gen.nodes) == 5
