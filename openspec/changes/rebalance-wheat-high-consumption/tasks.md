## 1. Calibración de Constantes

- [x] 1.1 Cambiar `TRIGO_PER_PAN` de `2.0` a `8.0` en `Game/data/constants.py`
- [x] 1.2 Actualizar `RETAIL_PRICE_PAN` a `115.0` (Ajustado para cubrir el nuevo coste de inputs)
- [x] 1.3 Actualizar `WHOLESALE_PRICE_PAN` a `95.0` (Mantenimiento de margen de panadero)
- [x] 1.4 Asegurar que `BASE_PRICE_TRIGO` sea `8.0` y `WHEAT_PER_FARMER_DAY` sea `15.0`

## 2. Refinamiento de Lógica de Lonja (B2B)

- [x] 2.1 En `Game/systems/economy.py`, refinar `handle_b2b_trade` para asegurar que el incremento de `p_idx` ocurre **siempre**, incluso si una transacción falla por falta de espacio, forzando la alternancia inmediata.
- [x] 2.2 Verificar que ningún campesino venda más de la capacidad disponible de un panadero sin antes haber rotado al siguiente.

## 3. Verificación de Homeostasis

- [x] 3.1 Ejecutar `tests/stress_test_100.py` y verificar supervivencia alta.
- [x] 3.2 Confirmar que el stock global de trigo se mantiene estable sin acumulación infinita (el consumo de 35*8 debe limpiar la producción de 19*15).
- [x] 3.3 Validar que el campesino termina el día con riqueza personal positiva tras su ración de 115M.
