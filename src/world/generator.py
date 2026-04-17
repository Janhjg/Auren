import json
import random
import os

class WorldGenerator:
    def __init__(self, seed=42):
        self.seed = seed
        self.nodes = {}
        self.capital_id = 0

    def generate_realm(self, num_nodes=10):
        """Genera un grafo de nodos interconectados procedimentalmente."""
        random.seed(self.seed)
        
        # 1. Crear nodos
        for i in range(num_nodes):
            self.nodes[i] = {
                "id": i,
                "name": f"Zona {i}" if i != 0 else "Nodo Capital",
                "type": "Capital" if i == 0 else "Rural",
                "resources": {"bread": 100 if i == 0 else 10},
                "capacity": 300 if i == 0 else 50,
                "growth_rate": 0.005,
                "connections": []
            }
        
        # 2. Crear conexiones (Grafo conectado)
        for i in range(num_nodes):
            # Conectar con el siguiente para asegurar que esté todo unido
            next_node = (i + 1) % num_nodes
            if next_node not in self.nodes[i]["connections"]:
                self.nodes[i]["connections"].append(next_node)
                self.nodes[next_node]["connections"].append(i)
                
            # Añadir 1-2 conexiones aleatorias extras
            extra_conns = random.randint(1, 2)
            for _ in range(extra_conns):
                target = random.randint(0, num_nodes - 1)
                if target != i and target not in self.nodes[i]["connections"]:
                    self.nodes[i]["connections"].append(target)
                    self.nodes[target]["connections"].append(i)
        
        self.calculate_distances()
        return self.nodes

    def calculate_distances(self):
        """
        Tier 1A: Métrica de Navegación Global.
        Calcula la distancia mínima de cada nodo al Nodo Capital (ID 0) usando BFS.
        """
        capital_id = self.capital_id
        # Reset distances
        for node in self.nodes.values():
            node["dist_to_capital"] = 999
            
        queue = [(capital_id, 0)]
        visited = {capital_id}
        self.nodes[capital_id]["dist_to_capital"] = 0
        
        while queue:
            current_id, dist = queue.pop(0)
            
            for neighbor_id in self.nodes[current_id]["connections"]:
                if neighbor_id not in visited:
                    visited.add(neighbor_id)
                    self.nodes[neighbor_id]["dist_to_capital"] = dist + 1
                    queue.append((neighbor_id, dist + 1))

    def save_to_file(self, path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            json.dump({"seed": self.seed, "nodes": self.nodes}, f, indent=4)
        print(f"Reino guardado en {path}")

    def load_from_file(self, path):
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.seed = data["seed"]
                self.nodes = {int(k): v for k, v in data["nodes"].items()}
                
                # Tier 1A: Asegurar que el gradiente existe
                self.calculate_distances()
            return True
        return False

if __name__ == "__main__":
    # Test rápido de generación
    gen = WorldGenerator()
    path = "data/world_state.json"
    
    if not gen.load_from_file(path):
        gen.generate_realm(15)
        gen.save_to_file(path)
    else:
        # Forzar guardado para persistir las distancias si se calcularon al cargar
        gen.save_to_file(path)
        print(f"Reino cargado y actualizado con distancias en {path}")
