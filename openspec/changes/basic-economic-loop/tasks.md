## 1. Migración de Estructura de Datos

- [ ] 1.1 Actualizar `generator.py` para añadir el recurso `wheat` (trigo) a los nodos rurales.
- [ ] 1.2 Modificar `initialize_agents` en `engine.py` para incluir `wheat`, `gold` y `perfil` en los diccionarios.
- [ ] 1.3 Asignar roles (Campesino, Panadero, Comerciante, Aldeano) en la inicialización.

## 2. Implementación de Mecánicas de Producción

- [ ] 2.1 Implementar `regenerate_wheat` en `systems.py` (Crecimiento de materia prima).
- [ ] 2.2 Implementar `forage_wheat` en `systems.py` (Cosecha manual para Campesinos).
- [ ] 2.3 Implementar `process_bakery` en `systems.py` (Transformación Trigo -> Pan).

## 3. Sistema de Comercio y Flujos

- [ ] 3.1 Implementar `execute_trade` en `systems.py` (Intercambio de recursos por oro en el mismo nodo).
- [ ] 3.2 Refinar las heurísticas de movimiento para que los agentes busquen socios comerciales.
- [ ] 3.3 Integrar todas las nuevas funciones en el `run_tick` del `SimulationManager`.

## 4. Visualización y Validación

- [ ] 4.1 Actualizar el `SimulationDashboard` para monitorear el oro y el trigo global.
- [ ] 4.2 Realizar test de estrés de 100 ticks para validar que no hay "hambruna sistémica" por falta de flujo.
