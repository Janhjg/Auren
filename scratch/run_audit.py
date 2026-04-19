import sys
import os

# Asegurar que el path incluya el src
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.core.engine import SimulationManager

import time

def run_audit(target_ticks=1100): # 2 días para la prueba visual
    print(f"--- Iniciando Monitor en Tiempo Real (v29.3b) ---")
    print(f"Objetivo: {target_ticks} ticks | Cámara lenta activada (0.05s/t)")
    manager = SimulationManager(headless=True)
    
    # Seleccionar agentes para seguimiento visual
    p_id = next(a["id"] for a in manager.entities.values() if a["perfil"] == "Panadero")
    a_id = next(a["id"] for a in manager.entities.values() if a["perfil"] == "Almacenero")
    c_id = next(a["id"] for a in manager.entities.values() if a["perfil"] == "Campesino")
    
    for i in range(1, target_ticks + 1):
        manager.run_tick()
        
        # Telemetría cada tick
        vivos = sum(1 for a in manager.entities.values() if a['state'] == 'VIVO')
        p = manager.entities[p_id]
        a = manager.entities[a_id]
        c = manager.entities[c_id]
        
        # Formato de línea: TICK | VIVOS | PANADERO (H/B) | ALMACENERO (O/B) | CAMPESINO (H)
        # H=Hambre, B=Bread, O=Oro
        print(f"T:{i:04d} | V:{vivos:02d} | Panadero[{p['hunger']:.0f}%|Bx{p['inventory'].get('bread',0)}] | Alm[{a['inventory']['gold']:.1f}o|Bx{a['inventory'].get('bread',0)}] | Camp[{c['hunger']:.0f}%] | IPR:{manager.current_ipr:.2f}", end='\r')
        
        # Ralentizar para que sea legible
        time.sleep(0.01)

        # Resumen Diario cada 550
        if i % 550 == 0:
            print(f"\n--- FIN DE JORNADA (Día {i//550}) ---")
            rey = next((ent for ent in manager.entities.values() if ent["perfil"] == "Rey"), None)
            print(f"Tesoro Real: {rey['inventory']['gold']:.1f} | Población: {vivos}/25")
            print("-" * 60)
                
    print(f"\n\n--- Prueba Visual Completada ---")
    vivos_final = sum(1 for a in manager.entities.values() if a['state'] == 'VIVO')
    print(f"Supervivencia: {vivos_final}/25")

if __name__ == "__main__":
    run_audit()
