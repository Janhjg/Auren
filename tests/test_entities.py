import pytest
from Game.entities.agent import Agent
from Game.core.time_system import TimeSystem
from Game.entities.resource import Bread, Wheat

class TestAgent:
    def test_agent_properties(self):
        """Test the O(1) inventory properties."""
        a = Agent("TEST-01", "FARMER", (10, 10))
        
        # Add items
        a.consumption_items.append(Bread("TEST"))
        a.investment_wheat.append(Wheat("TEST"))
        a.investment_bread.append(Bread("TEST"))
        a.investment_bread.append(Bread("TEST"))
        
        assert a.total_consumption_bread == 1
        assert a.total_wheat == 1
        assert a.total_investment_bread == 2

    def test_agent_to_dict(self):
        """Test serialization."""
        a = Agent("TEST-01", "PANADERO", (43, 45))
        a.wealth = 150.0
        d = a.to_dict()
        
        assert d["id"] == "TEST-01"
        assert d["guild"] == "PANADERO"
        assert d["economic"]["wealth"] == 150.0
        assert "stats" in d
        assert "status" in d

    def test_agent_think_sleep(self):
        """Test that agents sleep at the correct time."""
        a = Agent("TEST-01", "CAMPESINO", (10, 10))
        ts = TimeSystem()
        
        # T=412 is sleep start
        ts.tick = 412
        a.think(ts)
        
        assert a.current_intention == "SLEEP"
        assert not a.is_awake
        assert a.target_pos == list(a.home_pos)

    def test_agent_think_hunger(self):
        """Test emergency eating logic."""
        a = Agent("TEST-01", "CAMPESINO", (10, 10))
        a.hunger = 10.0 # Emergency threshold < 20
        a.consumption_items.append(Bread("TEST"))
        
        ts = TimeSystem()
        ts.tick = 100 # Middle of day
        a.think(ts)
        
        assert a.current_intention == "EATING"

    def test_agent_think_work(self):
        """Test that agents go to work."""
        a = Agent("TEST-01", "CAMPESINO", (10, 10))
        # Farmer-01 work start is 70 + (1 % 60) = 71
        ts = TimeSystem()
        ts.tick = 80 
        
        # Target pos should be a field (CAMPO_A/B/C)
        a.think(ts)
        assert a.current_intention == "HARVEST"
        # From constants: CAMPO_A: [15, 15], CAMPO_B: [85, 15], CAMPO_C: [50, 90]
        assert a.target_pos in [[15, 15], [85, 15], [50, 90]]
        # Wait, the logic for target_pos in Agent.think uses COORDS["CAMPO_A"] etc.
        # Let's check Agent.think lines 191-195
