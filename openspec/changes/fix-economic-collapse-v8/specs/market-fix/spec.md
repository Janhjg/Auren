## ADDED Requirements

### Requirement: Consistencia Monetaria de Suma Cero
Todo pago al agente por parte del sistema debe ser descontado de la tesorería real para evitar la inflación artificial por "bug de creación de moneda".

#### Scenario: Pago de Logística
- **WHEN** Un transportista entrega mercancía en el Molino o Mercado.
- **THEN** La tarifa logística se calcula y se resta de `world_nodes[0]["resources"]["gold"]` antes de sumarse al inventario del agente.

### Requirement: Registro de Auditoría Macroeconómica
El sistema debe documentar cada cierre diario para permitir análisis forense de la economía.

#### Scenario: Cierre de Día (Tick % 120)
- **WHEN** Se alcanza el cierre diario.
- **THEN** Se añade una entrada en `logs/economy_report.json` con IPR, $T, $P y el estado de la Tesorería.

### Requirement: Supervivencia Mínima Garantizada
Los precios dinámicos no deben impedir que los agentes trabajadores compren al menos un pan diario.

#### Scenario: Ajuste de Salario de Reserva
- **WHEN** El precio del pan ($P) sube.
- **THEN** El "Salario de Reserva" (pago por jornada de panadero o campesino) debe recalcularse como `P_p * 1.1`.
