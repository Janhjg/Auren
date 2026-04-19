## 1. Rebalanceo Metabólico

- [ ] 1.1 Reducir `base_decay` a 0.5 y eliminar factor de aceleración en `systems.py`.
- [ ] 1.2 Suavizar penalización de `apply_role_enforcement` de -10.0 a -2.0 por tick.
- [ ] 1.3 Aumentar `growth_rate` en campos de trigo a 0.1 en `systems.py`.

## 2. Dotación Inicial (Buffer de Supervivencia)

- [ ] 2.1 Actualizar `initialize_agents` en `engine.py` con 10 panes y 50 de oro inicial.
- [ ] 2.2 Establecer `hunger` inicial en 100.0.

## 3. Validación y Visualización

- [ ] 3.1 Verificar que el stock de pan en el Mercado sea visible y positivo tras el tick 50.
- [ ] 3.2 Test de estrés de 100 ticks sin defunciones.
