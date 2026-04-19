## Why

El modelo económico actual utiliza los nodos del mapa (específicamente el Nodo 0 "Almacén Real") como depósitos de oro abstractos similares a un banco central invisible. El cliente solicita que el sistema sea 100% físico y determinista, donde todo el oro resida exclusivamente en el inventario de los agentes. Esto elimina la creación o destrucción "mágica" de moneda y asegura una conservación material estricta.

## What Changes

- **Limpieza de Nodos**: Se eliminará el oro inicial de todos los nodos del escenario en `generator.py`.
- **Soberanía del Rey**: El agente `Rey` será el único poseedor inicial del tesoro real (3000 piezas).
- **Flujo Directo**: Se refactorizarán los sistemas de comercio local y panadería para que los pagos y cobros se realicen entre agentes (Campesino <-> Rey, Rey <-> Panadero), eliminando el intermediario abstracto del Nodo 0.
- **Conservación de Riqueza**: Se eliminará el gasto real destructivo en el mantenimiento para que la masa monetaria sea constante.

## Capabilities

### New Capabilities
- `physical-gold-ledger`: Sistema de contabilidad donde el oro solo puede existir en inventarios de agentes vivos o en tránsito explícito entre ellos.

### Modified Capabilities
- `economic-loop-v11`: Los sistemas de tributo y pago asalariado ahora dependen de la liquidez del agente Soberano.

## Impact

- `src/world/generator.py`: Modificación de las condiciones iniciales del reino.
- `src/core/engine.py`: Re-inicialización del patrimonio del Rey.
- `src/core/systems.py`: Re-cableado de `conduct_local_trade`, `apply_bakery_work` y `apply_economic_maintenance`.
