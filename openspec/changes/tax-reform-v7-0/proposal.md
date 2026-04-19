# Propuesta: Reforma Fiscal v7.0

## Problema
El sistema actual asfixia a los industriales al cobrar impuestos (5% Rey, 10% Nobles) sobre el total de la transacción. Si el margen de beneficio es pequeño, el impuesto supera la ganancia, llevando a la bancarrota técnica.

## Solución: Impuesto al Beneficio Neto
1. **Abolición de Tasas al Bruto**: Se eliminan las deducciones fiscales en `handle_b2b_trade` y `on_trade_request`.
2. **Prioridad Real**: A medianoche, los agentes devuelven primero sus préstamos más el interés dinámico calculado por la Banca Central de Auren.
3. **Gravamen Justo**: El beneficio neto se define como $Margen = RiquezaActual - (Deuda + Intereses + FloatOperativo)$. Los impuestos solo se aplican sobre este Margen.

## Impacto
Sostenibilidad total de la industria, fomento del crédito real y crecimiento orgánico de la masa monetaria en manos de los ciudadanos que producen.
