## ADDED Requirements

### Requirement: Dynamic Wheat Price Floor
The system SHALL enforce a dynamic minimum asking price for raw primary goods (e.g., wheat), formulated directly from the producer's survival threshold, preventing structural negative margins during inflationary surges.

#### Scenario: Farmer establishes wheat price
- **WHEN** a Farmer calculates the ask price for their produced wheat
- **THEN** the minimum acceptable price is formulated as `(Current_Bread_Price * Daily_Consumption) / Expected_Daily_Production`, incorporating a minimal risk margin.
