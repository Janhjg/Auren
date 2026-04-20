import pytest
from unittest.mock import MagicMock, patch
from Game.monitor.server import get_full_state
from Game.core.engine import Engine

class TestMonitorServer:
    def test_get_full_state_structure(self):
        """Test the state dictionary generation."""
        en = Engine()
        from Game.systems.economy import EconomySystem
        es = EconomySystem()
        en.add_system(es)
        
        from Game.entities.agent import Agent
        a = Agent("A-01", "REY", (0,0))
        en.add_agent(a)
        
        state = get_full_state(en)
        
        assert "time" in state
        assert "economy" in state
        assert "agents" in state
        assert len(state["agents"]) == 1
        assert state["economy"]["p_trigo"] == es.p_trigo

    @patch('Game.monitor.server.socketio')
    def test_handle_connect(self, mock_socketio):
        """Test socketio connection handler."""
        from Game.monitor.server import handle_connect
        # Mock emit to avoid real network calls
        with patch('Game.monitor.server.emit') as mock_emit:
            handle_connect()
            mock_emit.assert_called()

    @patch('Game.monitor.server.socketio')
    def test_handle_start(self, mock_socketio):
        """Test simulation start trigger."""
        from Game.monitor.server import handle_start
        with patch('Game.monitor.server.emit') as mock_emit:
            handle_start()
            # Verify background task was started
            mock_socketio.start_background_task.assert_called()
            mock_emit.assert_called_with('status', {'msg': 'Simulation Started'})
