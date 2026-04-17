# ESPECIFICACIONES: MOTOR IA (El Alma)

## 1. Knowledge Distillation
- **Estrategia:** Uso de modelos ultraligeros (1B-3B) especializados en outputs JSON, entrenados con datos sintéticos de alta fidelidad medieval.

## 2. Constrained Decoding (JSON Estricto)
- **Constraint:** Ningún LLM puede devolver texto enriquecido. Se usan gramáticas GBNF o librerías de restricción (Outlines) para forzar esquemas JSON validables de forma inmediata por el backend.

## 3. RAG Purgativo (Curva de Ebbinghaus)
- **Memoria:** Los recuerdos tienen un factor de decaimiento exponencial. 
- **Regla:** Solo los recuerdos con alto peso PAD (Emoción) se consolidan en la base de datos vectorial ChromaDB a largo plazo; el resto se purga para mantener la latencia baja.

## 4. Batch Inference & Context Swapping
- **Eficiencia:** Inferencia en lotes para agentes que presencian el mismo evento, minimizando los "cold starts" de la GPU/CPU.
