## ADDED Requirements

### Requirement: Mapa Cartesiano (x, y)
Todos los nodos del mundo deben poseer coordenadas bidimensionales fijas para permitir el cálculo de distancias físicas reales.

#### Scenario: Inicialización de Geografía
- **WHEN** Se genera el reino.
- **THEN** Cada nodo recibe una tupla `(x, y)` única y representativa de su función (ej. Rural lejos, Urbano cerca).

### Requirement: Movimiento por Ticks
El desplazamiento del agente entre dos nodos debe estar regido por la distancia euclidiana y una velocidad constante.

#### Scenario: Cálculo de Tiempo de Viaje
- **WHEN** Un agente decide moverse al Nodo B desde el Nodo A.
- **THEN** Se calcula la `distancia = sqrt((x2-x1)^2 + (y2-y1)^2)`.
- **THEN** El agente entra en estado `VIAJANDO` y consume `velocidad` unidades de distancia por tick.
- **THEN** No llega al destino hasta que `distancia_restante <= 0`.
