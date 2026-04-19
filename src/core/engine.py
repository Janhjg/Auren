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
from src.ui.dashboard import SimulationDashboard
from .agent_stats import StatManager
from .systems import conduct_local_trade, regenerate_wheat
from .market import Market
from src.core.systems import (
    apply_biological_status, regenerate_wheat, apply_bakery_work,
    conduct_local_trade, apply_economic_maintenance,
    calculate_stability_index, consume_resources, build_spatial_grid
)

class SimulationManager:
    def __init__(self, num_agents=25, headless=False):
        self.headless = headless
        self.gen = WorldGenerator()

        self.world_path = "data/world_state.json"
        
        # Cargar o generar mundo
        if not self.gen.load_from_file(self.world_path):
            self.gen.generate_realm() # Usa el default de 37 del Tratado v2.0
            self.gen.save_to_file(self.world_path)
            
        self.nodes = self.gen.nodes
        
        # Tier 1A: Forzar cálculo de distancias para el motor de instinto
        self.gen.calculate_distances()
        
        self.entities = {}
        self.num_agents = num_agents
        self.tick_count = 0
        
        # v20.0: ESCALA TEMPORAL RECALIBRADA
        self.TICKS_PER_DAY = 550
        self.TICKS_PER_HOUR = 50 # Nominalmente 50t = 1h (Día de 11h según visual)

        
        # Async Message Bus (Queues)
        self.ai_request_queue = queue.Queue()
        self.ai_response_queue = queue.Queue()
        
        # Tier 1A: Caché Epistemológica y Semántica (MD5)
        self.semantic_cache = {}
        
        self.active_rumors = []
        
        # v13.10: Calibración Estabilizadora (Menor sensibilidad a spikes de demanda)
        # v14.2: VELOCIDAD DE DESCUBRIMIENTO DE PRECIOS (Auto-regulación pura)
        # alpha=0.25 permite que el mercado reaccione antes de la extinción
        self.market_pan = Market("Pan", P_ref=0.50, eps_d=1.5, eps_s=1.0, alpha=0.0)
        self.market_trigo = Market("Trigo", P_ref=0.15, eps_d=1.2, eps_s=1.0, alpha=0.0)
        self.daily_accumulators = {
            'trigo': {'demand': 0.0, 'supply': 0.0},
            'pan': {'demand': 0.0, 'supply': 0.0}
        }
        self.current_ipr = 1.0 # Índice de Precios del Reino inicial
        
        # Auditoría Forense (v8.1)
        # Tier 1A: Telemetría v11.6
        self.stats = {
            "pan_producido_hoy": 0.0,
            "pan_consumido_hoy": 0.0,
            "stock_pan_hist": [], # v12.3: Nueva estadística de tendencia
            "vel_produccion": 0.0,
            "vel_consumo": 0.0,
            "agua_consumida_hoy": 0.0, # v13.0: Telemetría
            "distancia_recorrida_hoy": 0.0, # v13.0: Telemetría
            "p_trigo_hist": [0.1],
            "p_pan_hist": [0.5]
        }
        
        # Auditoría Forense: Identificadores de Log Directo
        if not os.path.exists("logs"): os.makedirs("logs")
        self.log_file = "logs/economy.csv"
        with open(self.log_file, "w") as f:
            f.write("tick,ipr,p_trigo,p_pan,treasury,pop_viva,stability\n")
        
        self.event_log = "logs/events.csv"
        with open(self.event_log, "w") as f:
            f.write("tick,subject_id,event_type,value,detail\n")
        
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
        # Roles directos del rediseño Feudal v11: 25 habitantes exactos.
        perfiles = (
            ["Rey"] * 1 +
            ["Noble"] * 2 +
            ["Campesino"] * 19 + 
            ["Panadero"] * 2 + 
            ["Almacenero"] * 1
        )
        
        for i in range(self.num_agents):
            perfil = perfiles[i]
            
            # Asignar Casa (Nodos 6-34)
            home_node = random.randint(6, 34)
            start_pos = home_node
            
            # Riqueza inicial por perfil v30.3: ABUNDANCIA DORADA
            wealth = 15.0 # Por defecto para Campesinos
            
            target_node = home_node
            wheat_inicial = 0
            
            if perfil == "Rey": wealth = 3000.0; target_node = 0; start_pos = 0
            elif perfil == "Noble": wealth = 20.0; target_node = 0; start_pos = 0 # Relocated to Hub v23.1
            elif perfil == "Almacenero": 
                wealth = 10.0 # Oro personal inicial
                target_node = 0; start_pos = 0 
                # v30.1: BOLSILLOS SEPARADOS (Capital de Giro)
                inv_extra = {"oro_negocio": 60.0, "bread_negocio": 0}
            elif perfil == "Panadero": 
                wealth = 10.0 # Oro personal inicial
                target_node = 0; start_pos = 0; wheat_inicial = 5; bread_inicial = 5
                # v30.3: DOBLE CONTABILIDAD (Inversión Silenciosa)
                inv_extra = {"oro_negocio": 50.0, "trigo_negocio": 35, "pan_negocio": 35}
            
            elif perfil == "Campesino": 
                wealth = 15.0
                target_node = (i % 3) + 1
                # Asignación de Feudos (v11.2): Noble 1 o Noble 2
                agent_senor_id = 1 if i < 12 else 2 # 9 para uno, 10 para otro
            
            start_coords = self.nodes[start_pos]["pos"]
            agente = {
                "id": i,
                "name": f"Agente {i:02d}",
                "perfil": perfil,
                "senor_id": agent_senor_id if perfil == "Campesino" else None,
                "state": "VIVO",
                "hp": 100.0,
                "hunger": 100.0, # v28.1: Necesidades al máximo
                "thirst": 100.0,
                "fatigue": 0.0,
                "stamina": 100.0, # v28.1: Stamina al máximo
                "moral": 100.0, # v29.3: Moral perfecta al inicio
                "stress": 0.0,  # v29.3: Estrés nulo al inicio
                "reputation": 50.0,
                "skill_level": 1,
                "experience": 0.0,
                "inventory": {"gold": wealth, "bread": 10 if perfil != "Panadero" else 40, "wheat": wheat_inicial, "water": 100},
                "debt": {"amount": 0.0, "creditor": None, "interest_rate": 0.05},
                "position": start_coords,
                "home_node": home_node,
                "target_node": target_node,
                "at_node_id": start_pos,
                "last_action": "IDLE",
                "history": [start_coords],
                "t_ayuno": 0
            }

            # v30.1: Aplicar cuentas de negocio si existen
            if 'inv_extra' in locals():
                agente["inventory"].update(inv_extra)
                del inv_extra # Limpiar para el siguiente agente

            self.entities[i] = agente


    def log_event(self, subject_id, event_type, value, detail):
        """Tier 1A: Bus de Eventos Forenses."""
        with open(self.event_log, "a") as f:
            f.write(f"{self.tick_count},{subject_id},{event_type},{value:.4f},{detail}\n")

    def run_tick(self):
        """Tier 1A: Loop de Tick Maestro v7.0 (Tratado v2.0)."""
        self.tick_count += 1
        
        # 1. BIOLOGÍA Y CONSUMO (v30.3: Sincronización metabólica nuclear)
        apply_biological_status(self.entities, self.daily_accumulators, self.TICKS_PER_DAY, self)
        consume_resources(self.entities, self.daily_accumulators, self)
        regenerate_wheat(self.entities, self.nodes, self.market_trigo, self.daily_accumulators, self.tick_count)
        
        # Procesamos a todos los agentes en cada tick para asegurar supervivencia
        for agent_id, agent in self.entities.items():
            if agent["state"] == "MUERTO": continue
            
            # A) METABOLISMO (v28.3: 0.109/tick = 60 puntos/día)
            agent["hunger"] = max(0, agent["hunger"] - 0.109)
            agent["thirst"] = max(0, agent["thirst"] - 0.065)
            
            # B) NUTRICIÓN (v28.3: Umbral 40% | Ganancia +60)
            if agent["hunger"] < 40.0 and agent["inventory"].get("bread", 0) >= 1:
                agent["inventory"]["bread"] -= 1
                agent["hunger"] = min(100.0, agent["hunger"] + 60.0)
                self.log_event(agent_id, "EAT", 1, f"Hambre restaurada a {agent['hunger']:.1f}")
            
            # C) HIDRATACIÓN (Auto-rellenado en nodos de agua)
            if agent.get("at_node_id") in [0, 4, 5, 35, 36]: # Nodos con agua
                agent["thirst"] = 100.0
                agent["inventory"]["water"] = 15
            elif agent["thirst"] < 50 and agent["inventory"].get("water", 0) >= 1:
                agent["inventory"]["water"] -= 1
                agent["thirst"] = min(100.0, agent["thirst"] + 50.0)

            # D) FATIGA Y HP
            # D) FATIGA Y HP (v30.3: Unificación Biológica)
            is_biological_sleep = agent.get("is_sleeping", False)
            is_night_sleep = (self.tick_count % 550 < 138) and (agent["at_node_id"] == agent["home_node"])
            agent["is_sleeping"] = is_biological_sleep or is_night_sleep

            if agent["is_sleeping"]:
                agent["fatigue"] = max(0, agent["fatigue"] - 0.70)
                agent["hp"] = min(100.0, agent["hp"] + 0.5)
            else:
                agent["fatigue"] = min(100.0, agent["fatigue"] + 0.02)
            
            # E) MUERTE POR INANICIÓN/SED (v29.3: Margen de 2 días = 0.09)
            if agent["hunger"] <= 0 or agent["thirst"] <= 0:
                agent["hp"] -= 0.09 
            
            if agent["hp"] <= 0:
                agent["state"] = "MUERTO"
                self.log_event(agent_id, "DEATH", 0, f"Perfil: {agent['perfil']} | Razon: Inanicion/Sed")

        # 2. ÁRBOL DE DECISIÓN (Hormonal & Heurístico)
        import random
        for agent_id, agent in self.entities.items():
            if agent["state"] == "MUERTO": continue
            # v13.3: Metabolismo ARMONIZADO (Ya se resta en apply_biological_status)
            current_pos = agent["position"]

            target_node_id = None
            
            # Prio 1: RECARGA DE AGUA (v30.3 Rescue: Hidratación Preventiva)
            if agent["inventory"].get("water", 0) < 20: 
                target_node_id = 36 # Fuente de Agua

            
            # Prio 2: ABASTECIMIENTO PREVENTIVO (v15.3: El Almacén es el único Punto de Venta)
            needs_bread = False
            if agent["perfil"] in ["Rey", "Noble"]:
                if agent["inventory"].get("bread", 0) < 4 or agent["hunger"] < 70:
                    needs_bread = True
            else:
                if agent["inventory"].get("bread", 0) < 3 or agent["hunger"] < 80:
                    needs_bread = True
            
            if needs_bread and agent["inventory"]["gold"] >= self.market_pan.P:
                target_node_id = 0 # SE COMPRA EN EL ALMACÉN (Nodo 0)



            # Prio 3: BIOLOGÍA ESTÁNDAR
            elif agent["stamina"] < 20 or agent["fatigue"] > 80:
                target_node_id = agent["home_node"]
            
            # Prio 4: ESTRÉS (X > 80)
            elif agent["stress"] > 80:
                target_node_id = 35 # Taberna

            # Prio 5: TRABAJO Y LOGÍSTICA (v20.2: Branched Schedules)
            else:
                day_tick = self.tick_count % self.TICKS_PER_DAY
                
                # --- TURNO DE SERVICIO (Almacenero, Panadero) ---
                if agent["perfil"] in ["Almacenero", "Panadero"]:
                    if day_tick < 80: 
                        target_node_id = agent["home_node"]
                        agent["last_action"] = "PREP_TRADE"
                    
                    # Lógica de Servicio (Hub por la mañana v27.0)
                    elif day_tick < 238:
                        target_node_id = 0 # Hub
                        agent["last_action"] = "PUBLIC_SERVICE"
                    
                    elif day_tick < 500:
                        # Si es Panadero, va al molino si tiene trigo
                        if agent["perfil"] == "Panadero":
                            target_node_id = 4 if agent["inventory"].get("wheat", 0) >= 10 else 0
                            agent["last_action"] = "WORK"
                        else: # Almacenero se queda en el Hub o descansa
                            target_node_id = 0
                            agent["last_action"] = "PUBLIC_SERVICE"
                    else:
                        target_node_id = agent["home_node"]
                        agent["last_action"] = "REST"

                # --- TURNO UNIFICADO (Población Civil v27.0) ---
                else:
                    if day_tick < 138:
                        target_node_id = agent["home_node"]
                        agent["last_action"] = "SLEEP"
                    
                    # MERCADO UNIFICADO (Mañana)
                    elif day_tick < 238:
                        # Ir al Hub si falta pan para llegar a la reserva (4 panes)
                        if agent["inventory"].get("bread", 0) < 4 and agent["perfil"] != "Rey":
                            target_node_id = 0
                        else:
                            target_node_id = agent["home_node"]
                        agent["last_action"] = "MORNING_MARKET"
                    
                    # TRABAJO UNIFICADO (Resto del día)
                    elif day_tick < 500:
                        if agent["perfil"] == "Campesino":
                            target_node_id = (agent["id"] % 3) + 1 # Feudos 1, 2, 3
                        else:
                            target_node_id = 0 # Nobles supervisan el Hub
                        agent["last_action"] = "WORK"
                    else:
                        target_node_id = agent["home_node"]
                        agent["last_action"] = "REST"




            # v13.0: FÍSICA DE NAVEGACIÓN (Prohibido Teletransporte)
            if target_node_id is not None:
                target_pos = self.nodes[target_node_id]["pos"]
                dx = target_pos[0] - current_pos[0]
                dy = target_pos[1] - current_pos[1]
                dist = (dx**2 + dy**2)**0.5
                
                if dist > 0:
                    # v19.0: VELOCIDAD ESTÁNDAR (2.5) para maximizar la velocidad de circulación (V)
                    speed = 2.5
                    if dist <= speed:
                        agent["position"] = target_pos
                    else:
                        agent["position"] = (
                            current_pos[0] + (dx/dist) * speed,
                            current_pos[1] + (dy/dist) * speed
                        )
                    agent["last_action"] = "MOVE"
                    agent["at_node_id"] = None
                    self.stats["distancia_recorrida_hoy"] += speed
                else:
                    agent["position"] = target_pos # Arribo exacto
                    agent["last_action"] = "AT_NODE"
                    agent["at_node_id"] = target_node_id # v13.0: Arribo confirmado



            # v13.6: Limpieza de flags
            if agent["perfil"] == "Almacenero":
                if target_node_id == 0: agent["visited_castle"] = True
                if target_node_id == 5: agent["visited_castle"] = False


        # 3. ACCIÓN (Producción Fija y Consumo)

        regenerate_wheat(self.entities, self.nodes, self.market_trigo, self.daily_accumulators, self.tick_count)
        
        # 2. Trabajo en Panadería (v11)
        apply_bakery_work(self.entities, self.nodes, self.market_trigo, self.market_pan, self.daily_accumulators, self.tick_count, self)

        
        # 3. Logística Gremial Manual Y Comercio Local (Centralizado)
        conduct_local_trade(self.entities, self.nodes, self.market_trigo, self.market_pan, self.daily_accumulators, self.tick_count, self)
        
        # --- CIERRE DIARIO (v20.0) ---
        # v14.4: REFORMA MONETARIA (Teoría Cuantitativa del Dinero)
        # Ajustamos precios basándonos en la masa monetaria y stock total del mundo
        if self.tick_count > 0 and self.tick_count % self.TICKS_PER_DAY == 0:

            # 1. Calcular Masa Monetaria Circulante (v21.9: Sin el Tesoro del Rey)
            circulating_gold = sum(a["inventory"].get("gold", 0) for a in self.entities.values() if a["perfil"] != "Rey" and a["state"] == "VIVO")
            
            # v22.1: ANCLAJE DE STOCK EN EL HUB (Lo que hay a la venta real)
            # El precio se basa solo en lo que el Almacenero tiene o lo que hay en el Hub
            hub_stock_bread = sum(n["resources"].get("bread", 0) for n in self.nodes.values() if n["id"] == 0)
            almacenero = next((a for a in self.entities.values() if a["perfil"] == "Almacenero"), None)
            if almacenero: hub_stock_bread += almacenero["inventory"].get("bread", 0)
            
            hub_stock_wheat = sum(n["resources"].get("wheat", 0) for n in self.nodes.values() if n["id"] == 0)

            # 2. Ajustar Precios Macroeconómicos (DESACTIVADO POR DECRETO REAL v30.3)
            # new_p_t = self.market_trigo.adjust_macro_price(circulating_gold, max(1.0, hub_stock_wheat), k_factor=0.01)
            # new_p_b = self.market_pan.adjust_macro_price(circulating_gold, max(1.0, hub_stock_bread), k_factor=0.05)
            
            # Suelos de seguridad (v22.1: Libertad de mercado total con suelo vital técnico)
            # self.market_trigo.P = max(0.01, new_p_t) 
            # self.market_pan.P = max(0.45, new_p_b) 
            
            # 3. Calcular IPR y Tasas de Flujo (U/t)
            self.current_ipr = (0.7 * (self.market_pan.P / 0.50)) + (0.3 * (self.market_trigo.P / 0.15))
            
            self.stats["vel_produccion"] = self.stats["pan_producido_hoy"] / self.TICKS_PER_DAY
            self.stats["vel_consumo"] = self.stats["pan_consumido_hoy"] / self.TICKS_PER_DAY

            
            # 4. Telemetría y Reinicio
            self.stats["pan_producido_hoy"] = 0.0
            self.stats["pan_consumido_hoy"] = 0.0
            self.daily_accumulators['trigo'] = {'demand': 0.0, 'supply': 0.0}
            self.daily_accumulators['pan'] = {'demand': 0.0, 'supply': 0.0}
            
            # v20.6: Loggeamos el precio FINAL (con suelo) para evitar confusión en el dashboard
            self.stats["p_trigo_hist"].append(self.market_trigo.P)
            self.stats["p_pan_hist"].append(self.market_pan.P)


            
            # Auditoría de Stock Global v12.3
            current_stock = sum(a["inventory"].get("bread", 0) for a in self.entities.values())
            current_stock += sum(node["resources"].get("bread", 0) for node in self.nodes.values())
            self.stats["stock_pan_hist"].append(current_stock)

            if len(self.stats["p_trigo_hist"]) > 10:
                self.stats["p_trigo_hist"].pop(0)
                self.stats["p_pan_hist"].pop(0)
                self.stats["stock_pan_hist"].pop(0)


            # 5. Auditoría Forense: LOG DAILY SNAPSHOT (v20.0)
            rey = next((a for a in self.entities.values() if a["perfil"] == "Rey" and a["state"] == "VIVO"), None)
            tesoro_rey = rey["inventory"]["gold"] if rey else 0.0
            pop_viva = len([a for a in self.entities.values() if a["state"] == "VIVO"])
            
            with open(self.log_file, "a") as f:
                # tick, ipr, p_trigo, p_pan, treasury, pop_viva, stability
                f.write(f"{self.tick_count},{self.current_ipr:.4f},{self.market_trigo.P:.4f},{self.market_pan.P:.4f},{tesoro_rey:.2f},{pop_viva},{getattr(self, 'stability_index', 0):.4f}\n")



        
        # 4. MANTENIMIENTO MACRO
        apply_economic_maintenance(self.entities, self.nodes, self.tick_count, self)

        
        # Estabilidad Nacional (IS)
        if self.tick_count % 10 == 0:
            self.stability_index = calculate_stability_index(self.entities, self.nodes)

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
                dashboard.update()
                while True:
                    try:
                        self.run_tick()
                        dashboard.update()
                        
                        # Espera robusta
                        if auto_tick:
                            end_time = time.time() + delay
                            while time.time() < end_time:
                                time.sleep(0.1)
                        else:
                            input("Presiona Enter para el siguiente tick...")
                    except Exception as e:
                        print(f"\n[ERROR CRÍTICO] Fallo en el Tick {self.tick_count}: {e}")
                        import traceback
                        traceback.print_exc()
                        break
        except KeyboardInterrupt:
            print(f"\n[SISTEMA] Interrupción detectada en Tick {self.tick_count}. Pausando...")
        except BaseException as e:
            print(f"\n[SISTEMA] Cierre inesperado (BaseException): {e}")

if __name__ == "__main__":
    manager = SimulationManager()
    manager.start(auto_tick=True, delay=1.0)
