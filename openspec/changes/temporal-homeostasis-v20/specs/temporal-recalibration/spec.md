## ADDED Requirements

### Requirement: Dilation of the Systemic Day
The engine SHALL define a complete simulation day as exactly 550 ticks to allow for complex asynchronous agent behaviors and logistical clearance.

#### Scenario: Day rollover
- **WHEN** the simulation tick count reaches a multiple of 550
- **THEN** internal daily counters (stats, taxes) SHALL reset or trigger accordingly.

### Requirement: Tick-to-Hour Mapping
The system SHALL map 50 ticks to 1 nominal in-game hour for the purpose of scheduling and metabolic calculations.

#### Scenario: Hour transition
- **WHEN** `tick_count % 50 == 0`
- **THEN** systems dependent on hourly updates (energy, hunger) SHALL apply their scaled deltas.
