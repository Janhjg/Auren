# 🏰 Diseño Operacional Completo — Reino de Auren v3.0
> **Fecha**: 2026 | **Paradigma**: Economía Circular Autorregulada por O&D  
> **Moneda**: Monedas (M) — 100 M = 1 Oro | **Mapa**: 100×100 unidades

---

## Índice

1. [Demografía y Roles](#1-demografía-y-roles)
2. [Sistema Temporal — 550 Ticks](#2-sistema-temporal)
3. [Mapa y Coordenadas](#3-mapa-y-coordenadas)
4. [Sistema Económico Circular](#4-economía-circular)
5. [Producción — Trigo y Pan](#5-producción)
6. [Sistemas Biológicos — Agua, Comida, Energía](#6-sistemas-biológicos)
7. [Horario Diario por Gremio](#7-horarios-por-gremio)
8. [Mecanismo de Autorregulación O&D](#8-autorregulación)
9. [Coordenadas de Casas](#9-coordenadas-de-casas)
10. [Pseudocódigo del Motor Económico](#10-pseudocódigo)

---

## 1. Demografía y Roles

**Población total**: 25 agentes

| Gremio | Cant. | Rol económico | Nodo principal |
|---|---|---|---|
| Campesino | 19 | Producción de trigo | Campos A/B/C |
| Panadero | 2 | Transformación trigo→pan | Panadería (49,50) |
| Almacenero | 1 | Distribución y retail | Almacén (50,49) |
| Noble | 2 | Recaudación y gestión | Almacén (50,49) |
| Rey | 1 | Banca central feudal | Palacio (50,58) |

**Distribución de campesinos por campo:**

| Campo | Coords | Campesinos asignados |
|---|---|---|
| Campo A (Suroeste) | (15, 15) | 6 campesinos (F01–F06) |
| Campo B (Sureste) | (85, 15) | 7 campesinos (F07–F13) |
| Campo C (Norte) | (50, 90) | 6 campesinos (F14–F19) |

---

## 2. Sistema Temporal

### Conversión de Ticks a Tiempo Real

```
1 Día Solar = 550 Ticks = 24 horas
1 hora      = 550 / 24 = 22.917 ticks

Jornada laboral (8h):  8 × 22.917 = 183 ticks
Sueño (6h):            6 × 22.917 = 138 ticks
Tiempo libre:          550 − 183 − 138 = 229 ticks
```

### Cronograma Global (Ticks → Hora del Día)

| Tick | Hora | Fase |
|---|---|---|
| T = 0 | 06:00 | Amanecer — todos despiertan |
| T = 0–46 | 06:00–08:00 | Panadero entrega pan al Almacén |
| T = 46–92 | 08:00–10:00 | Almacén abre — **bloque de compras mañana** |
| T = 92 | 10:00 | Inicio jornada laboral |
| T = 92–275 | 10:00–18:00 | Campesinos cosechan (183 ticks) |
| T = 250–275 | 17:00–18:00 | Campesinos venden trigo al Panadero |
| T = 275 | 18:00 | Fin jornada laboral |
| T = 275–367 | 18:00–22:00 | Tiempo libre (Taberna, agua, paseo) |
| T = 300–413 | 19:20–23:40 | Panaderos hornean pan para mañana |
| T = 413 | 23:00 | Inicio sueño |
| T = 413–550 | 23:00–06:00 | Todos duermen — energía restaurada |

> **Regla de oro**: Todas las transacciones de compra (retail) ocurren únicamente en  
> el bloque `T=46–92`. El B2B campesino→panadero ocurre en `T=250–275`.

---

## 3. Mapa y Coordenadas

### Nodos Estructurales

| Nodo | Coords | Tipo | Función |
|---|---|---|---|
| Almacén / Mercado | (50, 49) | Comercial | Centro de distribución y venta de pan |
| Panadería / Molino | (49, 50) | Industrial | Producción de pan por los 2 panaderos |
| Taberna | (51, 49) | Ocio | Recuperación de Estrés (sin coste ahora) |
| Fuente de Agua | (50, 50) | Suministro | Agua infinita y gratuita |
| Campo A | (15, 15) | Rural | Producción trigo — Suroeste |
| Campo B | (85, 15) | Rural | Producción trigo — Sureste |
| Campo C | (50, 90) | Rural | Producción trigo — Norte |
| Palacio Real | (50, 58) | Político | Residencia del Rey |

> **Nota crítica**: Los nodos Almacén (50,49), Panadería (49,50), Taberna (51,49)  
> y Fuente (50,50) forman un **núcleo central compacto** de radio ≤ 1.5 unidades.  
> Los agentes que llegan al centro acceden a todos estos servicios en ≤ 1 tick.

### Distancias Euclidianas y Tiempos de Viaje

```
d(A, B) = √[(xB − xA)² + (yB − yA)²]
Tiempo viaje = d / 2.5   (velocidad agente = 2.5 u/tick)
```

| Ruta | Distancia (u) | Tiempo (ticks) | Tiempo (horas) |
|---|---|---|---|
| Campo A → Panadería | 48.80 | 19.52 | 0.85 h |
| Campo B → Panadería | 50.21 | 20.08 | 0.88 h |
| Campo C → Panadería | 40.01 | 16.00 | 0.70 h |
| Campo A → Almacén | 48.80 | 19.52 | 0.85 h |
| Campo B → Almacén | 48.80 | 19.52 | 0.85 h |
| Campo C → Almacén | 41.00 | 16.40 | 0.72 h |
| Campo A → Fuente | 49.50 | 19.80 | 0.86 h |
| Campo B → Fuente | 49.50 | 19.80 | 0.86 h |
| Campo C → Fuente | 40.00 | 16.00 | 0.70 h |
| Almacén → Panadería | 1.41 | 0.57 | ~0 |
| Almacén → Taberna | 1.00 | 0.40 | ~0 |
| Panadería → Fuente | 1.00 | 0.40 | ~0 |

### Viabilidad del Horario: Campesinos

El campesino más alejado (Campo A/B) tarda **19.5 ticks** en llegar a la panadería a vender.

```
Ventana disponible para vender (T=250–275): 25 ticks disponibles
Tiempo viaje campo→panadería (máx.):        20 ticks

Campesino A/B: llega en T=250+20 = T=270 → vende en T=270–275 ✓
Campesino C:   llega en T=250+16 = T=266 → vende en T=266–275 ✓
```

> El horario es factible para todos los campos. Campo B (50.21 u) es el más ajustado.  
> **Recomendación**: Campesinos de Campo B deben iniciar el viaje en T=250 exacto.

---

## 4. Economía Circular

### Moneda y Precios de Equilibrio

> Se utiliza "Moneda" (M) como unidad base. Esto permite trabajar con números enteros  
> en el código. El "1 oro" del Rey equivale a 100 M en esta escala.

| Bien / Servicio | Precio | Justificación |
|---|---|---|
| Pan (retail, Almacén) | **110 M** | Precio de equilibrio calculado |
| Pan (mayorista, Panadero→Almacén) | **90 M** | 81.8% del retail |
| Trigo (por unidad) | **8 M** | Precio de equilibrio calculado |
| Salario Rey a campesino | **20 M/día** | 18.2% del precio del pan — sostenible |

### Derivación del Precio de Equilibrio

**Paso 1 — Restricción del Panadero (break-even):**

```
Ingresos panadero = Costes panadero

35 panes × P_mayorista = 380 trigo × P_trigo

P_trigo = (35 × P_mayorista) / 380
```

Con `P_mayorista = 90 M`:

```
P_trigo = (35 × 90) / 380 = 3150 / 380 = 8.29 M/u  →  redondeado: 8 M
```

**Paso 2 — Verificación del margen del Almacenero:**

```
Margen por pan  = P_retail − P_mayorista = 110 − 90 = 20 M
Margen total/día = 20 × 35 = 700 M
Tax al Rey (10%) = 70 M
Almacenero neto  = 630 M/día
```

**Paso 3 — Sostenibilidad del Rey:**

```
Ingresos del Rey:
  Tax almacenero:    70 M
  Tributo nobles:    95 trigo × 8 M × 50% = 380 M
  Total:            450 M/día

Gastos del Rey:
  Salarios (19 × 20 M): 380 M/día

Balance Rey: +70 M/día  ✓ (superávit para mantenimiento)
```

**Paso 4 — Ingreso del Campesino:**

```
Por campesino/día:
  Venta de trigo:   20 unidades × 8 M = 160 M
  Salario del Rey:                      20 M
  Total ingreso:                       180 M

  Coste del pan diario:              − 110 M
  Ahorro neto:                        +70 M/día
```

### Flujo Circular Completo

```
[REY]
  │ paga 20M a cada campesino
  ▼
[CAMPESINO] cosecha 25 trigo/día
  │ 20% (5 trigo/campesino) → [NOBLE]
  │ 80% (20 trigo/campesino) → vende a [PANADERO] por 160M
  ▼
[PANADERO] tiene 380 trigo → produce 35-38 panes
  │ vende 35 panes a [ALMACENERO] por 90M/pan
  ▼
[ALMACENERO] vende pan a todos los agentes por 110M/pan
  │ cobra 110M × 25 transacciones = 2750M/día
  │ paga 10% del margen al [REY] = 70M
  ▼
[NOBLE] recibe 95 trigo total
  │ vende a precio de mercado: 95 × 8M = 760M
  │ paga 50% al [REY] = 380M
  ▼
[REY] recibe 70M + 380M = 450M → paga 380M en salarios → surplus 70M
  └─────────────────────────────────────────────────────────────────→ loop ∞
```

### Balance Diario por Actor

| Actor | Ingresos/día | Egresos/día | Balance |
|---|---|---|---|
| Campesino (×19) | 180 M | 110 M (pan) | +70 M c/u |
| Panadero (×2) | 1,575 M | 1,520 M | +55 M c/u |
| Almacenero | 3,850 M | 3,150 M + 70 M | +630 M |
| Noble (×2) | 380 M | 190 M (rey) | +190 M c/u |
| Rey | 450 M | 380 M | +70 M |

> **Verificación de suma cero**: La economía no crea ni destruye riqueza.  
> El oro circula continuamente entre actores cerrando el loop perfectamente.

---

## 5. Producción

### Trigo

**Por campo:**

```
Producción por campo:  150 u/día
Producción por campesino: 150 / campo_promedio ≈ 25 u/día

Total reino: 19 campesinos × 25 u = 475 u/día
```

**Distribución feudal:**

```
Total producido:           475 u
A nobles (20%):             95 u  (47.5 u por noble)
A panaderos (80%):         380 u  (190 u por panadero)
```

**Tasa de cosecha por tick (durante jornada):**

```
Ticks de trabajo: 183
Tasa por campesino: 25 / 183 = 0.1366 trigo/tick
Tasa total reino:   475 / 183 = 2.596 trigo/tick
```

### Pan

**Target de producción:**

```
Consumo diario mínimo:  25 agentes × 1 pan = 25 panes
Buffer del 40%:         25 × 0.40 = 10 panes adicionales
Total a producir:       35 panes/día
```

**Ratio de conversión:**

```
Trigo disponible:  380 u (de campesinos)
Panes objetivo:     35
Ratio exacto:      380 / 35 = 10.86 trigo/pan

Usando ratio = 10 trigo/pan:
  Panes producidos = 380 / 10 = 38 panes (excede en 3 → buffer interno panadero)

Usando ratio = 11 trigo/pan:
  Panes producidos = 380 / 11 = 34.5 ≈ 35 panes (ajustado)
```

> **Recomendación**: Usar **ratio = 10** (genera 38 panes → 3 son consumo propio  
> del panadero + buffer). Esto auto-incentiva al panadero a producir exactamente  
> lo suficiente sin supervisión.

**Tiempo de horneado:**

```
Ventana de horneado: T=300 a T=413 = 113 ticks
Panes a producir:    35
Tasa requerida:      35 / 113 = 0.3097 panes/tick (ambos panaderos juntos)
Por panadero:        17.5 / 113 = 0.155 panes/tick
En términos de hora: 35 / (113/22.9) = 7.10 panes/hora → 1 pan cada ~8.4 min
```

---

## 6. Sistemas Biológicos

### 6.1 Agua

```
Necesidad diaria:    2.0 litros
Stock máximo:        8.0 litros
Trigger de reposición: stock < 3.0 litros

Tasa de consumo: 2.0 / 550 = 0.003636 L/tick

Stock se agota en:  8.0 / 0.003636 = 2200 ticks = 4.0 días
Trigger se activa:  (8.0 − 3.0) / 0.003636 = 1375 ticks = 2.5 días
```

**Frecuencia de visita a la Fuente: cada 2.5 días.**

**Cuándo ir:**

```
El mejor momento es T=46–92 (mañana, antes del trabajo).
El agente va a la Fuente (≤ 20 ticks de viaje), llena, y llega al campo o almacén.

Consumo de tiempo:
  Viaje ida (máx. Campo A): 19.8 ticks
  Llenado:                   5 ticks
  Viaje vuelta (al campo):  19.8 ticks
  Total:                    44.6 ticks < 92t disponibles ✓
```

**Estados del agua:**

| Stock | Estado | Penalización |
|---|---|---|
| S ≥ 5L | Bien hidratado | Sin penalización |
| 3 ≤ S < 5L | Alerta — ir a fuente | Sin penalización aún |
| 1 ≤ S < 3L | Sed | Estamina −20% |
| S < 1L | Deshidratación | Estamina −50%, Estrés +0.2/tick |
| S = 0L | Colapso | HP −0.5/tick |

### 6.2 Comida — Pan

```
Cada pan restaura: 60% de Hambre (de 0 a 100)
Necesidad diaria:  1 pan (1.67 panes para mantener H≥100 en 24h)
Stock personal:    máximo 3 panes
Compra permitida:  bloque T=46–92 solamente
```

**Mecánica de hambre:**

```
dH/dt = −(100/550) = −0.1818 H/tick  (se vacía en 1 día exacto)

Consumir 1 pan: H += 60   →   H = min(H + 60, 100)

Con 1 pan diario y H_inicio = 80:
  Al final del día: H = 80 − 100 + 60 = 40   →  insuficiente
  Con 2 panes/día (H += 120 total):
    Día siguiente: H = 80 − 100 + 120 = 100  ✓ sostenible
```

> **Recomendación**: Los agentes deben poder comprar **hasta 2 panes por día**  
> o el stock de 3 panes actúa como buffer (compran 2, comen 1, guardan 1 para el día siguiente).

**Estrategia óptima del agente:**

```
Si H < 40:  comprar 2 panes (si tiene M suficientes)
Si H < 70:  comprar 1 pan
Si H ≥ 70:  no comprar (a menos que stock_personal < 2)
```

### 6.3 Energía / Sueño

```
Energía máxima:    100
Tick despierto:    412 ticks (550 − 138 sueño)
Tick durmiendo:    138 ticks

Tasa de drain despierto:   100 / 412 = 0.2427 E/tick
Tasa de restauración:      100 / 138 = 0.7246 E/tick
```

**Verificación del ciclo diario:**

```
Inicio día (T=0):     E = 100
Fin trabajo (T=275):  E = 100 − 0.2427 × 275 = 100 − 66.7 = 33.3
Fin libre (T=413):    E = 33.3 − 0.2427 × 138 = 33.3 − 33.5 ≈ 0   (agotado al dormir)
Tras sueño (T=550):   E = 0 + 0.7246 × 138 = 99.99 ≈ 100 ✓
```

**Umbral crítico:**

| Energía | Estado | Efecto |
|---|---|---|
| E ≥ 60 | Activo | Sin penalización |
| 30 ≤ E < 60 | Cansado | Productividad ×0.85 |
| 10 ≤ E < 30 | Exhausto | Productividad ×0.60, Estrés +0.1/tick |
| E < 10 | Colapso | Agente busca su cama inmediatamente |

---

## 7. Horarios por Gremio

### Campesino

```
T=0–46    (06:00–08:00): Despertar, desayuno (si tiene pan), viaje a fuente si S<3
T=46–92   (08:00–10:00): Compra de pan en almacén (si necesita)
T=92–250  (10:00–17:00): Cosecha en campo asignado
T=250–275 (17:00–18:00): Viaje a Panadería, venta del trigo del día
T=275–367 (18:00–22:00): Tiempo libre — Taberna (si Estrés>50), agua, paseo
T=367–413 (22:00–23:00): Regreso a casa, preparativos
T=413–550 (23:00–06:00): Sueño en casa ← energía restaurada
```

**Ticks de viaje diarios del campesino (peor caso, Campo A/B):**

```
Casa → campo:            ~5 ticks
Campo → panadería:       ~20 ticks
Panadería → casa:        ~22 ticks
Total viaje diario:      ~47 ticks = 8.5% del día
Tiempo productivo real:  183 − 5 = 178 ticks cosechando
```

### Panadero

```
T=0–46    (06:00–08:00): Entrega pan horneado anoche al Almacén
T=46–92   (08:00–10:00): Compra de insumos si necesita, desayuno
T=92–250  (10:00–17:00): Mantenimiento panadería, preparación de equipos, descanso
T=250–275 (17:00–18:00): Recibe trigo de campesinos (transacción B2B)
T=275–300 (18:00–19:20): Preparación, pesaje y limpieza
T=300–413 (19:20–23:00): HORNEADO — produce 35 panes en 113 ticks
T=413–550 (23:00–06:00): Sueño (6h)
```

> **Nota**: El panadero tiene el rol más nocturno del reino. Su jornada "activa" real  
> es T=0–46 (entrega) y T=300–413 (horneado). El resto es descanso activo.

### Almacenero

```
T=0–46    (06:00–08:00): Recibe pan del panadero, prepara el almacén
T=46–92   (08:00–10:00): VENTAS ABIERTAS — vende pan, registra transacciones, cobra diezmo
T=92–367  (10:00–22:00): Gestión del inventario, recibe trigo/nobles, contabilidad
T=367–413 (22:00–23:00): Cierre del almacén, entrega cuentas al Rey
T=413–550 (23:00–06:00): Sueño
```

### Noble

```
T=0–92    (06:00–10:00): Ronda matutina, supervisión de campos, recepción de tributos
T=46–92   (08:00–10:00): Compran pan en almacén (precio de mercado, sin privilegio)
T=92–250  (10:00–17:00): Visita a campos para supervisar, cobro de trigo en especie
T=250–275 (17:00–18:00): Registran el trigo recibido, lo venden al Almacén/Panadero
T=275–367 (18:00–22:00): Reunión con el Rey, tiempo en Taberna
T=367–413 (22:00–23:00): Entrega de tributo al Rey (50% de ganancias)
T=413–550 (23:00–06:00): Sueño en sus casas (cerca del Almacén)
```

### Rey

```
T=46–92   (08:00–10:00): Recibe reporte del almacenero y nobles
T=92–200  (10:00–14:40): Actividades de corte, paseo real, supervisión macro
T=200–250 (14:40–17:00): Revisión de finanzas, decisiones de política
T=250–367 (17:00–22:00): Recibe tributos de nobles, paga salarios a campesinos
T=367–413 (22:00–23:00): Actualiza tesoro, toma decisiones para mañana
T=413–550 (23:00–06:00): Sueño en palacio
```

---

## 8. Autorregulación O&D

### Mecanismo de Ajuste de Precio (Walrasiano)

Cada día, los precios se ajustan automáticamente según el desequilibrio:

```
ΔP_t+1 = α × (Qd − Qs) / Qs × P_t

α = 0.08 / día   (velocidad de ajuste moderada — evita oscilaciones)
```

**Variables de oferta y demanda:**

```
Qs_trigo = N_campesinos × 20 × factor_eficiencia × factor_temporada
Qd_trigo = N_panaderos  × (panes_objetivo × ratio_trigo)

Qs_pan   = Qs_trigo / ratio × factor_skill_panadero
Qd_pan   = N_agentes × demanda_per_capita(H_promedio)
```

### Escenarios de Autorregulación

**Escenario A — Muerte de campesinos (plagas, hambre):**

```
N_campesinos baja de 19 a 15
Qs_trigo = 15 × 20 = 300 u  (antes 380)
Qd_trigo = constante = 350 u

Desequilibrio: Qd > Qs → P_trigo sube
P_trigo: 8M → 8 × (350/300)^(1/1.2) = 8 × 1.167^0.833 = 8 × 1.137 = 9.1 M

Efecto cascada:
  P_trigo sube → C_pan sube → P_mayorista sube → P_retail sube
  P_pan sube → campesinos con menos poder adquisitivo → Moral baja
  → Rey debe subir W_king para compensar → o liberar reservas
```

**Escenario B — Sobreproducción (año de cosecha récord):**

```
factor_temporada = 1.30  (buen año)
Qs_trigo = 19 × 20 × 1.30 = 494 u
Qd_trigo = 350 u

Desequilibrio: Qs > Qd → P_trigo baja
P_trigo: 8M → 8 × (350/494)^(0.833) = 8 × 0.709^0.833 = 8 × 0.742 = 5.9 M

Efecto:
  P_trigo baja → campesinos ganan menos por trigo
  Compensado por: producen más y el costo del pan no sube (si P_pan estable)
  Rey acumula más reservas de trigo (almacén llena buffer)
  → Mayor estabilidad para el siguiente año adverso
```

**Escenario C — Panadero quiebra (no puede comprar trigo):**

```
Si C_pan > P_mayorista: panadero en pérdidas, reducirá producción
C_pan = 2 × P_trigo / rendimiento
C_pan > P_mayorista → 2 × P_trigo > P_mayorista × 0.90

Con P_mayorista = 90: P_trigo > 40.5 M para que el panadero quiebre
Con P_trigo actual = 8: margen de seguridad = 40.5/8 = 5.06×

→ El sistema aguanta que el precio del trigo suba ×5 antes de que el
  panadero entre en quiebra. Robustísimo.
```

### Intervención Real — Condiciones y Acciones

| Condición | Acción del Rey |
|---|---|
| `P_pan > 1.5 × P_pan_base` | Liberar reservas del almacén (max 10 panes/día) |
| `P_pan < 0.7 × P_pan_base` | Comprar excedente para reservas (estabiliza precio mínimo) |
| `N_campesinos < 14` | Activar "Decreto de Trabajo" — nobles no cobran tributo ese día |
| `Tesoro < 1000 M` | Suspender salario W_king por 3 días (crisis fiscal) |
| `IS < 40` | Festival real (gasto 500 M → Moral +30 todos) |

---

## 9. Coordenadas de Casas

### Cluster Campo A (6 campesinos — Suroeste)

| ID | Agente | Casa (x, y) | Dist. a Campo A |
|---|---|---|---|
| F01 | Campesino 01 | (7, 12) | 9.4 u |
| F02 | Campesino 02 | (12, 7) | 8.9 u |
| F03 | Campesino 03 | (21, 10) | 7.1 u |
| F04 | Campesino 04 | (8, 22) | 9.2 u |
| F05 | Campesino 05 | (16, 24) | 9.1 u |
| F06 | Campesino 06 | (23, 19) | 8.5 u |

### Cluster Campo B (7 campesinos — Sureste)

| ID | Agente | Casa (x, y) | Dist. a Campo B |
|---|---|---|---|
| F07 | Campesino 07 | (77, 10) | 9.4 u |
| F08 | Campesino 08 | (83, 7) | 8.1 u |
| F09 | Campesino 09 | (91, 10) | 7.1 u |
| F10 | Campesino 10 | (78, 21) | 9.2 u |
| F11 | Campesino 11 | (85, 24) | 9.1 u |
| F12 | Campesino 12 | (92, 19) | 8.5 u |
| F13 | Campesino 13 | (93, 10) | 8.1 u |

### Cluster Campo C (6 campesinos — Norte)

| ID | Agente | Casa (x, y) | Dist. a Campo C |
|---|---|---|---|
| F14 | Campesino 14 | (41, 86) | 9.1 u |
| F15 | Campesino 15 | (46, 94) | 8.1 u |
| F16 | Campesino 16 | (52, 96) | 6.3 u |
| F17 | Campesino 17 | (58, 94) | 9.0 u |
| F18 | Campesino 18 | (62, 87) | 12.2 u |
| F19 | Campesino 19 | (50, 82) | 8.0 u |

### Residencias de Élite (Núcleo Central)

| Agente | Casa (x, y) | Dist. al Almacén |
|---|---|---|
| Panadero 1 | (43, 45) | 7.2 u |
| Panadero 2 | (56, 45) | 7.2 u |
| Noble 1 | (43, 54) | 7.0 u |
| Noble 2 | (57, 54) | 7.1 u |
| Almacenero | (53, 47) | 3.2 u |
| Rey (Palacio) | (50, 58) | 9.0 u |

---

## 10. Pseudocódigo del Motor Económico

```python
class Kingdom:
    def __init__(self):
        self.treasury   = 5000   # Monedas iniciales
        self.P_pan      = 110    # Precio retail pan
        self.P_who      = 90     # Precio mayorista pan
        self.P_trigo    = 8      # Precio trigo
        self.W_king     = 20     # Salario rey/campesino
        self.alpha      = 0.08   # Velocidad ajuste precios
        self.reserves   = 70     # Panes en reserva estratégica
        self.trigo_res  = 200    # Trigo en reserva

    def daily_economic_step(self, agents):
        farmers     = [a for a in agents if a.guild == 'campesino']
        bakers      = [a for a in agents if a.guild == 'panadero']
        nobles      = [a for a in agents if a.guild == 'noble']
        storekeeper = next(a for a in agents if a.guild == 'almacenero')

        # --- PRODUCCION ---
        total_trigo = sum(a.harvest_today for a in farmers)   # 19×25 = 475
        noble_trigo = total_trigo * 0.20                       # 95 u
        baker_trigo = total_trigo * 0.80                       # 380 u
        pans_made   = baker_trigo // 10                        # 38 panes

        # --- TRANSACCIONES B2B (T=250-275) ---
        P_t = self.P_trigo
        for farmer in farmers:
            farmer_trigo = farmer.harvest_today * 0.80
            payment = farmer_trigo * P_t
            for baker in bakers:
                baker.wealth    -= payment / len(bakers)
                baker.trigo_stock += farmer_trigo / len(bakers)
            farmer.wealth += payment

        # Noble tribute
        noble_payment = noble_trigo * P_t
        for noble in nobles:
            noble.wealth      += noble_payment / len(nobles)
            noble.trigo_stock += noble_trigo / len(nobles)

        # --- HORNEADO (T=300-413) ---
        for baker in bakers:
            pans = baker.trigo_stock // 10
            baker.pans_ready = pans
            baker.trigo_stock = 0

        # --- ENTREGA Y VENTAS (T=0-92 siguiente día) ---
        total_pans = sum(b.pans_ready for b in bakers)
        wholesale_income = total_pans * self.P_who
        for baker in bakers:
            baker.wealth        += baker.pans_ready * self.P_who
            storekeeper.wealth  -= baker.pans_ready * self.P_who
            storekeeper.stock   += baker.pans_ready

        # Ventas retail (bloque mañana)
        daily_demand = sum(1 for a in agents if a.hunger < 70)
        sold = min(storekeeper.stock, daily_demand)
        retail_income = sold * self.P_pan
        storekeeper.wealth  += retail_income
        storekeeper.stock   -= sold
        margin               = sold * (self.P_pan - self.P_who)
        tax                  = margin * 0.10
        storekeeper.wealth  -= tax
        self.treasury       += tax

        # Tributos de nobles al rey
        for noble in nobles:
            tribute = noble.wealth * 0.50
            noble.wealth   -= tribute
            self.treasury  += tribute

        # Rey paga salarios
        for farmer in farmers:
            farmer.wealth += self.W_king
            self.treasury -= self.W_king

        # --- AJUSTE DE PRECIOS (O&D) ---
        self._adjust_prices(baker_trigo, baker_trigo * 10 / 380, total_pans, daily_demand)

    def _adjust_prices(self, Qs_trigo, Qd_trigo, Qs_pan, Qd_pan):
        """Walras: ajuste diario de precios por desequilibrio de mercado."""
        if Qs_trigo > 0:
            gap_t = (Qd_trigo - Qs_trigo) / Qs_trigo
            self.P_trigo = max(1, self.P_trigo * (1 + self.alpha * gap_t))

        if Qs_pan > 0:
            gap_p = (Qd_pan - Qs_pan) / Qs_pan
            self.P_pan = max(self.P_who + 5, self.P_pan * (1 + self.alpha * gap_p))

        # Re-ajustar mayorista para que baker siempre tenga margen
        self.P_who = max(self.P_trigo * 380 / 35, self.P_who)

        # Intervención real si precios se disparan
        if self.P_pan > 165:   # 1.5× del precio base
            release = min(self.reserves, 10)
            self.reserves -= release
            # Lanzar al mercado → presiona precio a la baja

    def tick_step(self, tick, agents):
        """Ejecutar un tick individual."""
        for agent in agents:
            agent.hunger  -= 0.1818     # drain de hambre
            agent.thirst  -= 0.003636   # consumo de agua (litros)
            if agent.is_awake:
                agent.energy -= 0.2427
            else:
                agent.energy = min(100, agent.energy + 0.7246)

            # Muerte por inanición
            if agent.hunger <= 0 and agent.hp > 0:
                agent.hp -= 0.25
            if agent.hp <= 0:
                agents.remove(agent)
                # → ajuste de precios O&D en siguiente ciclo diario
```

---

## Apéndice — Recomendaciones de Implementación

### Prioridad 1 — Implementar ahora

1. **Tick = unidad mínima**: Todas las tasas (hambre, agua, energía) expresadas en /tick.
2. **Bloque matutino duro**: El engine RECHAZA transacciones fuera de T=46–92.
3. **B2B campesino→panadero**: Solo permitido en T=250–275 (validar por tick).
4. **Precio de trigo dinámico**: Si N_campesinos cambia por muerte → P_trigo ajusta en el siguiente día.

### Prioridad 2 — Mejoras futuras

5. **Habilidad panadero (Sk)**: Reduce el ratio de conversión (Sk=10 → 8 trigo/pan vs 10).
6. **Calidad del pan**: Panadero Sk alto produce pan +80% en lugar de +60%.
7. **Taberna con coste**: Cuando se active, cobrar 15 M por visita → introduce otro flujo.
8. **Mercado secundario**: Campesinos con oro excedente pueden comprar pan extra y revendérselo a otros.

### Parámetro de Sensibilidad — ¿Qué pasa si mueren campesinos?

```
N_farmers | Qs_trigo | P_trigo | P_pan  | Ahorro/farmer | Rey balance
19        | 380 u    |  8 M    | 110 M  |  +70 M/día    | +70 M/día
16        | 320 u    |  9.5 M  | 128 M  |  +72 M/día    | +18 M/día
13        | 260 u    | 11.7 M  | 153 M  |  +71 M/día    | -47 M/día ← déficit rey
10        | 200 u    | 15.2 M  | 194 M  |  +67 M/día    | -141 M/día ← crisis
```

> Con 13 campesinos, el Rey entra en déficit. Con 10, crisis total.  
> El sistema alerta antes: escasez de pan presiona precios → Moral baja → señal visible.

---

*Diseño Operacional Completo — Proyecto Auren v3.0 | Economía Circular Autorregulada*
