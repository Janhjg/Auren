## ADDED Requirements

### Requirement: cell-based-spatial-query
El motor debe limitar las comprobaciones N^2 a los agentes situados en el mismo nodo geográfico.

#### Scenario: colision-eventos-locales
- **WHEN** Un agente realiza una acción (Ej: "Robar pan") en la Zona A.
- **THEN** Solo los agentes que tengan `position == Zona A` en el tick actual recibirán el log de este evento para disparar una reacción.

#### Scenario: propagacion-rumor
- **WHEN** Ocurre un evento de alta criticidad (Ej: "Muerte del Rey").
- **THEN** El evento se empuja a un `RumorSystem` que en ticks subsecuentes infectará a los agentes en los nodos adyacentes al origen con la etiqueta de `Rumor`.
