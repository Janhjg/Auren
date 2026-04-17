## 1. Infraestructura de Cimientos

- [x] 1.1 Configurar entorno virtual con Python 3.12 y dependencias API (`openai`, `httpx`).
- [ ] 1.2 Implementar script de validación `ping_ollama.py` para asegurar conectividad.
- [ ] 1.3 Crear estructura de clases base para el ECS (`Entity`, `Component`, `System`).

## 2. Motor de Simulación (Músculo)

- [ ] 2.1 Definir componentes básicos: `Position`, `Resources` (Hambre, Oro), `AgentState`.
- [ ] 2.2 Crear sistema de `MovementSystem` basado en grafos de nodos.
- [ ] 2.3 Implementar sistema de `ConsumptionSystem` (Hambre decreciente por tick).

## 3. Integración de IA (Alma)

- [ ] 3.1 Crear el `AIBridge` para peticiones asíncronas a Ollama.
- [ ] 3.2 Implementar parser de JSON para los decretos de los agentes.
- [ ] 3.3 Configurar ChromaDB para la persistencia de recuerdos episódicos.
