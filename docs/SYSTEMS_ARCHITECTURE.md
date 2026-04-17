# Arquitectura de Sistemas - AUREN

Este documento detalla la estructura profesional y las capas de responsabilidad del simulador sistémico Auren.

## Estructura de Proyecto

La arquitectura sigue el patrón de separación de intereses (SoI), organizando el código en el directorio `src/`:

-   **`src/core/`**: Contiene el motor principal (`engine.py`) y las leyes físicas del mundo (`systems.py`). Aquí se procesa el ciclo vital (ECS).
-   **`src/world/`**: Gestión de la geografía procedimental y la persistencia de datos del mapa.
-   **`src/ai/`**: Capa de inteligencia (Fase B), donde se integran los modelos de lenguaje y la memoria a largo plazo.
-   **`src/ui/`**: Interfaz de visualización mediante TUI (Rich).

## Flujo de Datos

1.  **Carga/Generación**: El `WorldGenerator` crea el grafo de nodos y pre-calcula los gradientes de navegación.
2.  **Tick Sequence**:
    -   `Ecology`: Los nodos regeneran recursos logísticamente.
    -   `Spatial Grid`: Se mapean las posiciones de todos los agentes.
    -   `Decision`: Los agentes ejecutan su **Instinto** (Fase A) o su **Alma** (Fase B).
    -   `Metabolism`: Se descuentan consumos y se aplica decaimiento energético.
3.  **Persistence**: El estado se guarda en `data/world_state.json`.

## Reglas de Desarrollo

-   **Músculo Primero**: Ninguna decisión de IA debe romper las leyes físicas definidas en `systems.py`.
-   **Rigor Matemático**: Todos los comportamientos deben estar respaldados por fórmulas documentadas en [MATHEMATICAL_MODELS.md](MATHEMATICAL_MODELS.md).
