# Diseño Técnico: Simetría de Hidratación v5.3

## Refactorización de BehaviorSystem

### Fase de Consumo (Atomic Action)
Se estandarizará el bloque de necesidades vitales para que procese `DRINKING` de forma similar a `EATING`.
```python
if agent.current_intention == "DRINKING":
    if agent.water_stock >= 1.0:
        agent.water_stock -= 1.0
        agent.thirst = min(100.0, agent.thirst + 40.0)
    agent.current_intention = "IDLE"
    agent.target_pos = list(agent.pos)
    continue
```

### Fase de Interacción (Node Action)
- Se elimina el soporte para el nodo `FUENTE` en el manejador antiguo.
- Solo se permite `COLLECT_WATER` para la recarga logística (8L).

## Refactorización de Agent
- `think()`: Mantener la prioridad logística de recargar agua sobre las tareas de producción si el stock es < 3.0.

## Modularidad
Los sistemas de Hidratación y Alimentación compartirán el mismo ciclo de vida:
1. Evaluación de necesidad (Agent).
2. Acción Atómica de Consumo (BehaviorSystem).
3. Transacción Logística de Reposición (Nodo específico).
