## ADDED Requirements

### Requirement: Automatic Sovereign Lending
The King must act as a liquidity provider. When a Baker or Storekeeper attempts to purchase resources (Wheat or Bread) and lacks the required `investment_wealth`, the King will automatically transfer the difference to the agent. This amount is added to the agent's `debt`.

#### Scenario: Baker buys Wheat with no gold
- **WHEN** Baker has 0 gold and attempts `SELL_WHEAT` (buy from Farmer)
- **THEN** The King transfers 8 gold to the Baker, and Baker's `debt` increases by 8.

### Requirement: Daily Debt Repayment and Dynamic Interest
Every midnight, agents must repay their debt plus interest to the King. The interest rate must adjust based on the current debt-to-gold ratio in the kingdom.

#### Scenario: Interest Adjustment
- **WHEN** Total national debt increases
- **THEN** The `p_interest` rate increases in the next day's audit to signal risk.

### Requirement: Strategic Production Retention
Producers must retain 1 out of every 15 units of bread produced for their own sustenance, bypassing the market.

#### Scenario: Industrial Satiety
- **WHEN** a Baker finishes their 15th loaf
- **THEN** that loaf is moved to their `consumption_items` and they do not pay for it.
