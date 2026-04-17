## 1. Núcleo Asíncrono (Event-Bus)

- [x] 1.1 Modificar `core_engine/manager.py` para incluir un `queue.Queue` de eventos entrantes.
- [x] 1.2 Crear el thread/worker asíncrono para consumir contexto destinado a Ollama.

## 2. Spatial Partitioning & Culling

- [x] 2.1 Refactorizar el cálculo de colisiones/percepciones visuales de O(N²) a búsqueda por nodo capital.
- [x] 2.2 Implementar el sistema de diseminación (Rumores) para eventos entre nodos conectados.

## 3. Caché de Inferencias

- [x] 3.1 Implementar sistema de Hashing MD5 sobre strings de prompt para escenarios genéricos.
- [x] 3.2 Añadir validación de caché semántico antes de enviar el HTTP Post a Ollama.

## 4. Destilación de Conocimiento (Performance en Milisegundos)

- [x] 4.1 Reemplazar el backend masivo de pruebas (Llama3/Phi) por conectores preparados para el modelo destilado propio (Qwen/TinyLlama finetuneado).
- [x] 4.2 Establecer el sistema de "Actor Híbrido Multitarea" permitiendo intercambio en caliente de prompt sin recargar pesos de IA en la VRAM.
