## Why

Actualmente existe un desfase del 400% entre la producción de trigo (285 unidades) y su consumo (70 unidades). El usuario desea corregir este desequilibrio no reduciendo la producción de los campesinos, sino aumentando el requerimiento de materia prima por cada pan, manteniendo el volumen de panes producidos constante. Esto limpia el mercado de excedentes y asegura que el trigo fluya.

## What Changes

- **Aumento del Gasto de Materia Prima**: Ajustar `TRIGO_PER_PAN` de 2.0 a **8.0**. (35 panes * 8 = 280 consumo vs 19 campesinos * 15 = 285 producción).
- **Recalibración de Precios de Pan**: Al cuadruplicar el trigo por pan, el coste base sube. Se ajustará `RETAIL_PRICE_PAN` a **120.0 M** (Techo aceptable para el campesino que ahora vende sus 15 trigos a 8M = 120M de ingreso diario).
- **Refinamiento de Lonja**: Asegurar que la distribución B2B sea estrictamente equitativa para evitar monopolios de compra por parte de un solo panadero.

## Capabilities

### New Capabilities
- `high-density-baking`: Lógica de producción donde el pan requiere alta concentración de trigo.

### Modified Capabilities
- `walrasian-b2b-trade`: Refinamiento de la equidad en el reparto de la Lonja.
- `base-economic-calibration`: Ajuste de ratios de conversión y precios de supervivencia.

## Impact

Se modifica `Game/data/constants.py`, `Game/systems/production.py` y `Game/systems/economy.py`. Este cambio estabiliza el stock mundial de trigo sin sacrificar la actividad de los campesinos.
