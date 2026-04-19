## Why

El sistema de zonas aleatorias está causando el desacoplamiento de la oferta y la demanda, llevando a la hambruna masiva de los agentes. La economía actual carece de una infraestructura logística real y de incentivos de capital (oro) que circulen de forma efectiva. Necesitamos una geografía estructurada y roles logísticos (Transportistas) para asegurar que el trigo llegue al molino y el pan al mercado.

## What Changes

- **Geografía Determinista**: Se reemplazan las zonas aleatorias por una infraestructura fija:
    - **3 Campos de Trigo**: Nodos de producción primaria.
    - **1 Molino**: Único nodo de procesamiento de harina/pan.
    - **1 Almacén Central**: Gestión de stocks de reserva.
    - **1 Mercado**: Único punto de venta minorista al resto de agentes.
- **Rol de Transportista**: Agentes especializados en el movimiento de recursos entre infraestructuras.
- **Economía Circular de Salarios**: Introducción de un sistema de pagos por trabajo (salarios) que dinamice la circulación del oro.
- **Logística de Suministro**: Los agentes no solo "venden", sino que los transportistas "abastecen" el mercado.

## Capabilities

### New Capabilities
- `logistical-supply-chain`: Movimiento orquestado de recursos entre nodos productivos y comerciales.
- `specialized-infrastructure-nodes`: Nodos con funciones lógicas exclusivas (Molino, Almacén, Mercado).
- `dynamic-wage-system`: Circulación de oro basada en empleo y producción.

### Modified Capabilities
- `world-generation`: Pasará de ser aleatorio a seguir un esquema rígido de "Reino Estructurado".

## Impact

Modifica radicalmente `src/world/generator.py` (nodos determinados) y `src/core/systems.py` (logística de transporte). Requiere ajustes en `engine.py` para la distribución de nuevos roles.
