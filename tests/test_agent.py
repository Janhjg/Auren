import pytest
import sys
import os

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from Game.entities.agent import Agent
from Game.core.time_system import TimeSystem

class TestAgent:
    def test_init(self):
        """Test Agent constructor and initial state."""
        home = (10, 20)
        a = Agent("TEST-01", "CAMPESINO", home)
        assert a.id == "TEST-01"
        assert a.guild == "CAMPESINO"
        assert a.pos == home
        assert a.is_alive is True
        # Check initial stats
        assert a.hp == 100.0
        assert a.hunger == 80.0

    def test_properties(self):
        """Test agent inventory properties (total_wheat, etc)."""
        from Game.entities.resource import Wheat, Bread
        a = Agent("TEST-02", "PANADERO", (0,0))
        
        # Wheat
        assert a.total_wheat == 0
        a.investment_wheat.append(Wheat("TEST"))
        assert a.total_wheat == 1
        
        # Bread (Investment)
        assert a.total_investment_bread == 0
        a.investment_bread.append(Bread("TEST"))
        assert a.total_investment_bread == 1
        
        # Bread (Consumption)
        assert a.total_consumption_bread == 0
        a.consumption_items.append(Bread("TEST"))
        assert a.total_consumption_bread == 1

    def test_to_dict(self):
        """Test serialization for monitor/telemetry."""
        a = Agent("TEST-03", "REY", (50, 50))
        data = a.to_dict()
        assert data["id"] == "TEST-03"
        assert "economic" in data
        assert "stats" in data

    def test_think_logic(self):
        """Test decision making loop (Priorities)."""
        ts = TimeSystem()
        a = Agent("TEST-04", "CAMPESINO", (10, 20))
        
        # Test Default
        ts.tick = 400 # Daytime, work over
        a.think(ts)
        assert a.current_intention != "SLEEP"
        
        # Test Sleep Priority (Tick 412+)
        ts.tick = 415
        a.think(ts)
        assert a.current_intention == "SLEEP"
        assert a.is_awake is False

    def test_update(self):
        """Test update placeholder (v20.0)."""
        a = Agent("TEST-05", "CAMPESINO", (0,0))
        # Monolith update is currently pass, but we test callability
        a.update(None) 
