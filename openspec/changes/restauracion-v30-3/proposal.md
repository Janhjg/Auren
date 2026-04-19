## Why

La simulación "Auren" ha sufrido una degradación sistémica tras múltiples intentos de "limpieza" y refactorización que eliminaron la lógica de homeostasis estable alcanzada en la versión v30.3. Actualmente, el sistema presenta fallos de supervivencia (20/25 vivos), inestabilidad en el Dashboard y una ruptura del ciclo comercial triangular. Esta restauración es imperativa para recuperar el estado de salud nacional de 25/25 ciudadanos y un IPR estable de 1.000.

## What Changes

- **Restauración de Sistemas**: Volver a la lógica de comercio triangular original (Campesino -> Almacenero -> Panadero -> Almacenero -> Pueblo).
- **Contabilidad Dual**: Reapertura de las cuentas de negocio (`oro_negocio`, `trigo_almacen`, `pan_almacen`) para Panaderos y Almaceneros.
- **Refuerzo de Supervivencia**: Implementación de la tasa de daño por hambre de 0.09 HP/tick (margen de 2 días) y el límite de 5 panes por ciudadano.
- **Dashboard Homeostasis**: Recuperación de la visualización detallada de biometría (HP/H/S/E) y estados de inventario industrial.

## Capabilities

### Modified Capabilities
- `economia`: Restauración de las reglas de transferencia atómica y jerarquía fiscal v30.3.
- `motor_matematico`: Calibración de las tasas metabólicas y de descubrimiento de precios para asegurar Homeostasis.

## Impact

Este cambio es de alto impacto ya que sobrescribirá las versiones actuales de `src/core/systems.py`, `src/core/engine.py` y `src/ui/dashboard.py`. Se recomienda la eliminación definitiva de cualquier código de "limpieza" remanente para evitar conflictos de lógica.
