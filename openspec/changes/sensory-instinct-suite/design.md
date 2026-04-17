## Context

El sistema de instinto actúa como el "puente biológico" entre la física bruta y la inteligencia artificial. Permitirá que los agentes demuestren comportamientos emergentes coherentes (migración, asentamiento, huida) mediante heurísticas matemáticas de bajo nivel.

## Goals / Non-Goals

**Goals:**
- Sustituir el movimiento aleatorio por una selección ponderada basada en recursos.
- Implementar "Crowd Influence": Los agentes prefieren nodos con pan pero con pocos competidores.
- Implementar "Reposo": Si un agente tiene pan y hambre > 80%, su probabilidad de moverse cae a < 5%.

**Non-Goals:**
- No usaremos Ollama para estas decisiones (es lógica pura de Python).
- No implementaremos "rastros" persistentes (Pheromones) todavía, solo percepción de vecindad inmediata.

## Decisions

- **Algoritmo de Elección**: Usaremos `random.choices` con pesos calculados.
- **Peso de Recurso**: `Weight_Bread = ln(1 + node_bread)`.
- **Penalización por Gente**: `Weight_Crowd = 1 / (agents_in_node + 1)`.
- **Fórmula Final**: `Total_Weight = Weight_Bread * Weight_Crowd + epsilon` (epsilon para permitir exploración mínima).

## Risks / Trade-offs

- **Hacinamiento en la Capital**: Si la Capital es el único nodo con comida, todos irán allí e ignorarán los demás nodos incluso si se regeneran, hasta que la Capital se agote por completo.
