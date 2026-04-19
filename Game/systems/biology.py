from Game.data.constants import (
    HUNGER_DRAIN, WATER_DRAIN,
    ENERGY_DRAIN, ENERGY_REGEN
)

class BiologySystem:
    """
    Handles physiological changes over time (Hunger, Thirst, Energy).
    Aligned with v3.0 precise rates.
    """
    def update(self, time, agents):
        for agent in agents:
            if not agent.is_alive:
                continue

            # 1. Hunger Drain
            agent.hunger -= HUNGER_DRAIN
            if agent.hunger <= 0:
                agent.hunger = 0
                agent.hp -= 0.10 # Reduced for v7.5 (Grace period ~1 day)

            # 2. Thirst Drain
            agent.thirst -= WATER_DRAIN
            if agent.thirst <= 0:
                agent.thirst = 0
                agent.hp -= 0.20 # Reduced for v7.5 (Grace period ~12 hours)

            # 3. Energy Cycle
            if not agent.is_awake:
                agent.energy = min(100.0, agent.energy + ENERGY_REGEN)
            else:
                agent.energy -= ENERGY_DRAIN
                if agent.energy <= 0:
                    agent.energy = 0
                    agent.is_awake = False # Collapse

            # 4. Check Death
            if agent.hp <= 0:
                agent.hp = 0
                agent.is_alive = False
