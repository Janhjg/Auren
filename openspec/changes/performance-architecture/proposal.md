## Why

Para escalar Auren de un prototipo CLI a un mundo simulado de forma fluida, es imperativo aplicar las técnicas documentadas en `MURO_TECNICO.md` y nuevas optimizaciones de simulación de alto rendimiento. Si el motor espera sincrónicamente a que Ollama (la API de IA) termine de procesar textos o realiza escrituras constantes a ChromaDB por cada interacción, los FPS caerán y el determinismo matemático fallará. Abordar el "Fricción Asíncrona" y el "ChromaDB Thrashing" antes del Sprint 1 garantiza que podamos sostener a los 29 agentes y sus decisiones sin cuellos de botella.

## What Changes

- Desacoplamiento total entre el Game Loop (Músculo) y el LLM API (Alma) utilizando un Event/Message Bus.
- Implementación de Caché Epistemológica en RAM para retrasar operaciones pesadas de escritura vectorial.
- Integración de "Cognitive LOD" (Nivel de Detalle Mental) y Caching Semántico de Prompts para minimizar peticiones repetidas a Ollama.
- Implementación de Cuadrículas de particionamiento espacial (Spatial Partitioning) para que las colisiones y distancias de agentes se calculen en O(1) u O(log N) en lugar de O(N^2).

## Capabilities

### New Capabilities
- `async-message-bus`: Bus de eventos para orquestar la comunicación entre el ECS determinístico y la IA asíncrona sin bloquear el tick.
- `epistemological-ram-cache`: Buffer en memoria RAM para almacenar recuerdos de corto plazo (24h in-game), limitando las inserciones en ChromaDB a eventos diarios o críticos.
- `spatial-partitioning`: Sistema de grilla espacial para optimizar rápidamente las consultas de presencia y alcance geográfico de los agentes.
- `prompt-semantic-caching`: Sistema de caché intermedio que intercepta peticiones a Ollama. Si varios agentes "campesinos" sufren el mismo evento trivial simultáneo, se reutliza la inferencia generada y se reduce drásticamente el overhead cuadrático.
- `knowledge-distillation`: Framework para utilizar un modelo hiper-optimizado entrenado exclusivamente para Auren, reemplazando modelos genéricos masivos (Llama3) para lograr respuestas asíncronas en milisegundos usando un "Actor Híbrido Multitarea".

### Modified Capabilities

## Impact

- **Core Engine**: Afectará drásticamente la estructura de `manager.py` pasándolo a un modelo Event-Driven y transformando `systems.py` con lógicas de partición espacial.
- **Data Infra**: Añadirá un middleware antes de ChromaDB.
