## Context

Auren ha crecido más allá de un prototipo simple. La actual arquitectura basada en diccionarios de Python y archivos JSON es ineficiente para el nivel de rigor matemático exigido. Este diseño establece las bases de una "Arquitectura Simbiótica" profesional, donde el Músculo (C#/Python optimizado) maneja el 90% de la carga mediante arreglos planos y persistencia robusta.

## Goals / Non-Goals

**Goals:**
- Implementar un sistema ECS (Entity Component System) utilizando arreglos de NumPy para los estados de los 50 agentes.
- Sustituir la persistencia JSON por SQLite para una carga/descarga de mundo estable y estructurada.
- Implementar un Motor de Utilidad determinístico que pre-seleccione acciones basadas en Pesos de Personalidad y Necesidades.
- Refactorizar el loop principal a un modelo asíncrono puro (`asyncio`).

**Non-Goals:**
- No se incluirá renderizado gráfico (Godot) en esta fase.
- No se ampliará el número de agentes más allá de 50 en este sprint de blindaje.

## Decisions

- **NumPy ECS**: Se crearán arreglos de tipo `float32` para Hambre, Estatus (ELO) y Emociones (PAD). Esto garantiza acceso en tiempo constante y permite operaciones vectorizadas.
- **SQLite Schema**: Se definirá una tabla `agents` para persistencia a largo plazo y una tabla `nodes` para el grafo del mundo. Esto permite auditorías de estado en cualquier momento de la simulación.
- **Utility Evaluator**: Se implementará el sistema $U(a) = \sum w_i \cdot f_i(s)$. El "Músculo" calculará la utilidad de cada acción (Trabajo, Taberna, Descanso) y el agente ejecutará la de mayor puntaje, a menos que el "Alma" emita un Decreto superior.

## Risks / Trade-offs

- **Complejidad de Referencias**: Mapear IDs de agentes en arreglos de NumPy requiere un sistema de indexación estricto para no perder la coherencia.
- **Genesis 2.0**: Este cambio requiere un reseteo total del mundo actual para inicializar la base de datos SQLite.
