## Why

Para alcanzar el realismo sistémico solicitado por el Arquitecto, la economía de Auren no puede ser estática. Los campesinos deben tener un incentivo económico (oro) para producir, y los panaderos deben enfrentar costos de producción variables. Sin inflación y flujos circulares de oro, el sistema es una simple transferencia de recursos sin consecuencias sociales ni políticas profundas.

## What Changes

- **Economía Circular del Oro**: Los Panaderos comprarán activamente el trigo de los Campesinos utilizando oro. Los Campesinos usarán ese oro para comprar pan (u otros servicios futuros), completando el ciclo.
- **Modelo de Inflación Dinámica**: El precio del pan y del trigo se calculará en cada tick basándose en la relación Demanda/Oferta local: $P = P_{base} \cdot (1 + k \cdot \frac{D-S}{S})$.
- **Cálculos Matemáticos Complejos**: Implementación de curvas de oferta y demanda con elasticidad, donde la necesidad (hambre) aumenta la disposición a pagar.
- **Válvulas Anti-Colapso**: Siguiendo el MURO TÉCNICO, se implementarán mercaderes extranjeros que inyecten trigo/pan si los precios superan umbrales críticos de "hambruna sistémica".

## Capabilities

### New Capabilities
- `inflationary-price-model`: Modelo matemático que ajusta precios en tiempo real según la escasez.
- `circular-gold-mobility`: Los campesinos ahora son participantes activos del mercado, no solo proveedores.
- `economic-resilience-valves`: Mecanismos de inyección de recursos para prevenir spirales de muerte económica.

### Modified Capabilities
- `basic-economic-loop`: Se expande para permitir transacciones bidireccionales de oro y recursos.

## Impact

Modifica `src/core/systems.py` (lógica de precios y transacciones) y `src/core/math_systems.py` (fórmulas de inflación). Requiere ajustes en el Dashboard para visualizar la tasa de inflación global.
