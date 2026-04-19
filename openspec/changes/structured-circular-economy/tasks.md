## 1. Reurbanización Geográfica

- [ ] 1.1 Modificar `generator.py` para incluir la función `generate_structured_realm` (Mapa No Aleatorio).
- [ ] 1.2 Establecer IDs fijos: Capital(0), Campos(1-3), Molino(4), Mercado(5).
- [ ] 1.3 Eliminar la generación de nodos genéricos sobrantes.

## 2. Implementación de Cadena Logística

- [ ] 2.1 Crear el rol `Transportista` con estados de carga ("VACÍO", "CARGADO").
- [ ] 2.2 Implementar `apply_transport_logic` en `systems.py` para movimiento entre silos y molinos.
- [ ] 2.3 Refinar `conduct_trade` para que el Mercado sea el único punto de venta minorista legítimo.

## 3. Dinámica de Salarios (Economía Circular v3)

- [ ] 3.1 Implementar sistema de "Empleo": Los agentes reciben oro al entregar recursos en los nodos de destino.
- [ ] 3.2 Ajustar el metabolismo para ralentizar la muerte por hambre si el agente está trabajando activamente.
- [ ] 3.3 Integrar el ciclo de vida: Trabajo -> Salario -> Mercado -> Comida.

## 4. Visualización y Rigor de Rol

- [ ] 4.1 Actualizar Dashboard para mostrar el estado de la Cadena de Suministro (Silos, Cargas).
- [ ] 4.2 Bloquear movimientos fuera del itinerario de rol (Campesinos en campos, etc.).
- [ ] 4.3 Validación de 100 ticks sin defunciones masivas.
