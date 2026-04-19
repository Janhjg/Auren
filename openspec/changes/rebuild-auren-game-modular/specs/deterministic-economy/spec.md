## ADDED Requirements

### Requirement: Walrasian Price Balancing
Prices must adjust daily based on the supply and demand gap from the previous day.

#### Scenario: Wheat Scarcity
- **WHEN** Demand for Wheat (Qd) exceeds Supply (Qs)
- **THEN** The Wheat price (P_trigo) must increase by ΔP = α × (Qd - Qs) / Qs × P_t, where α = 0.08.

### Requirement: Circular Cash Flow
The economy must maintain a zero-sum gold flow between the Rey, Nobles, Almacenero, Panaderos, and Campesinos.

#### Scenario: Tax Payment
- **WHEN** The Almacenero makes a retail sale
- **THEN** 10% of the margin must be automatically deducted and transferred to the Rey's Treasury.
