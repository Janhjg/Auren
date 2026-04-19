# Tareas: Hidratación Discreta v5.3

## Fase 1: Limpieza de Legado
- [x] Eliminar el manejador `DRINK_WATER` (instantáneo) de `BehaviorSystem.py`.
- [ ] Eliminar referencias a `DRINK_WATER` en la inteligencia de `Agent.py`.

## Fase 2: Unificación de Consumo
- [ ] Refactorizar el bloque `DRINKING` en `BehaviorSystem.update()` para que sea una acción atómica modular (idéntica a `EATING`).
- [ ] Asegurar que `COLLECT_WATER` en `_handle_node_interaction` sea el único método de recarga de stock.

## Fase 3: Validación de Modularidad
- [ ] Ejecutar auditoría de 7 días.
- [ ] Confirmar que los agentes beben de forma autónoma lejos de la fuente.
- [ ] Verificar supervivencia 25/25.
