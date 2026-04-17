## Why

Sprint 0 ("The Trigger") establece el latido inicial del reino. Es la primera vez que los 29 agentes cobrarán vida propia dentro de un entorno sistémico, permitiendo validar la coherencia del movimiento determinístico y el ciclo de vida básico (Hambre/Pan) antes de integrar la inteligencia narrativa.

## What Changes

- Implementación del motor de simulación ECS (Python 3.12).
- Sistema de generación procedimental de nodos y conexiones (Grafo del Reino).
- Lógica de movimiento basada en Cadenas de Markov.
- Sistema de necesidades básicas con decaimiento matemático corregido (Realismo).
- Interfaz CLI (Rich) para monitorear el estado de los agentes.

## Capabilities

### New Capabilities
- `world-gen-procedural`: Generación de mapas de nodos y rutas comerciales de forma dinámica.
- `agent-deterministic-sim`: Motor ECS capaz de procesar ticks de simulación para 29 agentes simultáneos.
- `resource-decay-model`: Modelo matemático de consumo de recursos y riesgo de inanición.

### Modified Capabilities
- Ninguna.

## Impact

- **Core Engine**: Primera implementación funcional del bus de mensajes y el loop de sistemas.
- **Data Assets**: Creación del esquema inicial de base de datos para persistir el mapa generado.
