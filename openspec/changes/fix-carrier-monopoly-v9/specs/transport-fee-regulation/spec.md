## ADDED Requirements

### Requirement: Independent Transport Fee Formula
The system SHALL calculate transport fees based on a fixed percentage of the transaction value of the goods, or a stable base fee, entirely decoupled from direct indexation to the price of bread.

#### Scenario: Carrier computes transport fee
- **WHEN** a Carrier accepts a request to transport a quantity of goods
- **THEN** the transport fee is calculated as a bounded percentage of the negotiated cargo value, rather than a raw divisor of the bread price.

### Requirement: Progressive Wealth Redistribution
The system SHALL impose wealth caps or taxation on Carriers who accumulate disproportionate levels of capital, transferring excesses to the central Treasury to prevent total hoarding of the realm's money supply.

#### Scenario: Carrier wealth exceeds limits
- **WHEN** a Carrier's internal savings exceed a configured economic threshold
- **THEN** a tax coefficient is applied, deducting the penalty amount and injecting it back into the general circulation (Warehouse/Treasury).
