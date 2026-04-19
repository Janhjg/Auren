from Game.data.constants import TRIGO_PER_PAN
from Game.entities.resource import Wheat, Bread

class ProductionSystem:
    """
    Handles physical production by instantiating resource objects.
    Optimized for Bucketed Inventories.
    """
    def update(self, time, agents):
        phase = time.get_phase()
        
        # 1. Harvest (Campesinos)
        for agent in agents:
            if agent.guild.startswith("CAMPESINO") and agent.current_intention == "HARVEST":
                # Perpetual Rate v15.0 (15 units / 300 ticks)
                rate = 15.0 / 300.0
                agent.trigo_buffer += rate
                
                while agent.trigo_buffer >= 1.0:
                    new_wheat = Wheat(agent.id)
                    agent.investment_wheat.append(new_wheat)
                    agent.trigo_buffer -= 1.0

        # 2. Baking (Panaderos)
        for agent in agents:
            if agent.guild.startswith("PANADERO") and agent.current_intention == "BAKE":
                # Perpetual Rate v15.0 (12.75 loaves / 300 ticks)
                rate = 12.75 / 300.0 
                agent.pan_buffer += rate
                
                while agent.pan_buffer >= 1.0:
                    # Check if has 10 wheat in WHEAT BUCKET
                    if agent.total_wheat >= int(TRIGO_PER_PAN):
                        for _ in range(int(TRIGO_PER_PAN)):
                            if len(agent.investment_wheat) > 0:
                                agent.investment_wheat.pop(0) 
                                
                        # Create Bread
                        new_bread = Bread(agent.id)
                        agent.baking_counter += 1
                        
                        # Self-consumption rule: Keep 1 for self if needed
                        if agent.baking_counter >= 15:
                            agent.consumption_items.append(new_bread)
                            agent.baking_counter = 0
                        else:
                            agent.investment_bread.append(new_bread)
                            
                        agent.pan_buffer -= 1.0
                    else:
                        # Stop if out of material
                        agent.pan_buffer = min(agent.pan_buffer, 0.99)
                        break
