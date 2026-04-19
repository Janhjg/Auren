## Why

La simulación sufre de una "Espiral de Muerte" prematura (extinción en el tick 20). Esto se debe a que el metabolismo basal (hambre) es demasiado agresivo comparado con la latencia de la cadena de suministro logístico. Los agentes consumen sus reservas antes de que el primer cargamento de pan llegue del Molino al Mercado.

## What Changes

- **Sintonización Metabólica**: Reducir el decaimiento de hambre base de 1.5 a 0.5 para permitir el "arranque en frío" de la economía.
- **Incremento de Reservas Iniciales**: Aumentar el pan inicial de los agentes de 2 a 10 unidades para dar un colchón de supervivencia de 50+ ticks.
- **Optimización Logística**: Aumentar la capacidad de carga de los transportistas y la velocidad de regeneración de los campos de trigo.
- **Refuerzo de Visibilidad**: Corregir errores en el Dashboard que impiden ver el flujo real de recursos.

## Capabilities

### New Capabilities
- `survival-buffer`: Período de gracia inicial mediante reservas aumentadas y metabolismo ralentizado.

### Modified Capabilities
- `metabolism-system`: Eliminación de la aceleración de hambre en estados críticos para mayor previsibilidad.
- `inventory-initialization`: Aumento de recursos de arranque.

## Impact

No altera la estructura lógica (`generator.py`), sino los coeficientes matemáticos en `systems.py` y `engine.py`. Impacto bajo en arquitectura, impacto alto en estabilidad sistémica.
