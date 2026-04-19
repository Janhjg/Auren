## Context

The Auren engine currently models an economy where Transporters (Carriers) possess a monopoly on wealth accumulation. Because their transport fees are rigidly indexed to the price of bread ($fee = P_{bread} / 5.0$), they are perfectly hedged against inflation. Conversely, Farmers face rising bread prices without corresponding increases in their wheat prices, causing rapid starvation (Ticks 460-620). Nobles start with high wealth but have no income generation, leading to their eventual death once their savings evaporate (Tick 1304). This centralization of capital systematically destroys the multi-class simulation.

## Goals / Non-Goals

**Goals:**
- De-couple Carrier fees from direct bread price indexation.
- Implement dynamic pricing formulas for Primary Producers (Farmers) to maintain a viable margin above the poverty line as inflation rises.
- Introduce an income mechanic for Nobles (e.g., taxation/rents) to ensure wealth redistribution.
- Stabilize the multi-class economy to survive beyond 2000 ticks.

**Non-Goals:**
- Complete refactoring of the Auren economic core engine architecture.
- Introduction of new population classes outside of Farmer, Carrier, Merchant, and Noble.

## Decisions

1. **Carrier Fee Redesign**
   - *Alternative 1:* Flat nominal fees. (Rejected: Fails under high inflation scenarios).
   - *Alternative 2:* Profit-sharing model. (Accepted: Carriers take a percentage fee—e.g., 5-10%—of the transaction value of the goods transported, or base it strictly on weight/distance without inflationary multipliers).
   - *Decision:* Change carrier fee to a fixed percentage of the transaction value of the goods being moved, capping their profit margin.

2. **Farmer Dynamic Price Floor**
   - *Rationale:* Farmers cannot sell wheat at a structural loss.
   - *Decision:* Implement a dynamic price floor for Wheat based on the nutritional cost of the Farmer. $P_{wheat_{min}} = (P_{bread} \times Daily Consumption) / Expected Daily Production$. This ensures income scales appropriately with food costs.

3. **Noble Rent / Taxation Mechanic**
   - *Rationale:* Nobles need an income stream to avoid bleeding 100% of their starting capital to food consumption.
   - *Decision:* Introduce a localized rent or transaction tax. Nobles collect a sub-1% tax on all market transactions within their designated node or receive a periodic stipend from the Treasury (Sovereign Credit).

4. **Progressive Wealth Caps (Taxation on Carriers)**
   - *Decision:* To prevent Carriers hoarding all circulating currency, the Treasury/Nobles will levy an income tax on excess capital stockpiled by individuals, recycling the money back into the sovereign system.

## Risks / Trade-offs

- **Risk:** Hyperinflation spiral if the Farmer's dynamic price floor drives up bread prices too aggressively.
  - *Mitigation:* Implement strict damping multipliers and maximum percentage increases per tick to smooth out price shocks.
- **Risk:** Carriers starve if their percentage-based fees yield less than the cost of bread.
  - *Mitigation:* Set a hard fee floor that guarantees at least a fraction of nutritional parity per trip.
