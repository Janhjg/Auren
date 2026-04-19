## Why

To test the efficacy of the Sovereign Banking system (v4.0), the kingdom's liquidity needs to be concentrated in the hands of the King (the lender). This forces the working class to enter self-indebtedness to maintain production, simulating a debt-driven industrial economy.

## What Changes

Starting wealth distribution in `main.py` is re-balanced to a 70/20/10 split:
- **King**: 70% of total mass (M0).
- **Nobles**: 20% of total mass.
- **Workers**: 10% of total mass.

## Capabilities

### Modified Capabilities
- `starting-wealth-config`: The constants for initial gold per guild are updated.

## Impact

- `Game/main.py`: Update `gold_rey`, `gold_noble`, `gold_almacen`, `gold_panadero`, `gold_campesino`.
