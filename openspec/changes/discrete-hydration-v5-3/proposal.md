# Propuesta: Hidratación Discreta v5.2 (Modular)

## Problema
Actualmente, aunque existe un sistema de stock, los manejadores en `BehaviorSystem` todavía permiten o mezclan la lógica de beber en la fuente con la de consumir del stock. Esto genera redundancia y rompe la modularidad de "recolección vs consumo".

## Solución
Re-arquitecturar el sistema para que la hidratación sea puramente interna (acción discreta) y la fuente sea puramente logística.

## Requerimientos
1. **Eliminar Legado**: Quitar la intención `DRINK_WATER` y cualquier reseteo de sed instantáneo en nodos.
2. **Homogeneizar Consumo**: La acción de beber (`DRINKING`) debe funcionar exactamente como `EATING`:
   - Consume 1 unidad de stock.
   - Restaura el atributo vital.
   - Es una acción atómica que no requiere estar en un nodo específico.
3. **Logística Pura**: El nodo `FUENTE` solo procesa `COLLECT_WATER` para rellenar los 8L.

## Beneficios
- Modularidad total.
- Facilidad para añadir nuevos líquidos en el futuro.
- Claridad en el flujo de supervivencia del agente.
