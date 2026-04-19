## Why

El sistema actual (v30.3) ha cumplido su propósito de estabilidad inicial, pero carece del rigor matemático y la autonomía circular necesaria para una simulación a largo plazo escalable. El diseño v3.0 introduce una paridad monetaria clara (100M = 1 Oro), un ciclo temporal de 24 horas reales (550 ticks) sincronizado con horarios gremiales, y un mecanismo de autorregulación de precios basado en Oferta y Demanda (Walrasiano) que elimina la necesidad de intervenciones manuales constantes.

## What Changes

Se implementará una reestructuración total basada en el diseño "Reino de Auren v3.0":
- **Demografía**: Reasignación de roles para 25 agentes con ubicaciones residenciales fijas.
- **Geografía**: Mapa 100x100 con nodos compactos para el centro económico y campos rurales en la periferia.
- **Economía Circular**: Nuevo flujo de trigo a 8M y pan a 110M, con un sistema de impuestos del 20% al trigo para nobles y 10% de margen al Rey.
- **Sistema Temporal**: Implementación de bloques horarios estrictos (Comercio Mañanero, Cosecha, Horneado Nocturno).
- **Metabolismo**: Refinamiento de las tasas de consumo de agua (2L/día) y comida (1 pan/día) sincronizadas con los ticks.

## Capabilities

### New Capabilities
- `feudal-economic-engine`: Motor matemático que gestiona la transformación de trigo a pan (ratio 10:1), el flujo de impuestos feudal y el ajuste dinámico de precios.
- `circadian-scheduler`: Sistema de gestión de fases del día que restringe las acciones de compra y trabajo a bloques específicos (T=46-92 para retail, T=250-275 para B2B).
- `spatial-logistics-v3`: Motor de navegación que calcula distancias euclidianas y tiempos de viaje con una velocidad base de 2.5 u/t.

### Modified Capabilities
- `biological-survival-system`: Ajuste de las tasas de drenaje de hambre, sed y energía para alinearse con el ciclo de 550 ticks y la restauración total durante el sueño de 6h.

## Impact

- **Core**: Afecta drásticamente a `engine.py` y `systems.py`.
- **UI**: Requiere una actualización del Dashboard para mostrar los saldos en Monedas (M) y las nuevas fases horarias.
- **Data**: Modificará el estado persistente del mundo (`world_state.json`) al reubicar agentes y casas.
