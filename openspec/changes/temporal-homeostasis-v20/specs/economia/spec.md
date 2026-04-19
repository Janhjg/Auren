## ADDED Requirements

### Requirement: Sovereign Maintenance Pulse
The King SHALL distribute 1.0 gold as a "Royal Guard Salary" to each living agent every simulation day (550 ticks) to ensure liquidity circulation.

#### Scenario: Liquidity injection
- **WHEN** `tick_count % 550 == 120`
- **THEN** all living agents SHALL receive 1.0 gold from the treasury.

### Requirement: Reciprocal Taxation
The system SHALL collect a percentage of agent wealth as tax every simulation day to prevent sovereign bankruptcy.

#### Scenario: Tax collection
- **WHEN** `tick_count % 550 == 540`
- **THEN** a tax algorithm SHALL execute, returning a portion of circulated gold to the King's inventory.
