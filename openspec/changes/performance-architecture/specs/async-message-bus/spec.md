## ADDED Requirements

### Requirement: event-driven-llm-queue
El ECS debe despachar llamadas a la IA sin bloquear la iteración principal.

#### Scenario: ticket-ia-enviado
- **WHEN** Un agente tiene una justificación/decisión pendiente (Ej: Hambre llega a nivel amarillo).
- **THEN** El componente AI del agente encola su contexto en el `async_queue` y el ECS avanza al próximo tick. El agente recibe un componente `ThinkingState`.

#### Scenario: retorno-event-bus
- **WHEN** El thread de Ollama recibe un JSON válido que responde al prompt encolado.
- **THEN** El bus inyecta un evento en el pool de eventos entrantes del ECS. En el siguiente tick, el ECS retira el evento y lo aplica a las variables (ej: "Mover a nodo 2").
