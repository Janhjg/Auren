## 1. Sincronización del Motor (Engine Fixes)

- [x] 1.1 Corregir `tests/test_core.py`: Sustituir `update()` por `advance_tick()` en `TimeSystem`.
- [x] 1.2 Corregir `tests/test_core.py`: Sustituir `initialize()` por configuración manual de agentes o bootstrap.
- [x] 1.3 Añadir pruebas para `EventBus.subscribe` y `EventBus.emit`.
- [x] 1.4 Añadir pruebas para `Engine.add_system`, `add_agent` y `run`.

## 2. Pruebas de Entidad Agent

- [x] 2.1 Implementar `tests/test_entities.py`: Validar propiedades `total_wheat`, `total_investment_bread`, `total_consumption_bread`.
- [x] 2.2 Implementar `tests/test_entities.py`: Validar método `to_dict`.
- [x] 2.3 Implementar `tests/test_entities.py`: Validar lógica de `think` (sueño, hambre, trabajo).

## 3. Pruebas de Integración de Sistemas

- [x] 3.1 Implementar `tests/test_systems.py`: Validar `EconomySystem.perform_midnight_audit` (deuda, impuestos, salarios).
- [x] 3.2 Implementar `tests/test_systems.py`: Validar `BehaviorSystem._handle_node_interaction` (emisión de eventos).
- [x] 3.3 Implementar `tests/test_systems.py`: Validar `MetricsSystem.on_end_of_day`.

## 4. Pruebas de Navegación y Monitor

- [x] 4.1 Implementar `tests/test_world.py`: Validar `Navigation.get_distance`, `get_travel_time` y `move_towards`.
- [x] 4.2 Implementar `tests/test_monitor.py`: Validar `get_full_state` del servidor de monitoreo.
- [x] 4.3 Implementar `tests/test_monitor.py`: Validar `handle_connect` y `handle_start` usando mocks de SocketIO.

## 5. Ciclo de Vida y Auditoría Rigurosa

- [x] 5.1 Implementar `tests/test_lifecycle.py`: Validar `bootstrap_simulation` (conteo de agentes).
- [x] 5.2 Implementar `tests/test_lifecycle.py`: Validar `audit_rigor_v6_0` (mantenimiento de masa monetaria total).
- [x] 5.3 Ejecutar análisis final con `analyze_funcs.py` y confirmar 0 funciones faltantes.
