## 1. Persistencia de Métricas

- [x] 1.1 Modificar `Game/systems/metrics.py`: Implementar método `save_to_file` para exportación JSON.

## 2. Implementación del Stress Test

- [x] 2.1 Crear `tests/stress_test_100.py`: Script para ejecución de 100 días (55,000 ticks).
- [x] 2.2 Configurar registro de snapshots diarios (Población, Oro, Precios).

## 3. Ejecución y Validación

- [x] 3.1 Ejecutar `python tests/stress_test_100.py`.
- [x] 3.2 Analizar el archivo log generado y verificar supervivencia del 100% de los días.
- [x] 3.3 Confirmar estacionariedad de la masa monetaria.
