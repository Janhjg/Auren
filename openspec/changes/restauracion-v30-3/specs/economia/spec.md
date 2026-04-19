## MODIFIED Requirements

### Requirement: Ciclo de Producción
Se SHALL restaurar el flujo comercial triangular atómico para garantizar la movilidad de recursos en el reino.
- **Flujo:** Campesino (Trigo) -> Almacenero (Compra Masiva) -> Panadero (Compra Insumos/Horneado) -> Almacenero (Venta Mayorista) -> Pueblo (Consumo Final).
- **Mecánica:** Uso obligatorio de Cuentas Duales (`oro_negocio`, `trigo_almacen`, `pan_almacen`) para separar el capital industrial del ahorro personal.

#### Scenario: Venta de trigo campesino al almacenero
- **WHEN** un Campesino tiene trigo y el Almacenero tiene oro en su cuenta de negocio.
- **THEN** se SHALL transferir atómicamente la totalidad del trigo por el precio de mercado a la cuenta `trigo_almacen`.

#### Scenario: Compra de pan por el pueblo
- **WHEN** un ciudadano tiene hambre < 95 y menos de 5 panes en inventario.
- **THEN** SHALL intentar comprar 1 unidad de pan al Almacenero (o al Rey como reserva) usando su oro personal.

### Requirement: Tributación y Tensión Oculta
Se SHALL implementar el sistema de tributos dinámicos de la v30.3 para asegurar la liquidez del Tesoro Real.

#### Scenario: Cobro de impuestos dinámico
- **WHEN** es día de cobro y el Tesoro Real está < 2000 Oro.
- **THEN** la tasa de recaudación SHALL subir al 50% de los excedentes de los Nobles para recapitalizar el reino.
