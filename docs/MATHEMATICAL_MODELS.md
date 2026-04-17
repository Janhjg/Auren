# Modelos Matemáticos - AUREN

Este documento detalla las fórmulas que rigen la simulación para garantizar un entorno determinístico y riguroso.

## 1. Ecología y Recursos

### Crecimiento Logístico (Logarithmic Regrowth)
Para evitar la generación infinita y simular la capacidad de carga del ecosistema:
$$R(t+1) = R(t) + r \cdot R(t) \cdot (1 - \frac{R(t)}{K})$$
Donde:
- $R(t)$: Recursos actuales.
- $r$: Tasa de crecimiento (`growth_rate = 0.005`).
- $K$: Capacidad máxima del nodo (`capacity`).

## 2. Metabolismo y Energía

### Decaimiento Acelerado
El hambre decae de forma no lineal para castigar la inanición extrema:
$$\text{Decay} = \text{Base} \cdot (1 + \frac{20}{\text{Hunger} + 1}) \cdot \text{ActivityMult}$$
Donde:
- $\text{ActivityMult} = 1.5$ si el agente se movió en el último tick.

## 3. Navegación: Campo de Potencial Global

Sustituye el movimiento aleatorio por una atracción magnética hacia objetivos (como la Capital).

### Fórmula de Ponderación de Nodos (Instinto)
Para cada vecino $n$, calculamos su Atractivo ($W_n$):
$$W_n = \text{ln}(1 + R_n) \cdot \frac{1}{\text{Crowd}_n + 1} \cdot \frac{1}{\text{DistToCapital}_n + 1}$$
Donde:
- $R_n$: Pan disponible en el nodo.
- $\text{Crowd}_n$: Densidad de agentes actuales.
- $\text{DistToCapital}_n$: Distancia mínima calculada vía BFS al Nodo 0.

### Probabilidad de Selección
La elección del siguiente nodo se realiza mediante un muestreo ponderado:
$$P(\text{Move to } n) = \frac{W_n}{\sum W_j}$$
Esto asegura que un agente hambriento tenga una probabilidad abrumadora de moverse hacia la Capital o el nodo con más recursos si están "en el camino" correcto.
