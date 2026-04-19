from Game.core.time_system import TimeSystem
from Game.core.events import bus

class Engine:
    """
    Main Simulation Engine.
    Coordinates all systems and drives the tick-based simulation.
    Refactored for Synchronous Audit Priority at Day Transition.
    """
    def __init__(self, tick_delay: float = 0.0):
        self.time = TimeSystem()
        self.systems = []
        self.agents = []
        self.is_running = False
        self.tick_delay = tick_delay
        self.on_tick_callback = None

    def add_system(self, system):
        """Register a simulation system (e.g., BiologySystem)."""
        self.systems.append(system)

    def add_agent(self, agent):
        """Register an agent in the simulation."""
        self.agents.append(agent)
        agent.engine_ref = self

    def step(self):
        """Executes one single simulation tick."""
        # 1. Advance Time
        self.time.advance_tick()
        
        # 2. Check for Start of Day (Audit Priority)
        # We do this at Tick 0 BEFORE system updates to ensure prices/wealth are ready
        if self.time.tick == 0 and self.time.day > 1:
            economy_sys = next((s for s in self.systems if type(s).__name__ == "EconomySystem"), None)
            if economy_sys:
                economy_sys.perform_midnight_audit(self.agents)
            
            # Emit Metrics event AFTER audit
            bus.emit("END_OF_DAY", {"day": self.time.day - 1, "agents": self.agents})
        
        # 3. Update all systems (Logic Processing)
        for system in self.systems:
            system.update(self.time, self.agents)
        
        # 4. Update all agents (Physical/Biological state)
        for agent in self.agents:
            agent.update(self.time)

    def run(self, max_ticks: int = 550):
        """Runs the simulation for a fixed number of ticks."""
        import time
        self.is_running = True
        for _ in range(max_ticks):
            if not self.is_running:
                break
            self.step()
            
            # Emit state if callback is set
            if self.on_tick_callback:
                self.on_tick_callback(self)
                
            if self.tick_delay > 0:
                time.sleep(self.tick_delay)
