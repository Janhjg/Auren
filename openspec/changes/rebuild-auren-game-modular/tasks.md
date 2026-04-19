## 1. Project Initialization

- [ ] 1.1 Create `Game/` directory hierarchy.
- [ ] 1.2 Implement `Game/data/constants.py` with all Auren v3.0 values.

## 2. Core Modules

- [ ] 2.1 Implement `Game/core/events.py` (Message Bus).
- [ ] 2.2 Implement `Game/core/time_system.py` (Tick management).
- [ ] 2.3 Implement `Game/core/engine.py` (Main loop).

## 3. World & Entities

- [ ] 3.1 Implement `Game/world/map.py` and `Game/world/navigation.py`.
- [ ] 3.2 Implement `Game/entities/agent.py` and biological state.
- [ ] 3.3 Implement Specialized Guild behaviors in `Game/entities/guilds/`.

## 4. Systems

- [ ] 4.1 Implement `Game/systems/biology.py` (Per-tick drain logic).
- [ ] 4.2 Implement `Game/systems/production.py` (Harvest/Bake logic).
- [ ] 4.3 Implement `Game/systems/economy.py` (Walrasian balancing).
- [ ] 4.4 Implement `Game/systems/behavior.py` (Intention scheduler).

## 5. Entry & Validation

- [ ] 5.1 Implement `Game/main.py` orchestrator.
- [ ] 5.2 Create validation tests for each system.
