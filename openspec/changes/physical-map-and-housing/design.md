## Context

Auren opera como un grafo de nodos abstracto. La transición al "músculo" requiere que los agentes tengan una presencia física en el espacio y una vitalidad regida por ciclos de sueño y cansancio. Esto prepara el terreno para interacciones sociales basadas en la proximidad y rutinas diarias.

## Goals / Non-Goals

**Goals:**
- Implementar un mapa cartesiano (100x100 units).
- Transformar el movimiento en un proceso temporal basado en distancia euclidiana.
- Introducir el sistema de vitalidad tri-partito: Salud, Estamina y Sueño.
- Proveer infraestructuras residenciales (Casas) y de ocio (Tabernas) para el ciclo de recuperación.

**Non-Goals:**
- Colisiones entre agentes (por ahora se pueden superponer).
- Clima o terreno (todo el mapa se considera plano y uniforme).
- Sistema de parentesco en las casas (cada casa es individual).

## Decisions

- **Mecánica de Viaje**: Cuando un agente cambia de destino, se calcula la `distancia_restante`. Cada tick, el agente reduce esa distancia según su `velocidad`. Mientras la distancia sea > 0, el agente está en estado de tránsito y no puede interactuar con los recursos del nodo.
- **Metabolismo de Sueño y Estamina**:
    - El **Sueño** cae linealmente cada tick. Se recupera exponencialmente en las **Casas**.
    - La **Estamina** cae bruscamente al realizar acciones logísticas o de trabajo. Se recupera en **Tabernas**.
- **Atrición Cruzada**: La falta de Sueño o Hambre afecta directamente a los `Health Points (HP)`. La muerte solo ocurre si `HP <= 0`.
- **Distribución Urbana**:
    - Nodo 0 (Capital): (50, 50).
    - Nodos 1-3 (Campos): Periferia productiva.
    - Nodos 6-34 (Casas): Cluster residencial cercano al Mercado o Capital.

## Risks / Trade-offs

- **Ralentización de la Economía**: El tiempo de viaje aumentará drásticamente la latencia de entrega de pan. Podría causar hambrunas iniciales hasta que se reajuste la logística.
- **Complejidad de Depuración**: Seguir la "rutina" de 29 agentes con 3 barras de estado es más difícil que el modelo anterior de "solo hambre".
