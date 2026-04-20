## 1. Constantes y Configuración

- [x] 1.1 Añadir `MAX_WHEAT_STOCK = 70` en `Game/data/constants.py` (cota de bodega por Panadero)
- [x] 1.2 Corregir `self.hunger = 80.0` para todos los gremios en `Agent.__init__` (eliminar bypass de `500.0` para REY)

## 2. Round-Robin Persistente (EconomySystem)

- [x] 2.1 Añadir `self.b2b_p_idx = 0` al `__init__` de `EconomySystem` como estado de sesión persistente
- [x] 2.2 Reemplazar la variable local `p_idx = 0` en `handle_b2b_trade` por `self.b2b_p_idx`
- [x] 2.3 Añadir reset de `self.b2b_p_idx = 0` al inicio de `perform_midnight_audit` para reiniciar la rotación cada nuevo día

## 3. Límite de Inventario en la Lonja B2B

- [x] 3.1 En el bloque de préstamos soberanos del `update()` (tick 250-330): condicionar `issue_loan()` a `len(p.investment_wheat) < MAX_WHEAT_STOCK`
- [x] 3.2 En `handle_b2b_trade()`, añadir `room = max(0, MAX_WHEAT_STOCK - len(p.investment_wheat))` al cálculo de `batch_size`
- [x] 3.3 Actualizar fórmula de `batch_size` a: `min(c.total_wheat, batch_limit, can_afford, room)` para que ninguna transacción supere la capacidad restante del Panadero
- [x] 3.4 En el bloque de préstamos dentro de `handle_b2b_trade()`: añadir la misma guardia `len(p.investment_wheat) < MAX_WHEAT_STOCK` antes de llamar a `issue_loan()`

## 4. Verificación

- [ ] 4.1 Ejecutar `tests/stress_test_100.py` y confirmar 24+/25 agentes vivos al día 100
- [ ] 4.2 Verificar en `logs/stress_test_100_result.json` que la columna `price_pan` no excede el precio techo (~180 M) a lo largo de los 100 días
- [ ] 4.3 Verificar con `scratch/analyze_stress.py` que el stock de trigo a medianoche se mantiene estable (oscila ≤70 entre días, no crece indefinidamente)
