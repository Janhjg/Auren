## Context

El proyecto Auren carece de una suite de pruebas robusta que garantice la integridad de la simulación económica. Tras un análisis exhaustivo, se detectaron 27 funciones críticas sin cobertura y fallos sistemáticos en los tests existentes del motor.

## Goals / Non-Goals

**Goals:**
- Alcanzar el 100% de cobertura lógica en las 41 funciones identificadas.
- Corregir los fallos de `AttributeError` en `test_core.py`.
- Establecer un patrón de pruebas para sistemas asíncronos y de red (mocks).

**Non-Goals:**
- Refactorizar la lógica de negocio (solo se corrige el código de prueba).
- Implementar UI tests (solo lógica y API).

## Decisions

- **Pytest con Mocks**: Se utilizará `unittest.mock` para simular el comportamiento de `flask_socketio` y evitar dependencias de red durante los tests unitarios.
- **Configuración de Fixtures**: Se creará una estructura modular en `conftest.py` si es necesario, aunque para este sprint se priorizarán suites independientes.
- **Validación AST**: Se usará el script `analyze_funcs.py` como oráculo de verdad para verificar la cobertura final.

## Risks / Trade-offs

- [Riesgo] → La complejidad del `EconomySystem` puede hacer que los tests de integración sean difíciles de configurar.
- [Mitigación] → Usar estados pre-poblados de agentes mediante el `Agent.to_dict` y carga manual.
