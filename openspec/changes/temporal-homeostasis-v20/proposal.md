## Why

The current simulation (v19.0) suffers from artificial bottlenecks caused by a compressed time scale and restrictive transaction limits, leading to logistical systemic collapse. Expanding the day to 550 ticks and implementing a biological schedule will provide the "logistical velocity" necessary for the emergent economy to circulate resources effectively without forced extinctions.

## What Changes

- **Day Cycle Overhaul (BREAKING)**: Expansion of the systemic day from ~50 ticks to 550 ticks (50 ticks = 1 hour).
- **Bulk Transaction Logic**: Agents can now purchase all required resources (Bread/Wheat) in a single transaction if they have the funds.
- **Biological Shift Schedule**: Implementation of a 24-hour cycle with 8-10 hours of work and 6 hours of sleep.
- **Energy Homeostasis**: Recalibration of stamina such that 6 hours of sleep restores 100% capacity.
- **Proactive Resource Procurement**: Agents will prioritize buying food in the morning shift to ensure daily survival.
- **Sovereign Subsidy-Tax Loop**: Re-tuning the King's 1 gold subsidy and tax rates to ensure a sustainable monetary "heartbeat" that doesn't drain the treasury to zero.
- **Long-Term Audit Mode**: Extension of the audit simulation to 10 days (5500 ticks) with enhanced telemetry for CSV/Notebook analysis.

## Capabilities

### New Capabilities
- `temporal-recalibration`: Redefining the tick-to-hour ratio and simulation day length.
- `bulk-logistics-v2`: Support for multi-unit atomic transactions in trade systems.
- `circadian-scheduler`: Managing agent behavior shifts (Work/Sleep/Trade) based on tick-time.
- `audit-telemetry-v2`: Support for extended 5500-tick simulations and structured metadata for analytical notebooks.

### Modified Capabilities
- `economia`: Adjusting the subsidy/tax formulas and frequencies to match the 550-tick cycle.

## Impact

- **src/core/engine.py**: Modification of the `run_tick` cadence, IPR calculation frequency, and logging throughput.
- **src/core/systems.py**: Integration of the circadian scheduler and bulk trade logic in `conduct_local_trade`.
- **src/core/agent_stats.py**: Precision adjustment of stamina decay during work and regeneration during sleep.
- **scratch/run_audit.py**: Increase of target ticks to 5500 and optimization of terminal output frequency.
