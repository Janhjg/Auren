## ADDED Requirements

### Requirement: Cálculo de Inflación Dinámica
El precio de los recursos básicos (Trigo y Pan) debe ajustarse en cada tick basado en la escasez local.

#### Scenario: Subida de Precios por Escasez
- **WHEN** La demanda total de pan (hambre acumulada) es superior a la oferta disponible en un nodo.
- **THEN** El precio del pan aumenta siguiendo la fórmula de inflación logística.

### Requirement: Compra de Materia Prima (Circularidad)
Los agentes 'Panadero' deben comprar el trigo a los 'Campesinos' para poder producir.

#### Scenario: Transacción de Trigo
- **WHEN** Un 'Panadero' y un 'Campesino' coinciden en un nodo.
- **THEN** El Panadero transfiere oro al Campesino a cambio de unidades de trigo, permitiendo que el campesino tenga liquidez para comprar comida.

### Requirement: Válvula de Seguridad Económica
El sistema debe prevenir el colapso total (precios infinitos) inyectando recursos externos.

#### Scenario: Intervención de Mercaderes Extranjeros
- **WHEN** El precio global del pan supera las 15 monedas de oro.
- **THEN** Aparecen unidades de pan "importado" en el almacén de la capital a precio rebajado para estabilizar la economía.
