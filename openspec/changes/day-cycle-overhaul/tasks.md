## 1. Engine Architecture & Telemetry

- [ ] 1.1 Update `SimulationManager.run_tick()` math to scale processes assuming 550 ticks per day instead of 50.
- [ ] 1.2 Modify `run_audit.py` script settings to loop up to 5500 ticks representing exactly 10 days.
- [ ] 1.3 Ensure CSV logger in `engine.py` captures stats required for the 10-day tracking analysis smoothly (without buffering out-of-memory).

## 2. Core Biology & Daily Phases

- [ ] 2.1 Edit `apply_biological_status` in `systems.py` to identify the current phase based on `tick_count % 550` (Sleep, Morning, Work, Free).
- [ ] 2.2 Rebalance stamina mechanics: drain should be adjusted so a 412-tick active period leaves the agent with 0 stamina.
- [ ] 2.3 Implement full stamina regeneration within sleep phase (0-138 ticks), capping at 100%.

## 3. Bulk Buying & Market Logistics

- [ ] 3.1 Revise `conduct_local_trade` in `systems.py` to calculate target stock for standard actors: demand to cover present + tomorrow.
- [ ] 3.2 Update transaction logic so market buys transfer the full desired/available volume of Bread and Wheat atomically.

## 4. Economic Homeostasis Calibration

- [ ] 4.1 Refactor Sovereign Subsidies (King's Guard Salary/Maintenance) to run precisely over the new time constraints to ensure it acts as a balanced cyclical force.
- [ ] 4.2 Alter node rents and tax events to match the 550-tick scale (e.g. daily/weekly instead of arbitrarily every 120 ticks).
- [ ] 4.3 Run 5500-tick test via `run_audit.py` to guarantee no extinctions and generate the final output CSV.
