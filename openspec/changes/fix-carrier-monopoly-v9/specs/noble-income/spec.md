## ADDED Requirements

### Requirement: Noble Transaction Tribute (Rent)
The system SHALL implement a mechanism where Nobles receive passive income representing rent, taxation, or tribute from economic activities within the realm, ensuring their initial wealth depot does not simply evaporate due to consumption.

#### Scenario: Noble receives rent from transaction
- **WHEN** a market transaction (buy/sell of wheat or bread) successfully finalizes
- **THEN** a minimal fractional tax (e.g., 1%) is diverted from the transaction value and credited to a living Noble or the Sovereign Treasury.

#### Scenario: Noble passive stipend
- **WHEN** a simulation tick or day passes and the Noble performs their demographic updates
- **THEN** if a direct tax is not viable, the Noble receives an established fixed stipend dynamically adjusted to base sustenance costs.
