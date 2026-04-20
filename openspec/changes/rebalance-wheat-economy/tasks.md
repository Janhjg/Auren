## 1. Actualización de Constantes y Precios

- [ ] 1.1 Cambiar `WHEAT_PER_FARMER_DAY` de `15.0` a `3.7` en `Game/data/constants.py`
- [ ] 1.2 Cambiar `BASE_PRICE_TRIGO` de `8.0` a `25.0`
- [ ] 1.3 Cambiar `RETAIL_PRICE_PAN` de `99.0` a `90.0`
- [ ] 1.4 Cambiar `WHOLESALE_PRICE_PAN` de `81.0` a `74.0`

## 2. Refinamiento de la Lonja B2B

- [ ] 2.1 Asegurar que `self.b2b_p_idx` en `EconomySystem.handle_b2b_trade` se incremente después de cada transacción de lote (ya está implementado pero requiere verificación de lógica de flujo para asegurar alternancia máxima)
- [ ] 2.2 Verificar que el umbral de venta del campesino en `agent.py` siga en `10.0` para mayor frecuencia de visitas a la panadería.

## 3. Verificación y Homeostasis

- [ ] 3.1 Ejecutar `tests/stress_test_100.py` y verificar supervivencia > 20/25.
- [ ] 3.2 Analizar `logs/stress_test_100_result.json` para confirmar que el stock de trigo global no excede las 500 unidades y se mantiene equilibrado.
- [ ] 3.3 Confirmar estabilidad de la masa monetaria real (22,396 M) en el reporte final.
