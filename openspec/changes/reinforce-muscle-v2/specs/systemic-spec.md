## ADDED Requirements

### Requirement: Estatus Social Dinámico (ELO)
El sistema debe mantener un valor de ELO social para cada agente que represente su prestigio dentro del reino.

#### Scenario: Interacción Social Directa
- **WHEN** Dos agentes coinciden en el mismo nodo.
- **THEN** Existe una probabilidad de un "desafío social" donde el ELO se transfiere del perdedor al ganador basado en su diferencia actual.

### Requirement: Homeostasis Emocional (PAD)
Cada agente debe poseer un vector de estado emocional Pleasure-Arousal-Dominance.

#### Scenario: Decaimiento Emocional
- **WHEN** Pasa el tiempo (ticks) sin estímulos externos.
- **THEN** Los valores PAD tienden a 0 (estado neutral) a una tasa constante de "homeostasis".

### Requirement: Dinámicas de Mercado Local
El pan debe tener un precio variable en cada nodo determinado por la escasez.

#### Scenario: Ajuste de Precios por Oferta
- **WHEN** La cantidad de pan en un nodo disminuye por debajo del 20% de su capacidad.
- **THEN** El precio base se multiplica por un factor de escasez.

### Requirement: Rutinas Autónomas Ciclo-Vital 
Los agentes deben ejecutar comportamientos subconscientes para reducir la carga de deliberación.

#### Scenario: Transición de Rutina
- **WHEN** Se completa un tick de simulación.
- **THEN** El agente decide su próxima rutina (Trabajar/Taberna/Dormir) usando una matriz de transición de Markov.
