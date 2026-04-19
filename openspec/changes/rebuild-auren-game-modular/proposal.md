## Why

The current project structure is a collection of fragmented scripts and legacy logic that doesn't strictly adhere to the Auren v3.0 design specifications. To ensure a robust, deterministic, and scalable simulation, we need to restart from scratch inside a dedicated `Game/` directory. This reorganization will apply modern software engineering principles (Tier 1A) such as Data-Oriented Design, separation of concerns, and an event-driven architecture to eliminate side effects and ensure the stability of the circular economy.

## What Changes

We will initialize a completely new, modular code structure within the `Game/` folder. This includes:
1.  **Core Layer**: Tick-based engine, global event bus, and time management.
2.  **Simulation Layer**: Deterministic systems for Economics (Walrasian model), Biology (Needs), and Production.
3.  **Entity Layer**: Data-driven agent definitions and guild-specific logic.
4.  **Data Layer**: Configuration constants and map/topology definitions following the v3.0 specs.

## Capabilities

### New Capabilities
- `core-engine`: High-performance tick-based simulation engine with event-driven communication.
- `deterministic-economy`: Circular economic model with automated Walrasian price balancing.
- `biological-simulation`: Agent survival systems handling thirst, hunger, and fatigue.
- `role-based-behavior`: Hierarchical guild logic for Campesinos, Panaderos, Nobles, Almacenero, and the Rey.

### Modified Capabilities
- None: This is a fresh start in the `Game/` directory.

## Impact

- **New Files**: Complete hierarchy under `Game/`.
- **System Stability**: Significantly improved by segregating logic and data.
- **Maintainability**: Modular structure allows for independent testing and scaling of systems.
