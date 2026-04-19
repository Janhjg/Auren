## 1. Cimentación Matemática (Músculo)

- [ ] 1.1 Importar `math_systems` en `engine.py` y `systems.py`.
- [ ] 1.2 Actualizar `initialize_agents` con fields: `elo`, `pad`, `personality`, `routine`.
- [ ] 1.3 Configurar las personalidades iniciales basadas en el diseño (Líder, Cobarde, etc.).

## 2. Sistemas Biológicos y Sociales

- [ ] 2.1 Implementar `apply_pad_decay` en `systems.py`.
- [ ] 2.2 Implementar `apply_markov_routines` en `systems.py`.
- [ ] 2.3 Implementar lógica de precios de mercado en los nodos.

## 3. Orquestación y Loop

- [ ] 3.1 Integrar los nuevos sistemas en `SimulationManager.run_tick`.
- [ ] 3.2 Implementar la Válvula de Seguridad Económica (Mercaderes).
- [ ] 3.3 Refinar `apply_instinctive_movement` con sesgo de rutina y estatus.

## 4. Visualización y QA

- [ ] 4.1 Actualizar `SimulationDashboard` para mostrar ELO y PAD.
- [ ] 4.2 Verificar estabilidad en ejecución de 100 ticks.
