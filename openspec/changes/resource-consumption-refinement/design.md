## Context

Auren requiere que la supervivencia dependa del acceso a recursos físicos. Usaremos el ECS para desacoplar el hambre (fisiología) del pan (física/inventario).

## Goals / Non-Goals

**Goals:**
- Implementar componente `inventory` con el campo `bread`.
- Implementar componente `resources` en nodos del mapa.
- Lógica de alimentación automática cuando el hambre cae por debajo de 50.
- Lógica de recolección ("foraging") si el agente tiene `bread == 0` y está en un nodo con recursos.

**Non-Goals:**
- No implementaremos robo entre agentes en esta fase (se reserva para la fase de Conflicto).
- No implementaremos "Sed" o recursos complejos (hierro/piedra) todavía.

## Decisions

- **Tasa de Consumo**: 1 unidad de pan restaura 40 puntos de hambre.
- **Stock Inicial**: Cada agente inicia con 3 panes. El Nodo Capital inicia con 500 panes.
- **Foraging Rate**: Un agente puede recolectar un máximo de 5 panes por tick si hay disponibilidad en el nodo.

## Risks / Trade-offs

- **Extinción Masiva**: Si el Nodo Capital se agota y los agentes no se mueven para explorar otros nodos con comida, morirán rápidamente.
- **Micro-gestión de Ticks**: Añadir comprobaciones de inventario en cada tick aumenta el overhead, pero el Spatial Partitioning de O(1) debería mitigarlo.
