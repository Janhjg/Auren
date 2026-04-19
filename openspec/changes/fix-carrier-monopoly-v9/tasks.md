## 1. Músculo Productivo
- [x] 1.1 Aumentar la tasa de crecimiento del campesino a `0.3 * eff` en `systems.py` (regenerate_wheat).
- [x] 1.2 Ajustar el piso de precio campesino (`p_wheat_min`) a `p_pan * 0.40` para evitar imprimir oro ilimitado.

## 2. Equilibrio Transportista
- [x] 2.1 Modificar la tarifa logística para tener un techo proporcional más alto (`max(cargo_value * 0.15, market_pan.P * 0.30)`), escalando adecuadamente sin imprimir demasiado, garantizando que alcancen a cobrar por sus viajes más rápidos.

## 3. Validación y Ajuste Noble
- [x] 3.1 Revisar que la lógica Noble se mantenga en 1% y no genere quiebra en el "Treasury" (Almacén).
- [x] 3.2 Ejecutar `run_audit.py` y confirmar que no hay muertes y el tesoro no es negativo.
