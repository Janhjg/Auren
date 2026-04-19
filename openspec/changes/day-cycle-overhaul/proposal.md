## Why
The current simulation suffers from logistical bottlenecks and structural fatigue because the time scale (e.g. 50 ticks = 1 day) forces agents to accomplish too many tasks in too little systemic time, causing simultaneous crushes at the hubs and starvation despite circulating money. Expanding the day to 550 ticks, balancing biological needs relative to the new time, and introducing bulk logistical interactions will eliminate artificial bottlenecks and allow the emergent economy to function organically. Furthermore, we need deeper analytics over a 10-day period (5500 ticks) to properly diagnose economic outcomes.

## What Changes
- **Time Scale Expansion**: Increase a full day cycle to 550 ticks.
- **Bulk Transactions**: Allow agents to purchase multiple units of bread in a single transaction if they have the funds.
- **Biological Schedule**: Establish distinct 8-10 hour work shifts (including travel and trading) and 6 hours of sleep.
- **Energy Regeneration**: 6 hours of sleep restores 100% stamina (restoring 0 to 100).
- **Proactive Buying Habit**: Agents purchase bread in the morning (free time) for the current and next day.
- **Subsidies Calibration**: Adjust the King's 1 gold "Guard Salary" so that money fluctuates back to the King via taxes, preventing the Treasury from draining permanently.
- **Enhanced Telemetry/Visualization**: Expand statistics tracking to simulate 10 days and export rich CSV/analytical data for robust graphing (e.g., in a Jupyter Notebook).

## Capabilities

### New Capabilities
- `time-scale-expansion`: Expanding the systemic day to 550 ticks and redefining the tick-to-hour ratio.
- `biological-schedule`: Defining specific work and sleep hours, and recalibrating stamina drain/regeneration.
- `bulk-logistics`: Mechanics for buying massive quantities in single transactions.
- `advanced-telemetry`: Extended visualization and tracking logs for a 10-day simulation.

### Modified Capabilities
- `economic-homeostasis`: Adjusting the King's active subsidy so it guarantees survival but mathematically returns through adjusted taxes.

## Impact
- **engine.py**: The tick management, logging logic, and the engine loop will need to account for a 5500-tick run and 550-tick days.
- **systems.py**: The agent decision loop will need schedule states (working, sleeping, buying). The transaction logic needs to allow arbitrary variable purchases. Taxation/Subsidies will be re-tuned.
- **run_audit.py / Notebook**: We will need a better analytical output script (or python notebook) to graph the outcome of the 10-day run.
