## ADDED Requirements

### Requirement: Oro Físico Localizado en Agentes
El sistema SHALL garantizar que el oro solo exista dentro del `inventory` de los agentes (`entities`). Ningún nodo del escenario (`world_nodes`) debe actuar como reservorio de oro fuera de la distribución inicial.

#### Scenario: Transferencia entre Agentes
- **WHEN** un Campesino paga tributo al Rey
- **THEN** el ItemManager transfiere el oro del inventario del Campesino al inventario del agente Rey

### Requirement: Soberanía del Tesoro Real
El agente con perfil `Rey` SHALL inicializarse con la suma total del tesoro real (3000 piezas), actuando como la única fuente de liquidez estatal para salarios y compras.

#### Scenario: Pago de salarios
- **WHEN** el Panadero termina un lote de producción
- **THEN** el sistema transfiere el salario desde el inventario del agente Rey al inventario del Panadero

### Requirement: Conservación de la Masa Monetaria
El sistema SHALL deshabilitar cualquier función que destruya oro (`ItemManager.destroy`) dentro de los ciclos de mantenimiento económico habituales.

#### Scenario: Mantenimiento Diario
- **WHEN** se ejecuta el `apply_economic_maintenance`
- **THEN** no se deduce oro de ningún inventario sin una contraparte de transferencia
