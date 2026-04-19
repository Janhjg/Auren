- [x] 1.1 Crear `src/core/market.py` e implementar la clase `Market` con la Dinámica de Walras.
- [x] 1.2 Integrar los objetos de mercado y los acumuladores de oferta/demanda en `SimulationManager`.
- [x] 1.3 Inicializar los precios de equilibrio base según la calibración del Tratado v2.0.

## 2. Motor de Precios y Salarios Emergentes

- [x] 2.1 Refactorizar `regenerate_wheat` para que los campesinos vendan excedente a precio de mercado.
- [x] 2.2 Implementar el Salario de Reserva indexado al precio del pan en `systems.py`.
- [x] 2.3 Modificar `conduct_local_trade` para que las transacciones usen precios dinámicos y registren demanda.

## 3. Ciclo de Cierre Diario y Estabilización

- [x] 3.1 Implementar la lógica de "Cierre Diario" en `engine.py` (cada 120 ticks) para actualizar precios globales.
- [x] 3.2 Implementar el Índice de Precios del Reino (IPR) y las intervenciones del Rey (reservas estratégicas).
- [x] 3.3 Sustituir el mecanismo de `State Payroll` por transacciones de mercado puro.

## 4. Telemetría y Validación

- [x] 4.1 Actualizar el Dashboard Panorámico para mostrar los precios actuales y el estado de la Tesorería Real.
- [ ] 4.2 Realizar una prueba de estrés de 5 días (600 ticks) para verificar la convergencia de precios.
