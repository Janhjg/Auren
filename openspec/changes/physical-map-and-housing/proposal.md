## Why

La simulación actual de Auren es fundamentalmente abstracta: los agentes "saltan" entre nodos de forma instantánea y su única necesidad biológica es el hambre. Para alcanzar el realismo "estilo Smallville" requerido por el Arquitecto, el mundo debe tener **fisicidad**. La distancia debe importar, el viaje debe consumir tiempo y los agentes deben tener un lugar de descanso (hogar) para recuperar las energías agotadas por el trabajo y el movimiento.

## What Changes

Transformaremos el motor en un simulador espacial y fisiológico completo:
1.  **Geometría del Mundo**: Asignación de coordenadas cartesianas `(x, y)` a todos los nodos y cálculo de distancias euclidianas.
2.  **Infraestructura de Vida**: Incorporación de **Casas Individuales** (1 por agente) y **Tabernas** como puntos de interés para el descanso y la recuperación.
3.  **Tri-Vitalidad**: Implementación de **Salud (HP)**, **Estamina (SP)** y **Sueño (SLP)** como variables de estado críticas.
4.  **Movimiento Gradual**: El desplazamiento entre nodos dejará de ser instantáneo, requiriendo un número de ticks proporcional a la distancia y la velocidad del agente.

## Capabilities

### New Capabilities
- `spatial-movement-engine`: Gestiona el desplazamiento físico basado en distancia y velocidad, introduciendo el estado 'VIAJANDO'.
- `biological-status-system`: Orquesta el decaimiento y recuperación de Salud, Estamina y Sueño basado en la actividad y la ubicación.
- `residential-infrastructure`: Define y gestiona los nodos de Vivienda y Ocio (Casas y Tabernas) y sus efectos regenerativos.

### Modified Capabilities
- `simulation-orchestrator`: Modificado para manejar estados de tránsito y ciclos de día/noche (implícitos a través del sueño).
- `resource-consumption-logic`: Expandida para que el hambre afecte a la Salud directamente.

## Impact

- **engine.py**: Refactorización masiva de `run_tick` para manejar agentes en tránsito.
- **systems.py**: Nuevos sistemas biológicos y de recuperación en casas/tabernas.
- **generator.py**: Nueva lógica de generación de nodos residenciales con coordenadas fijas.
- **math_systems.py**: Incorporación de cálculos de distancia vectorial.
