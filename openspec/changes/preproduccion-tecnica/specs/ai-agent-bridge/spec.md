## ADDED Requirements

### Requirement: ollama-api-connector
El motor debe conectarse a un servidor local de Ollama para realizar inferencias.

#### Scenario: exitoso-ping-ollama
- **WHEN** El motor de simulación inicia.
- **THEN** Debe realizar un ping al endpoint `http://localhost:11434/api/tags` para validar la disponibilidad del servicio.

### Requirement: agents-memory-rag
Los agentes deben poder almacenar y recuperar recuerdos usando ChromaDB.

#### Scenario: guardar-recuerdo-visto
- **WHEN** Un agente presencia un evento importante.
- **THEN** El evento se vectoriza y se guarda en la colección de persistencia de ChromaDB.
