import math
import random

def apply_hunger_decay(entities, world_nodes):
    """
    Tier 1B: Metabolismo Dinámico.
    El decaimiento base se multiplica por la actividad (Movimiento = x1.5).
    """
    for entity_id, components in entities.items():
        if "hunger" in components:
            current = components["hunger"]
            base_decay = 1.5
            
            # Factor logístico de inanición
            acceleration = 1 + (20 / (max(current, 1)))
            
            # Multiplicador de Actividad
            # Si el agente se movió en el último tick, consume más
            activity_mult = 1.5 if components.get("last_action") == "MOVE" else 1.0
            
            decay = base_decay * acceleration * activity_mult
            components["hunger"] = max(0, current - decay)
            
            if components["hunger"] <= 0:
                components["state"] = "MUERTO"

def regenerate_node_resources(world_nodes):
    """
    Tier 1B: Ecología de Nodos.
    Crecimiento logístico: R(t+1) = R(t) + r*R(t)*(1-R(t)/K)
    """
    for node_id, node in world_nodes.items():
        r = node.get("growth_rate", 0.02)
        K = node.get("capacity", 300)
        current = node["resources"]["bread"]
        
        if current < K:
            # Fórmula de crecimiento logístico
            growth = r * current * (1 - current / K)
            # Asegurar crecimiento mínimo si hay al menos 1 unidad
            if current > 0:
                growth = max(growth, 0.1) 
            
            node["resources"]["bread"] = min(K, int(current + growth + 0.5))

def consume_resources(entities):
    """
    Tier 1A: Sistema de Alimentación.
    Si el hambre es baja (< 50) y tiene pan, consume 1 para restaurar 40.
    """
    for entity_id, components in entities.items():
        if components.get("state") == "MUERTO":
            continue
            
        hunger = components.get("hunger", 100)
        inventory = components.get("inventory", {})
        bread = inventory.get("bread", 0)
        
        if hunger < 50 and bread > 0:
            # Comer
            inventory["bread"] -= 1
            components["hunger"] = min(100, hunger + 40)

def forage_resources(entities, world_nodes):
    """
    Tier 1A: Recolección Pacífica.
    Si un agente no tiene pan, intenta recolectar del nodo actual.
    """
    for entity_id, components in entities.items():
        if components.get("state") == "MUERTO":
            continue
            
        pos_id = components.get("position")
        inventory = components.get("inventory", {})
        
        # Si le queda poco pan (< 2), intenta recolectar
        if inventory.get("bread", 0) < 2:
            node = world_nodes[pos_id]
            node_bread = node["resources"].get("bread", 0)
            capacity = node.get("capacity", 300)
            
            if node_bread > 0:
                # Probabilidad de éxito basada en la densidad (Densidad = Actual / Capacidad)
                success_prob = 0.2 + (0.8 * (node_bread / capacity))
                if random.random() < success_prob:
                    node["resources"]["bread"] -= 1
                    inventory["bread"] += 1
                    components["last_action"] = "FORAGE"

def apply_instinctive_movement(entities, world_nodes, spatial_grid):
    """
    Tier 1A: Suite de Instinto y Sensórica.
    Sustituye el azar de Markov por heurísticas de supervivencia.
    """
    for entity_id, components in entities.items():
        if components.get("state") == "MUERTO":
            continue
            
        hunger = components.get("hunger", 100)
        pos_id = components.get("position")
        current_node = world_nodes[pos_id]
        
        # 1. ESTADO METABÓLICO (Hormonal Overrides)
        is_panicked = hunger < 20
        is_resting = hunger > 80 and components["inventory"].get("bread", 0) > 0
        
        # Si está descansando, tiene una probabilidad muy baja de moverse (5%)
        if is_resting and random.random() > 0.05:
            components["last_action"] = "IDLE"
            continue
            
        # 2. DECISIÓN DE MOVIMIENTO (Presión Sistémica)
        # Probabilidad base de moverse: 20% (80% en Pánico)
        move_chance = 0.8 if is_panicked else 0.2
        
        if random.random() < move_chance:
            neighbors_ids = current_node["connections"]
            if not neighbors_ids:
                continue
                
            # 3. EVALUACIÓN SENSORIAL (Campo de Potencial Global)
            weights = []
            for n_id in neighbors_ids:
                neighbor = world_nodes[n_id]
                node_bread = neighbor["resources"].get("bread", 0)
                node_crowd = len(spatial_grid.get(n_id, []))
                node_dist = neighbor.get("dist_to_capital", 10)
                
                # FÓRMULA DE CAMPO DE POTENCIAL
                # W = (Pan_Local + 1) / (Densidad * Distancia_al_Objetivo)
                # Esto atrae magnéticamente al agente hacia nodos que acortan la distancia al Nodo 0
                attraction = 1.0 / (node_dist + 1.0)
                resource_bonus = math.log(1 + node_bread)
                crowd_penalty = 1.0 / (node_crowd + 1.0)
                
                w = resource_bonus * crowd_penalty * attraction
                weights.append(w + 0.1) # Basal exploration weight
                
            # 4. DIRECCIÓN (Weighted Random Selection)
            target_node_id = random.choices(neighbors_ids, weights=weights, k=1)[0]
            
            components["position"] = target_node_id
            components["history"].append(target_node_id)
            components["last_action"] = "MOVE"
        else:
            components["last_action"] = "IDLE"

def build_spatial_grid(entities):
    """
    Tier 1A: Particionamiento Espacial. 
    Agrupa los IDs de agentes por nodo para consultas O(1).
    """
    grid = {}
    for entity_id, components in entities.items():
        if components.get("state") == "MUERTO":
            continue
        pos = components.get("position")
        if pos is not None:
            if pos not in grid:
                grid[pos] = []
            grid[pos].append(entity_id)
    return grid

def distribute_rumors(world_nodes, active_rumors):
    """
    Distribuye eventos a nodos adyacentes (boca a boca).
    """
    new_rumors = []
    for rumor in active_rumors:
        # Reducir el TTL (Time To Live) del rumor
        rumor["ttl"] -= 1
        if rumor["ttl"] > 0:
            source_node = world_nodes[rumor["node_id"]]
            for adj_node in source_node["connections"]:
                # Propagar a nodos conectados con menor intensidad
                new_rumors.append({
                    "event": rumor["event"],
                    "node_id": adj_node,
                    "ttl": rumor["ttl"] - 1
                })
    return new_rumors
