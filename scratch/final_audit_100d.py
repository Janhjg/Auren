import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.core.engine import SimulationManager
import time

def run_100_day_audit():
    print("--- INICIANDO AUDITORÍA FORENSE FINAL (v30.3 TRUE GOLDEN) ---")
    print("Objetivo: 100 Días (55,000 Ticks) | Meta: 25/25 Supervivencia")
    
    manager = SimulationManager(headless=True)
    start_time = time.time()
    
    ticks_to_run = 55000
    report_interval = 5500 # Cada 10 días
    
    for i in range(1, ticks_to_run + 1):
        manager.run_tick()
        
        if i % report_interval == 0:
            day = i // 550
            vivos = len([a for a in manager.entities.values() if a["state"] == "VIVO"])
            rey = manager.entities[0]
            print(f"Día {day:03d}: {vivos}/25 vivos | Tesoro Real: {rey['inventory']['gold']:.1f} | IPR: {manager.current_ipr:.3f}")

    end_time = time.time()
    final_vivos = len([a for a in manager.entities.values() if a["state"] == "VIVO"])
    
    print("\n" + "="*50)
    print("--- AUDITORÍA COMPLETADA ---")
    print(f"Duración: {end_time - start_time:.2f} segundos")
    print(f"Supervivencia Final: {final_vivos}/25")
    print(f"Estado de Homeostasis: {'ALCANZADA' if final_vivos == 25 else 'FALLIDA'}")
    print("="*50)

if __name__ == "__main__":
    run_100_day_audit()
