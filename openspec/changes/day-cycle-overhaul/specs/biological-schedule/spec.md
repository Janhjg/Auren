## ADDED Requirements

### Requirement: Biological Shift Schedule
Agents SHALL divide their day (550 ticks) into clear activity blocks: Sleep, Morning Trade, and Work.

#### Scenario: Identifying current phase
- **WHEN** the `tick_count % 550` is less than 138 (6 simulation hours equivalent)
- **THEN** the agents are in Sleep phase and do not attempt work commutes or market interactions unless in starvation.

### Requirement: Complete Stamina Regeneration
During the 6-hour sleep phase, an agent's stamina SHALL regenerate linearly such that 6 hours restores 100% of stamina.

#### Scenario: Sleeping to full rest
- **WHEN** an agent goes to node their home node during sleep hours
- **THEN** their stamina regenerates to 100 before morning trade starts.

### Requirement: Proactive Morning Purchases
Agents SHALL prioritize purchasing necessary food stock during the Morning Trade phase.

#### Scenario: Morning grocery run
- **WHEN** it is the Morning phase
- **THEN** agents move to the market/hub to purchase enough bread for the current and subsequent day.
