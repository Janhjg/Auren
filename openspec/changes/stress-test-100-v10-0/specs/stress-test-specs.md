# Spec: Long-term Survival Audit

## Requirements
- El sistema debe ser capaz de ejecutar 100 días (55,000 ticks) sin interrupciones.
- Debe registrarse el estado diario de todos los agentes.
- La masa monetaria total (`gold_total`) debe ser validada al final de cada día para asegurar su conservación ($V_{final} = V_{inicial} \pm \epsilon$).

# Spec: Telemetry Persistence

## Requirements
- El `MetricsSystem` debe poseer un método `save_to_json(filename)` que serialize la lista `history`.
- Los datos deben guardarse con precisión de dos decimales para valores financieros.
