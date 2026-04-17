## Why

Sin instintos direccionales, los agentes de Auren son partículas aleatorias que mueren por azar estadístico, no por fallos sistémicos. Para que la lógica de "Hambre y Pan" sea funcional y coherente, los agentes deben poseer heurísticas básicas que les permitan reaccionar a su entorno inmediato sin necesidad de la IA (Fase B). Esto valida el "músculo" y deja a la IA libre para ocuparse de la estrategia de alto nivel (el "Alma").

## What Changes

- **Olfato de Recursos (Resource Sensing)**: Los agentes evaluarán el contenido de pan de los nodos adyacentes para decidir su dirección.
- **Sensibilidad de Competencia (Crowd Sensing)**: Los agentes evitarán nodos con demasiada densidad poblacional para reducir la competencia por el pan.
- **Estado de Pánico Metabólico**: Si el hambre cae por debajo del 20%, el agente ignorará el azar y se moverá obligatoriamente hacia el recurso más cercano.
- **Fatiga por Desplazamiento**: Moverse consecutivamente aumentará el decaimiento del hambre, forzando periodos de reposo si hay sustento.

## Capabilities

### New Capabilities
- `node-gradient-perception`: Capacidad de leer estados de recursos en nodos vecinos.
- `crowd-density-awareness`: Integración del Spatial Grid en la toma de decisiones instintiva.
- `metabolic-panic-logic`: Cambio de régimen de comportamiento basado en estados críticos.

## Impact

- **Core Engine**: `manager.py` procesará el instinto antes que el azar de Markov.
- **Systems**: Refactorización de `apply_movement_markov` a `apply_directed_instinct`.
- **Equilibrium**: Se espera una mayor tasa de supervivencia y una migración orquestada a la Capital.
