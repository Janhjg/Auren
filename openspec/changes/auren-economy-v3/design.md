## Context

La simulación actual opera bajo un modelo de homeostasis reactiva (v30.3). El rediseño v3.0 propone una arquitectura de **Estado Estacionario Autorregulado**. Se basa en un ciclo circadiano estricto de 550 ticks y una paridad monetaria de 100 Monedas (M) por 1 Oro, permitiendo un cálculo exacto de los flujos de capital.

## Goals / Non-Goals

**Goals:**
- Implementar el cronograma global exacto (T=0 a T=550) con fases de sueño, comercio y trabajo.
- Mapear 25 agentes a sus coordenadas residenciales específicas y nodos de trabajo (Campos A, B, C, Almacén, Panadería).
- Establecer un ratio de producción de pan de 10:1 (trigo:pan) para garantizar un excedente del 40%.
- Implementar el motor de ajuste de precios Walrasiano (alpha = 0.08) para equilibrar el mercado.
- Unificar la moneda a "Monedas (M)" para evitar errores de coma flotante en las transacciones retail.

**Non-Goals:**
- No se implementará el coste de la Taberna en esta fase (se mantiene como alivio de estrés gratuito).
- No se expandirá la población más allá de los 25 agentes originales.
- No se modificará el sistema de IA por ahora; se mantendrá el motor de instinto/destilación actual.

## Decisions

- **Arquitectura de Sincronización**: Se utilizará un `CircadianManager` integrado en el loop principal de `engine.py` que bloqueará/habilitará tipos de transacciones según el tick actual.
- **Sistema de Coordenadas Fijo**: A diferencia de versiones anteriores, las casas de los campesinos estarán agrupadas en "Clusters" cerca de sus respectivos campos de trabajo para optimizar el tiempo de 8h laborales.
- **Contabilidad Feudal**: Los nobles recibirán directamente el 20% del trigo cosechado (`ItemManager.transfer`), el cual el almacenero les comprará automáticamente para convertirlo en liquidez (oro).
- **Logística Euclidiana Directa**: Se descarta cualquier lógica de pathfinding compleja; los agentes se mueven en línea recta a 2.5 u/t hacia el nodo objetivo de su fase actual.

## Risks / Trade-offs

- **Factor Tiempo**: El bloque de compra de pan (T=46-92) es extremadamente corto (46 ticks). Si un campesino se demora en la fuente de agua, podría perder la oportunidad de comprar comida.
- **Velocidad vs Supervivencia**: Al bajar la velocidad a 2.5 (desde el 3.5 de la versión de rescate), los agentes de los campos A y B están en el límite del margen biológico. Cualquier pérdida de energía por estrés podría ser fatal.
- **Complejidad del Almacenero**: El Almacenero ahora debe gestionar compras masivas de pan a los panaderos por la mañana y ventas retail constantes, lo que requiere un buffer de liquidez mayor al inicio.
