## ADDED Requirements

### Requirement: Per-Tick Need Drain
Biological needs (Hunger, Thirst, Energy) must decrease every tick based on the Auren v3.0 constants.

#### Scenario: Hunger Accumulation
- **WHEN** 1 tick passes
- **THEN** Agent hunger must decrease by 0.1818 units, reaching 0 from 100 in exactly 550 ticks (1 day).

### Requirement: Survival Penalty
Agents must suffer statistical penalties if needs fall below critical thresholds.

#### Scenario: Exhaustion
- **WHEN** Energy falls below 30
- **THEN** Agent productivity must be multiplied by 0.60, and Stress must increase by 0.1/tick.
