## Why

Auren es un sistema determinístico complejo. Cualquier mínima desviación en el decaimiento del hambre o en la lógica de navegación de los agentes puede colapsar el ecosistema entero. Para garantizar que el "Músculo" sea sólido antes de añadir el "Alma" (IA), debemos validar absolutamente cada componente mediante una suite de pruebas rigurosa.

## What Changes

- Implementación de una suite de pruebas con `pytest`.
- Creación de pruebas unitarias para `world.py`, `systems.py` y `manager.py`.
- Pruebas de integridad del grafo (asegurar que todos los nodos sean alcanzables).
- Pruebas de estrés (long-run simulation) para detectar fugas de memoria o estados de terminación no deseados.
- Validación del Dashboard TUI.

## Capabilities

### New Capabilities
- `automated-qa-suite`: Infraestructura de pruebas automatizadas para el core engine.
- `graph-integrity-validation`: Validadores matemáticos para asegurar que el reino sea navegable.
- `stress-test-harness`: Capacidad de ejecutar la simulación de forma acelerada (headless) para recolectar métricas de estabilidad.

### Modified Capabilities

## Impact

- **Core Engine**: Adición de una carpeta `tests/`. Refactorización menor de lógicas para mejorar la testabilidad.
- **Data Assets**: Creación de semillas de prueba fijas para resultados reproducibles.
