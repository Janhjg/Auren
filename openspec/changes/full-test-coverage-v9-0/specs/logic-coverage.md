# Spec: Logic Coverage Verification

## Requirements

- Debe existir al menos un caso de prueba para cada una de las 41 funciones y métodos identificados por el analizador AST.
- Las pruebas deben cubrir:
  - Inicialización de Agentes.
  - Cálculo de propiedades (wheat, bread, consumption).
  - Ciclo de pensamiento (`think`) y transiciones de estado.
  - Sistemas de auditoría económica (pago de deudas, impuestos).
  - Endpoints del servidor de monitoreo (utilizando mocks para SocketIO).
  - Operaciones de navegación Euclidean.

---

# Spec: Deterministic Navigation Testing

## Requirements

- `get_distance` debe devolver el valor exacto basado en el teorema de Pitágoras.
- `move_towards` debe garantizar que el agente llegue exactamente al destino si la distancia es menor o igual a la velocidad (`SPEED`).
- `get_travel_time` debe ser consistente con la fórmula `distancia / velocidad`.

---

# Spec: Industrial Audit Validation

## Requirements

- El `EconomySystem` debe validar que la deuda de los industriales se reduzca correctamente durante la auditoría de medianoche.
- Los impuestos (King Tax y Noble Tax) deben restarse del excedente operativo de los industriales.
- El saldo total de oro en el sistema (`rey.wealth + todos_agentes.wealth`) debe ser rastreable para detectar fugas o creación de "dinero mágico".
