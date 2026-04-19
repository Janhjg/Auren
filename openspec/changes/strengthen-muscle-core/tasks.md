# Tasks: Blindaje del Músculo (Fase A Rigor)

Implementación del núcleo de alto rendimiento basado en NumPy y SQLite.

- [ ] **1. Infraestructura de Persistencia (SQLite)**
    - [ ] Diseñar el esquema SQL en `src/world/persistence.py`.
    - [ ] Implementar la clase `WorldDB` para guardar/cargar nodos y agentes.
    - [ ] Migrar el `WorldGenerator` para que escriba directamente en SQLite.
- [ ] **2. Motor ECS con NumPy**
    - [ ] Crear la clase `AgentECS` en `src/core/engine.py`.
    - [ ] Inicializar buffers para: `hambre`, `elo`, `pad`, `posiciones`.
    - [ ] Refactorizar la lógica de `entities` (diccionario) hacia los arreglos de NumPy.
- [ ] **3. Implementación del Motor de Utilidad**
    - [ ] Traducir las fórmulas del Notebook a funciones vectorizadas en `src/core/math_systems.py`.
    - [ ] Implementar `calculate_utility(agent_idx)` para evaluar `FORAGE`, `WORK`, `REST`.
- [ ] **4. Orquestación Asíncrona (Asyncio)**
    - [ ] Refactorizar `SimulationManager` para usar `async def run_tick()`.
    - [ ] Integrar el `OllamaBridge` (Alma) como una tarea de fondo de `asyncio`.
- [ ] **5. Visualización y QA**
    - [ ] Adaptar el `SimulationDashboard` para leer del buffer de NumPy.
    - [ ] Ejecutar prueba de estrés con 50 agentes y verificar integridad en `auren_world.db`.
