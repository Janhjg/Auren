## ADDED Requirements

### Requirement: Navegación Euclidiana Exacta
El sistema debe calcular la distancia real entre dos puntos (x,y) y determinar el tiempo de llegada basado en la velocidad nominal.

#### Scenario: Viaje Campo-Ciudad
- **WHEN** Un agente se desplaza de (15, 15) a (50, 49).
- **THEN** Se calcula la distancia d ≈ 48.8u y se requiere un tiempo de d / 2.5 ≈ 20 ticks para completar el trayecto.

### Requirement: Acceso de Radio Compacto
Los nodos del núcleo urbano deben considerarse accesibles simultáneamente si el agente está dentro de un radio de 1.5 unidades del centro.

#### Scenario: Suministro múltiple en el Hub
- **WHEN** Un agente está en (50, 50).
- **THEN** Tiene acceso inmediato (0 ticks de viaje extra) al Almacén, Panadería, Taberna y Fuente.

### Requirement: Consumo Metabólico en Tránsito
El drenaje de energía y hambre debe continuar aplicándose durante el movimiento.

#### Scenario: Agotamiento en viaje largo
- **WHEN** Un agente viaja durante 20 ticks.
- **THEN** Su energía se reduce en (0.2427 * 20) y su hambre en (0.1818 * 20).
