import sys
import os

# Añadir el path del proyecto
sys.path.append(os.getcwd())

from src.core.engine import SimulationManager

def run_audit(days=100):
    ticks = days * 120
    print(f"--- Iniciando Auditoría Maestro: {days} días ({ticks} ticks) ---")
    
    # SimulationManager ya maneja la carga del mundo en su __init__
    engine = SimulationManager(num_agents=29, headless=True)
    engine.entities = {} # Limpiar para forzar reinicialización controlada si fuera necesario
    engine.initialize_agents()
    
    for t in range(ticks):
        engine.run_tick()
        
        # Telemetría de Alta Frecuencia para el Agente 0
        if t < 100:
            a = engine.entities[0]
            print(f"Tick {t:3d} | Pos: {a['position']:2d} | H: {a['hunger']:5.2f} | S: {a['thirst']:5.2f} | HP: {a['hp']:5.2f} | State: {a['state']}")
        
        if t % 1200 == 0:
            vivos = len([a for a in engine.entities.values() if a["state"] == "VIVO"])
            is_val = getattr(engine, "stability_index", 0)
            treasury = engine.nodes[0]["resources"]["gold"]
            print(f"Tick {t:5d} | Vivos: {vivos:2d} | IS: {is_val:6.2f} | Oro: {treasury:8.2f}")
    
    vivos = [a for a in engine.entities.values() if a["state"] == "VIVO"]
    print("\n--- RESULTADOS FINALES ---")
    print(f"Población Final: {len(vivos)} / 29")
    print(f"Tesorería Real: {engine.nodes[0]['resources']['gold']:.2f} oro")
    print(f"Índice de Estabilidad: {getattr(engine, 'stability_index', 0)}")
    
    # Muestra de XP/Skill
    if vivos:
        a = vivos[0]
        print(f"Sample Agente {a['id']} ({a['perfil']}): Level {a['skill_level']}, XP {a['experience']:.1f}")

if __name__ == "__main__":
    run_audit()
