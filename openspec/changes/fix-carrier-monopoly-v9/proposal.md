## Why

The current simulation suffers from a systemic economic error where wealth concentrates entirely in the hands of Carriers (Transportistas), leading to mass extinction of all other populations (Farmers, Merchants, and Nobles). This occurs because transport fees are directly indexed to the price of bread ($fee = P_{bread} / 5.0$), allowing carrier income to rise alongside inflation, while farmers sell wheat at prices that fail to keep pace with their nutritional costs, and nobles lack any functional income source. We must fix this fundamental imbalance to ensure long-term, multi-class survival.

## What Changes

- Redesign the transport fee formula to break its direct indexation to bread prices, possibly tying it to the actual profit margins of the traded goods, weight, or distance.
- Ensure Farmers have a dynamic pricing mechanism for wheat that maintains a viable margin against the rising cost of bread.
- Provide Nobles with a viable income stream (e.g., taxation, land rents, or sovereign stipends) so their wealth does not purely evaporate.
- Introduce wealth sinks or progressive limitations on Carriers to prevent the absorption of the realm's total money supply.

## Capabilities

### New Capabilities
- `transport-fee-regulation`: Establish a stable transport fee system decoupled from direct bread price indexation.
- `noble-income`: Implement taxation or rent mechanics to provide Nobles with a sustainable income over 2000 ticks.

### Modified Capabilities
- `market-fix`: Adjust the commodity pricing mechanisms for primary goods (wheat) so producers (Farmers) can survive inflationary periods.

## Impact

- Modifies `Carrier.go` or equivalent logic in the transport module.
- Modifies `Farmer` / `Market` logic for base resource pricing.
- Modifies `Noble` logic to incorporate rent/tax events.
- Alters global money flows heavily impacting the distribution of wealth relative to the `Warehouse` / `Treasury`.
