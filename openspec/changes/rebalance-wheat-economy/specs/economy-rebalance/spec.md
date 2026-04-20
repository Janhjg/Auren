## ADDED Requirements

### Requirement: Campesino Production Quota
El sistema SHALL limitar la producción de trigo de cada campesino a `WHEAT_PER_FARMER_DAY = 3.7`. Esto asegura que la producción total del reino sea aproximadamente de 70 unidades de trigo por día.

#### Scenario: Producción diaria limitada
- **WHEN** un campesino trabaja durante un día completo
- **THEN** la cantidad total de trigo generada al final del día DEBE ser de aproximadamente 3.7 unidades.

### Requirement: Survival Income Pricing
El precio base del trigo (`BASE_PRICE_TRIGO`) SHALL ser de `25.0 M`. El precio de venta al por menor del pan (`RETAIL_PRICE_PAN`) SHALL ser de `90.0 M`.

#### Scenario: Rentabilidad del campesino
- **WHEN** un campesino vende su producción diaria (3.7 trigos x 25M) y compra 1 pan (90M)
- **THEN** el saldo final DEBE ser positivo (> 0 M).

### Requirement: Equitable Lonja Distribution
El sistema de comercio B2B SHALL distribuir las compras de trigo entre todos los panaderos disponibles en cada tick de la Lonja.

#### Scenario: Rotación en la Lonja
- **WHEN** múltiples campesinos están vendiendo trigo
- **THEN** el sistema DEBE alternar las compras entre los panaderos disponibles (Round-Robin), incluso si un solo campesino está vendiendo múltiples lotes.
- **THEN** el índice de rotación `p_idx` DEBE persistir durante toda la sesión de Lonja.

### Requirement: Panadero Inventory Management
El techo de inventario de trigo para el panadero (`MAX_WHEAT_STOCK`) SHALL ser de `150` unidades para proporcionar un buffer de suministro estable.

#### Scenario: Límite de compra activo
- **WHEN** un panadero alcanza las 150 unidades de trigo
- **THEN** el sistema SHALL dejar de emitir préstamos y detener las compras para ese panadero hasta que su inventario disminuya.
