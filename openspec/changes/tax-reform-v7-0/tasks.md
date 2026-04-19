# Tareas: Reforma Fiscal v7.0

## Fase 1: Abolición de Tasas al Bruto
- [x] Eliminar deducciones de impuestos (`tax_king`, `tax_noble`) en `handle_b2b_trade` de `EconomySystem.py`.
- [x] Eliminar deducciones de impuestos en `on_trade_request` (SELL_BREAD) en `EconomySystem.py`.

## Fase 2: Auditoría y Repago
- [x] Refactorizar `perform_midnight_audit` para priorizar el repago de deuda con `p_interest`.
- [x] Implementar el cálculo de "Beneficio Neto" (Profit over OperativeFloat).
- [x] Aplicar los tributos reales y nobles exclusivamente sobre el Beneficio Neto.

## Fase 3: Validación
- [ ] Verificar en `audit_deaths.py` que el Rey recupera oro a través de los intereses.
- [ ] Confirmar que el Almacenero mantiene un saldo positivo y creciente tras el pago de impuestos.
- [ ] Comprobar que la tasa de interés dinámica reacciona correctamente a los niveles de deuda.
