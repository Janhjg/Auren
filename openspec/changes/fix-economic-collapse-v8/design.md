# Design: Estabilización Económica v8.1 "Daga y Balanza"

Este diseño corrige los fallos de la v8.0 que llevaron a la extinción de los agentes y a la generación infinita de oro.

## Arquitectura de Flujo de Oro (Suma Cero)

Para evitar la inflación ilógica, el sistema se regirá por el principio de conservación de la masa monetaria:
- **Tarifas Logísticas**: Se descontarán de `world_nodes[0]["resources"]["gold"]`.
- **Wholesale Panadero**: Se descontará de `world_nodes[0]["resources"]["gold"]`.
- **Diezmo Real**: Seguirá alimentando la tesorería real.

## Sistema de Registro "Caja Negra"

Se implementará un observador en `SimulationManager.run_tick` que, cada 120 ticks, grabará una línea en `logs/economy_report.json`:
- `tick`, `ipr`, `p_trigo`, `p_pan`, `treasury_gold`, `avg_agent_gold`, `total_alive`.

## Mecanismo de Liquidez Soberana (QE)

Para evitar el "Freeze" económico:
- Si el Almacén Real llega a 0 oro, podrá seguir comprando trigo hasta un límite de **Deuda Soberana** (ej. 500 oro).
- Esto representa al Rey emitiendo "vales" o pagando con crédito.
- El IPR subirá proporcionalmente a esta deuda para simular inflación por emisión.

## Corrección de la Tasa de Mortalidad

- **Panaderos**: Aumentaremos el margen de ganancia del wholesale del 0.35 actual a uno indexado: `P_p * 0.70`.
- **Salario de Reserva**: Forzaremos que el pago mínimo diario por cualquier trabajo sea `P_p * 1.1` (asegurando 1 pan + ahorro).
