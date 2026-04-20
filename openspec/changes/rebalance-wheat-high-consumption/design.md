## Context

El Reino de Auren sufre de una sobreproducción de trigo crónica. Con 19 campesinos produciendo 15 unidades diarias cada uno, se generan 285 unidades de trigo para alimentar a solo 25 ciudadanos. El consumo actual de 2 trigos por pan es insuficiente para limpiar el mercado, colapsando los inventarios y la liquidez de los campesinos.

## Goals / Non-Goals

**Goals:**
- Incrementar el gasto de trigo por pan para que el consumo diario (35 panes * 8 trigos = 280) coincida con la producción (285).
- Ajustar precios para asegurar que el campesino pueda pagar su pan con la venta de su cosecha de 15 trigos.
- Garantizar un reparto equitativo en la Lonja mediante lógica Round-Robin persistente.

**Non-Goals:**
- No se reducirá la cantidad de campesinos.
- No se reducirá la tasa de cosecha de 15 trigos/día.

## Decisions

### Decisión 1: `TRIGO_PER_PAN = 8.0`
Este es el ratio mágico de equilibrio. 
- Producción Total: 19 * 15 = 285.
- Consumo Total: 35 * 8 = 280.
El excedente de 5 unidades es absorbido por el margen de error y el propio consumo de los panaderos.

### Decisión 2: Precios de Supervivencia (Banda 120M)
- **Ingreso Campesino**: 15 trigos * 8.0 M = 120.0 M/día.
- **Coste de Pan (Retail)**: Ajustado a **115.0 M**.
- **Rationale**: El pan cuesta más porque lleva 4 veces más trigo (64M en materia prima vs 16M antes). El campesino sobrevive con un ahorro neto de 5.0 M/día.

### Decisión 3: Refinamiento de Alternancia en Lonja
Asegurar que el índice `self.b2b_p_idx` no solo rote entre campesinos, sino que rote **obligatoriamente** tras cada lote de 10 unidades. Si un panadero está lleno (`MAX_WHEAT_STOCK`), el sistema debe saltar al siguiente sin detener el proceso para el campesino actual.

## Risks / Trade-offs

- **[Riesgo] Inflación de precios de pan** → El pan sube de 99 a 115. Esto afecta a los Nobles que tienen ingresos fijos. 
- **[Mitigación]** El Rey puede ajustar los préstamos si los Nobles pasan hambre, pero con 115M sigue dentro del rango de poder adquisitivo de los gremios urbanos.
- **[Riesgo] Desabastecimiento por falta de materia prima** → Al estar tan ajustado (285 vs 280), una huelga o muerte de campesinos puede causar hambruna rápida.
- **[Mitigación]** El stock de bodega de 150 trigos actúa como reserva para 2 días de emergencia.
