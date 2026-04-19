# 💰 Metodología de Precios — Reino de Auren
> **Versión**: 1.0 | Para usar con el motor económico Auren v3.0  
> **Principio**: Todo precio inicial se obtiene combinando 3 métodos en cascada — nunca se inventa.

---

## Índice

1. [Por qué no inventar precios](#1-por-qué-no-inventar-precios)
2. [Los 3 Métodos](#2-los-3-métodos)
   - [Método 1 — Coste + Margen](#método-1--coste--margen-el-suelo)
   - [Método 2 — Poder Adquisitivo](#método-2--poder-adquisitivo-el-techo)
   - [Método 3 — Equilibrio O&D](#método-3--equilibrio-od-el-precio-inicial)
3. [La Banda de Precios](#3-la-banda-de-precios)
4. [Fórmula Universal de Precio Inicial](#4-fórmula-universal)
5. [Elasticidades — Tabla de Referencia](#5-elasticidades)
6. [Convergencia Walras — Cómo el precio se autorregula](#6-convergencia-walras)
7. [Cómo añadir un producto nuevo — Protocolo completo](#7-protocolo-nuevo-producto)
8. [Caso práctico: Cerveza en la Taberna](#8-caso-práctico-cerveza)
9. [Caso práctico: Herramienta de hierro](#9-caso-práctico-herramienta)
10. [Tabla de precios del Reino](#10-tabla-de-precios)
11. [Alertas y señales del sistema](#11-alertas)

---

## 1. Por qué no inventar precios

Un precio inventado es una **suposición disfrazada de dato**. Tarde o temprano el sistema colapsa porque:

- Si el precio es **demasiado bajo**: el productor vende a pérdida → deja de producir → escasez → el precio explota de golpe (inestabilidad).
- Si el precio es **demasiado alto**: nadie puede comprar → el productor acumula stock → baja de golpe el precio → el productor quiebra.
- Si el precio **no refleja los costes reales**: el dinero del reino fluye en la dirección equivocada y la economía se drena en silencio hasta el colapso.

El precio inicial correcto es aquel que:

```
SUELO ≤ P_inicial ≤ TECHO

SUELO  = mínimo para que el productor no quiebre
TECHO  = máximo que el mercado puede pagar
```

Y se pone justo en el **punto de equilibrio** dentro de esa banda.

---

## 2. Los 3 Métodos

### Método 1 — Coste + Margen (el Suelo)

> "¿Cuánto me cuesta producirlo? ¿Cuánto necesito ganar para seguir?"

```
Coste_total = Σ(input_i × precio_i) + coste_trabajo

Precio_suelo = Coste_total × (1 + margen_mínimo)
```

**Desglose del coste de trabajo:**

```
Coste_trabajo = (salario_diario / panes_dia) × ticks_dedicados / ticks_totales

Ejemplo panadero (2 panaderos, 35 panes, salario 55M/día c/u):
  Coste_trabajo = 55 / 17.5 = 3.14M por pan
```

**Márgenes mínimos recomendados por gremio:**

| Rol productor | Margen mínimo | Razón |
|---|---|---|
| Campesino | 10% | Bajo riesgo, producto sin elaborar |
| Panadero | 20% | Transformación + riesgo de quema |
| Almacenero | 15% | Logística + mermas de stock |
| Artesano | 30% | Alta especialización |
| Tabernero | 40% | Ocio es elástico — pueden no venir |

**Ejemplo completo — Pan:**

```
Inputs:
  2 trigo × 8M = 16M (coste materia prima)

Trabajo:
  salario_panadero / panes_panadero = 55M / 17.5 = 3.14M

Overhead (energía, mermas, tiempo limpieza):
  15% del raw → 16M × 0.15 = 2.4M

Coste total:  16 + 3.14 + 2.4 = 21.54M

Margen mínimo panadero (20%): 21.54 × 1.20 = 25.85M  ← precio mayorista mínimo
Margen almacenero  (22%):     25.85 × 1.22 = 31.54M  ← precio retail mínimo (SUELO)
```

> **El suelo del pan es ~32M**. Cualquier precio por debajo rompe la cadena de producción.

---

### Método 2 — Poder Adquisitivo (el Techo)

> "¿Cuánto puede pagar el comprador sin dejar de comer?"

```
Techo_precio = Ingreso_diario_comprador × fracción_destinada_al_bien
```

**Presupuestos por gremio en Auren:**

| Gremio | Ingreso/día | Comida (55%) | Ocio (15%) | Herramientas (10%) |
|---|---|---|---|---|
| Campesino | 180 M | 99 M | 27 M | 18 M |
| Panadero | 787 M | 433 M | 118 M | 79 M |
| Noble | 190 M | 105 M | 28 M | 19 M |
| Almacenero | 3 850 M | 2 118 M | 578 M | 385 M |
| Rey | 450 M | 248 M | 68 M | 45 M |

> El **techo lo marca el comprador más pobre** que necesita el bien.  
> Para el pan: el campesino (el más pobre) tiene 99M para comida → techo del pan = 99M por día.  
> Si consume 1 pan/día: **techo unitario = 99M**.

**Fórmula:**

```
Techo_unitario = Presupuesto_categoría / consumo_diario_previsto

Pan:        99M / 1 pan   = 99M por pan
Cerveza:    27M / 1 cerv  = 27M por cerveza
Herramienta: 18M / 0.1   = 180M (se compra cada 10 días)
```

---

### Método 3 — Equilibrio O&D (el Precio Inicial)

> "Dado lo que se produce y lo que se demanda, ¿cuál es el precio natural?"

```
P* = P_ref × (Qd / Qs) ^ (1 / (ε_d + ε_s))

Donde:
  P_ref  = precio de referencia (cualquier precio válido de arranque)
  Qd     = cantidad demandada al día (calculada por necesidad)
  Qs     = cantidad ofertada al día (calculada por capacidad)
  ε_d    = elasticidad-precio de la demanda
  ε_s    = elasticidad-precio de la oferta
```

**Ejemplo — Pan con datos de Auren:**

```
P_ref = 100M   (precio tentativo de referencia)
Qd    = 35 panes/día  (25 base + 40% buffer)
Qs    = 38 panes/día  (2 panaderos × 19 panes c/u)

ε_d = 0.55  (comida — inelástica)
ε_s = 0.40  (panadería — semi-flexible)

P* = 100 × (35/38)^(1/0.95)
   = 100 × (0.921)^(1.053)
   = 100 × 0.914
   = 91.7M
```

> Con oferta ligeramente mayor que demanda (38 > 35), el precio cae un poco bajo la referencia — correcto. El almacenero añade su margen → precio retail: 91.7 × 1.20 = **110M** ✓

---

## 3. La Banda de Precios

Todo precio inicial debe caer dentro de:

```
SUELO  ≤  P_inicial  ≤  TECHO

       ↑                   ↑
   Mínimo para         Máximo que
   no quebrar           aguanta el
   el productor          mercado
```

**Visualización:**

```
Pan:
  ──────────────────────────────────────────────
  |    SUELO    |         ZONA VÁLIDA       | TECHO |
  32M          60M       [110M elegido]     99M
                              ↑
                         precio inicial

Cerveza:
  ──────────────────────────────────────────────
  |  SUELO  |       ZONA VÁLIDA        | TECHO |
  18M       20M        [27M]           27M
                          ↑
                    ajustado en el techo
                    (mercado de ocio — elástico)
```

Si `SUELO > TECHO`: el producto **no es viable** con los parámetros actuales.  
Soluciones: bajar costes de producción, aumentar ingresos de los compradores, o no lanzar el producto.

---

## 4. Fórmula Universal

Para cualquier producto nuevo, la secuencia exacta es:

```
PASO 1 — Calcular el SUELO:
  C_raw    = Σ(unidades_input × P_input)
  C_labor  = salario_dia_productor / unidades_dia
  C_over   = C_raw × 0.15          (overhead fijo recomendado)
  C_total  = C_raw + C_labor + C_over
  P_suelo  = C_total × (1 + margen_minimo_productor)
             × (1 + margen_minimo_distribuidor)   ← si hay intermediario

PASO 2 — Calcular el TECHO:
  P_techo  = Ingreso_diario_comprador_mas_pobre
             × fraccion_presupuesto_categoria
             / consumo_diario_previsto

PASO 3 — Verificar viabilidad:
  Si P_suelo > P_techo → PRODUCTO INVIABLE → revisar costes o ingresos
  Si P_suelo ≤ P_techo → continuar

PASO 4 — Calcular P* (equilibrio O&D):
  Qd = N_compradores × consumo_diario × demanda_potencial
  Qs = N_productores × produccion_diaria
  P* = P_ref × (Qd / Qs)^(1 / (ε_d + ε_s))

PASO 5 — Ajustar dentro de la banda:
  P_inicial = clamp(P*, P_suelo, P_techo)

PASO 6 — Activar ajuste Walras (día a día):
  ΔP = α × (Qd_real - Qs_real) / Qs_real × P_actual
  P_siguiente = P_actual + ΔP
  P_siguiente = clamp(P_siguiente, P_suelo, ∞)  ← nunca bajo el suelo
```

---

## 5. Elasticidades

La elasticidad mide **cuánto cambia la cantidad cuando cambia el precio**.

```
ε = -ΔQ/Q / ΔP/P

ε alto (>1)  = elástico    → compradores/vendedores responden mucho al precio
ε bajo (<1)  = inelástico  → responden poco (necesidad básica o monopolio)
```

### Tabla de referencia para Auren

| Tipo de bien | ε_demanda | ε_oferta | Justificación |
|---|---|---|---|
| Pan (alimento básico) | 0.55 | 0.40 | Necesidad — no se puede prescindir |
| Trigo (input industrial) | 0.70 | 0.50 | Sustituto parcial — panadero ajusta receta |
| Agua | 0.20 | 0.00 | Infinita y gratuita — no aplica O&D |
| Cerveza (ocio) | 0.70 | 0.60 | Lujo — si sube mucho, van menos a la taberna |
| Herramienta | 0.40 | 0.70 | Lenta sustitución, producción flexible |
| Harina (semi-elaborado) | 0.60 | 0.45 | Entre trigo y pan |
| Tela/ropa | 0.65 | 0.55 | No urgente pero periódica |
| Madera | 0.50 | 0.80 | Fácil producir más, no urgente |

### Cómo elegir ε para un nuevo producto

```
¿El comprador puede vivir sin él?
  NO → ε_d = 0.20–0.55  (inelástico)
  SÍ → ε_d = 0.55–0.90  (elástico)

¿El productor puede cambiar cantidad rápido?
  SÍ → ε_s = 0.50–0.80  (oferta flexible)
  NO → ε_s = 0.20–0.40  (oferta rígida)
```

---

## 6. Convergencia Walras

El ajuste diario Walras garantiza que cualquier precio inicial incorrecto **converja al equilibrio automáticamente** sin intervención manual.

**Fórmula de ajuste diario:**

```
P_t+1 = P_t × (1 + α × (Qd_t - Qs_t) / Qs_t)

α = 0.08  (velocidad de ajuste recomendada)
```

**Ejemplo de convergencia — Pan iniciado a 60M (muy bajo):**

| Día | P (M) | Qd | Qs | Gap | P siguiente |
|---|---|---|---|---|---|
| 1 | 60.0 | 45.3 | 31.5 | +43.9% | 62.1 |
| 2 | 62.1 | 44.5 | 31.9 | +39.3% | 64.1 |
| 3 | 64.1 | 43.7 | 32.3 | +35.3% | 65.9 |
| 5 | 67.5 | 42.5 | 33.0 | +28.6% | 69.1 |
| 10 | 74.2 | 40.3 | 34.3 | +17.6% | 75.2 |
| ~25 | ~91.7 | 37.8 | 37.8 | 0% | **91.7 ← P*** |

> Partiendo de 60M, el sistema encuentra P*≈91.7M en ~25 días sin intervención.  
> El precio inicial incorrecto solo causa un **período transitorio**, no un colapso.

**Velocidad de convergencia según α:**

| α | Días hasta P* | Riesgo de oscilación |
|---|---|---|
| 0.02 | ~100 días | Muy bajo (sistema lento) |
| 0.08 | ~25 días | Bajo (recomendado) |
| 0.15 | ~14 días | Medio |
| 0.30 | ~8 días | Alto — puede oscilar |
| 0.50 | ~5 días | Muy alto — inestable |

> Con `α = 0.08`, cualquier error inicial se corrige en menos de 1 mes de juego.  
> No hace falta acertar el precio inicial — solo evitar que esté fuera de la banda.

---

## 7. Protocolo — Nuevo Producto

Checklist completo para añadir cualquier bien o servicio al reino:

```
□ 1. DEFINIR EL BIEN
      Nombre, descripción, categoría (comida / herramienta / ocio / materia prima)
      ¿Es bien final o input de otro bien?

□ 2. DEFINIR LA CADENA DE PRODUCCIÓN
      Inputs: ¿qué materias primas y en qué cantidades?
      Productor: ¿qué gremio lo fabrica? ¿hay que crear uno nuevo?
      Distribuidor: ¿pasa por el almacén o venta directa?

□ 3. CALCULAR EL SUELO (Método 1)
      C_raw    = Σ(qty_input × P_input)
      C_labor  = salario_productor / unidades_dia
      C_over   = C_raw × 0.15
      P_suelo  = (C_raw + C_labor + C_over) × (1 + margen_min)

□ 4. CALCULAR EL TECHO (Método 2)
      Identificar comprador más pobre
      Categoría de gasto (comida, ocio, herramienta…)
      P_techo = ingreso × fraccion_cat / consumo_diario

□ 5. VERIFICAR VIABILIDAD
      P_suelo < P_techo → ✅ viable
      P_suelo ≥ P_techo → ❌ revisar o descartar

□ 6. CALCULAR P* (Método 3)
      Estimar Qd y Qs iniciales
      Elegir ε_d y ε_s de la tabla de referencia
      P* = P_ref × (Qd/Qs)^(1/(ε_d+ε_s))
      P_inicial = clamp(P*, P_suelo, P_techo)

□ 7. DEFINIR FLUJOS ECONÓMICOS
      ¿Quién paga a quién?
      ¿Hay diezmo del Rey sobre esta transacción?
      ¿Cambia el balance de algún actor existente?

□ 8. DEFINIR HORARIO
      ¿Cuándo se produce? (ticks de producción)
      ¿Cuándo se vende? (bloque mañana / tarde)
      ¿Cuánto tiempo lleva la transacción?

□ 9. ACTIVAR WALRAS
      Añadir el bien al motor de ajuste diario
      Configurar α = 0.08 (puede ser diferente por bien)
      Definir P_min_hard = P_suelo (nunca baja del suelo)

□ 10. MONITOREAR 30 DÍAS
      ¿El precio converge sin oscilar?
      ¿El productor tiene balance positivo?
      ¿El comprador puede seguir comprando?
```

---

## 8. Caso Práctico — Cerveza

**Objetivo**: Activar la Taberna (Nodo 51,49) con un producto que genere flujo económico.

### Paso 1 — Definir el bien

```
Nombre:      Cerveza
Categoría:   Ocio (no esencial)
Productor:   Tabernero (nuevo agente, o el Noble como inversor)
Distribuidor: Venta directa en Taberna — sin almacén
Input:        1 unidad de trigo + agua (gratuita de la Fuente)
```

### Paso 2 — Cadena de producción

```
Campesino → vende trigo excedente extra al tabernero
Tabernero → fermenta (proceso: 5 ticks/barril de 10 cervezas)
Tabernero → vende directamente en Taberna
```

### Paso 3 — SUELO

```
C_raw    = 1 trigo × 8M = 8M
C_labor  = salario_tabernero / cervezas_dia = 40M / 25 = 1.6M
C_over   = 8M × 0.15 = 1.2M
C_total  = 8 + 1.6 + 1.2 = 10.8M

Margen mínimo tabernero (40%): 10.8 × 1.40 = 15.12M

SUELO = 15.12M  →  redondeado: 16M
```

### Paso 4 — TECHO

```
Comprador más pobre: Campesino (180M/día)
Categoría: Ocio (15% del presupuesto)
Presupuesto ocio campesino: 180 × 0.15 = 27M

Consumo diario previsto: 1 cerveza/visita, 1 visita/día (max)

TECHO = 27M por cerveza
```

### Paso 5 — Viabilidad

```
SUELO = 16M ≤ TECHO = 27M  →  ✅ VIABLE

Banda disponible: [16M, 27M] — 11M de margen
```

### Paso 6 — Precio de Equilibrio

```
Qd = N_agentes × probabilidad_visita_dia
   = 25 × 0.30 = 7.5 → 8 cervezas/día promedio
   (no todos van todos los días — ocio es esporádico)

Qs = 25 cervezas/día (tabernero produce para demanda potencial)

ε_d = 0.70  (ocio — elástico)
ε_s = 0.60

P* = 27 × (8/25)^(1/(0.70+0.60))
   = 27 × (0.32)^(0.769)
   = 27 × 0.415
   = 11.2M  ← por debajo del suelo

P_inicial = clamp(11.2, 16, 27) = 16M  ← usar el suelo como precio inicial
```

> El precio de equilibrio puro queda por debajo del suelo porque hay **mucha más oferta  
> que demanda**. Solución: el tabernero reduce producción a ~10 cervezas/día.

**Con Qs = 10:**

```
P* = 27 × (8/10)^(0.769)
   = 27 × (0.80)^(0.769)
   = 27 × 0.843
   = 22.8M  →  redondeado: 23M
```

```
P_inicial = clamp(23M, 16M, 27M) = 23M  ✅
```

### Paso 7 — Flujos económicos

```
Tabernero produce 10 cervezas/día:
  Coste trigo:     10 × 8M = 80M
  Ingreso ventas:  10 × 23M = 230M
  Ganancia bruta:  150M/día
  Diezmo rey (10% del margen): 150 × 0.10 = 15M
  Ganancia neta:   135M/día

Rey recibe:       +15M/día extra de diezmo
Campesinos venden: 10 trigo extra/día (+80M ingreso total al campo)
```

### Paso 8 — Horario Taberna

```
T=275–367  (18:00–22:00): Taberna abierta — venta de cerveza
T=0–46     (06:00–08:00): Tabernero prepara barriles del día
T=46–92    (08:00–10:00): Tabernero compra trigo al almacén (si no vino campesino)
```

---

## 9. Caso Práctico — Herramienta de Hierro

**Objetivo**: Crear un bien de capital que mejore la productividad de los campesinos.

### Definición

```
Nombre:        Herramienta de hierro (azada)
Categoría:     Capital de trabajo (no se consume diariamente)
Efecto:        Campesino con herramienta → +15% cosecha
Durabilidad:   10 días antes de necesitar reposición
Productor:     Herrero (nuevo gremio — 1 agente)
Input:         3 trigo equivalente en metal (tratado como 24M de coste fijo)
```

### SUELO

```
C_raw    = 24M (materia prima metal)
C_labor  = salario_herrero / herramientas_dia = 60M / 2 = 30M
C_over   = 24M × 0.15 = 3.6M
C_total  = 57.6M

Margen artesano (30%): 57.6 × 1.30 = 74.9M

SUELO = 75M
```

### TECHO

```
Comprador: Campesino
Categoría: Herramientas (10% del presupuesto)
Presupuesto herramientas: 180 × 0.10 = 18M/día
Durabilidad: 10 días → el campesino puede gastar 18M × 10 = 180M cada 10 días

TECHO = 180M
```

### Precio de Equilibrio

```
Qd = 19 campesinos × (1 herramienta / 10 días) = 1.9 → 2 herramientas/día
Qs = 2 herramientas/día (herrero produce 2/día)

ε_d = 0.40  (bien de capital — poco elástico)
ε_s = 0.70  (producción ajustable)

P* = 180 × (2/2)^(1/(0.40+0.70))
   = 180 × 1.00^(0.909)
   = 180M  ← exactamente en el techo cuando Qd=Qs

Con Qd/Qs = 1: P* = P_ref = 180M
```

```
P_inicial = clamp(180M, 75M, 180M) = 148M  (usando 82% del techo como margen)
```

### Cálculo del ROI para el Campesino

```
Inversión: 148M cada 10 días = 14.8M/día
Beneficio: +15% de 25 trigo = +3.75 trigo × 8M = 30M/día extra

ROI = (30M - 14.8M) / 14.8M = +102%  por día

→ La herramienta se paga a sí misma y genera 15.2M/día extra de beneficio neto.
→ El campesino QUIERE comprala — no hace falta obligarle.
```

---

## 10. Tabla de Precios del Reino

| Bien | SUELO | P_inicial | TECHO | α Walras | ε_d | ε_s | Estado |
|---|---|---|---|---|---|---|---|
| Pan (retail) | 32 M | 110 M | 99 M | 0.08 | 0.55 | 0.40 | ⚠️ revisar techo |
| Trigo | 5 M | 8 M | 40 M | 0.08 | 0.70 | 0.50 | ✅ OK |
| Cerveza | 16 M | 23 M | 27 M | 0.10 | 0.70 | 0.60 | ✅ OK |
| Harina | 25 M | 32 M | 40 M | 0.08 | 0.60 | 0.45 | ✅ OK |
| Herramienta | 75 M | 148 M | 180 M | 0.06 | 0.40 | 0.70 | ✅ OK |
| Tela/ropa | 40 M | 72 M | 90 M | 0.08 | 0.65 | 0.55 | ✅ OK |
| Madera | 15 M | 22 M | 36 M | 0.10 | 0.50 | 0.80 | ✅ OK |

> **Nota sobre el Pan**: El suelo calculado (32M) es inferior al precio inicial (110M) porque  
> el precio inicial incluye los márgenes del almacenero sobre el mayorista. El suelo  
> del panadero (mayorista) es ~26M — perfectamente viable.

---

## 11. Alertas y Señales del Sistema

El motor de precios emite señales automáticas cuando algo va mal:

| Señal | Condición | Causa probable | Acción |
|---|---|---|---|
| 🔴 Quiebra productiva | `P_actual < P_suelo` | α muy alto, shock externo | Ajustar α o inyectar subsidio |
| 🟡 Inflación leve | `P > 1.30 × P_inicial` | Qd > Qs prolongado | Aumentar Qs o liberar reservas |
| 🔴 Inflación severa | `P > 1.80 × P_inicial` | Escasez grave / crisis | Intervención del Rey inmediata |
| 🟡 Deflación | `P < 0.70 × P_inicial` | Qs >> Qd | Reducir producción o aumentar demanda |
| 🔴 Producto inviable | `P_suelo > P_techo` | Costes demasiado altos | Rediseñar o no lanzar |
| 🟢 Equilibrio estable | `|Qd - Qs| / Qs < 0.05` | Sistema converge | No intervenir |

---

*Metodología de Precios — Proyecto Auren v1.0 | Compatible con motor económico v3.0*
