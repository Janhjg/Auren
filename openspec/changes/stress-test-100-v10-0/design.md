## Context

La versión 9.0 de los tests ha estabilizado la suite unitaria, pero el comportamiento emergente a largo plazo requiere una validación continua de 100 días para detectar inflaciones acumuladas o desbalances nutricionales.

## Goals / Non-Goals

**Goals:**
- Validar el sistema durante 55,000 ticks.
- Persistir la historia diaria (`population`, `total_gold`, `prices`).
- Confirmar el éxito si al día 100 la población es estable y la masa monetaria es constante.

**Non-Goals:**
- Optimización de rendimiento (se usará el motor actual).
- Visualización en tiempo real (ejecución puramente headless).

## Decisions

- **Mejora de MetricsSystem**: Se añadirá `save_to_json()` para que cualquier simulación pueda exportar su estado.
- **Script de Stress**: Se basará en `audit_deaths.py` pero con mayor granularidad de datos.

## Risks / Trade-offs

- [Riesgo] → El sistema de archivos puede llenarse si se registra "absolutamente todo" por cada tick.
- [Mitigación] → Se registrarán estados completos solo en la transición de día (Snapshots diarios).
