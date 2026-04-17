## 1. Infraestructura de AI Bridge

- [ ] 1.1 Implementar `core_engine/ai_bridge.py`: Cliente HTTP para Ollama con reintentos.
- [ ] 1.2 Integrar el bridge en el `ai_worker` del `SimulationManager`.

## 2. Sistema de Memoria y Contexto

- [ ] 2.1 Implementar `core_engine/memory.py`: Estructura de Memoria de Olvido (Ebbinghaus).
- [ ] 2.2 Crear el `ContextBuilder`: Función que une (Estado Agente + Inventario + Info Nodo + Memoria) en un prompt.

## 3. Acción y Decretos

- [ ] 3.1 Implementar el `DecreeParser`: Validador de esquemas JSON para las respuestas de la IA.
- [ ] 3.2 Conectar las respuestas validadas con los sistemas físicos (`apply_movement`, `apply_hunger_decay`).

## 4. Pruebas de Conciencia

- [ ] 4.1 Realizar test funcional: Un agente "hambriento" debe decidir activamente moverse a un nodo con comida.
