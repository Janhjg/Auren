# Tareas: Remodelación Maestro

Plan de ejecución para implementar el nuevo sistema de 5 capas.

## Infraestructura de Datos (Tier 1 & 2)
- [ ] Crear `src/core/agent_stats.py` con la lógica de decay diferencial para HP, Hambre, Sed, Estamina y Fatiga.
- [ ] Implementar la función de cálculo de Eficiencia Multivariable en `StatManager`.

## Geografía y Población
- [ ] Modificar `src/world/generator.py` para establecer las coordenadas exactas de los Nodos 0-5.
- [ ] Añadir "Fuentes de Agua" al generador.
- [ ] Inicializar agentes con el set completo de stats (Moral, Estrés, XP, etc.).

## Lógica de Sistemas (Core)
- [ ] Refactorizar `src/core/systems.py`:
    - [ ] `apply_biological_cycle`: Sustituir el drenaje simple por el ciclo de 5 variables.
    - [ ] `regenerate_wheat`: Implementar producción lineal modificada por habilidad y eficiencia.
    - [ ] `apply_bakery_work`: Añadir el cooldown de 5 ticks por lote de pan.

## Economía y Fiscalidad (Tier 3 & 5)
- [ ] Implementar cobro de Diezmo (10%) y margen comercial en `conduct_local_trade`.
- [ ] Crear el sistema de Deuda e Interés en `apply_economic_maintenance`.
- [ ] Implementar el cálculo del Índice de Estabilidad (IS) del Reino.

## Motor de Decisiones
- [ ] Actualizar el árbol de decisión en `src/core/engine.py` para incluir prioridades de Sed (Prio 1) y Estrés (Prio 5).

## Verificación
- [ ] Ejecutar auditoría de supervivencia de 100 días.
- [ ] Validar crecimiento de XP y niveles de Habilidad en el dashboard.
