## Context

Sprint 2: "The Soul". Conectamos el motor físico con la lógica de pensamiento. El motor ya soporta el Event Bus asíncrono; ahora necesitamos el contenido de esos mensajes.

## Goals / Non-Goals

**Goals:**
- Conexión vía HTTP/API con Ollama.
- Implementación de un "Context Builder": Transforma el estado del agente y su zona en un prompt estructurado.
- Sistema de memoria circular (Memoria de corto plazo).
- Interpretación de salida JSON estricta.

**Non-Goals:**
- No entrenaremos modelos en este sprint (usaremos modelos base como TinyLlama o Llama3).
- No implementaremos diálogos entre agentes (solo pensamiento interno).

## Decisions

- **Modelo de Inferencia**: Predeterminadamente Ollama (local).
- **Formato de Respuesta**: Los agentes deben emitir un JSON `{ "action": "MOVE|EAT|FORAGE", "target": "X", "reason": "..." }`.
- **Ebbinghaus Decay**: Los recuerdos se guardarán en una lista. Cada recuerdo tiene un `weight`. Cada 100 ticks, el `weight` se reduce un 20%. Si llega a 0, se elimina.

## Risks / Trade-offs

- **Latencia**: Incluso en asíncrono, si Ollama es lento, las decisiones de los agentes tardarán en verse aplicadas. Usaremos el Caché MD5 como mitigación única.
