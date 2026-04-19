## ADDED Requirements

### Requirement: Conversión Wheat-to-Bread Fija
El sistema debe transformar el trigo en pan usando un ratio exacto para garantizar la estabilidad de la oferta.

#### Scenario: Horneado nocturno exitoso
- **WHEN** El panadero tiene trigo_stock >= 10 unidades durante el bloque T=300 a T=413.
- **THEN** Se consume 10 unidades de trigo y se genera 1 unidad de pan (pan_negocio).

### Requirement: Flujo Tributario Dual
Los impuestos deben recaudarse de forma automática durante las transacciones para asegurar el flujo de capital al Tesoro Real.

#### Scenario: Venta de trigo con tributo noble
- **WHEN** Un campesino vende su cosecha (F.harvest_today) al panadero.
- **THEN** El 20% del valor/volumen se transfiere automáticamente a la cuenta de los Nobles y el 80% al campesino.

#### Scenario: Diezmo del Almacenero
- **WHEN** El almacenero realiza una venta de pan con margen (P_retail - P_wholesale).
- **THEN** El 10% de ese margen se transfiere instantáneamente al treasury del Rey.

### Requirement: Ajuste de Precios Walrasiano
El mercado debe recalibrar los precios cada noche basándose en el balance diario de Oferta (Qs) y Demanda (Qd).

#### Scenario: Escasez de pan
- **WHEN** La demanda de pan (Qd) es mayor que la oferta disponible (Qs) al final del día.
- **THEN** El precio del pan sube según la fórmula P_new = P_old * (1 + 0.08 * (Qd-Qs)/Qs).
