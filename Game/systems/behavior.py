from Game.data.constants import COORDS
from Game.world.navigation import Navigation

class BehaviorSystem:
    """
    Arbiter of movement and interaction.
    Delegates intention-making to individual agents.
    """
    def update(self, time, agents):
        for agent in agents:
            if not agent.is_alive:
                continue
                
            # 1. Individual Intelligence
            # Each agent evaluates its internal state and world state
            agent.think(time)

            # 2. Need Execution: Eating or Drinking (ABSOLUTE PRIORITY - Stops movement)
            if agent.current_intention == "EATING":
                # Priority 1: Personal pantry
                if len(agent.consumption_items) > 0:
                    bread_item = agent.consumption_items.pop(0) 
                    agent.hunger = min(100.0, agent.hunger + bread_item.satiety_value) 
                # Priority 2: Emergency (Investment stock)
                elif agent.total_investment_bread > 0:
                    bread_item = agent.investment_bread.pop(0)
                    agent.hunger = min(100.0, agent.hunger + bread_item.satiety_value)
                
                # Atomic Action: Reset intention
                if agent.guild not in ["ALMACENERO", "PANADERO"]:
                    agent.current_intention = "IDLE"
                    agent.target_pos = list(agent.pos)
                continue

            if agent.current_intention == "DRINKING":
                # Consumes 1 liter from stock for 40% hydration (v5.2)
                if agent.water_stock >= 1.0:
                    agent.water_stock -= 1.0
                    agent.thirst = min(100.0, agent.thirst + 40.0)
                
                # Atomic Action: Reset intention
                agent.current_intention = "IDLE"
                agent.target_pos = list(agent.pos)
                continue
            
            # 3. Physical Movement Execution
            if agent.pos != agent.target_pos:
                agent.pos = Navigation.move_towards(agent.pos, agent.target_pos)
            else:
                # Arrived at destination - Process local interactions
                self._handle_node_interaction(agent)

    def _handle_node_interaction(self, agent):
        """Processes logic when an agent is at its target node."""
        from Game.core.events import bus
        from Game.data.constants import MAX_WATER_STOCK
        
        # Determine if at a specific node
        if agent.current_intention == "COLLECT_WATER":
             # Refill the 8L tank (v5.2)
             agent.water_stock = MAX_WATER_STOCK
             agent.current_intention = "IDLE"
             agent.target_pos = list(agent.pos)
             
        elif agent.current_intention == "DRINK_WATER":
             # Legacy fallback: refill thirst directly
             agent.thirst = 100.0
             agent.current_intention = "IDLE"
             agent.target_pos = list(agent.pos)
             
        elif agent.current_intention == "BUY_BREAD":
             bus.emit("AGENT_AT_ALMACEN", {"agent": agent, "type": "BUY"})
        
        elif agent.current_intention == "SELL_WHEAT":
             bus.emit("AGENT_AT_ALMACEN", {"agent": agent, "type": "SELL"})
             
        elif agent.current_intention == "SELL_BREAD":
             bus.emit("AGENT_AT_ALMACEN", {"agent": agent, "type": "SELL_BREAD"})
             
        elif agent.current_intention == "BAKE":
             # Logic for bakers at bakery handled by ProductionSystem
             pass
