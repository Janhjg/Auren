## 1. Agent Infrastructure

- [x] 1.1 Add `self.debt = 0.0` to `Agent.__init__`.
- [x] 1.2 Add `self.baking_counter = 0` to `Agent.__init__`.

## 2. Production Security

- [x] 2.1 Implement the 1:15 retention rule in `ProductionSystem.update`.
- [x] 2.2 Verify that retained loaves bypass investment stock and go to `consumption_items`.

## 3. Sovereign Lending Engine

- [ ] 3.1 Initialize `self.p_interest = 0.05` in `EconomySystem.__init__`.
- [ ] 3.2 Add `issue_loan` helper in `EconomySystem` to transfer gold from King to Agent.
- [ ] 3.3 Apply automatic loans in `handle_b2b_trade` when Bakers lack wheat funds.
- [ ] 3.4 Apply automatic loans in `on_trade_request` (BUY) when Storekeeper lacks bread funds.

## 4. Banking Audit

- [ ] 4.1 Implement `perform_midnight_audit` debt collection (Debt + Interest).
- [ ] 4.2 Implement Dynamic Interest formula based on total national debt levels.

## 5. UI & Testing

- [x] 5.1 Update `run_console.py` Layout to include the "Debt" column.
- [x] 5.2 Display the current `p_interest` in the market panel.
- [x] 5.3 Stress test for 10+ days and verify no bankruptcies occur.
