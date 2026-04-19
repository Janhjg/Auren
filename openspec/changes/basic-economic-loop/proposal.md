## Why

Actualmente, el pan aparece de forma semiprocemidiental en los nodos. Para lograr el realismo sistémico deseado por el Arquitecto, debemos implementar una cadena de suministros donde los agentes dependan unos de otros. Esto crea conflictos orgánicos por la escasez y justifica el movimiento de los agentes por el mapa.

## What Changes

- **Cadena de Recursos**: Se introducen los recursos `trigo` (materia prima) y `oro` (medio de cambio).
- **Roles Especializados**: 
    - **Campesinos**: Cosechan trigo en nodos rurales.
    - **Panaderos**: Transforman trigo en pan en zonas con infraestructura.
    - **Comerciantes**: Distribuyen el pan y recolectan oro.
- **Intercambio Directo**: Los agentes podrán transferir recursos si están en el mismo nodo para completar la cadena.

## Capabilities

### New Capabilities
- `production-chain-wheat-bread`: Lógica de transformación de materias primas en productos de consumo.
- `inventory-management-v2`: Gestión extendida de inventarios (trigo, pan, oro).
- `economic-exchange`: Flujo de recursos y capital entre agentes especializados.

### Modified Capabilities
- `node-ecology`: Los nodos ahora producen trigo de forma natural en lugar de pan.
- `agent-instinct`: Los agentes ahora buscan recursos intermedios (el panadero busca trigo, el comerciante busca pan).

## Impact

Modifica `src/world/generator.py` (nodos), `src/core/engine.py` (inventarios y roles) y `src/core/systems.py` (lógica de producción).
