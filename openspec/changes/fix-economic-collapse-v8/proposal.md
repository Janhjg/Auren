## Why

La implementación inicial de la v8.0 ha generado un colapso sistémico debido a tres fallos críticos:
1. **Inflación Fantasma**: Las tarifas logísticas generan oro de la nada en lugar de descontarlo de la tesorería real.
2. **Deadlock de Tesorería**: Si el Rey se queda sin oro, deja de comprar trigo y pagar panaderos, lo que frena toda la economía y mata de hambre a la población.
3. **Falta de Bienestar Mínimo**: El Salario de Reserva no se está aplicando proactivamente, permitiendo que los precios del pan superen la capacidad de ahorro basal.

## What Changes

- **Balance Monetario**: Las tarifas de transporte ahora se deducen correctamente del Almacén Real.
- **Inyección de Liquidez (QE)**: Implementación de un mecanismo de "Gasto Soberano" donde el Rey puede incurrir en deuda técnica propia para mantener la compra de trigo si el IPR es bajo.
- **Seguimiento Cronológico (Blackbox)**: Creación de un sistema de log diario (`logs/economy_history.csv`) para registrar el estado de los 2000 ticks solicitados.
- **Ajuste de Salario de Reserva**: Enlace forzoso entre el precio del pan y la recompensa por trabajo diario.

## Capabilities

### New Capabilities
- `economic-logger`: Sistema de registro sistemático de variables macro para auditoría forense.
- `sovereign-liquidity`: Capacidad del Tesoro Real para operar con déficit controlado en crisis de demanda.

### Modified Capabilities
- `market-dynamics`: Corrección de las asignaciones de oro en la lógica de sistemas.

## Impact

- `src/core/systems.py`: Corrección de `conduct_logistics` y `conduct_local_trade`.
- `src/core/engine.py`: Integración del sistema de logs y lógica de déficit real.
- `logs/`: Nueva carpeta de auditoría económica.
