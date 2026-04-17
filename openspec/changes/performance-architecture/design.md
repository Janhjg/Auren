## Context

El entorno ECS en Python 3.12 (Sprint 0) es funcional, pero el cuello de botella más grande se aproxima en el Sprint 1: el cálculo asíncrono del LLM y la sobrecarga matricial de agentes cercanos interactuando. Este documento establece el diseño arquitectónico de rendimiento para Auren.

## Goals / Non-Goals

**Goals:**
- Desacoplar el loop determinístico del LLM para mantener Ticks de simulación constantes de 100ms.
- Implementar Caché Epistemológico y Semántico.
- Minimizar chequeos geométricos cruzados de O(N²) a O(1) por nodo usando Spatial Partitioning.

**Non-Goals:**
- No implementaremos el "Knowledge Distillation" del modelo de IA todavía; asumiremos un modelo rápido de caja negra conectado por API.

## Decisions

- **Event-Driven AI Bridge**: En cada Tick, si 5 agentes deben hablar, se emite un "AI_Request_Event" en una cola (Queue) de `asyncio`. El ECS no espera el resultado, avanza de Tick inmediatamente. Un thread worker asíncrono alimenta a Ollama y cuando obtiene el JSON de respuesta, emite un "AI_Response_Event" con el decreto correspondiente. El ECS lo inyecta al agente en el próximo Tick disponible.
- **Particionamiento Espacial Estricto**: Para el cálculo de distancias y percepciones visuales de los agentes se limitará la actualización cruzada a *los agentes en el mismo nodo*. El "boca a boca" (eventos propagados entre nodos colindantes) se tratará como *rumores de estado diferidos*, y no requiere que los 29 agentes se evalúen entre sí simultáneamente.
- **Caché Semántica (Prompt Hashing)**: Interceptor de prompts. Antes de ir a OpenAI/Ollama, el sistema unifica la string del context y genera un MD5 de la situación. Si la situación y el rol de agente repite su MD5, se inyecta un JSON ya parseado en nanosegundos (ideal para muchedumbres en motín).

## Risks / Trade-offs

- **Desincronización Emocional**: Si un "Tick" ocurre muy rápido y el Event-Bus tarda 4 segundos en devolver la respuesta de Ollama, el agente procesará su reacción al acontecimiento 40 Ticks reales después. Esta disonancia se "mitigará por lore" asumiendo que el agente tardó en darse cuenta o reflexionar, pero requiere un lock en los estados vitales temporales (no puede morir si estaba decidiendo cómo salvarse).
