# CAMBIO 001: IMPLEMENTACIÓN DEL SPRINT 0 (EL ESQUELETO)

## 1. CONTEXTO
Este es el primer paso de construcción física. Necesitamos que los cimientos de datos (ECS) y persistencia (SQLite) existan antes de llamar a cualquier IA.

## 2. TAREAS
- [ ] Implementar `world.py`: El orquestador del tiempo y los nodos espaciales.
- [ ] Implementar `agent_data.py`: Arrays contiguos para almacenar Hambre, Oro y ELO (Estructura ECS).
- [ ] Setup `db_manager.py`: Inicialización de SQLite y esquema de tablas de Agentes.
- [ ] Terminal Dashboard: Prototipo funcional con `rich` para visualizar el estado de 29 agentes en tiempo real.

## 3. ESPECIFICACIONES RELACIONADAS
- `specs/motor_matematico.md` (Referencia para Markov y ELO inicial).
