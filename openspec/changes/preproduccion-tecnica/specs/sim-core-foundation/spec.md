## ADDED Requirements

### Requirement: ecs-base-loop
El motor debe implementar un loop de simulación basado en el patrón ECS.

#### Scenario: inicializacion-entidades
- **WHEN** Se arranca la simulación con 29 agentes.
- **THEN** Se crean las entidades con componentes de `Hambre`, `Oro` y `Zonas`.

### Requirement: zone-connectivity-map
El reino debe ser un grafo de zonas interconectadas.

#### Scenario: movimiento-agente-valido
- **WHEN** Un agente decide moverse de la Zona A a la Zona B.
- **THEN** El sistema de movimiento verifica si existe una conexión entre ambas en el mapa de nodos.
