## ADDED Requirements

### Requirement: node-map-persistence
El reino debe generarse procedimentalmente y persistir en un archivo local.

#### Scenario: persistencia-reino-prepro
- **WHEN** Se genera el mapa por primera vez.
- **THEN** Se guarda en `data_assets/world_state.json`. Subsequent starts deben cargar este mapa si existe.

### Requirement: logistic-hunger-decay
El hambre de los agentes sigue una curva logística de decaimiento.

#### Scenario: inanicion-acelerada
- **WHEN** El nivel de hambre cae por debajo del 20%.
- **THEN** La tasa de pérdida por tick se duplica, aumentando el riesgo de muerte inminente.
