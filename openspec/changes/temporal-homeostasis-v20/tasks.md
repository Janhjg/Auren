## 1. Temporal & Engine Core

- [x] 1.1 Update `SimulationManager` constants to `TICKS_PER_DAY = 550`.
- [x] 1.2 Modify `run_tick` loop to use modulo 550 for daily events (IPR, taxes).
- [x] 1.3 Calibrate the IPR adjustment frequency to once every 550 ticks instead of 30.


## 2. Biological Schedules & Stats

- [x] 2.1 Update `StatManager.apply_vital_decay` to include the Circadian Scheduler logic.
- [x] 2.2 Implement linear stamina regeneration during SLEEP phase (+0.73 per tick).
- [x] 2.3 Adjust hunger and thirst decay rates to match the 550-tick cycle (approx 11x slower than v19 per tick).
- [x] 2.4 Update `apply_biological_status` in `systems.py` to handle the new SLEEP/WORK/TRADE states.


## 3. Advanced Trade Logistics

- [x] 3.1 Refactor `conduct_local_trade` to support bulk atomic transfers of resources.
- [x] 3.2 Implement "Preemptive Acquisition" logic: Agents buy 2-day stock if gold allows.
- [x] 3.3 Ensure the transaction fee and King's royalty handle bulk volumes correctly.


## 4. Economic Homeostasis & Audit

- [x] 4.1 Update the King's 1 gold subsidy frequency to every 550 ticks.
- [x] 4.2 Re-calibrate the Daily Tax collection at tick 540 of each cycle.
- [x] 4.3 Update `run_audit.py` to run for 5500 ticks by default.
- [x] 4.4 Extend the CSV logger to include `metadata.json` and consistent column formatting for Notebooks.
- [x] 4.5 Execute the 5500-tick audit and verify survival.

## 5. Estabilización de Mercado y Telemetría Avanzada (v20.4)

- [x] 5.1 Implementar indicadores de "Stock Total" (Pan/Trigo) incluyendo inventarios y nodos.
- [x] 5.2 Establecer suelos de precios dinámicos (Trigo: 0.12, Pan: 0.40) en el cierre diario.
- [x] 5.3 Reducir límites de acaparamiento (Campesinos: 3, Nobles: 5) para forzar rotación de mercado.
- [x] 5.4 Corregir y mostrar las tasas de flujo (U/t) calculadas sobre el ciclo de 550 ticks.
- [x] 5.5 Simplificar el Dashboard eliminando la columna "Tarea" para mejorar legibilidad.
- [x] 5.6 Realizar auditoría de validación de 10 días con el nuevo balance.

## 6. Realismo Brutal (v20.5)

- [x] 6.1 Recalibrar el oro inicial (Campesino: 5.0, Noble: 30.0, Servicio: 20.0).
- [x] 6.2 Ejecutar auditoría de estrés de 10 días para validar el flujo comercial real.

## 7. Justicia Económica y Tubería Logística (v20.6)

- [ ] 7.1 Intensificar metabolismo: Hambre decay a 0.11 en `agent_stats.py`.
- [ ] 7.2 Reformar Panadería: Eliminar sueldos automáticos; pagar solo por entrega en Nodo 0.
- [ ] 7.3 Circulación Almacenero: Pagar renta diaria del mercado a los Nobles.
- [ ] 7.4 Telemetría: Corregir suelos de precios (T: 0.30, P: 0.50) y registro histórico.
- [x] 7.5 Ajustar IA: Panaderos deben llevar pan al Nodo 0 cuando el Molino está lleno.

## 8. Sistema de Crédito Lombardo e IA de Ocio (v20.7)

- [ ] 8.1 Calibrar metabolismo: Hambre decay a 0.085 en `agent_stats.py`.
- [ ] 8.2 Desregular Trigo: Eliminar suelo artificial en `engine.py`.
- [ ] 8.3 Sistema de Crédito: Implementar préstamos Nobles -> Almacenero y amortización por ventas.
- [ ] 8.4 IA de Ocio: Agentes (Panaderos/Campesinos) se quedan en casa si el stock global es excesivo (>100 Pan / >500 Trigo).
- [x] 8.5 Auditoría de Ciclo Completo de 10 días.

## 9. Equilibrio Macroeconómico y Ahorro (v20.8)

- [ ] 9.1 Calibrar Producción: 10 Trigo -> 12 Pan; Tiempo de horneado 150 ticks.
- [ ] 9.2 Sistema de Ahorro: Limitar compra de pan si inventario >= 2.
- [ ] 9.3 Inyección Real (QE): El Rey compra trigo a campesinos pobres (< 3 oro).
- [ ] 9.4 Calibrar Campesinos: Producción de 1 trigo cada 150 ticks de trabajo.
- [ ] 9.5 Auditoría Final de Homeostasis (v20.8).

## 10. Descentralización Comercial y Auditoría de 100 Días (v21.0)

- [ ] 10.1 Compra Directa: Panaderos compran trigo a Campesinos en Nodo 0.
- [ ] 10.2 Mercado Mayorista: Panaderos venden pan con descuento al Almacenero.
- [ ] 10.3 Renta Proporcional: Nobles cobran 15% de ventas a los Panaderos por el Molino.
- [ ] 10.4 IA de Abastecimiento: Ciclo Panadero Compra -> Horneado -> Entrega.
- [ ] 10.5 QE y UBI Real: El Rey inyecta oro comprando trigo y dando subsidios de hambre (< 1 oro).
- [ ] 10.6 Preparar y ejecutar Auditoría de 100 Días (55,000 ticks).

## 11. Inyección de Capital y Restauración Biológica (v21.1)

- [ ] 11.1 Capital de Arranque: Panaderos (100), Almacenero (50), Campesinos (10 + 5 Pan).
- [ ] 11.2 Restaurar Ciclo Vital: Implementar EAT/DRINK en `engine.py`.
- [ ] 11.3 IA de Abastecimiento: Asegurar ciclo dinámico en Panaderos y Campesinos.
- [ ] 11.4 Crédito Almacenero: Línea de crédito real ilimitada si Oro < 5.
- [ ] 11.5 Ejecutar Gran Auditoría de 100 Días.

## 12. Refuerzo Biológico y Estabilidad Nuclear (v21.2)

- [ ] 12.1 Internalización Vital: Mover lógica de Metabolismo y Alimentación a `engine.py`.
- [ ] 12.2 Estabilidad Monetaria: Refinar UBI Real y Liquidez del Almacenero.
- [ ] 12.3 Ejecución de Auditoría Definitiva de 100 Días.

## 13. El Desafío de los 3 Días (v21.5)

- [ ] 13.1 Inicialización Estricta: 3 Panes para todos. Oro: Panadero (40), Almacenero (25), Campesino (10).
- [ ] 13.2 Mañana de Mercado: IA de abastecimiento si Pan < 3 en Ticks 138-220.
- [ ] 13.3 Liquidez Real: Inyección de 25 oro al Almacenero si Oro < 5.
- [ ] 13.4 Auditoría de Control de 100 Días.

## 14. Simetría Soberana y Equidad Natural (v21.7)

- [ ] 14.1 Purga de Subsidios: Eliminar `ROYAL_STIMULUS` y regalos de pan en `systems.py`.
- [ ] 14.2 Equilibrio de Precios: Calibrar relación Trigo/Pan para asegurar poder adquisitivo.
- [ ] 14.3 Mañana de Mercado: IA de abastecimiento si Pan < 3 en Ticks 138-238.
- [ ] 14.4 Inicialización Estricta: 3 Panes. Oro: Panadero (40), Campesino (10), Almacenero (30).
- [ ] 14.5 Ejecución de Gran Auditoría Soberana (100 Días).

## 15. Equilibrio de Adam Smith - La Mano Invisible (v21.9)

- [ ] 15.1 Oro Circulante: Modificar cálculo de IPR para excluir tesoro real en `engine.py`.
- [ ] 15.2 Sincronización de Ciclo: Asegurar que Panaderos compren Trigo el Día 2.
- [ ] 15.3 Purga de Caridad: Confirmar eliminación total de subsidios en `systems.py`.
- [ ] 15.4 Ejecución de Gran Auditoría Laissez-Faire (100 Días).

## 16. Hiper-Eficiencia Industrial y Sincronía (v22.0)

- [ ] 16.1 Aceleración de Horno: Reducir tiempo de horneado a 40 ticks en `systems.py`.
- [ ] 16.2 Pipeline de Suministro: Stock inicial de 6 panes y 24 trigo para Panaderos.
- [ ] 16.3 Auditoría de Integridad de 100 Días (Soberanía Pura).

## 17. El Gran Interconectado y Escudo Inflacionario (v22.1)

- [ ] 17.1 Sincronía Logística: Ajustar horarios de Panaderos en `engine.py` (Ticks 138-238).
- [ ] 17.2 Escudo Inflacionario: Reducir `alpha` a 0.05 en `market.py`.
- [ ] 17.3 Anclaje de Precios: Basar IPR en stock del Almacenero/Hub en `engine.py`.
- [ ] 17.4 Auditoría de Estabilidad Laissez-Faire (100 Días).

## 18. Purga Selectiva y Propiedad Industrial (v23.1)

- [ ] 18.1 Purga Estratégica: Eliminar Nodos 5, 35, 36. Mantener Residencias (6-34) en `generator.py`.
- [ ] 18.2 Reclamación de Propiedad: Eliminar desvío de pan al Molino en `systems.py`.
- [ ] 18.3 Auditoría Forense de 100 Días (Soberanía Pura).

## 19. La Jerarquía Gremial y Turnos Escalonados (v24.2)

- [ ] 19.1 Especialización Gremial: Exclusividad Almacenero (Retail) y Panadero (Mayorista) en `systems.py`.
- [ ] 19.2 Capital de Giro: Oro inicial Almacenero (60.0) en `engine.py`.
- [ ] 19.3 Sincronía Circadiana: Turnos A/B y Alborada de Panaderos (Tick 80) en `engine.py`.
- [ ] 19.4 Gran Auditoría de Supervivencia Económica (100 Días).

## 20. Protocolo de Grano Directo e Impulso Industrial (v25.1)

- [ ] 20.1 Comercio Directo: Habilitar Panadero -> Campesino (Trigo) en `systems.py`.
- [ ] 20.2 Velocidad Industrial: Cosecha (80), Horneado (30) en `systems.py`.
- [ ] 20.3 Capital e Inventario Inicial: Panadero (60 oro, 15 pan, 40 trigo) en `engine.py`.
- [ ] 20.4 Auditoría de Gran Escala (100 Días).

## 21. Doble Turno Industrial (v25.2)

- [ ] 21.1 Turnos de Suministro: Panadero 1 (Mañana) y Panadero 2 (Tarde) en `engine.py`.
- [ ] 21.2 Escalado de Producción: Lotes de 8-15 panes en `systems.py`.
- [ ] 21.3 Capacidad de Acopio: Aumentar reserva de Panaderos a 100 trigo en `systems.py`.
- [ ] 21.4 Auditoría de Estabilidad Final (100 Días).

## 22. El Almacenero Profesional y Salto de Rendimiento (v25.3)

- [ ] 22.1 Jornada Completa: Hub 138-500 para Almacenero en `engine.py`.
- [ ] 22.2 Rendimiento Industrial: 10 Trigo -> 18 Pan en `systems.py`.
- [ ] 22.3 Auditoría de Homeostasis Permanente (100 Días).

## 23. El Balance Contable y Equilibrio de Producción (v26.1)

- [ ] 23.1 Desaceleración Productiva: Tiempo de horneado (240) en `systems.py`.
- [ ] 23.2 Amortización Minorista: Deuda basada en el margen de beneficio en `systems.py`.
- [ ] 23.3 Disciplina Crediticia: Bloqueo de QE/Préstamos si hay deuda > 0 en `systems.py`.
- [ ] 23.4 Reserva Estratégica: Lote de 4 panes en `systems.py`.
- [ ] 23.5 Auditoría de Estabilidad Contable (100 Días).

## 24. El Mercado Unificado y Simplicidad Estructural (v27.0)

- [ ] 24.1 Unificación Circadiana: Eliminar turnos A/B y volver a horario único en `engine.py`.
- [ ] 24.2 Suministro de Arranque: Panaderos inician con 30 panes cada uno en `engine.py`.
- [ ] 24.3 Auditoría de Simplicidad Soberana (100 Días).

## 25. El Equilibrio Perfecto y Calibración Final (v28.1)

- [ ] 25.1 Estado Vital Máximo: Hambre y Stamina al 100.0 en `engine.py`.
- [ ] 25.2 Despesa de Mantenimiento: Inicio con 3 panes y límite de compra 3 en `engine.py` y `systems.py`.
- [ ] 25.3 Auditoría de Homeostasis Absoluta (100 Días).

## 26. Margen de Seguridad Industrual (v28.2)

- [ ] 26.1 Calibración Industrial: Tiempo de horneado (160) en `systems.py`.
- [ ] 26.2 Semilla de Suministro: Panaderos inician con 40 panes cada uno y 40 trigo en `engine.py`.
- [ ] 26.3 Auditoría de Homeostasis Garantizada (100 Días).

## 27. El Pan Estándar y Biología de Precisión (v28.3)

- [ ] 27.1 Ajuste Metabólico: Decaimiento (0.109) y Nutrición (+60) en `engine.py`.
- [ ] 27.2 Umbral de Mantenimiento: Comida al < 40% en `engine.py` y `systems.py`.
- [ ] 27.3 Auditoría de Homeostasis de Precisión (100 Días).

## 28. Economía de Margen y Purga Fiscal (v29.0)

- [x] 28.1 Purga Fiscal Total: Eliminar impuestos por tick y rentas periódicas en `systems.py`.
- [x] 28.2 Calibración de Margen (20%): Actualizar precios mayoristas y retail en `systems.py`.
- [x] 28.3 Reparto de Beneficio: Implementar deducciones sobre el margen en `systems.py`.
- [x] 28.4 Auditoría de Consistencia Fiscal (100 Días).

## 29. Recompra Soberana y Reservas Estratégicas (v29.1)

- [x] 29.1 Ciclo de Reserva Real: Implementar compra de excedentes por el Rey y Nobles en `systems.py`.
- [x] 29.2 Auditoría de Homeostasis Circular (100 Días).

## 30. Recalibración de Estabilidad Nacional (v29.2)

- [x] 30.1 Telemetría Veraz: Vincular el IPR al Tesoro Real en `systems.py`.
- [x] 30.2 Auditoría de Superviviencia Definitiva (100 Días).

## 31. Resiliencia Biológica y Estado Inicial Perfecto (v29.3)

- [x] 31.1 Buffer de Inanición: Ajustar daño a 0.09 HP/tick en `engine.py`.
- [x] 31.2 Arranque Perfecto: Inicializar agentes al 100% (Moral, Necesidades) en `engine.py`.
- [x] 31.3 Auditoría de Estabilidad Perpetua (100 Días).
- [ ] 31.4 Preparación para Prueba de Usuario: Actualizar `scratch/run_audit.py`.

## 32. Reforma de Jerarquía Feudal y Cuentas Claras (v30.1)

- [x] 32.1 Bolsillos Separados: Implementada base de `oro_negocio` y `bread_negocio` en `engine.py`.
- [x] 32.2 Impuesto Piramidal: Implementar tributos vinculados (Campesino->Noble, Noble->Rey) en `systems.py`.
- [x] 32.3 Consumo de Productor: Asegurar que Panaderos/Campesinos no compren lo que ellos mismos producen.
- [ ] 32.4 Auditoría de Homeostasis Jerárquica (100 Días).

- [x] 33.1 Tasa Dinámica: Implementar `tasa_noble_rey` variable (20% vs 50%) en `systems.py`.
- [ ] 33.2 Auditoría de Estabilización Real (100 Días).

## 34. Doble Contabilidad Industrial y Mercado Real (v30.3)

- [ ] 34.1 Cuentas Industriales (Panaderos): Implementar `oro_negocio`, `trigo_negocio` y `pan_negocio` en `engine.py` y `systems.py`.
- [ ] 34.2 Mercado de Emergencia Soberana: Implementar venta directa del Rey (100% libre de impuestos) si el Almacenero está vacío en `systems.py`.
- [ ] 34.3 Protocolo de Pre-pago Industrial: Asegurar que el capital de negocio fluya sin bloqueos personales ante la compra de insumos.
- [ ] 34.4 Auditoría de Homeostasis de Doble Cuenta (100 Días).
