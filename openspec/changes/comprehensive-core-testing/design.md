## Context

Auren requiere una validación exhaustiva de su lógica determinística. Usaremos `pytest` como framework principal debido a su integración con Python 3.12 y su capacidad para manejar fixtures complejas de estado del mundo.

## Goals / Non-Goals

**Goals:**
- Validar el decaimiento logístico del hambre (matemáticas).
- Asegurar la navegabilidad del grafo de 15 nodos (teoría de grafos).
- Comprobar que los 29 agentes mantienen su ID y estado en el loop ECS.
- Verificar la persistencia del archivo `world_state.json`.

**Non-Goals:**
- No se testeará la conexión con Ollama en esta suite (se usará el worker de respuesta mock).
- No se testeará el rendimiento gráfico de Godot.

## Decisions

- **Seed Fija para Tests**: Todos los tests usarán la semilla `42` para garantizar determinismo absoluto en los fallos.
- **Headless Mode**: Se creará una opción en el `SimulationManager` para correr ticks sin el `SimulationDashboard` para permitir tests automatizados rápidos.
- **Fixture de Mundo**: Crearemos un decorador que inyecte un reino de prueba con 3 nodos predefinidos para casos de borde de movimiento.

## Risks / Trade-offs

- **Tiempo de Ejecución**: Las pruebas de estrés de 10k ticks pueden ser lentas; se ejecutarán por separado bajo una marca de `@pytest.mark.slow`.
