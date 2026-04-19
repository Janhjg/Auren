## 1. Balance de Suma Cero (Fixing Gold Leaks)

- [ ] 1.1 Modificar `conduct_logistics` en `systems.py` para que las tarifas se resten del Almacén Real (Nodo 0).
- [ ] 1.2 Actualizar `apply_bakery_work` para que el pago mayorista sea `P_p * 0.70` y se reste del Almacén Real.
- [ ] 1.3 Corregir `conduct_local_trade` para asegurar que el diezmo se descuenta antes de pagar al agente.

## 2. Sistema de Auditoría y Logging

- [ ] 2.1 Implementar un método `log_economy_state` en `SimulationManager` para grabar datos en `logs/economy.csv`.
- [ ] 2.2 Configurar el cierre diario (Tick 120) para que ejecute el logger automáticamente.

## 3. Resiliencia Biológica y Crédito Soberano

- [ ] 3.1 Implementar el "Déficit Real": El Almacén Real podrá comprar trigo incluso con oro < 0 (hasta un límite).
- [ ] 3.2 Actualizar `W_res` (Salario de Reserva) para que los agentes cobren siempre al menos `P_p * 1.1` por jornada.

## 4. Validación de Larga Duración

- [ ] 4.1 Ejecutar la simulación durante 2000 ticks en modo headless.
- [ ] 4.2 Analizar los logs para verificar la convergencia de precios y la supervivencia de la población.
