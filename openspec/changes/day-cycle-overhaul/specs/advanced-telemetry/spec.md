## ADDED Requirements

### Requirement: Extensive Persistence Logs
The simulation SHALL export high-resolution market and demographic data to CSV at defined intervals.

#### Scenario: Exporting 10-day history
- **WHEN** `run_audit.py` finishes
- **THEN** a CSV file exists with 5500 records illustrating population, prices, and treasury wealth.

### Requirement: Python Dataviz Compatibility
The CSV output SHALL be strictly tabular to support direct loading into pandas DataFrames.

#### Scenario: Creating a dataframe
- **WHEN** a data scientist uses `pd.read_csv('logs/economy.csv')`
- **THEN** it parses correctly without malformed rows.
