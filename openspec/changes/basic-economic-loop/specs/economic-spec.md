## ADDED Requirements

### Requirement: Cadena de Producción Agrícola
Los agentes con el perfil 'Campesino' deben ser capaces de recolectar trigo de los campos.

#### Scenario: Recolección de Trigo
- **WHEN** Un 'Campesino' está en un nodo rural con recursos de trigo disponibles.
- **THEN** El trigo disminuye en el nodo y aumenta en el inventario del agente.

### Requirement: Transformación de Materia Prima
Los agentes con el perfil 'Panadero' deben ser capaces de convertir trigo en pan.

#### Scenario: Hornear Pan
- **WHEN** Un 'Panadero' tiene al menos 2 unidades de trigo en su inventario.
- **THEN** Se consumen 2 unidades de trigo y se genera 1 unidad de pan.

### Requirement: Sistema de Intercambio Local
Los agentes deben poder intercambiar recursos si coinciden espacialmente.

#### Scenario: Comercio por Proximidad
- **WHEN** Dos agentes están en el mismo nodo y uno tiene un recurso que el otro necesita (ej: Panadero necesita Trigo).
- **THEN** Se transfiere el recurso y se descuenta el oro del comprador.

### Requirement: Ecología de Materias Primas
Los nodos rurales deben regenerar trigo en lugar de pan.

#### Scenario: Crecimiento de Trigo
- **WHEN** Un nodo tiene el tipo 'Rural'.
- **THEN** El recurso 'wheat' crece logísticamente hasta su capacidad máxima.
