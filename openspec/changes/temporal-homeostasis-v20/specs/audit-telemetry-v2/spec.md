## ADDED Requirements

### Requirement: Decade-Level Simulation Span
The audit script MUST support a continuous execution of 5500 ticks to validate long-term economic stability.

#### Scenario: 10-day audit execution
- **WHEN** `run_audit.py` is executed with default parameters
- **THEN** it SHALL complete 5500 ticks and export a final state report.

### Requirement: Pandas-Optimized CSV Output
The simulation logger SHALL generate a `population_dynamics.csv` with strict headers and no malformed lines to Ensure seamless import into Jupyter Notebooks.

#### Scenario: Automated data analysis
- **WHEN** the simulation ends
- **THEN** a `pd.read_csv()` command on the output file SHALL yield a valid DataFrame with 'tick', 'vivos', 'p_pan', and 'tesoro_rey' columns.
