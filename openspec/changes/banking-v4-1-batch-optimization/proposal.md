## Why

The initial implementation of the Banking System (v4.0) suffered from "Micro-Lending Friction". Transactions were processed 1-by-1, causing thousands of debt entries per tick and high overhead. Additionally, industrial margins were too thin (15% tax + 5% interest), which prevented industrialists from accumulating enough profit to buy their own food and exit the debt cycle.

## What Changes

This optimization introduces **Batch Trading and Operational Liquidity**. Industrialists will now trade in blocks of up to 10 units, and the King will issue larger "Operational Loans" (500M minimum) to reduce transaction frequency. Profit margins are increased by reducing the industrial tax to 10% and the base interest rate to 2%.

## Capabilities

### Modified Capabilities
- `sovereign-lending`: Now issues loans in larger "Operational" blocks (500M) rather than precise micro-loans.
- `b2b-trade`: Bakers now buy wheat in batches of 10.
- `wholesale-trade`: Storekeepers now process entire bread lots in unified financial transactions.

## Impact

- `Game/systems/economy.py`: Refactor trade loops and loan logic.
- `Game/data/constants.py`: Lower industrial tax and interest sensitivity.
