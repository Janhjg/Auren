## 1. Modificaciones de Entidades e Inicialización

- [ ] 1.1 Actualizar `SimulationManager.initialize_agents` para incluir el componente `inventory` con `bread: 3`.
- [ ] 1.2 Actualizar `WorldGenerator` para añadir `resources: 100` a cada nodo generado.

## 2. Refinamiento en core_engine/systems.py

- [ ] 2.1 Implementar `consume_resources`: Si hambre < 50 y tiene pan, reducir 1 pan e incrementar hambre en 40.
- [ ] 2.2 Implementar `forage_resources`: Si pan == 0 y nodo tiene comida, transferir recurso del nodo al agente.
- [ ] 2.3 Refactorizar `apply_hunger_decay` para integrar las llamadas a consumo antes de aplicar la muerte.

## 3. Visualización y Validación

- [ ] 3.1 Actualizar `dashboard.py` para mostrar la cantidad de pan por agente en la tabla.
- [ ] 3.2 Crear test unitario en `tests/test_resources.py` para validar que el inventario se vacía y se llena.
