## ADDED Requirements

### Requirement: Tick Engine Control
The engine must execute a fixed loop of 550 ticks per day, representing 24 hours of game time.

#### Scenario: Sunrise Trigger
- **WHEN** Tick reaches 0
- **THEN** The engine must reset the day counter and notify all agents to transition to "Amanecer" phase.

### Requirement: Event-Based Communication
Systems must communicate via events (e.g., `TRADING_OCCURRED`, `DEATH_EVENT`) to ensure zero circular dependencies.

#### Scenario: Transaction Logging
- **WHEN** A transaction occurs between a Campesino and a Panadero
- **THEN** An event must be emitted and captured by the Economic System for price adjustment tracking.
