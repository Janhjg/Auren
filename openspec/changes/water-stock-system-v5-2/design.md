# Diseño Técnico: Gestión de Agua v5.2

## Cambios en Entidades

### `Agent`
- Nuevo atributo: `water_stock: float` (rango 0.0 a 8.0).
- Lógica de `think()`:
  - Si `self.water_stock < 3.0`: Intención `COLLECT_WATER`, destino `FUENTE`.
  - Si `self.thirst < 60.0` y `self.water_stock >= 1.0`: Beber inmediatamente (+40 sed, -1L stock).

## Cambios en Sistemas

### `BiologySystem`
- `WATER_DRAIN` ahora es una constante externa de `0.14545`.
- El sistema restará este valor de `agent.thirst` en cada tick.

### `BehaviorSystem`
- **Manejador de Intención `COLLECT_WATER`**: Cuando el agente está en el nodo `FUENTE`, resetear `water_stock` a 8.0.
- **Acción Atómica `DRINKING`**: Procesar el consumo de 1L y la recuperación de sed.

## Constantes
- `WATER_DRAIN = 0.14545`
- `MAX_WATER_STOCK = 8.0`
- `WATER_REFILL_THRESHOLD = 3.0`
