## 1. Fundamentación Matemática de la Inflación

- [ ] 1.1 Implementar la fórmula de inflación logística en `math_systems.py`.
- [ ] 1.2 Crear función `calculate_local_price(node_id)` que evalúe la relación Oferta/Demanda.
- [ ] 1.3 Validar que el precio base se ajusta dinámicamente según la escasez de trigo y pan.

## 2. Implementación de Economía Circular

- [ ] 2.1 Modificar `execute_trade` en `systems.py` para permitir la compra de Trigo por parte de los Panaderos.
- [ ] 2.2 Asegurar que los Campesinos reciban oro y lo utilicen para su propia alimentación.
- [ ] 2.3 Implementar el "Coste de Vida" básico (pequeño gasto de oro por tick para evitar acumulación infinita).

## 3. Válvulas de Seguridad y Equilibrio

- [ ] 3.1 Implementar `apply_foreign_merchant_safety_valve` en `systems.py`.
- [ ] 3.2 Establecer umbrales de intervención (ej: Precio Pan > 15 Oro).
- [ ] 3.3 Integrar el ciclo inflacionario en el `run_tick` global.

## 4. Visualización y QA Macroeconómico

- [ ] 4.1 Añadir indicador de "Tasa de Inflación" al Dashboard.
- [ ] 4.2 Verificar que el oro fluye de los Panaderos a los Campesinos de forma constante.
- [ ] 4.3 Test de 200 ticks: Confirmar que la economía no colapsa en "hiperinflación" infinita.
