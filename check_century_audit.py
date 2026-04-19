import os
import sys
import time
from Game.main import bootstrap_simulation

def run_century_audit():
    # Simulate 100 days (100 x 550 = 55000 ticks)
    days = 100
    total_ticks = days * 550
    engine, metrics = bootstrap_simulation()
    
    print(f"Iniciando el 'Test del Siglo' (100 días / {total_ticks} ticks)...")
    start_time = time.time()
    
    for d in range(1, days + 1):
        for _ in range(550):
            engine.step()
        
        # Cada 20 días damos un reporte rápido
        if d % 20 == 0:
            alive = len([a for a in engine.agents if a.is_alive])
            gold = sum(a.wealth + a.investment_wealth for a in engine.agents)
            print(f"Día {d}: {alive}/25 vivos | Oro Total: {gold:.2f}")

    end_time = time.time()
    
    # --- RESULTADOS FINALES ---
    farmers = [a for a in engine.agents if a.guild.startswith("CAMPESINO")]
    bakers = [a for a in engine.agents if a.guild == "PANADERO"]
    almacenero = [a for a in engine.agents if a.guild == "ALMACENERO"][0]
    
    print("\n" + "="*50)
    print("        RESULTADOS DEL SIGLO DE AUREN")
    print("="*50)
    print(f"Duración: {end_time - start_time:.2f} segundos de CPU")
    print(f"Población Final: {len([a for a in engine.agents if a.is_alive])}/25")
    
    gold_final = sum(a.wealth + a.investment_wealth for a in engine.agents)
    print(f"Oro Total en el Sistema: {gold_final:.2f}")
    
    print("\n--- STOCKS ESTRATÉGICOS ---")
    print(f"Pan en Almacén Real: {len(almacenero.investment_bread)}")
    trigo_total = sum(a.total_wheat for a in engine.agents)
    print(f"Trigo Total en Graneros: {trigo_total}")
    
    print("\n--- SALUD FINANCIERA (Campesinos) ---")
    avg_wealth = sum(f.wealth for f in farmers) / len(farmers)
    print(f"Riqueza Media por Campesino: {avg_wealth:.2f} oro")
    
    print("="*50)

if __name__ == "__main__":
    run_century_audit()
