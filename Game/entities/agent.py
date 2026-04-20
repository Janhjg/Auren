import random
from Game.data.constants import TICKS_PER_DAY, HUNGER_DRAIN, WATER_DRAIN, ENERGY_DRAIN
from Game.entities.resource import Bread, Wheat

class Agent:
    """
    Base Agent class. Focuses on state data and inventory of OBJECTS.
    Optimized for O(1) access to resource counts using bucketed lists.
    """
    def __init__(self, agent_id: str, guild: str, home_pos: tuple):
        self.id = agent_id
        self.guild = guild
        self.pos = home_pos
        self.home_pos = home_pos
        self.engine_ref = None
        
        # Stats (0-100)
        self.hp = 100.0
        self.hunger = 80.0  # All agents start at the same satiety level
        self.thirst = 100.0   
        self.water_stock = 8.0 # Tank v5.2: 8 liters max
        self.energy = 100.0
        
        # Individual Schedule v5.0 (Realistic 8-10h)
        # Stagger work starts based on Agent ID
        seed = int(agent_id.split("-")[1]) if "-" in agent_id else 0
        self.work_start = 70 + (seed % 60) 
        self.work_duration = 180 + (seed % 50) # 180-230 ticks (8-10 hours)
        self.sleep_start = 412 # Fixed for all
        self.sleep_duration = 138 # 6 hours
        self.stress = 0.0
        
        # Initial Inventory / Buckets of OBJECTS
        self.consumption_items = [] # List of Bread objects
        
        # BUCKETED INVESTMENT STOCK (For O(1) counts)
        self.investment_wheat = [] 
        self.investment_bread = []
        
        self.extra_items = [] # King's extra stock
        
        self.wealth = 50.0 
        self.investment_wealth = 0.0 
        self.last_wealth_audit = 50.0 # Tracking for profit-based taxation v15.4
        
        # Fractional buffers for production (to instantiate full objects)
        self.trigo_buffer = 0.0
        self.pan_buffer = 0.0
        self.baking_counter = 0 # Counter for 1:15 rule
        self.debt = 0.0 # Sovereign debt to the Crown
        
        # Simulation flags
        self.is_alive = True
        self.is_awake = True
        self.current_intention = "IDLE"
        self.target_pos = list(home_pos)
        
        # Telemetry v9.0: Atomic Time Tracking
        self.activity_log = {} # Records ticks spent per intention
        
        # Individual variability
        if self.guild in ["REY", "NOBLE"]:
             self.hunger_threshold = 50.0
        elif self.guild in ["PANADERO", "ALMACENERO"]:
             self.hunger_threshold = 40.0 # Proactive eating for industrials
        else:
             self.hunger_threshold = 25.0
        self.energy_threshold = 10.0

    @property
    def total_wheat(self): return len(self.investment_wheat)
    
    @property
    def total_investment_bread(self): return len(self.investment_bread)

    @property
    def total_consumption_bread(self): return len(self.consumption_items)

    def to_dict(self):
        return {
            "id": self.id,
            "guild": self.guild,
            "pos": [round(self.pos[0], 2), round(self.pos[1], 2)],
            "stats": {
                "hp": round(self.hp, 1),
                "hunger": round(self.hunger, 1),
                "thirst": round(self.thirst, 2),
                "energy": round(self.energy, 1),
            },
            "economic": {
                "wealth": round(self.wealth, 1),
                "investment_wealth": round(self.investment_wealth, 1),
                "pan_total": len(self.consumption_items),
                "wheat_total": self.total_wheat,
                "inv_bread_total": self.total_investment_bread
            },
            "status": {
                "is_alive": self.is_alive,
                "is_awake": self.is_awake,
                "intention": self.current_intention
            }
        }

    def think(self, time_system):
        """
        Decision module. Updates intention and target_pos.
        Prioritizes: Sleep > Vital Emergency > Work > Free Time Management.
        """
        from Game.data.constants import COORDS
        tick = time_system.tick
        phase = time_system.get_phase()
        
        # Telemetry v9.0: Record this tick's activity (at the start to capture all paths)
        self.activity_log[self.current_intention] = self.activity_log.get(self.current_intention, 0) + 1
        
        # 1. COMPULSORY RESTORATIVE SLEEP (6h)
        # 138 ticks * 0.7246 regen = 100 energy recovery
        if tick >= self.sleep_start:
            self.current_intention = "SLEEP"
            self.target_pos = list(self.home_pos)
            self.is_awake = False
            return
        
        self.is_awake = True
        
        # 2. VITAL EMERGENCY (Survival Interrupts)
        # Only stops work if critically hungry (<20).
        # Water is now managed via personal stock (v5.2).
        if self.hunger < 20.0 and (len(self.consumption_items) > 0 or self.total_investment_bread > 0):
            self.current_intention = "EATING"
            return
        
        # 2.1 WATER MANAGEMENT (Logistics & Consumption)
        # Priority A: Logistics - Refill tank if low
        if self.water_stock < 3.0:
            self.current_intention = "COLLECT_WATER"
            self.target_pos = list(COORDS["FUENTE"])
            return
        # Priority B: Consumption - Drink from tank if thirsty
        if self.thirst < 60.0 and self.water_stock >= 1.0:
            self.current_intention = "DRINKING"
            # No movement needed for drinking from personal tank
            self.activity_log[self.current_intention] = self.activity_log.get(self.current_intention, 0) + 1
            return

        # 3.0 B2B SYNC WINDOW (La Lonja - Common Trading Time)
        # Staggered logic v5.1: Regardless of individual shifts, raw materials
        # MUST flow during this shared window to ensure meeting.
        if 250 <= tick <= 330:
            if not self.guild.endswith("REY") and not self.guild.endswith("NOBLE"):
             if self.energy < 20 and phase != "ENTREGA_PAN":
                  # Prevent collapse by sleeping early if very tired
                  pass 
            if self.guild.startswith("CAMPESINO") and self.total_wheat >= 10.0:
                self.current_intention = "SELL_WHEAT"
                self.target_pos = list(COORDS["PANADERIA"])
                self.activity_log[self.current_intention] = self.activity_log.get(self.current_intention, 0) + 1
                return
            if self.guild.startswith("PANADERO"):
                # Panaderos stay home to receive wheat and bake
                self.current_intention = "BAKE" 
                self.target_pos = list(COORDS["PANADERIA"])
                self.activity_log[self.current_intention] = self.activity_log.get(self.current_intention, 0) + 1
                return

        # 3.0.5 DAWN DELIVERY (Emergency Supply)
        # Bakers deliver bread AS SOON AS THEY WAKE UP if they have stock
        phase = time_system.get_phase()
        if phase == "ENTREGA_PAN" and self.guild.startswith("PANADERO") and self.total_investment_bread >= 10:
             self.current_intention = "SELL_BREAD"
             self.target_pos = list(COORDS["ALMACEN"])
             return

        # 3.1 WORK SHIFT (8-10h Realism)
        # Storekeeper special public service window (T=80-380)
        is_storekeeper = self.guild == "ALMACENERO"
        w_start = 80 if is_storekeeper else self.work_start
        w_end = 380 if is_storekeeper else (self.work_start + self.work_duration)
        
        if w_start <= tick < w_end and not (self.hunger < 35.0 and len(self.consumption_items) < 1):
            if is_storekeeper:
                 # Internal trade logic inside the warehouse
                 phase = time_system.get_phase()
                 self.current_intention = "RECEIVE_BREAD" if phase == "ENTREGA_PAN" else "SELL_RETAIL"
                 self.target_pos = list(COORDS["ALMACEN"])
            elif self.guild.startswith("CAMPESINO"):
                 # Commute to bakery only if significant wheat lot is ready
                 if self.total_wheat >= 10.0:
                      self.current_intention = "SELL_WHEAT"
                      self.target_pos = list(COORDS["PANADERIA"])
                 else:
                      self.current_intention = "HARVEST"
                      fid = int(self.id.split("-")[1]) if "-" in self.id else 0
                      if fid <= 6: self.target_pos = list(COORDS["CAMPO_A"])
                      elif fid <= 13: self.target_pos = list(COORDS["CAMPO_B"])
                      else: self.target_pos = list(COORDS["CAMPO_C"])
            elif self.guild.startswith("PANADERO"):
                 # Emergency Supply v5.1.1: walk if 4+ loaves are ready (faster turnover)
                 if self.total_investment_bread >= 4:
                      self.current_intention = "SELL_BREAD"
                      self.target_pos = list(COORDS["ALMACEN"])
                 else:
                      self.current_intention = "BAKE"
                      self.target_pos = list(COORDS["PANADERIA"])
            return

        # 4. FREE TIME MANAGEMENT (Survival Preparation)
        # Agents use this time to buy bread or drink water voluntarily
        # Preventative stock replenishment
        # Buying earlier (70% satiety) to allow travel time
        if (len(self.consumption_items) < 1 or self.hunger < 70.0) and self.wealth >= 10.0:
             self.current_intention = "BUY_BREAD"
             self.target_pos = list(COORDS["ALMACEN"])
             return
        # Healthy eating limit for free time
        if self.hunger < 40.0 and (len(self.consumption_items) > 0 or self.total_investment_bread > 0):
             self.current_intention = "EATING"
             return

        # 5. IDLE / GO HOME
        self.current_intention = "IDLE"
        self.target_pos = list(self.home_pos)

        self.current_intention = "IDLE"
        self.target_pos = list(self.home_pos)

    def update(self, time):
        pass

    def __repr__(self):
        return f"[{self.guild}] {self.id} | Bread:{len(self.consumption_items)} | Wheat:{self.total_wheat} | Inv_Bread:{self.total_investment_bread}"
