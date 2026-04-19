## ADDED Requirements

### Requirement: 550 Ticks Systemic Day
The engine SHALL define one full day cycle as 550 ticks, scaled uniformly across systemic aggregations and agent lifecycles.

#### Scenario: Running the engine for a full day
- **WHEN** the main loop hits 550 ticks
- **THEN** it counts as exactly 1 logic day having passed for logging purposes.

### Requirement: 10-Day Audit
The `run_audit.py` script SHALL run for a default of 5500 ticks instead of 2000.

#### Scenario: Auditing long-term success
- **WHEN** the user executes run_audit.py
- **THEN** the simulation attempts to survive for 5500 ticks.
