## Context

Auren requiere una arquitectura que separe el "Músculo" (simulación determinística) del "Alma" (inteligencia de agentes). Debido a limitaciones de entorno (falta de compiladores), la IA se integrará como un servicio externo (Ollama API), permitiendo que el Core Engine en Python 3.12 sea ligero y portátil.

## Goals / Non-Goals

**Goals:**
- Implementar un motor ECS (Entity Component System) en Python para la simulación del reino.
- Establecer un Bridge (Puente) asíncrono con Ollama para la toma de decisiones de los agentes.
- Garantizar que el estado del mundo sea persistente y recobrable mediante SQLite.

**Non-Goals:**
- No se implementará el renderizado visual en Godot en este hito (solo la estructura del proyecto).
- No se realizará entrenamiento de modelos (solo inferencia).

## Decisions

- **Arquitectura del Motor**: ECS (Entity Component System). Se usará para manejar los 29 agentes y los recursos del reino de forma eficiente.
- **Comunicación IA**: Cliente de OpenAI API apuntando a un endpoint local de Ollama.
- **Persistencia**: SQLite para el estado del mundo y ChromaDB para la memoria de largo plazo de los agentes (RAG).

## Risks / Trade-offs

- **Latencia de Red**: Al desacoplar el LLM vía API, hay un overhead de red local, pero se gana estabilidad en la instalación.
- **Versión de Python**: El cambio a 3.12 soluciona incompatibilidades de Wheels pero requiere que el usuario tenga esta versión instalada específicamente.
