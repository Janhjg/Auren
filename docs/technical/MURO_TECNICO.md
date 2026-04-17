# 🧱 MURO TÉCNICO Y DE PREVENCIÓN (Auditoría Auren)

Este documento registra los cuellos de botella críticos, vacíos sistémicos e inconsistencias detectadas en la arquitectura de Auren, sirviendo como guía de soluciones obligatorias durante el desarrollo.

## 1. CUELLOS DE BOTELLA TÉCNICOS (Rendimiento)

### 1.1 La Fricción Asíncrona del LLM (Game Loop vs Inferencia)
* **El Problema:** El mundo usa ticks matemáticos rápidos. La inferencia de la IA (generar texto) toma entre 1-5 segundos. Si el motor espera a que el LLM termine de pensar para avanzar al siguiente tick, el juego se congelará constantemente.
* **La Solución:** Desacoplamiento Asíncrono (*Message Bus*). El código matemático decide y ejecuta la acción en el Tick 1 de forma instantánea. El "porqué" (el diálogo generado por el LLM) se lanza como un proceso en segundo plano y aparece 3 segundos después como una burbuja de chat o entrada de crónica, sin frenar el flujo del mundo.

### 1.2 Sobrecarga I/O Vectorial (ChromaDB Thrashing)
* **El Problema:** Hacer consultas a una base de datos vectorial cada vez que 2 agentes de los 25 se cruzan provocará hiperactividad en el disco, destruyendo el rendimiento.
* **La Solución:** **Caché Epistemológica RAM.** Los recuerdos de las últimas 24 horas in-game viven en la memoria de trabajo ordinaria (RAM). Solo los eventos críticos o llegadas al final del día proceden a una vectorización (embedding) e inserción en batch a ChromaDB. El RAG solo se utiliza en eventos a largo plazo.

---

## 2. VACÍOS DE DISEÑO (Gaps Sistémicos)

### 2.1 El Traductor "Alma a Músculo" (Parseo de Acciones)
* **El Problema:** Si el LLM solo emite texto libre ("¡Asesinaré al Rey esta noche!"), el motor tradicional (Python/C#) no sabe qué animar ni qué variable tocar.
* **La Solución:** Imposición de Sintaxis JSON. El LLM está forzado a responder en estructuras rígidas que el código pueda interpretar. (Ej: `{"accion": "CONSPIRAR", "target": "REY", "dialogo": "¡Asesinaré al Rey!"}`). 

### 2.2 El Colapso de la Economía Cerrada (Death Spiral Económica)
* **El Problema:** En el Equilibrio de Nash planteado, si una mala cosecha reduce drásticamente el trigo, los precios suben a números ridículos, llevando al hambre total y extinguiendo a los 25 agentes (Game Over irreversible).
* **La Solución:** **Fuente/Sumidero Externo (Mercaderes Extranjeros).** Crear un sistema límite. Si el precio del pan supera el umbral crítico "X", aparece mercancía extranjera para inyectar recursos al ecosistema, evitando el colapso matemático total.

---

## 3. INCONSISTENCIAS LÓGICAS (Choques de Ideas Visión/Código)

### 3.1 El Sistema ELO vs La Estructura de Autoridad Legal
* **El Problema:** El ELO indica prestigio. Si un campesino gana mucho ELO y un guardia pierde mucho ELO, matemáticamente el campesino es "superior", pero el guardia sigue siendo quien tiene el botón de `DETENER`.
* **La Solución:** Separar **Autoridad Legal** (Músculo/Hardcoded) de **Prestigio/Influencia** (ELO). La guardia arresta al campesino (Ley), pero como el guardia tiene menos ELO, lo hace justificándose o con terror en el output narrativo. Esto escala la sub-fórmula de $Tension_Revuelta$, castigando al reinado por usar vasallos incompetentes.

### 3.2 El Mito de "Un modelo generalista" vs Pesos Muertos
* **El Problema:** Usar modelos pre-entrenados como Llama-3 o Phi-3 (incluso con esquemas JSON rígidos) es matemáticamente ineficiente. Estos modelos cargan billones de parámetros enseñándoles sobre la Revolución Francesa, Python o Física Cuántica. Todo eso es "Peso Muerto" en RAM e infiere lentitud innecesaria en la GPU para que unNPC granjero diga "Tengo hambre".
* **La Solución:** **Knowledge Distillation (Destilación de Conocimiento) para un Modelo Propio.** No se programa un LLM de cero, pero se toma una arquitectura minúscula (como TinyLlama o Qwen 0.5B) y se "Destila". Se entrena exclusivamente con datos sintéticos generados del simulador de reino. El modelo *pierde* la capacidad de saber qué es internet o la historia, pero se vuelve extremadamente rápido y diminuto para predecir exclusivamente las emociones y JSONs lógicos de Auren, usando una fracción ínfima de RAM de video.

### 3.3 El Carga-Descarga de Modelos en Ram (Swapping Thrashing)
* **El Problema:** Invocar diferentes mini-modelos por cada Agente destruirá el bus de la memoria de la placa de video y trabará el sistema operativo.
* **La Solución:** **Actor Híbrido Multitarea.** El motor carga *nuestro modelo destilado* UNA ÚNICA VEZ en la VRAM. Cuando el Agente A va a hablar, se envía el contexto de "A" al modelo. Luego limpia el contexto, e ingresa el contexto de "B". Es un solo "cerebro de actor" procesando todos los guiones sin recargar los pesos.

---

## 4. TÉCNICAS DE ESCALABILIDAD MASIVA (Optimización Extrema)
Estas estrategias previenen el colapso de software cuando se pasa del MVP inicial a la beta masiva, solucionando problemas físicos del CPU y GPU de la computadora host.

### 4.1 Saturación de Memoria por OOP Clásico
* **El Problema:** La Programación Orientada a Objetos clásica fragmenta la RAM cuando iteran miles de variables. Las Cadenas de Markov tardarán microsegundos de más y eso se acumulará hundiendo los FPS.
* **La Solución:** **ECS (Entity Component System) + Data Oriented Design.** Almacenar las estadísticas en arrays planos y continuos permitiendo paralelizacion multihilo (SIMD).
 
### 4.2 Reprocesamiento de Reglas Clave (Token Bloat)
* **El Problema:** El 90% del prompt base del LLM al enviarse siempre es el mismo (las reglas del universo y constitución). Procesarlo en cada petición desperdicia inferencia severamente.
* **La Solución:** **KV Cache anclado.** Guardar ese chunk repetitivo pre-decodificado (Key-Value) directo en la memoria de la tarjeta de video, inyectando solo el fragmento pequeño temporal a procesar.

### 4.3 Peticiones Individualizadas Cúbicas
* **El Problema:** El tiempo de "Cargar-Predecir-Recibir" para un NPC encolado frenará a los otros 20 NPCs restantes si están reaccionando a un mismo motín en una lluvia de eventos.
* **La Solución:** **Batch Inference (Inferencia de Respuesta en Lote).** Combinar contextos en un superset de reacción. Ordenar al modelo generar el parseo JSON de X agentes a la vez reciclando la interpretación del mismo nodo de información grupal.

### 4.4 Demasiados Agentes de Nivel Base Activos
* **El Problema:** Simular hasta las rutinas diarias o las matemáticas del bosque del que el jugador está a 15 kilómetros y no le importan.
* **La Solución:** **LOD Cognitivo (Level Of Detail Mental).** Culling lógico de IA donde los que están lejos tiran "dados matemáticos mensuales" o desaparecen temporalmente, reduciendo todo el consumo base a la región Activa adyacente del jugador.
