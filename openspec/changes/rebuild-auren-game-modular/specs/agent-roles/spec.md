## ADDED Requirements

### Requirement: Schedule-Based Intentions
Agents must change their target destination and behavior based on the current tick range.

#### Scenario: Work Start
- **WHEN** Tick reaches 92
- **THEN** Campesinos must change their destination to their assigned field (A, B, or C).

### Requirement: Euclidean Navigation
Movement must be deterministic based on a 100x100 grid and a speed of 2.5 units per tick.

#### Scenario: Minimum Travel Time
- **WHEN** A Campesino travels from Campo A (15,15) to Panadería (49,50)
- **THEN** The total travel time must be exactly d / 2.5 ≈ 19.52 ticks.
