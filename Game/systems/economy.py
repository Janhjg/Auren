from Game.data.constants import (
    WALRAS_ALPHA, KING_RETAIL_TAX, NOBLE_TAX_PERCENT, 
    RETAIL_PRICE_PAN, WHOLESALE_PRICE_PAN, BASE_PRICE_TRIGO,
    KING_WAGE_FARMER
)
from Game.core.events import bus

class EconomySystem:
    """
    Object-Based Circular Economy.
    Moves physical resource objects between agent buckets.
    Robust against Walrasian singularities and O(N) rendering hangs.
    """
    def __init__(self):
        from Game.data.constants import BASE_PRICE_TRIGO, WHOLESALE_PRICE_PAN, RETAIL_PRICE_PAN
        self.p_trigo = BASE_PRICE_TRIGO
        self.p_pan_wholesale = WHOLESALE_PRICE_PAN
        self.p_pan_retail = RETAIL_PRICE_PAN
        
        self.daily_demand_trigo = 0.0
        self.daily_supply_trigo = 0.0
        self.daily_demand_pan = 0.0
        self.daily_supply_pan = 0.0
        
        self.p_interest = 0.05 # Initial Interest Rate (5%)
        self.last_p_trigo = self.p_trigo
        self.last_p_pan = self.p_pan_retail
        
        bus.subscribe("AGENT_AT_ALMACEN", self.on_trade_request)

    def issue_loan(self, amount, agent, rei=None):
        """Issues an Operational Loan. Draws from the Sovereign Treasury."""
        # Banking v4.7: Sovereign Treasury Abstraction (Immortal Credit)
        actual_loan = max(300.0, amount)
        
        # If the King exists, we track his personal investment wealth
        if rei:
            rei.investment_wealth -= actual_loan 
        
        # Credit is issued regardless of physical agent presence
        agent.investment_wealth += actual_loan
        agent.debt += actual_loan
        return True

    def update(self, time, agents):
        tick = time.tick
        # Identify the Sovereign for banking operations (v6.0 Fix)
        reyes = [r for r in agents if r.guild == "REY" and r.is_alive]
        rei = reyes[0] if reyes else None
        
        # B2B SYNC WINDOW (La Lonja: 250-330)
        if 250 <= tick <= 330:
            # Proactive Liquidity: Ensure bakers can afford the daily harvest
            panaderos = [a for a in agents if a.guild == "PANADERO" and a.is_alive]
            for p in panaderos:
                if p.investment_wealth < 500.0 and rei:
                    # Sovereign Loan: Deducts from Rey's Treasury (v6.0)
                    self.issue_loan(1000.0, p, rei) 
            
            self.handle_b2b_trade(agents)
            
    def handle_b2b_trade(self, agents):
        """Campesinos sell Wheat to Bakers during Lonja. Fair Trade v6.0."""
        campesinos = [c for c in agents if c.guild == "CAMPESINO" and c.is_alive and c.total_wheat > 0]
        panaderos = [p for p in agents if p.guild == "PANADERO" and p.is_alive]
        reyes = [r for r in agents if r.guild == "REY" and r.is_alive]
        rei = reyes[0] if reyes else None
        nobles = [a for a in agents if a.guild == "NOBLE" and a.is_alive]
        
        if not panaderos: return

        # 1. Pre-trade liquidity injection to ensure ALL bakers can afford harvest
        for p in panaderos:
            if p.investment_wealth < 500.0 and rei:
                self.issue_loan(1000.0, p, rei)

        # 2. Fair Trade v6.0: Round-Robin Distribution
        p_idx = 0
        for c in campesinos:
            # Only trade if actually at the Bakery (Coord sync)
            from Game.data.constants import COORDS
            dist = ((c.pos[0] - COORDS["PANADERIA"][0])**2 + (c.pos[1] - COORDS["PANADERIA"][1])**2)**0.5
            if dist > 30: continue 

            # Batch Trading loop: rotates PER BATCH (10 units)
            while c.total_wheat > 0:
                p = panaderos[p_idx % len(panaderos)]
                
                # Calculate Batch Size
                batch_limit = 10
                can_afford = int(p.investment_wealth // self.p_trigo)
                batch_size = min(c.total_wheat, batch_limit, can_afford)
                
                if batch_size > 0:
                    total_payment = batch_size * self.p_trigo
                    p.investment_wealth -= total_payment
                    c.wealth += total_payment
                    
                    for _ in range(batch_size):
                        if len(c.investment_wheat) > 0:
                            item = c.investment_wheat.pop(0)
                            p.investment_wheat.append(item)
                            self.daily_demand_trigo += 1
                            self.daily_supply_trigo += 1
                    
                    # ROTATE to the next baker for the NEXT 10 units
                    p_idx += 1
                else: 
                    # If this baker can't afford it, skip to the next
                    p_idx += 1
                    # If we've circled through all bakers and none can afford, stop trade for this farmer
                    if (p_idx % len(panaderos)) == 0: 
                        break

    def on_trade_request(self, data):
        """Processes trade requests. Ensures Almacenero is the sole retailer."""
        agent = data["agent"]
        trade_type = data["type"]
        phase = agent.engine_ref.time.get_phase()
        
        agents = agent.engine_ref.agents
        almaceneros = [a for a in agents if a.guild == "ALMACENERO" and a.is_alive]
        reyes = [a for a in agents if a.guild == "REY" and a.is_alive]
        
        if not almaceneros: return
        almacenero = almaceneros[0]
        rei = reyes[0] if reyes else None
        
        if trade_type == "BUY":
            if phase != "MERCADO_ABIERTO": return
            
            # A. RE-SUPPLY: If out of stock, Almacenero buys from King
            if almacenero.total_investment_bread <= 0 and rei and len(rei.extra_items) > 0:
                # Banking v4.0: Loan if broke
                if almacenero.investment_wealth < self.p_pan_wholesale:
                    self.issue_loan(self.p_pan_wholesale - almacenero.investment_wealth, almacenero, rei)
                
                if almacenero.investment_wealth >= self.p_pan_wholesale:
                    almacenero.investment_wealth -= self.p_pan_wholesale
                    rei.investment_wealth += self.p_pan_wholesale
                    item = rei.extra_items.pop(0)
                    almacenero.investment_bread.append(item)
            
            # B. RETAIL: Almacenero sells to agent O(1)
            is_self = (agent == almacenero)
            # v13.0 Precision Cap: Max 3 loaves per citizen
            if (is_self or agent.wealth >= self.p_pan_retail) and agent.total_consumption_bread < 3:
                if almacenero.total_investment_bread > 0:
                    if not is_self:
                        agent.wealth -= self.p_pan_retail
                        almacenero.investment_wealth += self.p_pan_retail
                    
                    item = almacenero.investment_bread.pop(0)
                    agent.consumption_items.append(item)
                    
                    # Atomic Action: Reset IDLE only for non-storekeeper agents
                    if not is_self:
                        agent.current_intention = "IDLE"
                        agent.target_pos = list(agent.home_pos)

        elif trade_type == "SELL_BREAD" and agent.guild == "PANADERO":
            if phase not in ["ENTREGA_PAN", "MERCADO_ABIERTO"]: return
            
            # Batch Trading v4.1: Storekeeper buys the entire lot in one transaction
            total_lot = agent.total_investment_bread
            if total_lot <= 0: return # Nothing to sell
            
            p_wholesale = self.p_pan_wholesale
            total_cost = total_lot * p_wholesale
            
            # Banking v4.3: Operational Loan for Storekeeper if broke
            if almacenero.investment_wealth < total_cost and rei:
                self.issue_loan(max(300.0, total_cost - almacenero.investment_wealth), almacenero, rei)

            if almacenero.investment_wealth >= total_cost:
                # v7.0: Tax Abolition on Sales. Industrial receives 100% of payment.
                almacenero.investment_wealth -= total_cost
                agent.investment_wealth += total_cost
                
                # Physical transfer of all items
                while len(agent.investment_bread) > 0:
                    item = agent.investment_bread.pop(0)
                    almacenero.investment_bread.append(item)
                    self.daily_supply_pan += 1
            elif rei:
                # Emergency Buyout (Bailout)
                price = total_cost * 0.7 
                if rei.investment_wealth >= price:
                    rei.investment_wealth -= price
                    agent.investment_wealth += price
                    while len(agent.investment_bread) > 0:
                        item = agent.investment_bread.pop(0)
                        rei.extra_items.append(item)
                        self.daily_supply_pan += 1
                else:
                    pass

            agent.current_intention = "IDLE"
            agent.target_pos = list(agent.home_pos)

    def on_end_of_day(self, data):
        pass

    def perform_midnight_audit(self, agents):
        reyes = [a for a in agents if a.guild == "REY" and a.is_alive]
        almaceneros = [a for a in agents if a.guild == "ALMACENERO" and a.is_alive]
        nobles = [a for a in agents if a.guild == "NOBLE" and a.is_alive]
        farmers = [a for a in agents if a.guild == "CAMPESINO" and a.is_alive]

        if not reyes: return
        rei = reyes[0]

        # 1. Government Salaries
        for f in farmers:
            wage = KING_WAGE_FARMER
            if rei.investment_wealth >= wage:
                rei.investment_wealth -= wage
                f.wealth += wage

        # 2. Political Tributes (Nobles pay to King based on their own profit)
        for n in nobles:
            benefit = max(0.0, n.investment_wealth - 100.0) # Float protection
            tribute = benefit * NOBLE_TAX_PERCENT
            n.investment_wealth -= tribute
            rei.investment_wealth += tribute

        # 3. Industrial Audit (Debt Repayment -> Profit Calc -> Tax)
        industrials = [a for a in agents if a.guild in ["PANADERO", "ALMACENERO"] and a.is_alive]
        total_kingdom_debt = 0.0
        
        for ind in industrials:
            # A. DEBT REPAYMENT (Priority #1)
            # Principal + Dynamic Interest
            payment_due = ind.debt * (1 + self.p_interest)
            total_kingdom_debt += ind.debt
            
            # Operative protection: Increase to 400 to allow multiple batch buys (Wheat lot=80)
            operative_float = 400.0
            available_for_payments = max(0.0, ind.investment_wealth - operative_float)
            
            if available_for_payments >= payment_due:
                # Full Repayment
                ind.investment_wealth -= payment_due
                rei.investment_wealth += payment_due
                ind.debt = 0.0
            else:
                # Partial Repayment: Interest first
                interest_sum = ind.debt * self.p_interest
                interest_payment = min(available_for_payments, interest_sum)
                ind.investment_wealth -= interest_payment
                rei.investment_wealth += interest_payment
                available_for_payments -= interest_payment
                
                # Principal payment (partial)
                principal_payment = min(available_for_payments, ind.debt)
                ind.investment_wealth -= principal_payment
                rei.investment_wealth += principal_payment
                ind.debt -= principal_payment
            
            # B. NET PROFIT TAXATION (Priority #2)
            # Profit is whatever remains above the operative float after debt settlement
            final_surplus = max(0.0, ind.investment_wealth - operative_float)
            
            if final_surplus > 0:
                # Taxes (v7.0 Profit-Based)
                tax_king = final_surplus * 0.05
                tax_noble = final_surplus * 0.10
                
                # Apply Taxes
                ind.investment_wealth -= (tax_king + tax_noble)
                rei.investment_wealth += tax_king
                if nobles:
                    t_n = tax_noble / len(nobles)
                    for n in nobles: n.investment_wealth += t_n
                
                # Dividend for the agent: 10% of remaining surplus moves to personal wealth
                remaining_surplus = max(0.0, ind.investment_wealth - operative_float)
                dividend = remaining_surplus * 0.10
                ind.investment_wealth -= dividend
                ind.wealth += dividend

        # 5. Price Adjustment (Walrasian) - WITH CLAMPING AND SAFETY
        self.last_p_trigo = self.p_trigo
        self.last_p_pan = self.p_pan_retail
        ALPHA = WALRAS_ALPHA
        
        # 6. Interest Rate Adjustment (Central Bank Logic)
        # Interest rises if debt is high, falls if low
        target_debt = 1000.0 # Standard kingdom risk tolerance
        debt_delta = (total_kingdom_debt - target_debt) / target_debt if target_debt > 0 else 0
        self.p_interest = max(0.01, min(0.30, self.p_interest * (1 + ALPHA * debt_delta)))
        
        # Wheat Adjustment
        if self.daily_supply_trigo > 0:
            gap = (self.daily_demand_trigo - self.daily_supply_trigo) / self.daily_supply_trigo
            self.p_trigo = max(1.0, self.p_trigo * (1 + ALPHA * gap))
            
        # Pan Adjustment
        if self.daily_supply_pan > 0:
            gap = (self.daily_demand_pan - self.daily_supply_pan) / self.daily_supply_pan
            self.p_pan_retail = max(self.p_pan_wholesale + 5.0, self.p_pan_retail * (1 + ALPHA * gap))
        
        # Ensure minimum survival prices
        self.p_trigo = max(1.0, self.p_trigo)
        self.p_pan_retail = max(10.0, self.p_pan_retail)
        self.p_pan_wholesale = max(8.0, self.p_pan_retail * 0.82)
        
        # Reset Counters
        self.daily_demand_trigo = 0
        self.daily_supply_trigo = 0
        self.daily_demand_pan = 0
        self.daily_supply_pan = 0
