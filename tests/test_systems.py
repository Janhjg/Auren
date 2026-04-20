import pytest
import sys
import os

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from unittest.mock import MagicMock
from Game.systems.behavior import BehaviorSystem
from Game.systems.biology import BiologySystem
from Game.systems.production import ProductionSystem
from Game.world.navigation import Navigation
from Game.entities.agent import Agent
from Game.core.time_system import TimeSystem
from Game.entities.resource import Wheat

from Game.core.engine import Engine
from Game.systems.economy import EconomySystem
from Game.systems.metrics import MetricsSystem
from Game.entities.resource import Bread

class TestEconomy:
    def test_midnight_audit_salaries(self):
        """Test that the King pays farmers."""
        es = EconomySystem()
        
        rei = Agent("KING-01", "REY", (0,0))
        rei.wealth = 1000.0
        
        farmer = Agent("FARMER-01", "CAMPESINO", (0,0))
        farmer.wealth = 0.0
        
        # Manually run audit logic
        es.perform_midnight_audit([rei, farmer])
        
        from Game.data.constants import KING_WAGE_FARMER
        assert farmer.wealth == KING_WAGE_FARMER
        assert rei.wealth == 1000.0 - KING_WAGE_FARMER

    def test_midnight_audit_taxes(self):
        """Test noble tributes and industrial taxation."""
        es = EconomySystem()
        
        rei = Agent("KING-01", "REY", (0,0))
        rei.wealth = 1000.0
        
        noble = Agent("NOBLE-01", "NOBLE", (0,0))
        noble.wealth = 200.0 
        
        baker = Agent("BAKER-01", "PANADERO", (0,0))
        baker.investment_wealth = 1000.0 
        
        es.perform_midnight_audit([rei, noble, baker])
        
        # Post-stipend Floor: King starts with 1000, pays 100 to Noble = 900.
        # Any value > 900 proves he is collecting taxes.
        assert rei.wealth > 900.0

class TestSystems:
    def test_behavior_node_interaction(self):
        """Test event emission on arrival."""
        bs = BehaviorSystem()
        a = Agent("BEH-01", "CAMPESINO", (10, 10))
        a.target_pos = (10, 10)
        a.pos = (10, 10)
        a.current_intention = "BUY_BREAD"
        
        # Mock TimeSystem
        ts = TimeSystem()
        ts.tick = 100
        
        # Mock EventBus and Engine
        from Game.core.events import bus
        received = []
        def on_event(data):
            received.append(data)
        
        bus.subscribe("AGENT_AT_ALMACEN", on_event)
        
        # Give agent an engine and time system for the real EconomySystem subscriber
        en = Engine()
        en.time = ts
        a.engine_ref = en
        
        # Prevent .think() from overriding our test setup
        a.think = MagicMock()
        
        bs.update(ts, [a])
        
        assert len(received) == 1
        assert received[0]["agent"] == a
        assert received[0]["type"] == "BUY"

    def test_metrics_end_of_day(self):
        """Test metrics recording."""
        ms = MetricsSystem()
        en = Engine()
        a = Agent("A-01", "REY", (0,0))
        en.add_agent(a)
        en.add_system(ms)
        # ms.on_end_of_day expects data["agents"]
        ms.on_end_of_day({"day": 1, "agents": [a]})
        
        # Should create a file or update internal state
        import os
        assert os.path.exists("simulation_metrics.json")
