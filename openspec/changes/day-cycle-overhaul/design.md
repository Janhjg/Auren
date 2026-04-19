## Context

The simulation "Auren" currently suffers from compressed tick limits (where a day is too short, e.g., 50 ticks) and highly constrained bulk restrictions (an agent can buy up to max 5 or 10 breads). Since an agent takes time to walk to the market and back, they effectively spend their entire "day" trying to buy bread but get caught in a transaction loop or travel bottleneck. The aim is to make the economy flow naturally. By expanding the ticks per day to 550, and dividing the day into active hours and sleep hours, we create a biologically believable schedule. Additionally, removing arbitrary artificial transaction limits allows agents with money to buy what they need instantly, leaving them free time to recover.

## Goals / Non-Goals

**Goals:**
- Scale the length of the simulation day to 550 ticks in `engine.py`.
- Incorporate a 10-day run target (5500 ticks) in `run_audit.py` or equivalent test.
- Implement an active schedule (8-10 "hours" for work/trade) and sleep schedule (6 "hours" for stamina regeneration) in `systems.py`.
- Remove arbitrary bulk buying caps for bread/wheat (if an agent wants to buy 20 breads and has the gold, they can).
- Re-tune the King's automatic wage / subsidy from 1.2 gold (which was draining him) into something mathematically sound for 5500 ticks, adjusting the `apply_economic_maintenance` tick schedules to match the new 550-tick scale.
- Collect rich telemetry across the run and export for visual analysis.

**Non-Goals:**
- Completely rewriting the node or graph structure.
- Introducing complex new resources beyond Wheat, Bread, and Gold.
- Adding arbitrary external events (e.g. natural disasters), the focus is purely on the economic engine.

## Decisions

- **Tick Scaling:** A day is 550 ticks. If a day is 24 "hours", then 1 "hour" is approx 23 ticks. We will map agent logic to a daily schedule using modulo `tick_count % 550`.
  - Sleep Phase: ticks `0` to `138` (approx 6 hours). Stamina regenerates fully during this time.
  - Morning Phase (Trade): ticks `139` to `184` (approx 2 hours). Agents proactively move to the market/hub to purchase bread for themselves.
  - Work Phase: ticks `185` to `415` (approx 10 hours). Agents go to the fields/mill to work.
  - Evening/Free Phase: ticks `416` to `549` (approx 6 hours). Free roaming, eating, etc.
- **Sleep & Regeneration Formula:** 1 hour of sleep = ~16.6 stamina. Total 6 hours = 100 stamina. Stamina drain from working/moving must be scaled down to ensure they can work an 8-10 hour shift on 100 stamina.
- **Infinite Bulk Buying:** Instead of `while agent["inventory"]["bread"] < 5`, agents calculate their demand (e.g., 2 breads for today + 2 for tomorrow = 4 demand) and purchase up to that limit in a *single atomic operation* with the seller, avoiding constant back-and-forth loops.
- **Subsidies & Maintenance Cycles:** Instead of taxes happening every 120 ticks, they should happen once a day (e.g., tick 500). The King's "Guard Salary" should be small enough (e.g. 0.5 gold/day) or tied to taxes, so the money circles back.
- **Analytics Exporter:** Instead of just terminal output, `run_audit.py` will persist historical data structured perfectly for Python/Pandas visualization in notebooks.

## Risks / Trade-offs

- **Risk: King's Treasury Exhaustion** → If the King pays out 25 gold per day and taxes only recover 10 gold, over 10 days he loses 150 gold. Over 2000 ticks it was fatal, over 5500 ticks it could break. 
  *Mitigation:* The "Salary" only triggers if the King has a safe surplus, or it's dynamically balanced so taxes always match or slightly exceed expenses for the top tier.
- **Risk: Famine in Morning Rush** → All agents go to the market at once in the morning phase, causing temporary empty shelves. 
  *Mitigation:* Agents buy for "tomorrow" meaning if they miss one morning, they still have buffer stock. The Baker works an extra long shift or scales batch sizing.
