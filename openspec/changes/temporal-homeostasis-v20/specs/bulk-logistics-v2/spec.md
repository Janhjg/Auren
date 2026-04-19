## ADDED Requirements

### Requirement: Atomic Multi-Unit Transactions
The trade system SHALL allow an agent to acquire multiple units of a resource (Bread, Wheat) in a single tick transaction if sufficient gold and stock are present.

#### Scenario: Buying weekly supplies
- **WHEN** an agent at a market node needs 5 breads and has the gold
- **THEN** only one transaction event SHALL be logged and inventories updated by 5 units instantly.

### Requirement: Removal of Inventory Caps in Trade
The `conduct_local_trade` logic MUST NOT artificially cap the quantity of a single trade to 1 unit per tick.

#### Scenario: Bulk purchase exceeding previous caps
- **WHEN** an agent attempts to buy 10 units of wheat
- **THEN** the system SHALL process all 10 units in the current tick instead of spreading them over 10 ticks.
