import random
from Game.core.engine import Engine
from Game.entities.agent import Agent
from Game.systems.biology import BiologySystem
from Game.systems.production import ProductionSystem
from Game.systems.economy import EconomySystem
from Game.systems.behavior import BehaviorSystem
from Game.systems.metrics import MetricsSystem
from Game.entities.resource import Bread
from Game.data.constants import POPULATION, COORDS

def bootstrap_simulation():
    engine = Engine()
    
    # Sovereign Treasury & Population Liquidity (Total: 22400.00)
    gold_rey = 11000.0
    gold_noble = 3000.0     # 1500 each
    gold_almacen = 1000.0
    gold_panadero = 2000.0  # 1000 each
    gold_campesino = 284.0  # 284 each (x19 = 5400 approx)
    
    # 1. Instantiate Agents
    all_agents = []

    # Campesinos (19)
    for i in range(1, POPULATION["CAMPESINO"] + 1):
        if i <= 6: home = (7 + i, 12 + i)
        elif i <= 13: home = (77 + i-6, 10 + i-6)
        else: home = (41 + i-13, 86 + i-13)
        
        a = Agent(f"FARMER-{i:02d}", "CAMPESINO", home)
        a.wealth = gold_campesino 
        a.water_stock = random.uniform(2.0, 8.0) # Logistics Staggering (v7.6)
        a.investment_wealth = 0.0 
        all_agents.append(a)
    
    # Panaderos (2)
    for i in range(1, POPULATION["PANADERO"] + 1):
        home = (43 if i==1 else 56, 45)
        a = Agent(f"BAKER-{i:02d}", "PANADERO", home)
        a.wealth = 150.0
        a.water_stock = random.uniform(2.0, 8.0)
        a.investment_wealth = (gold_panadero / 2) - 150.0
        all_agents.append(a)
        
    # Almacenero (1)
    a = Agent("STOREKEEPER-01", "ALMACENERO", (53, 47))
    a.wealth = 300.0
    a.water_stock = random.uniform(2.0, 8.0)
    a.investment_wealth = gold_almacen - 300.0
    all_agents.append(a)
    
    # Rey & Nobles
    k = Agent("KING-01", "REY", COORDS["PALACIO"])
    k.wealth = 1000.0
    k.investment_wealth = gold_rey - 1000.0
    all_agents.append(k)
    
    n1 = Agent("NOBLE-01", "NOBLE", (43, 54))
    n1.wealth = 1000.0
    n1.water_stock = random.uniform(2.0, 8.0)
    n1.investment_wealth = (gold_noble / 2) - 1000.0
    all_agents.append(n1)
    
    n2 = Agent("NOBLE-02", "NOBLE", (57, 54))
    n2.wealth = 1000.0
    n2.water_stock = random.uniform(2.0, 8.0)
    n2.investment_wealth = (gold_noble / 2) - 1000.0
    all_agents.append(n2)

    # 2. Universal Setup: Add to engine and give starting bread
    for a in all_agents:
        # Stagger water stock v5.2.1: 5.0 to 8.0L to prevent congestion
        a.water_stock = 5.0 + random.random() * 3.0
        
        # Everyone starts with 2 loaves of bread for survival
        for _ in range(2):
            a.consumption_items.append(Bread("SYSTEM"))
        
        # Seed the Storekeeper with 15 commercial loaves to buffer Day 4 dawn
        if a.id == "STOREKEEPER-01":
            for _ in range(15):
                a.investment_bread.append(Bread("SOVEREIGN_SEED"))
                
        engine.add_agent(a)

    # 3. Register Systems
    engine.add_system(BiologySystem())
    engine.add_system(BehaviorSystem())
    engine.add_system(ProductionSystem())
    engine.add_system(EconomySystem())
    
    metrics_sys = MetricsSystem()
    engine.add_system(metrics_sys)
    
    return engine, metrics_sys

if __name__ == "__main__":
    print("Initializing Auren v3.8 Discrete Resource Framework...")
    engine, metrics = bootstrap_simulation()
    engine.run(max_ticks=550)
    print("\nSimulation Complete.")
