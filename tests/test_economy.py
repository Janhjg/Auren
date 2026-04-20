import pytest
import sys
import os

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from Game.systems.economy import EconomySystem
from Game.entities.agent import Agent
from Game.core.time_system import TimeSystem
from Game.entities.resource import Wheat, Bread

class TestEconomy:
    def test_init(self):
        """Test Economy initialization and base prices."""
        econ = EconomySystem()
        assert econ.p_trigo == 8.0
        assert econ.p_pan_retail == 115.0
        assert econ.daily_demand_pan == 0

    def test_issue_loan(self):
        """Test sovereign credit issuance."""
        econ = EconomySystem()
        rei = Agent("KING", "REY", (50, 50))
        rei.wealth = 5000.0
        
        p = Agent("BAKER", "PANADERO", (0, 0))
        p.investment_wealth = 0.0
        
        econ.issue_loan(1000.0, p, rei)
        
        assert p.investment_wealth == 1000.0
        assert p.debt == 1000.0
        assert rei.wealth == 4000.0

    def test_handle_b2b_trade(self):
        """Test wheat transactions during Lonja."""
        econ = EconomySystem()
        c = Agent("FARMER", "CAMPESINO", (49, 50)) # At Panaderia
        p = Agent("BAKER", "PANADERO", (49, 50))
        
        # Setup stock & liquidity
        c.investment_wheat.append(Wheat("FARMER"))
        p.investment_wealth = 100.0
        
        Initial_c_wealth = c.wealth
        
        econ.handle_b2b_trade([c, p])
        
        assert c.total_wheat == 0
        assert p.total_wheat == 1
        assert p.investment_wealth < 100.0
        assert c.wealth > Initial_c_wealth

    def test_on_trade_request_buy(self):
        """Test retail purchase via Event Bus logic."""
        econ = EconomySystem()
        ts = TimeSystem()
        ts.tick = 200 # Mercado Abierto
        
        a = Agent("BUYER", "CAMPESINO", (50, 49)) # At Almacen
        a.wealth = 200.0
        a.engine_ref = type('obj', (object,), {'time': ts, 'agents': [a]})
        
        al = Agent("STKR", "ALMACENERO", (50, 49))
        al.investment_bread.append(Bread("TEST"))
        al.investment_wealth = 0.0
        
        # Inject agents into mock or real engine ref
        a.engine_ref.agents.append(al)
        
        data = {"agent": a, "type": "BUY"}
        econ.on_trade_request(data)
        
        assert a.total_consumption_bread == 1
        assert a.wealth < 200.0
        assert al.investment_wealth > 0

    def test_midnight_audit(self):
        """Test Walrasian price adjustments and wages."""
        econ = EconomySystem()
        initial_p = econ.p_pan_retail
        
        # Simulate high demand
        econ.daily_demand_pan = 100.0
        econ.daily_supply_pan = 10.0
        
        agents = [Agent("K", "REY", (0,0))]
        agents[0].investment_wealth = 5000.0
        
        econ.perform_midnight_audit(agents)
        
        # Price should increase (Walras Logic)
        assert econ.p_pan_retail > initial_p
