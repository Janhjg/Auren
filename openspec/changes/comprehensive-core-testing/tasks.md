## 1. Infraestructura de Pruebas

- [ ] 1.1 Instalar `pytest` y configurar el archivo `conftest.py` con fixtures básicas.
- [ ] 1.2 Refactorizar `SimulationManager` para permitir el modo "Headless" (sin dashboard) en pruebas.

## 2. Pruebas Unitarias y de Integración

- [ ] 2.1 Implementar `tests/test_world.py`: Verificación de grafos, semillas y persistencia JSON.
- [ ] 2.2 Implementar `tests/test_systems.py`: Validar HungerSystem (curva logística) y Movimiento (Markov).
- [ ] 2.3 Implementar `tests/test_manager.py`: Validar el ciclo vital de los 29 agentes y la consistencia de IDs.

## 3. Pruebas de Estrés y Validación Final

- [ ] 3.1 Crear el script `tests/stress_run.py` para simular 10,000 ticks acelerados.
- [ ] 3.2 Ejecutar la suite completa y validar que el resultado sea 100% verde (Pass).
