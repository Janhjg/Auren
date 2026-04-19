## Context

The current project lacks a formal architecture, making it difficult to enforce the deterministic economic and biological rules defined in Auren v3.0. This design establishes a modular, event-driven, and data-oriented framework in a new `Game/` directory to serve as the foundation for the entire simulation.

## Goals / Non-Goals

**Goals:**
- **Modularity**: Separation of core engine, world data, agent behavior, and economic systems.
- **Determinism**: Every system operates on a per-tick basis using the mathematical formulas from the design doc.
- **Rule Enforcement**: Strict adherence to the Tier 1A (Lead Software Engineer) standards (Event Bus, Data-Oriented).
- **Scalability**: The structure should easily accommodate future expansions (e.g., Tavern costs, skilled workers).

**Non-Goals:**
- **Legacy Migration**: We will NOT attempt to patch the existing `src/` files. We are starting clean.
- **Visual Presentation**: This design focuses on the backend simulation logic. UI/Frontend will remain decoupled.

## Decisions

- **Event-Driven Architecture**: All communication between systems (e.g., Production system telling Economy system a sale happened) will go through a central Message Bus to prevent circular dependencies.
- **Schedule-Driven AI**: Instead of complex LLM calls for every action, agents will follow a hard-coded schedule (based on the doc's 550-tick cycle) that triggers "Intentions".
- **Walrasian Economic Loop**: Prices for Trigo and Pan will be adjusted at the end of every day based on the (Qd - Qs) / Qs formula.
- **Biological Drain**: Hunger, Thirst, and Energy will be updated every tick using the precise rates (e.g., -0.1818 Hunger/tick).

## Risks / Trade-offs

- **Implementation Effort**: Rebuilding from scratch takes more time than patching, but ensures long-term stability.
- **Complexity**: The event bus adds a layer of indirect communication, which requires careful logging but prevents "spaghetti code".
- **Performance**: While Python is slower, the 100x100 map and 25 agents are small enough for a tick-based simulation at 550 ticks/day.
