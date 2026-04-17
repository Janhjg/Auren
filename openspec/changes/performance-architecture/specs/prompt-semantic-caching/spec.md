## ADDED Requirements

### Requirement: md5-prompt-caching
El motor de IA debe calcular hashes semánticos para evitar inferencias repetidas de eventos idénticos en la misma zona.

#### Scenario: muchedumbre-misma-reaccion
- **WHEN** 5 agentes genéricos ("Campesino") en el mismo Nodo experimentan el mismo evento y su nivel de hambre es el mismo estrato (Ej: Verde).
- **THEN** El LLM procesará solo el prompt del Agente 1. El Event Bus detectará que los MD5 de los prompts de Agente 2 a 5 son iguales y clonará el parseo JSON de Agente 1 para el resto, resolviendo las interacciones subinstantáneamente sin llamar a Ollama.
