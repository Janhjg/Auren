## Context

La aleatoriedad geográfica actual está rompiendo el flujo de recursos. Los agentes mueren porque el "Trade de Proximidad" depende del azar y los roles están dispersos. El Arquitecto solicita una geografía estructurada para garantizar el determinismo económico y la supervivencia masiva.

## Goals / Non-Goals

**Goals:**
- Implementar una geografía fija: 3 Campos de Trigo, 1 Molino, 1 Almacén, 1 Mercado.
- Introducir el rol de **Transportista** para mover trigo al molino y pan al mercado.
- Establecer un sistema de **Salarios** (Oro por Trabajo) en lugar de solo compraventa.
- Lograr una estabilidad poblacional de al menos 100 ticks sin colapso.

**Non-Goals:**
- No se implementará detección de obstáculos o colisiones complejas.
- El almacén no cobrará alquiler por ahora.

## Decisions

- **Estructura del Grafo**: Se generará un mapa en "estrella" o "hub-and-spoke" donde el Almacén/Capital es el centro, conectado a los Campos, Molino y Mercado.
- **Lógica de Logística**:
    - **Transportista de Trigo**: Viaja a Campos $\rightarrow$ Carga $\rightarrow$ Viaja a Molino $\rightarrow$ Descarga. Recibe salario del Molino.
    - **Transportista de Pan**: Viaja a Molino $\rightarrow$ Carga $\rightarrow$ Viaja a Mercado $\rightarrow$ Descarga. Recibe salario del Mercado.
- **Economía de Salarios**: El Molino "contrata" campesinos y transportistas. El oro inicial se distribuye a través de estos pagos, forzando la rotación del capital.
- **Especialización estricta**: Un Campesino bloqueado o fuera de su zona será considerado un error sistémico.

## Risks / Trade-offs

- **Cuello de Botella Logístico**: Si los 5 transportistas mueren o se bloquean, el reino muere. **Mitigación**: Posibilidad de reasignar roles de emergencia.
- **Complejidad de Estado**: El agente ahora debe saber si está "Cargado" o "Vacío". Se usará la `inventory` existente para este estado.
