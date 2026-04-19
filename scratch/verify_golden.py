import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.core.engine import SimulationManager
import sys

def verify_golden_v30_3():
    print("--- INICIANDO VERIFICACIÓN LITERAL v30.3 ---")
    manager = SimulationManager(headless=True)
    
    # Verificar inicialización
    panadero = next((a for a in manager.entities.values() if a["perfil"] == "Panadero"), None)
    if not panadero:
        print("[FAIL] No se encontró Panadero.")
        return

    print(f"Estado Inicial Panadero (ID {panadero['id']}):")
    print(f"  Gold: {panadero['inventory'].get('gold')}")
    print(f"  Oro Negocio: {panadero['inventory'].get('oro_negocio')}")
    
    if 'oro_negocio' not in panadero['inventory']:
        print("[FAIL] La Contabilidad Dual NO está activa.")
        return
    else:
        print("[SUCCESS] Contabilidad Dual detectada.")

    # Ejecutar 50 ticks
    print("\nEjecutando 50 ticks de simulación...")
    for _ in range(50):
        manager.run_tick()
        
    print(f"\nEstado tras 50 ticks:")
    print(f"  HP promedio: {sum(a['hp'] for a in manager.entities.values())/25:.1f}")
    print(f"  Oro Negocio Panadero: {panadero['inventory'].get('oro_negocio')}")
    print(f"  Pan Almacen Almacenero: {next(a for a in manager.entities.values() if a['perfil'] == 'Almacenero')['inventory'].get('pan_almacen')}")
    
    print("\n--- VERIFICACIÓN COMPLETADA ---")

if __name__ == "__main__":
    verify_golden_v30_3()
