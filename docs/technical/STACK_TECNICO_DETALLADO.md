# 🛠️ STACK TÉCNICO E INVENTARIO DE HERRAMIENTAS: AUREN

Este documento define las herramientas obligatorias para el desarrollo de Auren, divididas por capas de responsabilidad (Músculo vs Alma).

---

## 1. NÚCLEO DE DESARROLLO (BACKEND)
*   **Lenguaje:** **Python 3.11+**. Elegido por su ecosistema nativo de IA y facilidad de prototipado asíncrono.
*   **Arquitectura de Datos:** **ECS (Entity Component System)** utilizando arreglos de `NumPy` para operaciones matemáticas masivas en paralelo (Hambre, oro, agresión).
*   **Persistencia:** **SQLite**. Para el estado del mundo, logs de eventos y parámetros de los 29 agentes.
*   **Asincronía:** `asyncio` para gestionar el Message Bus sin bloquear el loop de simulación.

## 2. CAPA DE INTELIGENCIA (EL ALMA)
*   **Inferencia Local:** **Llama.cpp** (vía `llama-cpp-python`). Permite ejecutar modelos cuantizados con bajísimo uso de recursos.
*   **Constrained Decoding:** **Outlines** o gramáticas **GBNF**. Obligatorio para forzar que el LLM responda estrictamente en formato JSON, eliminando errores de parseo.
*   **Modelos Recomendados (Destilados):**
    *   **Qwen-1.5B-Chat / TinyLlama:** Para campesinos (Tier 1).
    *   **Llama-3-8B-Instruct:** Para el Rey y eventos críticos (Tier 3).
*   **Memoria RAG:** **ChromaDB**. Almacenamiento vectorial para los recuerdos episódicos de los agentes.

## 3. INTERFAZ Y VISUALIZACIÓN
*   **Dashboard CLI:** **Rich**. Para tablas, paneles y barras de estado bellas en la terminal durante el Sprint 0.
*   **UI Interactiva:** **Textual**. Framework tipo TUI para menús complejos y la "Ventana del Alma".
*   **Motor Gráfico (Fase Alpha):** **Godot 4.2+**. Integración vía Python-Bridge para el renderizado pixel art.

## 4. HERRAMIENTAS DE INGENIERÍA Y QA
*   **SDD (Specification Driven Development):** **OpenSpec**. Gestión de `project.md`, `specs/` y `changes/`.
*   **Testing:** **Pytest**. Pruebas unitarias para validar que el oro y el hambre no tengan desbordamientos numéricos.
*   **Entornos Virtuales:** `venv` o `Conda`.
*   **Control de Versiones:** Git.

## 5. RECURSOS ADICIONALES (CREACIÓN)
*   **Dataset Sintético:** Scripts locales con GPT-4 (vía API) para generar los primeros 100,000 pares de entrenamiento para la destilación del modelo local.
*   **Pixel Art:** **Aseprite**. Para los spritesheets del Hito 3.
