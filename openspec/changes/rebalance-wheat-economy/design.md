## Context

La configuración actual de población (19 campesinos vs 2 panaderos) crea un cuello de botella estructural. Con una producción de 15 trigos/día por campesino, el reino genera 285 trigos para un consumo de solo 70. Esto satura las bodegas instantáneamente, bloqueando las ventas de los campesinos y matándolos por falta de oro para comprar pan.

## Goals / Non-Goals

**Goals:**
- Estabilizar la producción de trigo a ~70 unidades diarias (3.7 por campesino).
- Ajustar el precio del trigo a 25.0 M para que el campesino sea rentable con baja producción.
- Ajustar el precio del pan acorde al nuevo coste de materia prima (90.0 M Retail).
- Mejorar la rotación de ventas entre panaderos para evitar monopolios de compra.

**Non-Goals:**
- No se cambiará el número de agentes (se mantienen los 25 solicitados).
- No se cambiará la tasa de consumo de hambre (0.17/tick).

## Decisions

### Decisión 1: Ajuste de Productividad (`WHEAT_PER_FARMER_DAY = 3.7`)
Reducir la producción drásticamente para que coincida con la capacidad de horneado (35 panes * 2 trigos = 70 trigos). Esto evita el stock muerto.

### Decisión 2: Precio de Supervivencia (`BASE_PRICE_TRIGO = 25.0`)
Con baja producción, el campesino necesita un precio unitario más alto para cubrir su dieta de 90-100 gold diarios.
- 3.7 trigos * 25 M = 92.5 M de ingresos.
- Coste Pan = 90.0 M.
- Resultado: Supervivencia asegurada con margen de ahorro pequeño.

### Decisión 3: Calibración de Derivados (Pan)
El pan debe subir de precio para reflejar el trigo de 25.0 M.
- Coste Inputs: 50.0 M (2 trigos).
- Margen Industrial: Pan Wholesale 74.0 M, Retail 90.0 M.
- Esto mantiene la viabilidad de panaderos y almaceneros.

### Decisión 4: Rotación Persistente Refinada
Asegurar que `self.b2b_p_idx` rote **siempre** después de cada transacción individual de 10 unidades, para que ningún campesino "vacíe" su inventario sobre un solo panadero si el otro tiene espacio.

## Risks / Trade-offs

- **[Riesgo] Escasez si la cosecha falla** → Mitigation: El stock de seguridad de 150 en la bodega del panadero permite absorber 2 días de mala cosecha.
- **[Riesgo] Masa monetaria inestable** → Mitigation: El Land Tax y el Diezmo Real seguirán drenando el exceso de oro hacia el Rey para redistribuirlo en préstamos operativos.
- **[Trade-off] Menos dinámica de precios** → Al estar tan cerca del coste de vida, los precios tendrán menos rango de oscilación, pero se gana una estabilidad vitalicia.
