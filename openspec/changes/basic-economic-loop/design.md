## Context

El sistema actual de Auren genera pan espontáneamente en los nodos, lo cual carece de realismo económico. Se ha solicitado implementar una cadena de suministros completa (Trigo -> Pan -> Venta) para que la supervivencia del reino dependa de la interacción entre roles especializados.

## Goals / Non-Goals

**Goals:**
- Implementar la producción de `trigo` en nodos rurales.
- Diferenciar roles de **Campesino** (productor), **Panadero** (procesador) y **Vendedor/Aldeano** (comerciante/consumidor).
- Establecer un sistema de **intercambio por proximidad** donde los agentes comercien si están en el mismo nodo.
- Mantener la estructura de diccionario de agentes sin migraciones complejas.

**Non-Goals:**
- No se implementará un sistema de libros de órdenes o subastas complejas.
- No se usará el sistema ELO para la economía en esta fase.

## Decisions

- **Recursos**: Los nodos rurales tendrán `resources["wheat"]`. Los agentes tendrán `inventory["wheat"]` e `inventory["gold"]`.
- **Especialización**: 
    - El Campesino solo puede recolectar trigo.
    - El Panadero solo puede transformar trigo (2 unidades) en pan (1 unidad).
- **Intercambio Simple**: Se utilizará una función de "Trade de Proximidad". Si un agente que necesita un recurso coincide con uno que lo tiene y quiere venderlo, se realiza una transferencia de oro básica.
- **Precios**: Se usarán precios fijos (ej: Trigo = 1 Oro, Pan = 5 Oro) para validar la cadena antes de añadir volatilidad.

## Risks / Trade-offs

- **Bloqueo Logístico**: Si los campesinos no se encuentran con los panaderos, el sistema morirá de hambre. Se mitigará permitiendo que los agentes busquen nodos con "alta demanda" o "alta oferta" según su rol.
