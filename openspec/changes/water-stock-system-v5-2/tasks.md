# Tareas: Implementación de Agua v5.2

## Fase 1: Infraestructura y Datos
- [x] Actualizar `constants.py` con `WATER_DRAIN`, `MAX_WATER_STOCK` y `WATER_REFILL_THRESHOLD`.

## Fase 2: Lógica del Agente
- [x] Inicializar `water_stock = 8.0` en `Agent.__init__`.
- [x] Implementar evaluación de stock y sed en `Agent.think()`.

## Fase 3: Sistemas Vitales
- [x] Actualizar `BiologySystem` para usar el nuevo ratio de drenaje de sed.
- [x] Implementar el manejador de `COLLECT_WATER` y la acción de `DRINKING` en `BehaviorSystem`.

## Fase 4: Verificación
- [ ] Validar el ciclo de 3-4 días de recarga mediante simulación headless.
- [ ] Confirmar supervivencia total (25/25) tras 5 días.
