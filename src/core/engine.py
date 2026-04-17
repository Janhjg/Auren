import time
import threading
import queue
import hashlib
import random
import sys
import os

# Inyectar la raíz del proyecto para permitir ejecuciones directas y modo paquete
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.world.generator import WorldGenerator
from src.core.systems import apply_hunger_decay, apply_instinctive_movement, build_spatial_grid, distribute_rumors, consume_resources, forage_resources, regenerate_node_resources
from src.ui.dashboard import SimulationDashboard

class SimulationManager:
    def __init__(self, num_agents=29, headless=False):
        self.headless = headless
        self.gen = WorldGenerator()

        self.world_path = "data/world_state.json"
        
        # Cargar o generar mundo
        if not self.gen.load_from_file(self.world_path):
            self.gen.generate_realm(15)
            self.gen.save_to_file(self.world_path)
            
        self.nodes = self.gen.nodes
        
        # Tier 1A: Forzar cálculo de distancias para el motor de instinto
        self.gen.calculate_distances()
        
        self.entities = {}
        self.num_agents = num_agents
        self.tick_count = 0
        
        # Async Message Bus (Queues)
        self.ai_request_queue = queue.Queue()
        self.ai_response_queue = queue.Queue()
        
        # Tier 1A: Caché Epistemológica y Semántica (MD5)
        self.semantic_cache = {}
        
        self.active_rumors = []
        
        self.initialize_agents()
        self.start_ai_worker()

    def start_ai_worker(self):
        """Worker en segundo plano para procesar llamadas al LLM destilado."""
        def ai_worker():
            # "Actor Híbrido Multitarea": Cargado en RAM una vez (simulado)
            print("[System] LLM Destilado Cargado en VRAM de forma persistente.")
            
            while True:
                request = self.ai_request_queue.get()
                if request is None:
                    break
                
                # Generar Prompt y MD5
                prompt = f"Agent {request['agent_id']} at tick {self.tick_count}: state {request.get('state')}"
                prompt_hash = hashlib.md5(prompt.encode('utf-8')).hexdigest()
                
                # Validación de Caché Semántico
                if prompt_hash in self.semantic_cache:
                    result = self.semantic_cache[prompt_hash]
                else:
                    # Simulación de Inferencia (Milisegundos con Qwen/TinyLlama finetuneado)
                    time.sleep(0.05) 
                    result = "Decisión calculada vía destilación"
                    self.semantic_cache[prompt_hash] = result
                
                response = {
                    "agent_id": request["agent_id"],
                    "action": "THINK",
                    "result": result,
                    "tick": self.tick_count,
                    "cached": prompt_hash in self.semantic_cache
                }
                self.ai_response_queue.put(response)
                self.ai_request_queue.task_done()
                
        self.ai_thread = threading.Thread(target=ai_worker, daemon=True)
        self.ai_thread.start()

    def initialize_agents(self):
        """Tier 0: Inicializa los 29 agentes distribuidos por el reino."""
        for i in range(self.num_agents):
            # Posición aleatoria para ver la migración a la capital
            start_pos = random.randint(0, len(self.nodes) - 1)
            self.entities[i] = {
                "id": i,
                "name": f"Agente {i:02d}",
                "hunger": 60.0,
                "inventory": {"bread": 1},
                "position": start_pos,
                "state": "VIVO",
                "last_action": "IDLE",
                "history": [start_pos]
            }

    def run_tick(self):
        """Ciclo vital del reino con Ecología e Instintos."""
        self.tick_count += 1
        
        # 1. Sistemas Ecológicos (Nodos)
        regenerate_node_resources(self.nodes)
        
        # 2. Percepción Espacial (O(log N))
        # Se genera ANTES del movimiento para que el instinto sepa dónde hay gente
        self.spatial_grid = build_spatial_grid(self.entities)
        
        # 3. Sistemas Mecánicos e Instintivos (Agentes)
        consume_resources(self.entities)
        forage_resources(self.entities, self.nodes)
        apply_hunger_decay(self.entities, self.nodes)
        
        # Movimiento dirigido por el instinto (Heurística de Pesos)
        apply_instinctive_movement(self.entities, self.nodes, self.spatial_grid)
        
        if self.active_rumors:
            self.active_rumors = distribute_rumors(self.nodes, self.active_rumors)
        
        # 2. IA / Decretos (Asíncrono)
        # Procesar respuestas de la IA sin bloquear el iterador
        while not self.ai_response_queue.empty():
            response = self.ai_response_queue.get()
            agent_id = response["agent_id"]
            if agent_id in self.entities:
                # Aplicar decisión (Ej: Quitar estado 'ThinkingState')
                pass
            self.ai_response_queue.task_done()

    def start(self, auto_tick=True, delay=1.0):
        if self.headless:
            try:
                while True:
                    self.run_tick()
                    if auto_tick:
                        time.sleep(delay)
            except KeyboardInterrupt:
                pass
            return

        dashboard = SimulationDashboard(self)

        
        try:
            with dashboard.live_context():
                while True:
                    self.run_tick()
                    dashboard.update()
                    
                    if auto_tick:
                        time.sleep(delay)
                    else:
                        input("Presiona Enter para el siguiente tick...")
        except KeyboardInterrupt:
            print("\nSimulación pausada por el Arquitecto.")

if __name__ == "__main__":
    manager = SimulationManager()
    manager.start(auto_tick=True, delay=1.0)
