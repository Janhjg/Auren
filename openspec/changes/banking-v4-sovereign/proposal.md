## Why

The current economy in Auren suffers from a "liquidity trap" where gold accumulates in the King's treasury or the industrialist's investment pools, causing a collapse in personal citizen wealth (M1) and halting the production chain. This change introduces a Central Banking model to ensure the "blood" (gold) of the kingdom continues to flow through credit and investment.

## What Changes

The King is transformed from a passive taxpayer to a Sovereign Investor. He will automatically issue loans to bakers and storekeepers to fund their operations (buying wheat/bread). This debt will carry an interest rate and be repaid during the midnight audit. To ensure bio-economic stability, agents will also retain a portion of their production for self-consumption.

## Capabilities

### New Capabilities
- `sovereign-lending`: Automatic credit system for industrials (Bakers/Storekeepers) funded by the Crown.
- `dynamic-interest`: A Walrasian price-adjustment for the cost of credit based on total national debt.
- `emergency-retention`: A "Tax in Kind" where 1 of every 15 loaves is kept by the producer for food security.

### Modified Capabilities
- `economic-audit`: The midnight audit now includes debt collection and interest adjustments.

## Impact

- **Engine/Systems**: `EconomySystem` will handle lending/interest; `ProductionSystem` handles retention.
- **Entities**: `Agent` class will track personal `debt` and `baking_counter`.
- **UI**: Dashboard will display debt levels and current interest rates.
