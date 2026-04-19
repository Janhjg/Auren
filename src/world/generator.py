import json
import random
import os

class WorldGenerator:
    def __init__(self, seed=42):
        self.seed = seed
        self.nodes = {}
        self.capital_id = 0

    def generate_realm(self, num_nodes=37):
        """Genera el escenario formal de Auren (v7.0 Maestro)."""
        random.seed(self.seed)
        
        # 1. NODOS ESTRATÉGICOS (Urbanismo Centralizado v14.0: La Plaza de la Fuente)
        strategic_nodes = {
            0:  {"name": "Almacén Real", "pos": (50, 49), "type": "Capital", "res": {"gold": 0, "bread": 100, "wheat": 0}},
            4:  {"name": "Molino", "pos": (49, 50), "type": "Industrial", "res": {"wheat": 0, "bread": 0}},

            
            1: {"name": "Campo A", "pos": (15, 15), "type": "Rural", "res": {"wheat": 100, "gold": 0}},
            2: {"name": "Campo B", "pos": (85, 15), "type": "Rural", "res": {"wheat": 100, "gold": 0}},
            3: {"name": "Campo C", "pos": (50, 90), "type": "Rural", "res": {"wheat": 100, "gold": 0}},
        }

        # 2. Generar Nodos de Residencia (Anillo Urbano)
        import math
        for i in range(num_nodes):
            if i in strategic_nodes:
                data = strategic_nodes[i]
                self.nodes[i] = {
                    "id": i,
                    "name": data["name"],
                    "type": data["type"],
                    "pos": data["pos"],
                    "resources": data["res"],
                    "connections": []
                }
            else:
                # Residencias en anillo concéntrico radio 5-12
                angle = random.uniform(0, 2 * math.pi)
                radius = random.uniform(5, 12)
                px = 50 + radius * math.cos(angle)
                py = 50 + radius * math.sin(angle)
                
                self.nodes[i] = {
                    "id": i,
                    "name": f"Residencia {i}",
                    "type": "Residencial",
                    "pos": (round(px, 2), round(py, 2)),
                    "resources": {"bread": 0},
                    "connections": []
                }

        
        return self.nodes

    def calculate_distances(self):
        """
        Tier 1A: Métrica de Navegación Euclidiana.
        Calcula distancias reales entre nodos conectados.
        """
        import math
        for node in self.nodes.values():
            node["distances"] = {}
            for target_id, target in self.nodes.items():
                if target_id != node["id"]:
                    d = math.sqrt((node["pos"][0] - target["pos"][0])**2 + 
                                  (node["pos"][1] - target["pos"][1])**2)
                    node["distances"][target_id] = round(d, 2)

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
