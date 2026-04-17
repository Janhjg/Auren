## Why

Auren es un proyecto complejo que requiere un cimiento técnico sólido para su simulación determinística ("Músculo") y su integración de IA ("Alma"). La preproducción técnica asegura que la infraestructura de datos, el flujo de trabajo de los agentes y la conexión entre el motor de Python y el frontend de Godot estén correctamente alineados antes de comenzar el desarrollo intensivo de mecánicas.

## What Changes

- Establecimiento de la arquitectura base del **Core Engine** (Python/ECS).
- Configuración del entorno de persistencia (ChromaDB + SQLite).
- Inicialización del **Visual Frontend** (Godot 4.x).
- Implementación de la infraestructura de IA local (Ollama/Outlines).
- Resolución de conflictos de dependencias críticas en entornos Windows.

## Capabilities

### New Capabilities
- `sim-core-foundation`: Estructura basal del motor de simulación para manejar entidades y procesos determinísticos.
- `ai-agent-bridge`: Capacidad de comunicación y parseo de comandos entre modelos de lenguaje locales y el motor de juego.
- `persistent-world-state`: Almacenamiento optimizado para la historia y el estado dinámico del reino.

### Modified Capabilities
- Ninguna (Fase inicial).

## Impact

- **Core Engine**: Afecta la organización de módulos en Python.
- **Dependencies**: Requiere ajustes en `requirements.txt` para compatibilidad con Windows.
- **Frontend**: Establece la base del proyecto en Godot.
