# DESIGN: Infraestructura Logística y Arte

## 1. Arquitectura de Motores
Utilizaremos un modelo desacoplado:
- **Motor de Simulación (Cerebro):** Script de Python que gestione el ECS y las llamadas asíncronas al LLM.
- **Motor de Visualización (Cuerpo):** Godot 4 cargando Spritesheets y mapeando nodos espaciales a partir del estado enviado por el motor de Python (vía Socket local o archivo compartido).

## 2. Pipeline de Arte
- **Dirección:** 16-bit Grim Medieval.
- **Workflow:** Los artistas trabajan en Aseprite -> Spritesheets -> Godot Nodes.
- **Dinámica:** La IA influye en el arte mediante "States". Ej: Si un agente tiene Ira > 80, el motor inyecta un cambio de shader o de sprite "enfadado".

## 3. Equipo y Presupuesto
- **Jerarquía:** Basada en `AGENTS.md`.
- **Inferencia:** Estrategia de Inferencia en Lote (Batching) para optimizar el uso de VRAM y reducir costes/tiempo de respuesta.
