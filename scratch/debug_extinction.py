import json
import logging
from src.core.engine import SimulationManager

def run_debug():
    mgr = SimulationManager(25)
    for i in range(1500):
        mgr.run_tick()
        if i % 100 == 0:
            alives = [a for a in mgr.entities.values() if a["state"] == "VIVO"]
            print(f"--- TICK {i} ---")
            print(f"Alives: {len(alives)}")
            print(f"Mercado Bread: {mgr.nodes[5]['resources'].get('bread', 0)}")
            print(f"Molino Bread: {mgr.nodes[4]['resources'].get('bread', 0)}")
            print(f"Molino Wheat: {mgr.nodes[4]['resources'].get('wheat', 0)}")
            print(f"Almacen Wheat: {mgr.nodes[0]['resources'].get('wheat', 0)}")
            print(f"Almacenero Pos: {[a['position'] for a in mgr.entities.values() if a['perfil'] == 'Almacenero'][0]}")
            print(f"Panadero Pos: {[a['position'] for a in mgr.entities.values() if a['perfil'] == 'Panadero']}")
            print(f"Noble Pos: {[a['position'] for a in mgr.entities.values() if a['perfil'] == 'Noble']}")
            print(f"Campesino 0 Pos: {mgr.entities[3]['position']}, Wealth: {mgr.entities[3]['inventory'].get('gold',0)}, Bread: {mgr.entities[3]['inventory'].get('bread',0)}, Hunger: {mgr.entities[3]['hunger']}")
            if len(alives) == 0:
                print("EXTINCTION")
                break

run_debug()
