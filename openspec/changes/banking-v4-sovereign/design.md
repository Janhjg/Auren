## Context

Auren's economy is currently bottlenecked by gold circulation. The King's treasury often holds the majority of liquid gold, while industrialists (Bakers/Storekeepers) lack the cash to fund their daily operations, leading to a production stall despite physical resources being available.

## Goals / Non-Goals

**Goals:**
- Implement a Sovereign Credit System where the King acts as a Central Bank.
- Ensure "Zero-Bankruptcy" by allowing debt to carry over if liquid funds are insufficient for repayment.
- Stabilize the supply chain by ensuring Bakers and Storekeepers always have the funds to buy Wheat/Bread.
- Maintain industrial nutrition via a 1:15 production retention rule.

**Non-Goals:**
- Implementing a complex stock market or multiple banks.
- Modifying the biology or navigation systems.

## Decisions

- **Architecture**: Move loan-triggering logic into `EconomySystem.py`.
- **Debt-Tracking**: Add a `debt` field to the `Agent` class to maintain state across days.
- **Dynamic Interest**: Implement a Walrasian formula in the midnight audit to adjust the interest rate (`p_interest`) based on the delta of national debt.
- **Production Safety**: Move the 1:15 retention logic into `ProductionSystem.py` to ensure food security for workers independently of their debt status.
- **UI Extension**: Update the `run_console.py` Layout to display debt and interest as critical macroeconomic indicators.

## Risks / Trade-offs

- **Risk**: The King could eventually hold a mountain of "paper wealth" (debt) but have no liquid gold if agents never sell enough bread.
- **Trade-off**: The complexity of the audit logic increases, but the system's resilience to Day 3 stalls is significantly improved.
