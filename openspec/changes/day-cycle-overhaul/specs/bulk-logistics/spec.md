## ADDED Requirements

### Requirement: Single-Transaction Bulk Buying
Agents SHALL be able to purchase any amount of bread required to satisfy their multi-day inventory target in a single market interaction without arbitrary caps.

#### Scenario: Buying bread for two days
- **WHEN** an agent needs 4 breads and has sufficient gold, and the seller has sufficient stock
- **THEN** the transaction completes entirely in one tick, transferring 4 bread and corresponding gold.
