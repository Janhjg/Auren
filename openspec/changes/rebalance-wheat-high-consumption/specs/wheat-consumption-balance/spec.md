## ADDED Requirements

### Requirement: High Density Bread Recipe
El sistema SHALL requerir `TRIGO_PER_PAN = 8.0` unidades de trigo para producir 1 hogaza de pan. 

#### Scenario: Horneado consume 8 trigos
- **WHEN** un panadero inicia la acción `BAKE`
- **THEN** el sistema DEBE sustraer 8 unidades de trigo del inventario de inversión por cada pan producido.

### Requirement: Farmer Production Preservation
La tasa de cosecha de los campesinos SHALL mantenerse en `15.0` unidades de trigo por día (`WHEAT_PER_FARMER_DAY`).

#### Scenario: Cosecha diaria estable
- **WHEN** un campesino completa su turno de trabajo
- **THEN** el inventario DEBE contener 15 nuevas unidades de trigo.

### Requirement: Price Homeostasis for Nutrition
El precio de venta al público del pan SHALL ajustarse a `115.0 M` para compensar el incremento en el coste de materia prima. El precio base del trigo SHALL mantenerse en `8.0 M`.

#### Scenario: Poder adquisitivo del campesino
- **WHEN** un campesino vende su cosecha (15 * 8 = 120M) y compra su ración diaria de pan (1 a 115M)
- **THEN** el campesino DEBE mantener una riqueza personal positiva (> 0).

### Requirement: Equitable Lonja Distribution Refinement
El sistema de Lonja SHALL alternar de forma obligatoria entre panaderos tras cada transacción de 10 unidades (`batch_size`).

#### Scenario: Rotación forzada
- **WHEN** un campesino tiene 30 de trigo para vender y hay dos panaderos con liquidez y espacio
- **THEN** el primer lote de 10 se vende a P1.
- **THEN** el segundo lote de 10 se vende a P2.
- **THEN** el tercer lote de 10 se vende a P1.
