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
                # Perpetual Rate v15.3 (Compensates for 180-tick short shifts)
                rate = 15.0 / 180.0
                agent.trigo_buffer += rate
                
                while agent.trigo_buffer >= 1.0:
                    new_wheat = Wheat(agent.id)
                    agent.investment_wheat.append(new_wheat)
                    agent.trigo_buffer -= 1.0
 
        # 2. Baking (Panaderos)
        for agent in agents:
            if agent.guild.startswith("PANADERO") and agent.current_intention == "BAKE":
                # Adjusted Rate (v15.8: 14.5 loaves / 180 ticks) -> 29/day total
                # This creates a +4 bread surplus vs 25 citizens.
                rate = 14.5 / 180.0 
                agent.pan_buffer += rate
                
                while agent.pan_buffer >= 1.0:
                    # Consumption logic based on TRIGO_PER_PAN constant
                    if agent.total_wheat >= int(TRIGO_PER_PAN):
                        for _ in range(int(TRIGO_PER_PAN)):
                            if len(agent.investment_wheat) > 0:
                                agent.investment_wheat.pop(0) 
                                
                        # Create Bread
                        new_bread = Bread(agent.id)
                        
                        # (v15.8) Professional Production: NO SELF-CONSUMPTION HACKS.
                        # All bread goes to the business stock. The baker buys his own food with his salary.
                        agent.investment_bread.append(new_bread)
                            
                        agent.pan_buffer -= 1.0
                    else:
                        # Stop if out of material
                        agent.pan_buffer = min(agent.pan_buffer, 0.99)
                        break
