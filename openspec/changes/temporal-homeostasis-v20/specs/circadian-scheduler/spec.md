## ADDED Requirements

### Requirement: Phase-Based Agent Artificial Intelligence
Agents SHALL transition between different behavioral states (SLEEP, TRADE, WORK) based on the current tick offset within the 550-tick day.

#### Scenario: Sleep transition
- **WHEN** the tick offset is between 0 and 137
- **THEN** agents SHALL move to their home node and cease all work/trade activities.

### Requirement: Linear Energy Recovery
During the SLEEP phase, the agent's stamina SHALL regenerate linearly to ensure 100% capacity is reached within the allotted 137 ticks.

#### Scenario: High exhaustion recovery
- **WHEN** an agent enters the SLEEP phase with 0 stamina
- **THEN** by tick 137 of the same cycle, their stamina SHALL be 100%.

### Requirement: Morning Logistics Priority
Agents SHALL prioritize moving to trade nodes and acquiring food resources during the MORNING TRADE phase (Ticks 138 - 188).

#### Scenario: Proactive purchase
- **WHEN** a Campesino has < 3 breads during the Morning phase
- **THEN** their target node SHALL be the Hub (Node 0) for acquisition.
