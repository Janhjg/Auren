import math
import random
import numpy as np

def calculate_elo_social(r_a, r_b, a_gana_desafio, k=50):
    """
    Sistema ELO para estatus social.
    r_a: ELO del agente A.
    r_b: ELO del agente B.
    a_gana_desafio: True si A humilla/vence a B.
    """
    esperanza_a = 1 / (1 + 10 ** ((r_b - r_a) / 400))
    score_a = 1 if a_gana_desafio else 0
    nuevo_ra = r_a + k * (score_a - esperanza_a)
    return round(nuevo_ra, 1)

def apply_ebbinghaus_decay(memories, current_tick, hours_per_tick=1):
    """
    Curva de Olvido de Ebbinghaus.
    Filtra memorias cuya probabilidad de retención R < 0.2.
    R = e^(-t/S)
    """
    filtered_memories = []
    for memory in memories:
        t = (current_tick - memory["tick"]) * hours_per_tick
        S = max(0.1, memory.get("strength", 1.0))
        retention = math.exp(-t / S)
        if retention >= 0.2:
            filtered_memories.append(memory)
    return filtered_memories

def update_pad_vector(current_pad, delta_p, delta_a, delta_d):
    """
    Modelo PAD (Pleasure, Arousal, Dominance).
    """
    new_p = max(-1.0, min(1.0, current_pad["p"] + delta_p))
    new_a = max(-1.0, min(1.0, current_pad["a"] + delta_a))
    new_d = max(-1.0, min(1.0, current_pad["d"] + delta_d))
    return {"p": new_p, "a": new_a, "d": new_d}

def run_sir_rumor_tick(world_nodes, active_rumors, beta=0.5, gamma=0.1):
    """
    Modelo SIR para propagación de rumores.
    """
    updated_rumors = []
    for rumor in active_rumors:
        origin_node = world_nodes.get(rumor["node_id"])
        if not origin_node: continue
        
        S = rumor.get("S", 40)
        I = rumor.get("I", 1)
        N = S + I
        
        nuevos_infectados = beta * (S * I) / N
        nuevos_recuperados = gamma * I
        
        rumor["S"] = max(0, S - nuevos_infectados)
        rumor["I"] = I + nuevos_infectados - nuevos_recuperados
        
        if rumor["I"] > 0.1: # El rumor sigue vivo
            updated_rumors.append(rumor)
            
    return updated_rumors

def calculate_rebellion_probability(tension, threshold=60, k=0.3):
    """
    Curva Sigmoide (Tipping Point Social).
    """
    return 1 / (1 + math.exp(-k * (tension - threshold)))

def get_markov_transition(current_state, transition_matrix):
    """
    Cadenas de Markov para rutinas subconscientes.
    """
    if current_state not in transition_matrix:
        return current_state
    
    options = list(transition_matrix[current_state].keys())
    weights = list(transition_matrix[current_state].values())
    return random.choices(options, weights=weights)[0]

def calculate_vectorized_utility(hunger, elo, pad, personality, nodes_info):
    """
    Tier 3: Motor de Utilidad Vectorizado (NumPy).
    Calcula U(a) para cada agente y cada acción posible.
    Retorna los índices de las mejores acciones.
    
    Acciones: 0: FORAGE, 1: WORK, 2: SOCIALIZE, 3: REST
    """
    num_agents = len(hunger)
    num_actions = 4
    utilities = np.zeros((num_agents, num_actions), dtype=np.float32)
    
    # 1. FORAGE Utility (Survival focus)
    # Crece con el hambre (hambres bajas = alta necesidad) y si hay pan en el nodo
    bread_map = nodes_info['bread_current']
    bread_availability = np.array([bread_map.get(int(p), 0) for p in nodes_info['positions']])
    utilities[:, 0] = personality[:, 1] * (100 - hunger) * (bread_availability / 300.0)
    
    # 2. WORK Utility (Greed focus)
    # Crece con la codicia y si el nodo es productivo (Capital tiene más trabajo)
    work_opportunity = np.array([1.0 if int(p) == 0 else 0.5 for p in nodes_info['positions']])
    utilities[:, 1] = personality[:, 0] * work_opportunity * 50
    
    # 3. SOCIALIZE Utility (Social focus)
    # Crece con la sociabilidad y el Arousal (activación emocional)
    utilities[:, 2] = personality[:, 2] * (pad[:, 1] + 1.0) * 40
    
    # 4. REST Utility (Recovery focus)
    # Crece cuando el hambre es alta (>80) o el arousal es bajo (cansancio)
    utilities[:, 3] = (hunger/2.0) + (1.0 - pad[:, 1]) * 20
    
    # Retornar la acción con mayor utilidad
    return np.argmax(utilities, axis=1)

def calculate_linear_production(labor_ticks, rate=0.1):
    """
    Modelo de Producción Lineal (Tratado Auren v2.0).
    W = rho_w * ticks
    """
    production = rate * labor_ticks
    return round(production, 2)

def calculate_clearing_price(current_price, demand, supply, lambda_adj=0.005):
    """
    Modelo de Ajuste Walrasiano (Tratado Auren v2.0).
    P(t+1) = P(t) + lambda * (D - S)
    """
    PRICE_MIN = 0.05
    PRICE_MAX = 0.30 # Acotado por tratado para el trigo privado
    
    # Diferencial de mercado
    adjustment = lambda_adj * (demand - supply)
    new_price = current_price + adjustment
    
    return max(PRICE_MIN, min(PRICE_MAX, round(new_price, 3)))

def calculate_local_demand(entities, node_id, resource_type):
    """
    Calcula la demanda potencial de un recurso en un nodo.
    """
    demand = 0
    for agent in entities.values():
        if agent["position"] == node_id and agent["state"] == "VIVO":
            if resource_type == "bread":
                demand += (100 - agent["hunger"]) / 20
            elif resource_type == "wheat":
                if agent.get("perfil") == "Panadero":
                    demand += 2 
    return max(1, demand)

def calculate_euclidean_distance(pos_a, pos_b):
    """
    Tier 1A: Métrica de Navegación Física.
    pos_a, pos_b: [x, y]
    """
    return math.sqrt((pos_a[0] - pos_b[0])**2 + (pos_a[1] - pos_b[1])**2)
