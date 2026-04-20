## ADDED Requirements

### Requirement: Baker Wheat Stock Ceiling
El sistema SHALL impedir que un Panadero compre Trigo si su inventario actual supera o iguala `MAX_WHEAT_STOCK = 70` unidades. Esta constante DEBE existir en `Game/data/constants.py`.

#### Scenario: Panadero con bodega llena no compra
- **WHEN** un Panadero tiene `len(investment_wheat) >= 70` al inicio de la Lonja B2B
- **THEN** el sistema NO emite ningún préstamo soberano para ese Panadero
- **THEN** el sistema NO ejecuta ninguna transacción de Trigo para ese Panadero en esa sesión de Lonja

#### Scenario: Panadero con bodega parcial compra hasta el tope
- **WHEN** un Panadero tiene `len(investment_wheat) < 70` y hay Trigo disponible
- **THEN** el `batch_size` de cada transacción SHALL estar limitado por `max(0, 70 - len(p.investment_wheat))`
- **THEN** el Panadero SHALL recibir Trigo hasta rellenar su bodega pero nunca sobrepasarla

### Requirement: Sovereign Loan Conditioned on Inventory Need
El sistema SHALL solo emitir préstamos soberanos a un Panadero si dicho Panadero tiene capacidad de almacenaje restante (su inventario actual < `MAX_WHEAT_STOCK`).

#### Scenario: No se emite préstamo si bodega fllena
- **WHEN** `len(panadero.investment_wheat) >= MAX_WHEAT_STOCK`
- **THEN** `issue_loan()` NO SHALL ser invocado para ese Panadero en esa sesión de Lonja

#### Scenario: Préstamo emitido solo cuando hay necesidad y capacidad
- **WHEN** `len(panadero.investment_wheat) < MAX_WHEAT_STOCK` Y `panadero.investment_wealth < 500.0`
- **THEN** el sistema SHALL invocar `issue_loan()` con los fondos mínimos necesarios para cubrir la diferencia de bodega a precio de Trigo actual

### Requirement: Round-Robin de Distribución Persistente
El índice de rotación de Panaderos (`p_idx`) SHALL ser almacenado como estado persistente del `EconomySystem`, no como variable local de la función `handle_b2b_trade`. Esto garantiza que entre ticks de la Lonja la rotación continúe equitativamente.

#### Scenario: Distribución equitativa en un día con 3 Granjeros vendiendo
- **WHEN** hay 3 Granjeros vendiendo en la Lonja y 2 Panaderos activos
- **THEN** cada Panadero SHALL recibir aproximadamente el mismo número de lotes de Trigo (±1 lote)
- **THEN** el índice p_idx SHALL persistir entre llamadas consecutivas a `handle_b2b_trade`

#### Scenario: Reset de índice al inicio de nueva sesión de Lonja
- **WHEN** comienza un nuevo día (medianoche) y se inicia la siguiente Lonja
- **THEN** el `p_idx` SHALL reiniciarse a `0` para comenzar la rotación desde el primer Panadero de manera justa

## ADDED Requirements

### Requirement: King Hunger Initialization
El atributo `hunger` del agente de clase `REY` SHALL inicializarse a `80.0`, igual que el resto de los agentes mortales. Ningún gremio SHALL tener un valor de hunger inicial superior a `100.0`.

#### Scenario: Rey inicia con hambre normal
- **WHEN** se instancia un agente con `guild == "REY"`
- **THEN** `agent.hunger` SHALL ser `80.0`, NO `500.0`
- **THEN** el motor de visualización SHALL mostrar la barra de hambre del Rey dentro del rango `[0, 100]`
