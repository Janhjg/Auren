## 1. Margin & Constants Optimization

- [ ] 1.1 Lower industrial tax to 10% in `constants.py` (or audit logic).
- [ ] 1.2 Set base interest rate to 2% and reduce `WALRAS_ALPHA` for liquidity stability.

## 2. Operational Credit Engine

- [ ] 2.1 Update `issue_loan` in `EconomySystem` to enforce a minimum loan of 500M.
- [ ] 2.2 Ensure the King only loans if he has enough treasury reserves.

## 3. Batch Trading Implementation

- [ ] 3.1 Refactor `handle_b2b_trade` to process wheat in batches of 10 per transaction.
- [ ] 3.2 Refactor `on_trade_request (SELL_BREAD)` to process the entire baker's lot in a single financial transaction.

## 4. Verification

- [ ] 4.1 Verify debt grows in meaningful "Operational" jumps.
- [ ] 4.2 Verify industrial investment wealth (`Riq(I)`) grows positively after 3+ days.
