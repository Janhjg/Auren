import json
import random

def run_soul_tick(entities, world_nodes, spatial_grid, bridge, tick_count, request_queue):
    """
    Tier 1B: El Sistema de Deliberación Asíncrono.
    Encola peticiones para el Soul Worker sin bloquear el motor.
    """
    # 1. MECANISMO DE ATENCIÓN
    # Priorizamos agentes VIVOS que no hayan pensado pronto
    candidates = [
        a_id for a_id, a in entities.items() 
        if a["state"] == "VIVO" and (tick_count - a["soul"].get("last_decision_tick", -10)) > 8
    ]
    
    if not candidates:
        return

    # Limitamos a 2 agentes por tick para mantener el rendimiento
    # En un entorno real, esto se haría asíncrono
    selected_ids = random.sample(candidates, min(len(candidates), 2))
    
    for a_id in selected_ids:
        agent = entities[a_id]
        current_node = world_nodes[agent["position"]]
        
        # 2. PERCEPCIÓN: Obtener datos de vecinos
        neighbors_data = []
        for n_id in current_node["connections"]:
            n = world_nodes[n_id]
            crowd = len(spatial_grid.get(n_id, []))
            neighbors_data.append({
                "id": n_id,
                "name": n["name"],
                "bread": n["resources"].get("bread", 0),
                "dist_to_capital": n.get("dist_to_capital", 0),
                "crowd": crowd
            })
            
        # 3. CONSTRUIR PROMPT DE ALTO CONTEXTO
        prompt = f"""
        ERES {agent['soul']['identity']} EN EL MUNDO DE AUREN.
        ESTATUS SOCIAL (ELO): {agent.get('elo', 800)}
        EMOCIONES (PAD): Placer={agent['pad']['p']}, Activación={agent['pad']['a']}, Dominancia={agent['pad']['d']}
        ESTADO FÍSICO: Hambre={agent['hunger']:.1f}%, Inventario={agent['inventory']['bread']} pan.
        UBICACIÓN: {current_node['name']}
        
        OPCIONES DE ENTORNO:
        {json.dumps(neighbors_data, indent=2)}
        
        RESPONDE EN JSON:
        {{
            "pensamiento": "Tu razonamiento narrativo según tu ELO y PAD",
            "accion": "MOVE" | "FORAGE" | "IDLE",
            "target_node": ID_NODO
        }}
        """
        
        # Encolar para procesamiento asíncrono
        request_queue.put({"agent_id": a_id, "prompt": prompt})
