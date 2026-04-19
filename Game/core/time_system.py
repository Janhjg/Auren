from Game.data.constants import TICKS_PER_DAY

class TimeSystem:
    """
    Handles the passage of time in Ticks.
    1 Day = 550 Ticks.
    """
    def __init__(self):
        self.tick = 0
        self.day = 1

    def advance_tick(self):
        self.tick += 1
        if self.tick >= TICKS_PER_DAY:
            self.tick = 0
            self.day += 1

    def get_phase(self) -> str:
        """ Returns the current game phase based on official cronograma. """
        t = self.tick
        
        # T=0-65: Delivery (Baker to Almacen)
        if 0 <= t < 65:
            return "ENTREGA_PAN"
            
        # T=65-400: Retail Market (Buying)
        if 65 <= t < 400:
            return "MERCADO_ABIERTO"
            
        # T=110-200: Primary work
        if 110 <= t < 200:
            return "TRABAJO"
            
        # T=200-300: B2B Trade (Farmers to Bakers)
        if 200 <= t < 300:
            return "B2B_TRADING"
            
        # T=275-300: Cleanup / Prep
        if 275 <= t < 300:
            return "TIEMPO_LIBRE"
            
        # T=300-413: Baking
        if 300 <= t < 413:
            return "HORNEADO"
            
        # T=413-550: Sleep
        if 413 <= t < 550:
            return "SUEÑO"
            
        return "IDLE"

    def __repr__(self):
        return f"Day {self.day} | Tick {self.tick} ({self.get_phase()})"
