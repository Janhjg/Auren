## ADDED Requirements

### Requirement: Atrición de Vitalidad
Los agentes deben poseer tres barras de estado biológico: Salud (HP), Estamina (SP) y Sueño (SLP).

#### Scenario: Agotamiento por Actividad
- **WHEN** Un agente se mueve o trabaja.
- **THEN** La Estamina se reduce proporcionalmente a la intensidad de la acción.
- **THEN** El Sueño se reduce linealmente por cada tick despierto.

### Requirement: Recuperación Sistémica
La recuperación de estadísticas vitales solo ocurre en nodos especializados.

#### Scenario: Descanso en Hogar
- **WHEN** Un agente está en su nodo de Vivienda (Casa).
- **THEN** Recupera Sueño (+20/tick) y Salud (+5/tick).
- **WHEN** Un agente está en una Taberna.
- **THEN** Recupera Estamina (+15/tick) a cambio de un coste en oro.
