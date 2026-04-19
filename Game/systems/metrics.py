from Game.core.events import bus

class MetricsSystem:
    """
    Collects and snapshots simulation data for analysis.
    Optimized for Bucketed Inventories.
    """
    def __init__(self):
        self.history = []
        bus.subscribe("END_OF_DAY", self.on_end_of_day)

    def update(self, time, agents):
        pass

    def on_end_of_day(self, data):
        day = data["day"]
        agents = data["agents"]
        
        alive_agents = [a for a in agents if a.is_alive]
        total_gold = sum(a.wealth + a.investment_wealth for a in agents)
        
        # Accessing EconomySystem via engine if possible
        economy_system = next((s for s in agents[0].engine_ref.systems if type(s).__name__ == "EconomySystem"), None)
        
        if not economy_system: return
        
        snapshot = {
            "day": day,
            "population": len(alive_agents),
            "avg_hunger": sum(a.hunger for a in alive_agents) / len(alive_agents) if alive_agents else 0,
            "total_gold_circulation": total_gold,
            "price_trigo": economy_system.p_trigo,
            "price_pan": economy_system.p_pan_retail,
            "total_bread_inventory": sum(len(a.consumption_items) + a.total_investment_bread for a in agents),
            "total_wheat_inventory": sum(a.total_wheat for a in agents)
        }
        self.history.append(snapshot)
