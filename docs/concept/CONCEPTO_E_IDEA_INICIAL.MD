# CONCEPTO E IDEA INICIAL: AUREN (Simulador de Reino)

## 1. Visión General
* **El Núcleo:** Simulación de mundo abierto (sandbox) donde el jugador observa, interfiere y lee la historia generada orgánicamente de un reino medieval.
* **Estilo Visual:** En fase MVP será mediante una Terminal Dashboard (basado en texto y menús enriquecidos). Posteriormente evolucionará a **Pixel Art 2D (16-bit)** para ser ligero y evocativo.
* **Autonomía Absoluta:** Un reino de 25-40 Agentes dotados de su propia personalidad, roles sociales, necesidades, recuerdos y objetivos. Operan sin intervención directa del jugador.
* **Estructura Imperial:** Jerarquía social con un Rey, Nobles, Guardias, Artesanos, Campesinos y Mendigos.

---

## 2. La Filosofía Central: Arquitectura Simbiótica
El problema clásico es que ejecutar un LLM enorme para saber cuándo alguien come o adónde va colapsa la PC. La solución de Auren es la **Arquitectura Simbiótica**:
* **El Músculo y la Biología (Las Matemáticas):** Deciden deterministamente los estados de hambre, las rutinas diarias físicas, los flujos económicos y quién gana una influencia social. Funciona extremadamente rápido en segundo plano (sumas y multiplicaciones).
* **El Alma y el Lenguaje (Motor IA / LLMs):** Solo "despiertan" cuando es estrictamente necesario, leyendo los números de los modelos matemáticos para justificar *narrativamente* el porqué de los actos, dialogar entre personajes o ejecutar sentencias políticas.

---

## 3. Fundaciones Matemáticas (El Determinismo Subyacente)

### 3.1. Teoría de Utilidad (Toma de Decisiones Base)
En lugar de preguntar al LLM "¿Qué harás hoy?", el sistema evalúa mediante ecuaciones qué acción da mayor satisfacción $U(a) = \sum w_i \cdot f_i(s)$. El código selecciona las 3 acciones óptimas y el LLM elige cómo ejecutar la que mejor sirva a la narrativa personal del agente.

### 3.2. Cadenas de Markov Discretas (Rutinas Autónomas)
El movimiento diario básico (ej: trabajar 80% $\rightarrow$ taberna 15% $\rightarrow$ dormir 5%) se rige por matrices de probabilidad estadística pseudo-aleatoria (Cadenas de Markov). Ahorra de 90 a 95% de consultas computacionales en la rutina.

### 3.3. Ciclos Bio-Económicos (Homeostasis)
El hambre física dicta la política. Si el nivel de energía de un campesino baja (fórmula matemática de desgaste), automáticamente sube su factor numérico de "agresión". El LLM, al despertar, genera diálogos hostiles orgánicamente a raíz de su hambre física real, sin estar pre-scripteado.

### 3.4. Curva Logística/Sigmoide (Puntos de Quiebre de Rebeliones)
Las crisis no son escaladas lineales aburridas. La tensión se soporta y absorbe hasta llegar a un umbral $x_0$, tras el cual la probabilidad de motín estalla violentamente siguiendo una curva en 'S'. Genera caos determinista y Tipping Points abruptos.

### 3.5. Sistema de Rating ELO (Ajedrez Social y Prestigio)
La reputación y la victoria dialéctica/social operan como un torneo de ajedrez. Humillar a alguien de mayor rango roba muchísima autoridad (Puntos ELO). En vez de instruir al LLM sobre quién es poderoso, el LLM lee "ELO 800 vs ELO 2500" y actúa con la sumisión adecuada.

### 3.6. El Espacio Emocional PAD (Pleasure, Arousal, Dominance)
Los estados anímicos son vectores 3D matemáticos ($E_{nuevo} = E_{actual} + \Delta E$), no etiquetas de texto. Esto rige la hostilidad, alegría y dominancia detrás de cada agente sin pedirle a la IA que se psicoanalice constantemente.

### 3.7. Dinámica de Rumores (Modelo Epidemiológico SIR)
Los chismes se comportan como virus matemáticos infecciosos ($\frac{dI}{dt} \approx \\beta \\frac{SI}{N}$). Quien está cerca de un infectado tiene una tasa de contagio $\beta$ de adquirir el recuerdo ("El Rey está enfermo"). La IA entra en juego únicamente para rolear y para el "efecto de teléfono escacharrado" (distorsión de la información).

### 3.8. La Curva del Olvido de Ebbinghaus (Memoria Eficiente)
Evita que el RAG (base de datos vectorial de recuerdos) colapse enviando toda la vida del campesino al LLM. Los recuerdos se desintegran exponencialmente ($R = e^{-t / S}$), sobreviviendo más tiempo los que tuvieron mayor impacto emocional ($S$). Recuerdos debajo del umbral de retención se descartan antes de pasarlos a la IA.

### 3.9. Ecosistema de Depredador-Presa (Ecología Lotka-Volterra)
El mundo natural reacciona. Si el trigo escasea y los agentes cazan ciervos masivamente para sobrevivir, la población biológica colapsa bajo las *Ecuaciones de Lotka-Volterra*. Esto desata, matemáticamente, que lobos hambrientos ataquen la aldea. El LLM se ahorra simular ecosistemas; simplemente reacciona con terror narrativo cuando el código pone un lobo en su granja.

### 3.10. Progreso Tecnológico Viral (Memética SIR)
La tecnología no se "investiga" ni hay árboles estáticos de progreso. Si un artesano inventa el arado de hierro (RNG basado en stats), es un "Meme" que contagia a otros bajo el modelo epidemiológico SIR. Cuando suficientes agentes "enferman" de esta idea nueva, la producción del reino mejora masivamente de un plumazo y se refleja en el Libro de Crónicas.

### 3.11. Sistema de Disuasión y Efecto Panóptico
El sistema mide matemáticamente el "Calor/Visibilidad". Si hay guardias cerca, la ecuación ($TensiónOculta = Hambre \times \frac{Odio}{Riesgo}$) disuade automáticamente la criminalidad sin consultar al LLM. Sin embargo, el LLM lee el valor alto de "Tensión Oculta", lo que lo induce a generar de forma paranoica charlas sobre golpes de estado clandestinos a espaldas de la seguridad pública.

### 3.12. Macro-Entidades Fantasma (Autopoiesis Institucional)
Instituciones como el "Gremio de Herreros" o "La Guardia Real" no son solo grupos de agentes, son *Autómatas Matemáticos de Estado*. Tienen su propia "Tesorería" e "Intimidación". Operan como un agujero negro que emite sentencias, cobra multas automáticas y altera los precios base de los mercados. Los aldeanos de IA interactúan con ellas y les temen como si fuesen deidades sin rostro.

---

## 4. El Cerebro Cognitivo (La Capa de LlMs/SLMs)

### 4.1. El Triángulo de Consciencia (Asignación de Recursos)
* **Tier 1 (Campesinos - Phi-3/Modelos de 1-2B):** Responden a triggers (ve un robo, sufre hambre extrema). Modelos microscópicos locales que corren en CPU o lógica If/Else de las mates superiores si no pasa nada.
* **Tier 2 (Nobles - Llama 3/Mistral 8B - GPU Local):** Activos periódicamente para juzgar, conspirar o emitir respuestas ante quejas.
* **Tier 3 (Rey y Mega Eventos - IA Premium Vía API/Gran Modelo Local):** Intervenciones clave de altísimo nivel.

### 4.2. Legado y "Testamento Cognitivo"
Cuando un agente muere, su sucesor (el hijo) no empieza en blanco. Hereda un archivo que resume sus *odio, lealtades, y compromisos* generados por la IA paterna. El hijo de un noble odiará al Rey orgánicamente porque su familia porta ese trauma.

### 4.3. Paranoia y Teléfono Escacharrado Controlado
Las desfiguraciones y "alucinaciones" del modelo de la IA se asumen como *feature*. Si un Agente Paranoico recibe un rumor normal, su reflexión agravará el contexto creando una conspiración ficticia internamente y actuando luego en consecuencia. 

### 4.4. Leyes, Edictos, Rituales y Cismas (Sistemas Emergentes)
El sistema LLM genera prompts de sistema dinámicos a partir de eventos:
* **Leyes Políticas:** Si el rey ordena castigar el hambre, inyecta su edicto como regla global de LLM al resto del reino.
* **Religión/Tradiciones:** Si una anomalía matemática de clima sucede y un campesino (SLM) la declara "signo divino", esto puede propagarse creando rituales o facciones fanáticas independientes a largo plazo.
* **Facciones:** Fomentadas por convergencia de reflexiones ("El pan está caro, unámonos para derrocar al Duque").

---

## 5. Diseño y Jugabilidad (UX y Observación)

### 5.1 Sistema de Nodos Espaciales
No se computan metros cuadrados inútiles. El mundo está basado en Zonas Semánticas conectadas ("La Aldea", "Los Campos", "El Castillo"). Mientras los agentes viajan entre ellos sufren tiempos muertos matemáticamente, siendo susceptibles a intercepciones y peligros, ahorrando renders y cálculos absurdos.

### 5.2. Ventana del Alma (Soul Window)
La UI definitiva. Como en *Dwarf Fortress* interactivo; haces clic en un agente en su terminal/visualizador y ves su ELO Social, sus Vectores Emocionales, sus necesidades biométricas, y su memoria reciente para descubrir los entresijos silenciosos.

### 5.3. El Grafo de Relaciones
Una visualización del respeto y el odio latentes dictaminados por los modelos ELO y PAD de cada NPC en relación a todos los habitantes.

### 5.4. El Libro de Crónicas Automático
Mientras el jugador deje el juego inactivo o en x3 de velocidad, el sistema de LLMs toma un resumen en background de los sucesos matemáticos que rompieron los umbrales (ej: Rebeliones Sigmoides cruzadas, Caídas bruscas de ELO del soberano) redactando una crónica épica e histórica ("El Día de la Cosecha Sangrienta...").

---

## 6. Análisis de Mercado y Audiencia Objetivo

### 6.1 Audiencia Objetivo (Target Audience)
Auren está dirigido a un público de **jugadores "System-Driven" (impulsados por sistemas)** y amantes de los simuladores emergentes.
* **El Jugador de Gestión / God Games:** Fan de títulos como *RimWorld*, *Dwarf Fortress* o *Crusader Kings III*. Buscan complejidad, intriga política, observar dinastías caer y disfrutar del lema *"Perder es divertido"* si la historia resultante es épica.
* **El Entusiasta Tecnológico:** Usuarios fascinados por el estado del arte de la Inteligencia Artificial que buscan ir más allá del simple "chatear con ChatGPT" y quieren ver sistemas multi-agente vivos interactuando de forma real y asíncrona.

### 6.2 Análisis de Competencia y Hueco de Mercado
Actualmente el mercado sufre un abismo entre dos extremos que no se tocan, generando nuestra ventaja competitiva:
1. **Los Juegos Comerciales (RimWorld):** Tienen sistemas económicos geniales, pero su IA es 100% predecible (If/Else). Los personajes no tienen "alma", lenguaje natural, ni memoria dinámica profunda; la trama la imagina el jugador, no la escribe el ente.
2. **Los Experimentos Académicos IA (Smallville):** Usan LLMs para que agentes hablen, pero carecen de matemáticas de videojuegos optimizadas. Son simulaciones excesivamente lentas, sin "Game Loop", sin economía, y que colapsan técnicamente muy rápido porque usan LLMs como motores de físicas.

**Nuestra Ventaja (El Hueco):** Auren puentea por fin estos dos mundos. Proporcionamos la **estabilidad técnica adictiva y optimizada** de un clásico juego de gestión matemática, recubierto por un **motor cognitivo hiper optimizado (LLMs destilados)** que inyecta alma, memoria y conspiraciones en rico lenguaje natural. Ningún juego comercial AAA está haciendo esto hoy en sistemas locales de PC.
