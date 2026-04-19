## 1. Geografía y Estructura del Mundo

- [ ] 1.1 Actualizar `WorldGenerator` para asignar coordenadas `(x, y)` deterministas a los nodos 0-5.
- [ ] 1.2 Generar 29 casas (Nodos 6-34) con coordenadas cercanas a las zonas de trabajo (vivienda dispersa).
- [ ] 1.3 Implementar `euclidean_distance` en `math_systems.py`.

## 2. Fisiología del Agente

- [ ] 2.1 Modificar `SimulationManager.initialize_agents` para añadir `hp`, `sp` y `slp` (100.0).
- [ ] 2.2 Asignar una casa única a cada agente durante la inicialización.
- [ ] 2.3 Implementar el sistema `apply_biologic_status` en `systems.py` para gestionar el decaimiento de estadísticas.

## 3. Motor de Movimiento y Recuperación

- [ ] 3.1 Refactorizar `apply_instinctive_movement` para calcular la `distancia_restante` en lugar de cambiar la posición instantáneamente.
- [ ] 3.2 Implementar el estado `VIAJANDO` en el motor principal.
- [ ] 3.3 Crear el sistema de recuperación en casas/tabernas.
