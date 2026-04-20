## Why

Es necesario validar la estabilidad a largo plazo (homeostasis) del sistema económico y vital de Auren para asegurar que las reglas de mercado, el sistema de deuda y el metabolismo de los agentes no colapsen tras periodos prolongados. 

## What Changes

- **Auditoría de Estrés**: Implementación de un script para ejecutar 100 días de simulación sin intervención manual.
- **Registro de Telemetría**: Capacidad de volcar la historia completa de la simulación a un archivo JSON para análisis post-mortem.
- **Validación de Conservación**: Verificación de que la masa monetaria total se mantiene constante (sin fugas ni creación de dinero no rastreado).

## Capabilities

### New Capabilities
- `long-term-survival-audit`: Validación de supervivencia y estabilidad económica en ventanas de 100 días.
- `telemetry-persistence`: Persistencia de métricas de simulación en archivos externos.

## Impact

- `Game/systems/metrics.py`: Modificación para permitir exportar datos.
- `tests/stress_test_100.py`: Nuevo script de utilidad.
