## ADDED Requirements

### Requirement: world-connectivity-check
El generador de mundos debe asegurar que todos los nodos sean alcanzables desde el Nodo Capital.

#### Scenario: grafo-conectado
- **WHEN** Se genera un mapa de nodos.
- **THEN** Se debe aplicar un algoritmo de búsqueda (BFS) para confirmar que no existen islas gráficas aisladas.

### Requirement: hunger-math-verification
El HungerSystem debe cumplir con la curva de decaimiento logística especificada.

#### Scenario: decaimiento-bajo-umbral
- **WHEN** Un agente tiene 10% de hambre.
- **THEN** El decaimiento inyectado por el sistema debe ser al menos 3x veces superior al decaimiento base (100% hambre).

### Requirement: entity-persistence-integrity
Ninguna entidad debe desaparecer o mutar sus datos básicos durante el loop.

#### Scenario: consistencia-ids
- **WHEN** Se corren 100 ticks.
- **THEN** La cuenta de entidades vivas + muertas debe ser siempre exactamente 29.
