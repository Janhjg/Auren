## Context

Auren v19.0 suffered from "Logistical Friction" where agents spent most of their ticks moving or performing single-unit trades, leading to starvation despite having gold. The time scale was too compressed (50 ticks/day equivalent), and transaction caps forced repetitive, inefficient trips to the Hub. v20.0 introduces a dilated time scale (550 ticks/day) and a biological schedule to ensure "Logistical Velocity".

## Goals / Non-Goals

**Goals:**
- Implement a 550-tick day cycle with explicit phases (Sleep, Work, Trade).
- Enable bulk transactions (atomic buying of N units) to eliminate transaction bottlenecks.
- Balance Energy (Stamina) such that 6h of sleep (137 ticks) provides 100% recovery.
- Calibrate the Monetary Cycle (King's Subsidy vs. Node Taxes) for 10-day sustainability.
- Export high-resolution simulation telemetry for Pandas-based analysis.

**Non-Goals:**
- Introducing new resources (remain with Bread, Wheat, Gold, Water).
- Modifying the world map or node coordinates.

## Decisions

- **Temporal Mapping**:
    - `TICKS_PER_DAY = 550`.
    - 1 Hour = 50 Ticks (Nominal). Note: This implies an 11-hour "Day" in-engine to match user's request of 550 total.
- **Agent Circadian Rhythm**:
    - `0 - 137 ticks`: **SLEEP**. (Regeneration: +0.73 Stamina/tick).
    - `138 - 188 ticks`: **MORNING TRADE**. Agents buy for Today + Tomorrow.
    - `189 - 489 ticks`: **WORK**. (Drain: base -0.15 Stamina/tick).
    - `490 - 550 ticks`: **EVENING / MAINTENANCE**. Taxes and royalties collected here.
- **Bulk Market Logic**:
    - `conduct_local_trade` will use a "Greedy Acquisition" strategy. Instead of a loop, the agent computes `needed = max_inventory - current_inventory` and performs one single `ItemManager.transfer` for `min(needed, seller_stock, affordable_amount)`.
- **Monetary Pulse**:
    - The King inyects 1.0 gold/day to each subject at tick 120.
    - Taxes are collected at tick 540. The tax rate is dynamic based on the King's target treasury (3000 gold).
- **Telemetry Suite**:
    - Logging will be batched or sampled every 10 ticks to avoid overwhelming disk I/O over 5500 ticks.
    - Output will include a `metadata.json` for Notebook integration.

## Risks / Trade-offs

- **[Risk] Economic Inflation** → If the King injects too much gold without effective sinks, IPR will skyrocket.
    - *Mitigation*: Adjust tax rate based on money supply velocity (QTM balance).
- **[Risk] Stamina Death-Spiral** → If travel distance is too high for the new drain rate.
    - *Mitigation*: Dynamically adjust `base_stamina_decay` in `agent_stats.py` as a global engine parameter.
- **[Trade-off] Multi-unit buying** → May deplete the Hub faster than the Baker can restock.
    - *Mitigation*: Increase Baker efficiency and wheat buffer.
