# Diseño Técnico: Reforma Fiscal v7.0

## 1. Desmantelamiento de Tasas Gross
Se modificarán los siguientes handlers para eliminar las deducciones automáticas:
- `handle_b2b_trade`: El campesino recibirá el 100% del pago acordado.
- `on_trade_request (SELL_BREAD)`: El panadero recibirá el 100% del pago mayorista.

## 2. Secuencia de Auditoría Nocturna (Integración Dinámica)
La función `perform_midnight_audit` se refactorizará siguiendo este orden imperativo:

### Fase A: Repago de Deuda (Prioridad 1)
- Utilizar la variable `self.p_interest` (Banca Central Dinámica).
- Calcular `total_due = agent.debt * (1 + self.p_interest)`.
- El agente paga todo lo posible manteniendo un `operative_float` de 100.0.

### Fase B: Cálculo del Beneficio Neto
- `Benefit = agent.wealth - 100.0 (Float)`.
- Si `Benefit > 0`, este es el Margen Imponible.

### Fase C: Impuesto sobre Beneficio
- `Tribute_King = Benefit * 0.05`.
- `Tribute_Noble = Benefit * 0.10`.
- El agente paga estos tributos solo si su capital sobrante lo permite.

## 3. Actualización de Interés
Se mantendrá la fórmula Walrasiana al final de la auditoría para ajustar `self.p_interest` según la salud crediticia global del Reino.
