# Tareas: Rigor Económico v6.0

## Fase 1: Integridad Monetaria
- [x] Localizar e identificar al agente `REY` en el bucle principal de `EconomySystem.update()`.
- [x] Corregir la llamada a `issue_loan` pasando el objeto `rei` para asegurar la deducción del Tesoro.
- [x] Verificar que no existan otras llamadas a `issue_loan` sin el argumento `rei`.

## Fase 2: Reparto Equitativo (Lonja)
- [x] Refactorizar `handle_b2b_trade` en `EconomySystem.py`.
- [x] Implementar el ciclo `for` rotativo (Round-Robin) entre panaderos para la compra de trigo.
- [x] Asegurar que cada transacción de trigo aplique correctamente los tributos reales y nobles.

## Fase 3: Auditoría y Cierre
- [ ] Actualizar `audit_deaths.py` para calcular el `Total_Gold` del sistema en cada tick.
- [ ] Ejecutar simulación de 7 días y confirmar que `Total_Gold` permanece constante.
- [ ] Confirmar que la industria del pan no colapsa tras cerrar la impresión de dinero mágico.
