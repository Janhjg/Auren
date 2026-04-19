## 1. Escenario Físico

- [x] 1.1 Eliminar el oro inicial de los nodos en `src/world/generator.py`.
- [x] 1.2 Limpiar cualquier estado de mundo persistente (`data/world_state.json`) para forzar la regeneración.

## 2. Inicialización de Riqueza

- [x] 2.1 Modificar `initialize_agents` en `src/core/engine.py` para asignar 3000 piezas de oro iniciales al agente con perfil `Rey`.

## 3. Refactor de Transacciones de Estado

- [x] 3.1 Identificar al agente `Rey` en `src/core/systems.py` dentro de `conduct_local_trade`.
- [x] 3.2 Cambiar las transferencias de pago por trigo (Diezmo) para que salgan del inventario del Rey.
- [x] 3.3 Cambiar el cobro de la venta de pan para que entre en el inventario del Rey.
- [x] 3.4 Cambiar el pago de salarios de panaderos en `apply_bakery_work` para que salga del inventario del Rey.
- [x] 3.5 Cambiar el estipendio del Almacenero en `conduct_local_trade` para que salga del inventario del Rey.

## 4. Consistencia y Mantenimiento

- [x] 4.1 Eliminar la destrucción de oro en `apply_economic_maintenance` en `src/core/systems.py`.

## 5. Validación

- [x] 5.1 Ejecutar `run_audit.py` y verificar estadísticamente que la suma total de oro en el reino es constante y que el Rey actúa como el fondo de liquidez.
