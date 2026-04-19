## MODIFIED Requirements

### Requirement: Curvas Sigmóides (Puntos de Inflexión)
Se SHALL ajustar la sensibilidad de la curva de supervivencia para otorgar un margen de 2 días de inanición a los ciudadanos.
- **Tasa de Daño:** Pérdida de HP de **0.09 por tick** cuando el hambre o la sed llegan a 0.
- **Matemática:** Supervivencia de 1100 ticks (2 días) antes del colapso fatal.

#### Scenario: Ciudadano sin comida en viaje largo
- **WHEN** un ciudadano tiene hambre 0 y está a una distancia de 200px del Almacenero.
- **THEN** SHALL sobrevivir al menos 2 días completos de viaje antes de que su HP llegue a 0.

### Requirement: Cadenas de Markov Discretas
Se SHALL sincronizar el metabolismo con el ciclo circadiano de 550 ticks.
- **Hambre:** Reducción de 0.109 por tick (nominal para requerir 1-2 panes diarios).
- **Stamina:** Recuperación garantizada de 100% durante el sueño (0-137 ticks).

#### Scenario: Ciclo de sueño estable
- **WHEN** el tick está entre 0 y 137 y el agente está en su casa.
- **THEN** la stamina SHALL aumentar a razón de +0.73/tick hasta llegar a 100.

### Requirement: Hidratación Extrema
Se SHALL garantizar que los ciudadanos prioricen la hidratación para evitar la muerte súbita en el día 3.
- **Tasa de Sed:** Reducción de 0.065 por tick.
- **Autopreservación:** Si `water` < 1, el destino SHALL ser el Nodo 36.

#### Scenario: Rellenado de agua en la fuente
- **WHEN** un ciudadano está en el Nodo 36.
- **THEN** su sed SHALL restaurarse al 100% y su inventario `water` a 15 unidades.
