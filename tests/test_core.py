import pytest
import sys
import os

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from Game.core.engine import Engine
from Game.core.time_system import TimeSystem
from Game.core.events import EventBus

class TestTimeSystem:
    def test_init(self):
        """Test TimeSystem initialization."""
        ts = TimeSystem()
        assert ts.tick == 0
        assert ts.day == 1

    def test_advance_tick(self):
        """Test TimeSystem tick progression."""
        ts = TimeSystem()
        ts.advance_tick()
        assert ts.tick == 1
        
        # Test day rollover
        from Game.data.constants import TICKS_PER_DAY
        ts.tick = TICKS_PER_DAY - 1
        ts.advance_tick()
        assert ts.tick == 0
        assert ts.day == 2

    def test_get_phase(self):
        """Test phase calculation based on ticks."""
        ts = TimeSystem()
        ts.tick = 100
        phase = ts.get_phase()
        assert isinstance(phase, str)
        assert len(phase) > 0

class TestEventBus:
    def test_emit_subscribe(self):
        """Test basic event bus functionality."""
        bus = EventBus()
        received_data = []
        
        def callback(data):
            received_data.append(data)
            
        bus.subscribe("TEST_EVENT", callback)
        bus.emit("TEST_EVENT", {"val": 123})
        
        assert len(received_data) == 1
        assert received_data[0]["val"] == 123

class TestEngine:
    def test_init(self):
        """Test Engine initialization."""
        en = Engine()
        assert hasattr(en, 'time')
        assert hasattr(en, 'agents')
        assert hasattr(en, 'systems')

    def test_add_agent_system(self):
        """Test adding elements to engine."""
        en = Engine()
        class MockSystem:
            def update(self, t, a): pass
        
        from Game.entities.agent import Agent
        a = Agent("TEST-01", "TEST", (0, 0))
        
        en.add_agent(a)
        en.add_system(MockSystem())
        
        assert len(en.agents) == 1
        assert len(en.systems) == 1
        assert a.engine_ref == en

    def test_step(self):
        """Test a single engine step."""
        from Game.main import bootstrap_simulation
        en, _ = bootstrap_simulation()
        initial_tick = en.time.tick
        en.step()
        assert en.time.tick == initial_tick + 1

    def test_run(self):
        """Test running engine for multiple ticks."""
        en = Engine()
        en.run(max_ticks=10)
        assert en.time.tick == 10
