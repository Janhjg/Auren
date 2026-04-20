## Why

La economía actual presenta un desequilibrio masivo: 19 campesinos producen ~285 unidades de trigo al día, mientras que el consumo máximo de los 2 panaderos es de solo 70 unidades (para 35 panes). Este exceso del 400% satura las bodegas, colapsa el flujo de caja de los campesinos (quienes no pueden vender suficiente para comprar pan) y genera una acumulación absurda de stock inútil. Además, la distribución de ventas entre mercaderes es desigual, favoreciendo a unos sobre otros.

## What Changes

- **Reducción de la Tasa de Producción de Trigo**: Ajustar la producción de los 19 campesinos para que el total se acerque a la demanda real de 70-80 trigos diarios.
- **Recalibración del Precio Base del Trigo**: Subir el precio base del trigo para compensar la menor producción por campesino, asegurando que sus ingresos permitan la compra de pan (supervivencia).
- **Mejora del Sistema de Reparto B2B (Lonja)**: Refinar la lógica de distribución para garantizar que todos los panaderos reciban suministros de manera equitativa.
- **Sincronización de Costes de Producción**: Asegurar que el precio del pan (retail) siga cubriendo los nuevos costes de materia prima (trigo) manteniendo los márgenes establecidos en la metodología.

## Capabilities

### New Capabilities
- `dynamic-wheat-quota`: Sistema de ajuste de cuotas de producción para evitar la saturación del mercado.

### Modified Capabilities
- `walrasian-b2b-trade`: Mejora en la equidad de distribución del trigo entre panaderos.
- `base-economic-calibration`: Ajuste de las constantes de producción y precios base para lograr homeostasis.

## Impact

Este cambio afecta a `Game/data/constants.py`, `Game/systems/economy.py` y `Game/entities/agent.py`. Es fundamental para evitar la extinción masiva de campesinos por falta de liquidez y para estabilizar la masa monetaria del reino.
