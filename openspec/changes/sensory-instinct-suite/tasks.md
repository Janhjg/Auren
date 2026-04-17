## 1. Percepción y Heurística de Ponderación

- [ ] 1.1 Implementar `calculate_node_weight(node, agent_count)`: Función matemática que devuelve el atractivo de un nodo según Pan/Población.
- [ ] 1.2 Actualizar `systems.py` para incluir la lógica de selección de vecinos proporcional al peso (Instinto).

## 2. Pánico y Reposo Metabólico

- [ ] 2.1 Implementar `Metabolic State Override`: Si Hambre < 20, forzar movimiento hacia el nodo con más pan sin probabilidad de "IDLE".
- [ ] 2.2 Implementar `Idleness Check`: Si Hambre > 80 y tiene Pan, aumentar probabilidad de quedarse en el nodo actual para ahorrar energía.

## 3. Integración en el Engine

- [ ] 3.1 Sustituir `apply_movement_markov` por `apply_instinctive_movement` en `manager.py`.
- [ ] 3.2 Reordenar el loop: El `build_spatial_grid` debe ejecutarse antes del movimiento para que los agentes sepan dónde está la multitud.

## 4. Validación del Instinto

- [ ] 4.1 Crear `tests/test_instinct.py`: Validar que un agente hambriento elige el nodo con 100 panes sobre el nodo con 10 panes el 90% de las veces.
- [ ] 4.2 Ejecutar 100 ticks y verificar la convergencia masiva en el Nodo Capital.
