## Why

El prototipo actual de Auren utiliza estructuras de datos genéricas (diccionarios) y persistencia volátil (JSON), lo cual genera límites físicos de escalabilidad y falta de rigor matemático. Para que los agentes muestren un comportamiento emergente real (Fase B), el "Músculo" debe ser absoluto, determinista y de alto rendimiento. Esta propuesta busca "blindar" la Fase A mediante tecnologías industriales.

## What Changes

1. **ECS con NumPy**: Migración del estado de los agentes a arreglos planos de NumPy para permitir operaciones matemáticas masivas (Hambre, Estatus, PAD) en paralelo y con coste de acceso constante O(1).
2. **Persistencia SQLite**: Sustitución de `world_state.json` por una base de datos relacional para garantizar la integridad de los datos, el historial de crónicas y la carga eficiente de mundos complejos.
3. **Loop Asíncrono (Asyncio)**: Refactorización del controlador para usar el loop de eventos nativo de Python, permitiendo una gestión más limpia del Message Bus y la inferencia de IA.
4. **Motor de Utilidad**: Implementación de una lógica de decisión heurística donde el agente evalúa acciones (Trabajar, Taberna, Descansar) mediante una matriz de utilidad antes de emitir cualquier pensamiento.

## Capabilities

### New Capabilities
- `numpy-ecs`: Gestión de entidades mediante arreglos de alto rendimiento.
- `sqlite-persistence`: Almacenamiento estructurado y duradero del mundo y agentes.
- `utility-engine`: Lógica determinística de elección basada en necesidades y personalidad.

### Modified Capabilities
- `agent-instinct`: El instinto deja de ser una atracción simple para ser una evaluación de utilidad compleja.

## Impact

Afecta a `engine.py`, `systems.py` y `generator.py`. Requiere una "Génesis 2.0" (borrado de datos antiguos).
