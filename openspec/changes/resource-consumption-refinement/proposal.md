## Why

La supervivencia en Auren es actualmente un contador pasivo que castiga a los agentes por existir. Para que la simulación sea sistémica y estalle la narrativa emergente, el hambre debe estar vinculada a la posesión física de recursos. Los agentes no deben morir simplemente por el paso del tiempo, sino por la incapacidad de obtener sustento en un mundo con recursos finitos.

## What Changes

- Introducción del componente `Inventory` para todos los agentes.
- Definición de `Recursos` (Pan) como un objeto coleccionable.
- Los Nodos del mapa ahora contienen un stock de recursos (`Resources` component).
- La lógica de hambre ahora dispara eventos de alimentación: si el hambre baja de un umbral, el agente consume pan de su inventario.
- Los agentes pueden recolectar pan de los nodos si su inventario está bajo.

## Capabilities

### New Capabilities
- `agent-inventory-system`: Gestión de items (Pan) vinculada al ID del agente.
- `node-resource-management`: Capacidad de los nodos para spawnear, almacenar y ser saqueados de recursos.
- `feeding-behavior-logic`: Decisión automática de consumo basada en estados fisiológicos.

## Impact

- **Systems**: Refactorización profunda de `apply_hunger_decay`.
- **World**: Actualización de `world_state.json` para incluir stocks iniciales en nodos.
- **Dashboard**: Nuevas columnas para visualizar el inventario de pan de los agentes.
