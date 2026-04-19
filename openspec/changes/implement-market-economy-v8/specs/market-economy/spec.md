## ADDED Requirements

### Requirement: Ajuste Dinámico de Precios
El sistema debe calcular y aplicar un nuevo precio de equilibrio cada 120 ticks basándose en la discrepancia acumulada entre la oferta y la demanda.

#### Scenario: Escasez de Suministro
- **WHEN** La demanda de pan (Qd) es superior a la oferta (Qs) durante un ciclo diario.
- **THEN** El precio del pan debe incrementarse según la fórmula de Walras $\Delta P = \alpha \times (Qd - Qs) / Qs$.

### Requirement: Salarios Emergentes de Reserva
El salario que un agente considera aceptable para trabajar debe estar indexado al coste de mantenimiento biológico (principalmente el precio del pan).

#### Scenario: Inflación de Alimentos
- **WHEN** El precio del pan sube de 0.50 a 1.00 oro.
- **THEN** El salario de reserva de los campesinos debe actualizarse de forma que puedan seguir adquiriendo al menos 1 unidad de pan diaria.

### Requirement: Intervención Estabilizadora Real
El Almacén Real debe actuar como regulador para evitar el colapso del sistema por hiperinflación.

#### Scenario: IPR Crítico
- **WHEN** El Índice de Precios del Reino (IPR) supera el umbral de 1.20 (20% de inflación).
- **THEN** El Rey debe liberar stock de reserva al mercado para deprimir artificialmente el precio y estabilizar la economía.
