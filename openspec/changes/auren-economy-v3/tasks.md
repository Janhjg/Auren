## 1. Demografía y Catastro v3.0

- [ ] 1.1 Actualizar `world_state.json` con las coordenadas exactas de las 25 casas y asignación de 19 campesinos por campo.
- [ ] 1.2 Configurarlos perfiles iniciales con 10M de oro inicial y stocks de seguridad (3 panes, 8L agua).

## 2. Motor Temporal y Ciclo Circadiano

- [ ] 2.1 Implementar el `CircadianScheduler` en `engine.py` para gestionar los 550 ticks/día.
- [ ] 2.2 Sincronizar el drenaje metabólico (hambre, sed, energía) a tasas por tick calculadas para la v3.0.
- [ ] 2.3 Crear disparadores de fase para restringir el comportamiento (Bloque matutino T=46-92, Trabajo T=92-250, B2B T=250-275, Horneado T=300-413).

## 3. Economía Circular y Comercio Feudal

- [ ] 3.1 Unificar el sistema de contabilidad a "Monedas (M)" en `ledger.py` o similar.
- [ ] 3.2 Implementar el flujo de comercio triangular con el impuesto del 20% de trigo para los nobles.
- [ ] 3.3 Desarrollar el margen de beneficio retail del Almacenero con el 10% de impuesto real.
- [ ] 3.4 Implementar el mecanismo Walrasiano de ajuste de precios basado en oferta y demanda.

## 4. Logística y Navegación

- [ ] 4.1 Actualizar el motor de movimiento para usar distancias euclidianas exactas y velocidad 2.5 u/t.
- [ ] 4.2 Validar que el "Radio de Hub" (1.5u) permita transacciones instantáneas en el centro.

## 5. Telemetría y Validación

- [ ] 5.1 Adaptar el Dashboard UI para reflejar los nuevos precios en M y el reloj circadiano.
- [ ] 5.2 Realizar auditoría forense de 100 días para certificar la supervivencia 25/25 bajo el nuevo régimen.
