## Why

El Arquitecto desea finalizar la **Fase A: El Músculo** con rigor absoluto, pero manteniendo la estabilidad de la arquitectura actual basada en diccionarios. Esta propuesta busca integrar todos los modelos matemáticos de "La Chispa" (ELO, PAD, Markov, Dinámicas de Mercado) en el motor estable para garantizar que el mundo sea sistémicamente reactivo y coherente antes de introducir la deliberación de la IA (Fase B).

## What Changes

- **Integración Social y Emocional**: Inicialización y procesamiento de vectores PAD (Emociones) y niveles de ELO (Estatus) para todos los agentes.
- **Lógica de Mercado**: Implementación de precios variables para el recurso básico (Pan) basados en la relación Oferta/Demanda en cada nodo.
- **Rutinas Subconscientes**: Activación de cadenas de Markov para que los agentes ciclen entre Trabajo, Taberna y Descanso de forma autónoma.
- **Válvulas de Seguridad**: Inyección de recursos por "Mercaderes Extranjeros" para prevenir colapsos sistémicos irreversibles.
- **Desgaste Sistémico**: Implementación de homeostasis emocional y metabolismo acelerado por actividad.

## Capabilities

### New Capabilities
- `social-status-elo`: Jerarquía basada en el prestigio social de los agentes.
- `emotional-vectors-pad`: Estado psicológico tridimensional que afecta la toma de decisiones.
- `market-dynamics`: Microeconomía local con fluctuación de precios y escasez.
- `autonomous-routines`: Ciclos de vida subconscientes que reducen la carga cognitiva global.

### Modified Capabilities
- `agent-instinct`: El instinto ahora considera el estatus social y el estado emocional además del hambre.

## Impact

Afecta a `engine.py` (inicialización y loop), `systems.py` (lógica física y económica) y `dashboard.py` (visualización de nuevas métricas). Requiere el uso de la librería `math_systems.py` ya existente.
