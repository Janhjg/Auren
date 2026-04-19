## Context

Tras revertir el proyecto a la arquitectura estable de diccionarios, es necesario consolidar la **Fase A: El Músculo**. El diseño actual es funcional pero carece del rigor matemático prometido en los documentos de concepto. Este diseño establece la integración de sistemas biológicos, sociales y económicos en el núcleo estable de Auren.

## Goals / Non-Goals

**Goals:**
- Implementar una jerarquía social real via **ELO**.
- Implementar homeostasis emocional via vectores **PAD**.
- Activar rutinas autónomas mediante **Cadenas de Markov** (Trabajo, Taberna, Descanso).
- Establecer una **economía de mercado** básica donde la escasez afecte el precio.
- Garantizar la estabilidad sistémica mediante **válvulas económicas** (Mercaderes).

**Non-Goals:**
- No se realizarán migraciones a arreglos de NumPy ni bases de datos SQLite en este cambio.
- No se activará la deliberación de la IA (Fase B/Alma).

## Decisions

- **Inyección de Atributos**: Cada agente tendrá en su diccionario inicial los campos `elo`, `pad` (p, a, d), `personality` y `routine`.
- **Precios Dinámicos**: Los nodos calcularán un precio local basado en `(Demanda de Agentes / Oferta de Pan)`. Los agentes priorizarán nodos con precios más bajos o mayor abundancia.
- **Orquestación del Tick**: El loop principal en `engine.py` llamará secuencialmente a: 1. Regeneración, 2. Rutinas Markov, 3. Consumo/Recolección, 4. Metabolismo y PAD, 5. Movimiento Heurístico.
- **Uso de Librería Matemática**: Se aprovecharán las funciones ya escritas en `math_systems.py` (ELO, Ebbinhaus, PAD) para mantener el determinismo.

## Risks / Trade-offs

- **Carga CPU**: Procesar heurísticas complejas para 29 agentes en diccionarios es más lento que NumPy, pero para este número de entidades el impacto es insignificante en comparación con la ganancia en estabilidad de desarrollo.
