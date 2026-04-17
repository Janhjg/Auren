# DESIGN: Integración de Herramientas

## 1. Pipeline Músculo (Backend)
- Se usará un Singleton para la conexión a SQLite.
- El ECS operará sobre una clase `World` que contenga buffers de memoria planos para los atributos de los agentes.

## 2. Pipeline Alma (IA)
- Uso de `llama-cpp-python` para cargar el modelo en modo servidor compartido o librería compartida.
- Implementación del decorador `@constrained` para asegurar el cumplimiento del esquema JSON antes de que el comando llegue al motor.

## 3. Persistencia de Memoria
- Sistema de RAG que filtre resultados por "Timestamp" y "Relevancia Semántica" (ChromaDB Query).
