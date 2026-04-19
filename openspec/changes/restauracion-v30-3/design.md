## Context

Tras el colapso de las versiones de "limpieza" (v30.4 a v30.12), el sistema ha perdido su capacidad de autorregulación. La v30.3 original representaba el cenit de estabilidad con un IPR de 1.000 y 25 ciudadanos vivos. El diseño actual restaurará esa arquitectura mediante un volcado de lógica estable y la corrección de la integración visual.

## Goals / Non-Goals

**Goals:**
- Restaurar la supervivencia del 100% (25/25 vivos) tras 100 días de simulación.
- Recuperar el Dashboard detallado con desglose biológico completo (HP/H/S/E).
- Reactivar el comercio triangular atómico con contabilidad dual estricta.

**Non-Goals:**
- No se incluirán optimizaciones de rendimiento nuevas.
- No se realizarán simplificaciones de código (arquitectura íntegra).
- No se alterará el mapa actual para no invalidar el `world_state.json`.

## Decisions

- **Motor Centralizado (Engine)**: Se mantendrá el `run_tick` como único orquestador de la biología y la economía, asegurando la llamada secuencial a `apply_biological_status` y `consume_resources` en cada tick.
- **Doble Contabilidad (Systems)**: Todas las funciones de comercio usarán `ItemManager.transfer` con rutas específicas (`target_key`) para separar el ahorro personal del capital de giro industrial.
- **Física Temporal**: El día se mantendrá en 550 ticks con una tasa metabólica de 0.109/tick para armonizar con el ciclo de sueño/trabajo v30.3.

## Risks / Trade-offs

- **[Riesgo: Inflación]** → El Rey actuará como sumidero y fuente de liquidez para mantener el IPR en 1.000 si el mercado privado falla.
- **[Riesgo: Muerte por Viaje]** → Implementación del margen de 2 días de inanición (0.09 HP/tick) para compensar la topología del mapa actual.
