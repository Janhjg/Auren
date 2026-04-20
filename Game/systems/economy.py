from Game.data.constants import (
    WALRAS_ALPHA, KING_RETAIL_TAX, NOBLE_TAX_PERCENT, 
    RETAIL_PRICE_PAN, WHOLESALE_PRICE_PAN, BASE_PRICE_TRIGO,
    KING_WAGE_FARMER, MAX_WHEAT_STOCK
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
        
        self.b2b_p_idx = 0  # Persistent round-robin index for fair baker distribution
        self.p_interest = 0.001 # (v15.13) Minimal Interest for repayment (0.1% daily)
        self.last_p_trigo = self.p_trigo
        self.last_p_pan = self.p_pan_retail
        
        bus.subscribe("AGENT_AT_ALMACEN", self.on_trade_request)

    def issue_loan(self, amount, agent, rei=None):
        """Issues an Operational Loan. Draws from the Sovereign Treasury."""
        actual_loan = max(300.0, amount)
        
        # If the King exists, protect his grocery money (leave at least 150.0)
        if rei:
            if rei.wealth - actual_loan < 150.0:
                actual_loan = max(0.0, rei.wealth - 150.0)
            
            if actual_loan > 0:
                rei.wealth -= actual_loan 
        
        if actual_loan > 0:
            agent.investment_wealth += actual_loan
            agent.debt += actual_loan
        return actual_loan

    def update(self, time, agents):
        tick = time.tick
        # Identify the Sovereign for banking operations (v6.0 Fix)
        reyes = [r for r in agents if r.guild == "REY" and r.is_alive]
        rei = reyes[0] if reyes else None
        
        # B2B SYNC WINDOW (La Lonja: 250-330)
        if 250 <= tick <= 330:
            self.handle_b2b_trade(agents)
            
    def handle_b2b_trade(self, agents):
        """Campesinos sell Wheat to Bakers during Lonja. Fair Trade v6.0."""
        campesinos = [c for c in agents if c.guild == "CAMPESINO" and c.is_alive and c.total_wheat > 0]
        panaderos = [p for p in agents if p.guild == "PANADERO" and p.is_alive]
        reyes = [r for r in agents if r.guild == "REY" and r.is_alive]
        rei = reyes[0] if reyes else None
        nobles = [a for a in agents if a.guild == "NOBLE" and a.is_alive]
        
        if not panaderos: return

        # 2. Fair Trade v6.0: Persistent Round-Robin Distribution
        p_idx = self.b2b_p_idx
        for c in campesinos:
            # Only trade if actually at the Bakery (Coord sync)
            from Game.data.constants import COORDS
            dist = ((c.pos[0] - COORDS["PANADERIA"][0])**2 + (c.pos[1] - COORDS["PANADERIA"][1])**2)**0.5
            if dist > 30: continue 

            # Batch Trading loop: rotates PER BATCH (10 units)
            # [v15.14] Fair Trade Loop: Each farmer tries each baker once per batch
            batch_limit = 10
            attempts = 0
            while c.total_wheat > 0 and attempts < len(panaderos):
                p = panaderos[p_idx % len(panaderos)]
                attempts += 1
                
                # Check room and ability to pay
                room = max(0, MAX_WHEAT_STOCK - len(p.investment_wheat))
                if room <= 0:
                    p_idx += 1
                    continue

                # Precise Loan logic (from v15.17)
                total_liquid = p.investment_wealth + p.wealth
                if total_liquid < self.p_trigo and rei:
                    self.issue_loan(self.p_trigo, p, rei)

                can_afford = int(p.investment_wealth // self.p_trigo)
                batch_size = min(c.total_wheat, batch_limit, can_afford, room)
                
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
                    
                    # ROTATE to the next baker for the NEXT batch
                    p_idx += 1
                    attempts = 0 # Reset attempts as we successfully traded
                else: 
                    p_idx += 1
        
        # Save the persistent index for continuity across lonja ticks
        self.b2b_p_idx = p_idx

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
            
            # A. RE-SUPPLY: If out of stock, Almacenero buys from King OR Nobles (v15.8)
            if almacenero.total_investment_bread <= 0:
                # First check Nobles (Speculators)
                speculators = [n for n in agents if n.guild == "NOBLE" and n.total_investment_bread > 0]
                if speculators:
                    noble = speculators[0]
                    # Logic: Noble sells back to store at retail price (profit for Noble!)
                    if almacenero.investment_wealth >= self.p_pan_retail:
                        almacenero.investment_wealth -= self.p_pan_retail
                        noble.wealth += self.p_pan_retail
                        item = noble.investment_bread.pop(0)
                        almacenero.investment_bread.append(item)
                
                # Second check King (Sovereign reserve)
                elif rei and len(rei.extra_items) > 0:
                    # Banking v4.0: Loan if broke
                    if almacenero.investment_wealth < self.p_pan_wholesale:
                        self.issue_loan(self.p_pan_wholesale - almacenero.investment_wealth, almacenero, rei)
                    
                    if almacenero.investment_wealth >= self.p_pan_wholesale:
                        almacenero.investment_wealth -= self.p_pan_wholesale
                        rei.wealth += self.p_pan_wholesale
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
                            self.daily_demand_pan += 1
                        
                        item = almacenero.investment_bread.pop(0)
                        agent.consumption_items.append(item)
                    
                    # Atomic Action: Reset intention (v15.11)
                    # We reset even if trade didn't happen (empty store) to prevent stalling.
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
            
            # [v15.17] Emergency Credit: Only borrow if stock is low (<10)
            # AND the store is truly broke. Prevents unnecessary debt for massive stock.
            total_liquid = almacenero.investment_wealth + almacenero.wealth
            if almacenero.total_investment_bread < 10 and total_liquid < p_wholesale and rei:
                needed = p_wholesale - total_liquid
                self.issue_loan(needed, almacenero, rei)

            # Limit buying to actual capacity after possible constrained loan
            affordable_qty = int(almacenero.investment_wealth // p_wholesale)
            actual_buy = min(total_lot, affordable_qty)

            if actual_buy > 0:
                actual_cost = actual_buy * p_wholesale
                almacenero.investment_wealth -= actual_cost
                agent.investment_wealth += actual_cost
                
                for _ in range(actual_buy):
                    item = agent.investment_bread.pop(0)
                    almacenero.investment_bread.append(item)
                    self.daily_supply_pan += 1

            elif rei:
                # Emergency Buyout (Bailout)
                price = total_cost * 0.7 
                if rei.wealth - price >= 150.0:
                    rei.wealth -= price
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
        
        # Reset the round-robin index each new day for fair start
        self.b2b_p_idx = 0

        # 1. Universal Wealth Recycling (v15.7 Ouroboros)
        # Prevents gold hoarding and ensures King's liquidity for loans.
        for a in agents:
            if a.guild != "REY" and a.is_alive:
                excess = max(0.0, a.wealth - 200.0)
                if excess > 0:
                    land_tax = excess * 0.20 # 20% Tax on savings
                    a.wealth -= land_tax
                    rei.wealth += land_tax

        # 2. Nobles: Royal Stipend & Profit-Based Tribute (v15.6)
        for n in nobles:
            # A. Royal Stipend: 100M ensures survival (50M bread + 10M tax + 40M savings)
            stipend = 100.0
            if rei.wealth >= stipend:
                rei.wealth -= stipend
                n.wealth += stipend
            
            # B. Tribute based on PROFIT (Ganancias), not gross wealth
            profit = max(0.0, n.wealth - n.last_wealth_audit)
            tribute = profit * NOBLE_TAX_PERCENT
            n.wealth -= tribute
            rei.wealth += tribute
            
        # 2.5 Noble Arbitrage (v15.8): Buy the surplus to maintain industrial liquidity
        if almaceneros and nobles:
            almacenero = almaceneros[0]
            # If the store has "too much" bread (excess vs demand)
            surplus = max(0, almacenero.total_investment_bread - 10) # Keep 10 buffer
            if surplus > 0:
                # Nobles buy 50% of the surplus to inject gold into the industry
                buy_qty = min(surplus, 10) 
                cost = buy_qty * self.p_pan_wholesale
                buyer = nobles[0]
                if buyer.wealth >= cost:
                    buyer.wealth -= cost
                    almacenero.investment_wealth += cost
                    for _ in range(buy_qty):
                        item = almacenero.investment_bread.pop(0)
                        buyer.investment_bread.append(item)

        # 3. Industrial Audit (Debt Repayment -> Profit Calc -> Tax)
        industrials = [a for a in agents if a.guild in ["PANADERO", "ALMACENERO"] and a.is_alive]
        total_kingdom_debt = 0.0
        
        for ind in industrials:
            # A. PROFESSIONAL SALARY (v15.8) - Priority #1
            # Workers earn 60.0 gold for their personal wallet before business expenses
            salary = min(60.0, ind.investment_wealth)
            ind.investment_wealth -= salary
            ind.wealth += salary

            # B. DEBT JUBILEE & REPAYMENT (Priority #2)
            # Debt is capped to prevent infinite spirals.
            ind.debt = min(5000.0, ind.debt)
            payment_due = ind.debt * (1 + self.p_interest)
            total_kingdom_debt += ind.debt
            
            # Operative protection: (v16.2) 1,200M allows 150 units of wheat (8M) 
            # without triggering forced loans.
            operative_float = 1200.0
            available_for_payments = max(0.0, ind.investment_wealth - operative_float)
            
            if available_for_payments >= payment_due:
                # Full Repayment
                # DIAGNOSTIC (v15.16):
                print(f"[AUDIT] {ind.id} SALDANDO DEUDA COMPLETA: {ind.debt:.1f}")
                
                ind.investment_wealth -= payment_due
                rei.wealth += payment_due
                ind.debt = 0.0
            else:
                # Partial Repayment: Interest first
                interest_sum = ind.debt * self.p_interest
                interest_payment = min(available_for_payments, interest_sum)
                ind.investment_wealth -= interest_payment
                rei.wealth += interest_payment
                available_for_payments -= interest_payment
                
                # Principal payment (partial)
                principal_payment = min(available_for_payments, ind.debt)
                
                # DIAGNOSTIC (v15.16):
                if principal_payment > 0: print(f"[AUDIT] {ind.id} pagando {principal_payment:.1f} de capital. Deuda restante: {ind.debt:.1f}")

                ind.investment_wealth -= principal_payment
                rei.wealth += principal_payment
                ind.debt -= principal_payment
            
            # C. Debt Clean-up (v15.9): Wipe micro-debt to prevent floating point residues
            if ind.debt < 1.0:
                ind.debt = 0.0
            
            # B. NET PROFIT TAXATION (Priority #2)
            # Profit is whatever remains above the operative float after debt settlement
            final_surplus = max(0.0, ind.investment_wealth - operative_float)
            
            if final_surplus > 0:
                # Taxes (v7.0 Profit-Based)
                tax_king = final_surplus * 0.05
                tax_noble = final_surplus * 0.10
                
                # Apply Taxes
                ind.investment_wealth -= (tax_king + tax_noble)
                rei.wealth += tax_king
                if nobles:
                    t_n = tax_noble / len(nobles)
                    for n in nobles: n.wealth += t_n
                
                # Dividend for the agent: 10% of remaining surplus moves to personal wealth
                remaining_surplus = max(0.0, ind.investment_wealth - operative_float)
                dividend = remaining_surplus * 0.10
                ind.investment_wealth -= dividend
                ind.wealth += dividend

        # 4.5 Reset Audit Baselines for the next cycle
        for a in agents:
            if a.is_alive:
                a.last_wealth_audit = a.wealth


        # 5. Price Adjustment (Walrasian) - WITH CLAMPING AND SAFETY
        self.last_p_trigo = self.p_trigo
        self.last_p_pan = self.p_pan_retail
        ALPHA = WALRAS_ALPHA
        
        # 6. Interest Rate Adjustment (Central Bank Logic) RESTORED v15.16
        # Interest rises if debt is high, falls if low
        target_debt = 10000.0 # (v15.16) Increased tolerance to allow industry breathing room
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
        
        # Ensure minimum survival prices (v15.7 Floor: 40M)
        self.p_trigo = max(1.0, self.p_trigo)
        self.p_pan_retail = max(40.0, self.p_pan_retail)  
        self.p_pan_wholesale = max(8.0, self.p_pan_retail * 0.82)
        
        # Reset Counters
        self.daily_demand_trigo = 0
        self.daily_supply_trigo = 0
        self.daily_demand_pan = 0
        self.daily_supply_pan = 0
