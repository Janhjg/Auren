## Context

Sprint 0 establece el cimiento mecánico de Auren. Implementaremos un motor de simulación puramente determinístico donde 29 agentes operan en un reino procedimental. La prioridad es la coherencia matemática y la trazabilidad del estado.

## Goals / Non-Goals

**Goals:**
- Generar un grafo de zonas persistente durante la sesión.
- Implementar el loop ECS: MoveSystem -> HungerSystem -> LogSystem.
- Visualizar el estado vital de todos los agentes mediante un dashboard TUI.
- Modelo de hambre logístico (decaimiento acelerado).

**Non-Goals:**
- No hay interacción directa del jugador con los agentes en este hito.
- La IA narrativa (Ollama) queda fuera de este sprint (se usarán mocks para la toma de decisiones).

## Decisions

- **Persistencia del Mapa**: El reino generado se guardará en `data_assets/world_state.json` para mantener la persistencia durante la fase técnica.
- **Modelo de Movimiento**: Cadenas de Markov sobre el grafo de zonas. El "Nodo Capital" es el origen de todas las entidades.
- **Tecnología Visual**: Framework `Rich` para el dashboard de terminal.
- **Estructura de Datos**: ECS simplificado. Componentes almacenados en diccionarios indexados por ID de entidad.

## Risks / Trade-offs

- **Complejidad del Dashboard**: Renderizar 29 agentes en tiempo real puede saturar buffers de terminal antiguos; se optimizará la frecuencia de refresco.
- **Determinismo**: Se usará una semilla (seed) fija para la generación procedimental durante las pruebas.
