# scratch/audit_100_days.py
import sys
import os
sys.path.append(os.getcwd()) # Añadir la raíz del proyecto

from src.core.engine import SimulationManager
import time

def run_100_day_audit():
    print("--- Iniciando Gran Auditoría Soberana de Auren (Objetivo: 100 Días / 55,000 ticks) ---")
    manager = SimulationManager(headless=True)
    
    start_time = time.time()
    total_ticks = 55000
    
    for tick in range(total_ticks):
        manager.run_tick()
        
        # Reporte cada día (550 ticks)
        if (tick + 1) % 550 == 0:
            day = (tick + 1) // 550
            vivos = len([a for a in manager.entities.values() if a["state"] == "VIVO"])
            rey = next((a for a in manager.entities.values() if a["perfil"] == "Rey"), None)
            oro_rey = rey["inventory"]["gold"] if rey else 0
            
            print(f"Día {day:03d} | Vivos: {vivos:02d}/25 | IPR: {manager.current_ipr:.3f} | Tesoro: {oro_rey:.1f}")
            
            if vivos == 0:
                print("!!! COLAPSO TOTAL DEL REINO !!!")
                break
                
    end_time = time.time()
    duration = end_time - start_time
    vivos_final = len([a for a in manager.entities.values() if a["state"] == "VIVO"])
    
    print("\n--- RESUMEN DE LA INVESTIGACIÓN DE 100 DÍAS ---")
    print(f"Duración Real: {duration:.2f} segundos")
    print(f"Supervivencia Final: {vivos_final}/25")
    
    if vivos_final >= 20:
        print("RESULTADO: ÉXITO - Homeostasis Estable Alcanzada.")
    else:
        print("RESULTADO: FALLO - Reajuste Sistémico Requiere Atención.")

if __name__ == "__main__":
    run_100_day_audit()
