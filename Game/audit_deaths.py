from Game.main import bootstrap_simulation
from Game.systems.economy import EconomySystem

def audit_rigor_v6_0():
    engine, metrics = bootstrap_simulation()
    economy_sys = next(s for s in engine.systems if isinstance(s, EconomySystem))
    
    # Calculate Initial Total Gold in the system
    # Include all agents' wealth and investment wealth
    initial_gold = sum([a.wealth + a.investment_wealth for a in engine.agents])
    
    print(f"INITIAL SYSTEM GOLD: {initial_gold:.2f}")
    print(f"{'Day':<5} | {'Tick':<5} | {'Alive':<8} | {'Total_Gold':<12} | {'Avg_Water':<10} | {'Avg_Thirst':<10} | {'Br_Stock':<8}")
    print("-" * 95)

    for _ in range(550 * 7): # Run 7 days
        engine.step()
        tick = engine.time.tick
        day = engine.time.day
        
        if tick % 100 == 0:
            alive_agents = [a for a in engine.agents if a.is_alive]
            alive_count = len(alive_agents)
            
            # Total Gold Audit (Conservation of Value)
            # We count wealth of ALL agents (alive and dead) to ensure closed system
            current_gold = sum([a.wealth + a.investment_wealth for a in engine.agents])
            
            avg_water = sum([a.water_stock for a in alive_agents]) / alive_count if alive_count > 0 else 0
            avg_thirst = sum([a.thirst for a in alive_agents]) / alive_count if alive_count > 0 else 0
            
            almacenero = next((a for a in engine.agents if a.id == "STOREKEEPER-01"), None)
            bread_stock = almacenero.total_investment_bread if almacenero else 0
            
            print(f"{day:<5} | {tick:<5} | {alive_count:<8} | {current_gold:<12.2f} | {avg_water:<10.1f} | {avg_thirst:<10.1f} | {bread_stock:<8}")
            
            # Tolerance for float rounding errors: 1.0 gold
            if abs(current_gold - initial_gold) > 1.0:
                print(f"!!! INFLATION/DEFLATION DETECTED !!! Delta: {current_gold - initial_gold:.2f}")
                # break # Continue to see the trend
            
            if alive_count < 25:
                dead_guilds = {}
                for a in engine.agents:
                    if not a.is_alive:
                        dead_guilds[a.guild] = dead_guilds.get(a.guild, 0) + 1
                print(f"--- DEATH DETECTED --- Dead: {dead_guilds}")
                # break

if __name__ == "__main__":
    audit_rigor_v6_0()
