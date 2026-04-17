## Why

Una vez validado el motor físico (ECS) y el rendimiento, Auren necesita "conciencia". El Sprint 2 tiene como objetivo dotar a los agentes de la capacidad de tomar decisiones basadas en su entorno (nodos, otros agentes, recursos) y su pasado (memoria), utilizando Ollama como motor de inferencia asíncrono.

## What Changes

- Integración del bridge con **Ollama** (vía API asíncrona).
- Implementación de la **Memoria de Olvido (Ebbinghaus)**: Los agentes almacenarán recuerdos que perderán detalle con el tiempo.
- Creación del **Parser de Decretos**: Un sistema que traduce el JSON de la IA a acciones físicas en el ECS (ej: "Moverse a X", "Comer", "Saquear").
- Inyección de contexto espacial: El prompt de la IA incluirá datos del nodo actual y agentes cercanos (vía Spatial Grid).

## Capabilities

### New Capabilities
- `ollama-async-bridge`: Conexión robusta con la IA sin bloqueos de frame.
- `ebbignhaus-memory-system`: Almacenamiento episódico con decaimiento de importancia.
- `json-decree-parser`: Intérprete formal para la toma de decisiones autónoma.

### Modified Capabilities
- `agent-inventory-system`: (Prerrequisito) El sistema de inventario debe estar activo para que la IA tenga algo sobre lo que decidir.

## Impact

- **Core Engine**: `manager.py` empezará a despachar prompts reales en lugar de mocks.
- **Performance**: Activación del Caché Semántico (MD5) para optimizar la latencia del LLM.
