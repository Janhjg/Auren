## Why

La suite de pruebas actual de Auren tiene una deuda técnica del 66% (27 funciones sin test) y 3 errores críticos en `test_core.py` debido a refactorizaciones recientes. Para asegurar la estabilidad de la simulación económica y sistémica, es imperativo alcanzar una cobertura total de la lógica principal.

## What Changes

- **CORRECCIÓN**: Sincronización de `test_core.py` con la arquitectura actual del motor (renombrado de `advance_tick` y eliminación de `initialize`).
- **NUEVO**: Suite de pruebas unitarias para la entidad `Agent`.
- **NUEVO**: Suite de pruebas de integración para los sistemas `EconomySystem`, `BehaviorSystem` y `MetricsSystem`.
- **NUEVO**: Suite de pruebas deterministas para el módulo `Navigation`.
- **NUEVO**: Suite de pruebas de API con mocks para `monitor/server.py`.
- **NUEVO**: Validación del proceso de arranque en `main.py`.

## Capabilities

### New Capabilities
- `logic-coverage-verification`: Sistema de validación exhaustiva de cada función lógica del motor Auren.
- `deteministic-navigation-testing`: Validación de precisión matemática en el movimiento de agentes.
- `industrial-audit-validation`: Pruebas de rigor sobre el ciclo de deuda, impuestos y salarios.

### Modified Capabilities
- `core-engine-tests`: Actualización de los requisitos de prueba para el motor síncrono.

## Impact

- `tests/`: Creación de `test_entities.py`, `test_world.py`, `test_monitor.py` y `test_lifecycle.py`.
- `tests/test_core.py` y `tests/test_systems.py`: Modificaciones extensivas.
- `Game/`: Sin impacto directo en el código fuente (solo lectura para validación).
