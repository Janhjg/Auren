# 📜 Tratado Estadístico Maestro — Proyecto Auren
> **Versión**: 1.0 | **Fase**: Post-Hito A (eb8e81c) | **Autor**: Sistema de Diseño Integrado  
> **Moneda**: Oro | **Unidad temporal**: Tick | **Día Solar**: 120 Ticks

---

## Índice

1. [El Escenario — Referencia Geográfica](#1-el-escenario)
2. [Factor Humano — Agentes y Roles](#2-factor-humano)
3. [Arquitectura de Stats — 5 Capas](#3-arquitectura-de-stats)
   - [Tier 1 · Stats Vitales](#tier-1--stats-vitales)
   - [Tier 2 · Stats Psicológicos](#tier-2--stats-psicológicos)
   - [Tier 3 · Stats Económicos](#tier-3--stats-económicos)
   - [Tier 4 · Stats de Habilidad](#tier-4--stats-de-habilidad)
   - [Tier 5 · Macroestats del Reino](#tier-5--macroestats-del-reino)
4. [Sistema de Eficiencia Productiva](#4-sistema-de-eficiencia-productiva)
5. [Cascadas de Penalización](#5-cascadas-de-penalización)
6. [Economía Completa — Flujos y Balances](#6-economía-completa)
7. [Tabla Maestra de Parámetros](#7-tabla-maestra-de-parámetros)
8. [Pseudocódigo de Tick](#8-pseudocódigo-de-tick)

---

## 1. El Escenario

| Elemento | Valor |
|---|---|
| Extensión del mapa | 100 × 100 unidades (plano Euclidiano) |
| Navegación | Punto-a-punto continuo |
| Día Solar `T` | 120 Ticks |

### Nodos y Coordenadas

| ID | Nombre | Coordenadas | Función |
|---|---|---|---|
| 0 | Almacén Real | (50, 50) | Capital, tesoro, hub B2B central |
| 1 | Campo A | (20, 20) | Producción primaria — trigo |
| 2 | Campo B | (80, 20) | Producción primaria — trigo |
| 3 | Campo C | (50, 85) | Producción primaria — trigo |
| 4 | Molino | (40, 40) | Transformación B2B: trigo → pan |
| 5 | Mercado | (60, 60) | Intercambio B2C — retail |
| 6–34 | Residencias | Clusters | Descanso, recuperación de stats |
| 35 | Taberna | (55, 52) | Recuperación de Estamina + Moral + Estrés |

---

## 2. Factor Humano

**Población total**: 29 Agentes

| Gremio | Cantidad | Función Principal | Ciclo de acción |
|---|---|---|---|
| Campesino | 19 | Cosecha de Trigo | Trabajar → Vender Excedente → Dormir |
| Panadero | 4 | Producción de Pan | Comprar Trigo → Hornear → Vender al Almacén |
| Transportista | 4 | Logística B2B | Mover Trigo/Pan entre nodos |
| Nobleza | 2 | Gestión y gasto | Recaudar Diezmo → Paseo Real → Gastar |

---

## 3. Arquitectura de Stats — 5 Capas

Cada agente posee stats organizados en capas por **velocidad de cambio** y **alcance de impacto**.  
La capa más baja (Tier 1) cambia tick a tick. La más alta (Tier 5) es macro y agrega el sistema completo.

```
[Tier 5 — Reino]       ←  agrega Tiers 1-4 de todos los agentes
[Tier 4 — Habilidad]   ←  crece a largo plazo, no decae
[Tier 3 — Economía]    ←  transaccional, event-driven
[Tier 2 — Psicología]  ←  decay lento, multiplica eficiencia
[Tier 1 — Vital]       ←  decay por tick, supervivencia inmediata
```

---

### Tier 1 · Stats Vitales

> Controlan la supervivencia inmediata. Se actualizan **cada tick** sin excepción.

---

#### 1.1 Salud `HP`

- **Rango**: `[0, 100]`
- **Valor inicial**: `100`
- **Umbral crítico**: Muerte del agente si `HP = 0`

**Ecuación de decay:**

```
dHP/dt =  0                         si Hambre > 0
dHP/dt = -0.25                      si Hambre = 0  AND  t_ayuno ≤ 10
dHP/dt = -0.833                     si Hambre = 0  AND  t_ayuno > 10
```

> `t_ayuno` = contador de ticks consecutivos con `Hambre = 0`

**Recuperación:**

```
HP += 5 / tick    mientras duerme en Residencia y Hambre > 50
HP += 2 / tick    mientras duerme en Residencia y Hambre > 20
HP += 0           si Hambre ≤ 20 (sueño no regenera sin sustento)
```

**Impactos secundarios de HP bajo:**

| Rango HP | Penalización |
|---|---|
| `HP > 60` | Sin penalización |
| `40 < HP ≤ 60` | Eficiencia × 0.85 |
| `20 < HP ≤ 40` | Eficiencia × 0.60 |
| `HP ≤ 20` | Eficiencia × 0.30, agente busca descanso forzado |
| `HP = 0` | **Muerte** — agente eliminado del sistema |

---

#### 1.2 Hambre `H`

- **Rango**: `[0, 100]`
- **Valor inicial**: `100`
- **Interpreta 100 como**: Completamente saciado

**Ecuación de decay:**

```
dH/dt = -0.833 / tick    (en todo momento mientras está activo)
```

> Vaciado total en exactamente 120 ticks = 1 día solar sin comer.  
> `T_inanición = 100 / 0.833 ≈ 120.05 ticks`

**Recuperación:**

```
H += 30    al consumir 1 unidad de Pan
H += 12    al consumir 0.5 unidades de Pan (ración de emergencia)
H  = min(H + ingesta, 100)    (no supera el máximo)
```

**Umbrales de penalización:**

| Rango H | Efecto |
|---|---|
| `H > 50` | Sin penalización |
| `30 < H ≤ 50` | Estamina decae × 1.2 |
| `10 < H ≤ 30` | Estamina decae × 1.5, Moral -0.1/tick |
| `H = 0` | Inicia contador `t_ayuno`, HP empieza a decaer |

---

#### 1.3 Sed `S` *(NUEVO)*

- **Rango**: `[0, 100]`
- **Valor inicial**: `100`
- **Ratio de decay**: más rápido que el hambre — la deshidratación mata antes.

**Ecuación de decay:**

```
dS/dt = -1.2 / tick    (activo o en reposo)
dS/dt = -1.8 / tick    si el agente está en ruta larga (distancia > 30 unidades)
```

> Vaciado total en `100 / 1.2 ≈ 83.3 ticks` ≈ **0.69 días** sin agua.

**Recuperación:**

```
S += 40    al acceder a Fuente de Agua (nodo gratuito, tiempo de acceso: 2 ticks)
S += 20    al consumir Cerveza en Taberna (eficiencia reducida vs agua pura)
S  = min(S + ingesta, 100)
```

**Umbrales de penalización:**

| Rango S | Efecto |
|---|---|
| `S > 40` | Sin penalización |
| `20 < S ≤ 40` | Estamina decae × 1.4 |
| `S ≤ 20` | Estamina decae × 2.0, Estrés +0.3/tick |
| `S = 0` | HP decae -0.5/tick, independiente de Hambre |

> **Nota de diseño**: La Sed crea una presión temporal más urgente que el hambre. Un agente puede trabajar un día sin comer, pero en ≈80 ticks sin agua empieza a colapsar. Esto hace que las **Fuentes de Agua** sean infraestructura estratégica, no decorativa.

---

#### 1.4 Estamina `E`

- **Rango**: `[0, 100]`
- **Valor inicial**: `80`
- **Interpreta 0 como**: Agente paralizado, incapaz de trabajar o moverse eficientemente

**Ecuación de decay (trabajando/viajando):**

```
dE/dt = -0.40 / tick    (estado: trabajando o viajando)
dE/dt =  0              (estado: descansando sentado, no durmiendo)
dE/dt = +3.0 / tick     (estado: sentado en Taberna)
dE/dt = +8.0 / tick     (estado: durmiendo en Residencia)
```

**Modificadores de decay:**

```
decay_efectivo = 0.40 × mod_sed × mod_hambre

mod_sed    = 1.0 si S > 40  |  1.4 si 20 < S ≤ 40  |  2.0 si S ≤ 20
mod_hambre = 1.0 si H > 50  |  1.2 si 30 < H ≤ 50  |  1.5 si H ≤ 30
```

> Ejemplo: campesino con `H=25` y `S=15`:  
> `decay = 0.40 × 1.5 × 2.0 = 1.20 / tick` — se agota en `100 / 1.20 ≈ 83` ticks

**Impacto en producción:**

```
factor_estamina = E / 100
producción_tick = tasa_base × factor_estamina × factor_habilidad × factor_moral
```

---

#### 1.5 Sueño / Fatiga `F`

- **Rango**: `[0, 100]` donde `100 = colapso por fatiga`
- **Valor inicial**: `0` (descansado)

**Ecuación de acumulación:**

```
dF/dt = +0.40 / tick    (estado: despierto y activo)
dF/dt = -15.0 / tick    (estado: durmiendo en Residencia)
```

> Para una jornada de 80 ticks activo: `F acumulada = 80 × 0.40 = 32`  
> Para recuperar esos 32 puntos durmiendo: `32 / 15.0 ≈ 2.13 ticks` mínimo  
> Una noche completa de 40 ticks = recupera hasta `600` — más que suficiente para resetear.

**Umbrales:**

| Rango F | Efecto |
|---|---|
| `F < 40` | Sin penalización |
| `40 ≤ F < 70` | Moral -0.05/tick, probabilidad de error +5% |
| `70 ≤ F < 90` | Eficiencia × 0.70, Estrés +0.2/tick |
| `F ≥ 90` | Colapso: agente se detiene y busca descanso forzado |
| `F = 100` | Colapso total: agente cae inconsciente, no responde |

---

### Tier 2 · Stats Psicológicos

> Cambian lentamente. Actúan como **multiplicadores globales** de la eficiencia y el comportamiento social. Se actualizan cada 5 ticks para optimizar rendimiento.

---

#### 2.1 Moral `M`

- **Rango**: `[0, 100]`
- **Valor inicial**: `70` (neutro-positivo)

**Es el multiplicador central de productividad.**

**Fórmula de eficiencia basada en Moral:**

```
factor_moral = 0.50 + 0.50 × (M / 100)

Ejemplos:
  M = 100  →  factor_moral = 1.00  (máxima productividad)
  M = 70   →  factor_moral = 0.85
  M = 50   →  factor_moral = 0.75
  M = 0    →  factor_moral = 0.50  (mínimo funcional, no 0)
```

**Ecuación de decay:**

```
dM/dt = -0.10 / tick    si Riqueza_personal < 0.5 oro (pobreza)
dM/dt = -0.05 / tick    si Hambre < 30
dM/dt = -0.05 / tick    si Estrés > 70
dM/dt = +0.00 / tick    estado neutro (condiciones básicas cubiertas)
dM/dt = +0.10 / tick    si en Taberna (bonus social)
```

> Los efectos son **aditivos**. Un agente pobre, hambriento y estresado puede perder  
> `-0.10 - 0.05 - 0.05 = -0.20 / tick` de Moral.

**Fuentes de recuperación:**

| Acción | Bonus Moral |
|---|---|
| Cobrar salario completo | +5 por transacción |
| Visitar Taberna | +20 por visita (cap: 1 visita/día) |
| Festival Real (evento) | +30 para todos los agentes del reino |
| Día sin deuda | +0.05/tick pasivo |
| Completar tarea de gremio | +2 por tarea |

---

#### 2.2 Estrés `X`

- **Rango**: `[0, 100]`
- **Valor inicial**: `10`
- **Diseño**: Previene la explotación indefinida de los agentes. A mayor Estrés, mayor probabilidad de comportamiento disruptivo.

**Ecuación de acumulación:**

```
dX/dt = +0.15 / tick    si E < 20 (sobreexigencia física)
dX/dt = +0.20 / tick    si Deuda > 0 (presión financiera)
dX/dt = +0.10 / tick    si S ≤ 20 (sed crítica)
dX/dt = +0.05 / tick    si F > 70 (sobrefatiga)
dX/dt = -0.10 / tick    descansando en Residencia
dX/dt = -0.30 / tick    en Taberna
dX/dt = -0.50 / tick    día libre (evento: Festival)
```

**Umbrales de comportamiento:**

| Rango X | Comportamiento del agente |
|---|---|
| `X < 30` | Normal |
| `30 ≤ X < 60` | Moral decae × 1.5 |
| `60 ≤ X < 80` | Eficiencia × 0.75, ignora órdenes de baja prioridad |
| `80 ≤ X < 100` | Probabilidad 2%/tick de abandono de tarea |
| `X = 100` | **Strike**: agente no trabaja hasta que X < 60 |

---

#### 2.3 Reputación Social `R`

- **Rango**: `[0, 100]`
- **Valor inicial**: `50` (neutro)
- **Escala cualitativa**: Paria (0–20) / Plebeyo (21–50) / Respetado (51–75) / Notable (76–90) / Eminente (91–100)

**Ecuación de cambio:**

```
dR = +0.5    por transacción comercial completada con éxito
dR = +2.0    por pago de deuda completo
dR = -5.0    por default de deuda
dR = -10.0   por evento de robo detectado
dR = -0.01 / tick    decay pasivo (el olvido social)
```

**Efectos de Reputación alta:**

```
R > 80:  precio_venta *= 1.10   (clientes confían más)
R > 90:  acceso a Tier de Crédito AAA
R < 20:  precio_venta *= 0.85   (desconfianza del mercado)
R < 10:  agente excluido del Mercado (Nodo 5) por 24 horas
```

---

### Tier 3 · Stats Económicos

> Manejados por transacciones, no por tick. Se actualizan en tiempo de evento.

---

#### 3.1 Riqueza Personal `W`

- **Rango**: `(-∞, +∞)` — puede ser negativo (deuda implícita)
- **Valor inicial**: por gremio

| Gremio | W inicial |
|---|---|
| Campesino | 2.0 oro |
| Panadero | 5.0 oro |
| Transportista | 3.0 oro |
| Nobleza | 50.0 oro |

**Flujos:**

```
W += precio_venta × unidades_vendidas × (1 - tasa_diezmo)
W -= precio_compra × unidades_compradas
W += salario_diario    (al final de cada día solar)
W -= costo_comida      (por cada Pan consumido)
```

---

#### 3.2 Deuda `D`

- **Rango**: `[0, +∞)`
- **Valor inicial**: `0`
- **Tasa de interés**: `5% / día solar`

**Ecuación de crecimiento:**

```
D_t+1 = D_t × 1.05    (compuesto cada día solar)
```

**Ejemplo de progresión:**

```
Día 1:  D = 10.00 oro   (préstamo inicial)
Día 7:  D = 10 × 1.05^7  = 14.07 oro
Día 14: D = 10 × 1.05^14 = 19.80 oro
Día 30: D = 10 × 1.05^30 = 43.22 oro
```

**Umbral de servidumbre:**

```
Si D > 20 oro  AND  W < 1 oro:
    → Agente entra en estado "Siervo del Rey"
    → 80% de ingresos van al Almacén Real hasta saldar D
    → Moral -= 0.20/tick mientras en servidumbre
    → Estrés += 0.25/tick mientras en servidumbre
```

---

#### 3.3 Crédito `C`

Sistema de 5 tiers que determina acceso a préstamos y condiciones comerciales.

**Fórmula de score de crédito:**

```
score_C = (R / 100) × 40 + (W / W_max) × 30 + (1 - D / D_max) × 30
```

> Donde `W_max = 100 oro` y `D_max = 50 oro` son valores de referencia normalizadores.

| Score | Tier | Acceso a préstamo | Tasa interés |
|---|---|---|---|
| `0–20` | D (Paria) | Sin acceso | — |
| `21–40` | C (Riesgo alto) | Hasta 5 oro | 15%/día |
| `41–60` | B (Estándar) | Hasta 15 oro | 8%/día |
| `61–80` | A (Bueno) | Hasta 30 oro | 5%/día |
| `81–100` | AAA (Eminente) | Hasta 50 oro | 2%/día |

---

### Tier 4 · Stats de Habilidad

> No decaen. Crecen a lo largo de sesiones. Son la única fuente de mejora permanente de un agente.

---

#### 4.1 Nivel de Habilidad `Sk`

- **Rango**: `[1, 10]`
- **Valor inicial**: `1` (novato)
- **Interpreta Sk=10 como**: Maestro del gremio

**Multiplicador de producción:**

```
factor_habilidad = 1.0 + 0.12 × (Sk - 1)

Sk = 1   →  ×1.00  (base)
Sk = 2   →  ×1.12
Sk = 3   →  ×1.24
Sk = 5   →  ×1.48
Sk = 7   →  ×1.72
Sk = 10  →  ×2.08  (maestro produce el doble)
```

**Fórmula de producción completa por tick:**

```
produccion_tick = tasa_base × factor_habilidad × factor_estamina × factor_moral × factor_hp

Para un campesino maestro con stats perfectos:
produccion_tick = 0.10 × 2.08 × 1.00 × 1.00 × 1.00 = 0.208 trigo/tick
```

> Esto justifica económicamente que el Rey cuide a sus agentes — un Maestro bien alimentado produce el **doble** que un novato colapsado.

---

#### 4.2 Experiencia `XP`

- **Rango**: `[0, 100]` por nivel (se reinicia al subir de nivel)
- **Valor inicial**: `0`

**Acumulación de XP:**

```
XP += 1.0    por cada cosecha/acción completada (Tier base)
XP += 2.0    por cada transacción comercial exitosa
XP += 0.5    por cada ruta de transporte completada
XP += 5.0    por evento especial (Festival, misión del Rey)
```

**Condición de subida de nivel:**

```
Si XP >= 100:
    Sk += 1
    XP  = 0    (reset)
    M  += 10   (satisfacción del logro)
    R  += 5    (reconocimiento social)
```

**Tiempo estimado para alcanzar Maestro (Sk=10):**

```
XP necesaria total = 9 niveles × 100 XP = 900 XP

A 1 XP/tarea y ~80 tareas/día:
  900 / 80 = 11.25 días solares para alcanzar Sk=10 en condiciones óptimas
```

---

### Tier 5 · Macroestats del Reino

> Agregados del sistema completo. No pertenecen a ningún agente individual. Se calculan cada 10 ticks (ventana de aggregación).

---

#### 5.1 Tesorería Real `T_r`

- **Valor inicial**: `3000.0 oro`

**Flujos de salida:**

```
T_r -= 6.5 oro / día    (mantenimiento: guarnición e infraestructura base)
T_r -= salario_campesino × 19    si Rey decide pagar salario directo
T_r -= costo_festival    (evento opcional: 50 oro → Moral +30 para todos)
```

**Flujos de entrada:**

```
T_r += precio_venta_pan × 0.10    (diezmo del 10% por cada transacción en Nodo 5)
T_r += 0.15 × pan_vendido         (margen comercial del Almacén Real)
T_r += repago_deudas_siervos
```

**Proyección de sostenibilidad sin ingresos:**

```
T_r / gasto_diario = 3000 / 6.5 ≈ 461 días
```

**Umbral de colapso fiscal:**

```
Si T_r < 100 oro:
    → No se pueden pagar salarios
    → Moral de todos los agentes: -0.30/tick
    → Estabilidad -= 3 / día
```

---

#### 5.2 Índice de Estabilidad `IS`

- **Rango**: `[0, 100]`
- **Valor inicial**: `75`

**Fórmula de cálculo (cada 10 ticks):**

```
IS = avg(M_todos) × 0.40
   + (1 - avg(X_todos) / 100) × 0.25
   + (T_r > 500 ? 1 : T_r / 500) × 0.20
   + (Orden_Público / 100) × 0.15
```

> Pesos: Moral del pueblo (40%) + ausencia de estrés (25%) + solvencia fiscal (20%) + seguridad (15%)

**Ejemplo numérico:**

```
avg(M) = 65,  avg(X) = 35,  T_r = 800,  OP = 80

IS = 65/100 × 40 + (1 - 35/100) × 25 + 1.0 × 20 + 80/100 × 15
IS = 26.0 + 16.25 + 20.0 + 12.0
IS = 74.25  →  redondeado: 74
```

**Umbrales de gobernabilidad:**

| Rango IS | Estado del Reino |
|---|---|
| `IS ≥ 80` | Próspero — producción bonus +5% |
| `60 ≤ IS < 80` | Estable — sin modificadores |
| `40 ≤ IS < 60` | Tensión — probabilidad de eventos negativos 5%/día |
| `20 ≤ IS < 40` | Crisis — 15% prob. huelga por gremio / día |
| `IS < 20` | **Revuelta** — agentes dejan de obedecer la meta-acción asignada |

---

#### 5.3 Infraestructura `Infra`

- **Rango**: `[0, 100]` por nodo
- **Valor inicial**: `80` (nodos activos), `0` (nodos no construidos)

**Ecuación de decay:**

```
dInfra/dt = -0.05 / tick    (deterioro pasivo)
dInfra/dt = -0.20 / tick    si flujo de uso > capacidad × 1.5 (sobrecarga)
```

**Recuperación (inversión):**

```
Infra += 20    por cada 50 oro invertidos por la Nobleza (acción "Invertir en Infraestructura")
```

**Efectos por nivel de infraestructura:**

```
Infra ≥ 80:  velocidad_transporte × 1.20, producción_nodo × 1.10
Infra ≥ 50:  sin modificador
Infra < 50:  velocidad_transporte × 0.80
Infra < 20:  Nodo desactivado — agentes redirigidos al siguiente más cercano
```

---

#### 5.4 Orden Público `OP`

- **Rango**: `[0, 100]`
- **Valor inicial**: `85`

**Ecuación de cambio:**

```
dOP = -2.0    por evento de robo detectado
dOP = -5.0    por huelga de un gremio
dOP = +0.1 / tick    si IS > 60 (estabilidad mantiene el orden)
dOP = -0.2 / tick    si IS < 30 (inestabilidad erosiona el orden)
```

**Efectos:**

```
OP < 30:    probabilidad 1%/tick de robo aleatorio entre agentes
OP < 10:    transacciones en Nodo 5 suspendidas (mercado cerrado)
OP > 90:    R de todos los agentes +0.01/tick (sociedad ordenada)
```

---

## 4. Sistema de Eficiencia Productiva

La eficiencia final de un agente en un tick dado es el **producto de todos los factores activos:**

```
Eficiencia = factor_hp × factor_hambre × factor_sed × factor_estamina
           × factor_fatiga × factor_moral × factor_habilidad × factor_infra
```

### Definición de cada factor

```
factor_hp        = HP / 100                                    ∈ [0, 1]
factor_hambre    = 1.0  si H > 50  |  0.85 si 30<H≤50  |  0.60 si H≤30
factor_sed       = 1.0  si S > 40  |  0.85 si 20<S≤40  |  0.50 si S≤20
factor_estamina  = E / 100                                     ∈ [0, 1]
factor_fatiga    = 1.0  si F < 40  |  0.70 si 70≤F<90  |  0.30 si F≥90
factor_moral     = 0.50 + 0.50 × (M / 100)                    ∈ [0.5, 1]
factor_habilidad = 1.0 + 0.12 × (Sk - 1)                      ∈ [1, 2.08]
factor_infra     = 1.10 si Infra≥80  |  1.00 si normal  |  0.80 si Infra<50
```

### Ejemplo completo — campesino "en crisis"

```
HP = 55    →  factor_hp        = 0.55
H  = 25    →  factor_hambre    = 0.60
S  = 15    →  factor_sed       = 0.50
E  = 30    →  factor_estamina  = 0.30
F  = 75    →  factor_fatiga    = 0.70
M  = 40    →  factor_moral     = 0.50 + 0.50×0.40 = 0.70
Sk = 3     →  factor_habilidad = 1.24
Infra = 60 →  factor_infra     = 1.00

Eficiencia = 0.55 × 0.60 × 0.50 × 0.30 × 0.70 × 0.70 × 1.24 × 1.00
           = 0.55 × 0.60 = 0.330
           × 0.50         = 0.165
           × 0.30         = 0.0495
           × 0.70         = 0.03465
           × 0.70         = 0.024255
           × 1.24         = 0.030076

Producción = 0.10 × 0.030 = 0.003 trigo/tick    ← ~3% de su potencial
```

### Ejemplo completo — campesino "en óptimo"

```
HP = 95, H = 80, S = 90, E = 85, F = 10, M = 90, Sk = 7, Infra = 85

factor_hp        = 0.95
factor_hambre    = 1.00
factor_sed       = 1.00
factor_estamina  = 0.85
factor_fatiga    = 1.00
factor_moral     = 0.50 + 0.50×0.90 = 0.95
factor_habilidad = 1.0 + 0.12×6 = 1.72
factor_infra     = 1.10

Eficiencia = 0.95 × 1.00 × 1.00 × 0.85 × 1.00 × 0.95 × 1.72 × 1.10
           = 0.95 × 0.85   = 0.8075
           × 0.95           = 0.767125
           × 1.72           = 1.31946
           × 1.10           = 1.45141

Producción = 0.10 × 1.451 = 0.1451 trigo/tick    ← 45% sobre la tasa base
```

---

## 5. Cascadas de Penalización

Las cascadas muestran cómo un fallo en un stat se propaga al resto del sistema.

### Cascada tipo A — "Sed Crítica"

```
Sed ≤ 20
    → Estamina decae × 2.0
    → Estrés += 0.30/tick
        → Estrés > 60
            → Moral -= extra
            → Eficiencia × 0.75
                → Producción colapsa
                → Rey recibe menos trigo/diezmo
                    → Presión fiscal → Infraestructura sin mantenimiento
```

### Cascada tipo B — "Ciclo de Pobreza"

```
W < 0.5 oro
    → No puede comprar Pan
        → Hambre baja
            → HP empieza a drenar
            → Moral -= 0.10/tick
                → Pide préstamo (Deuda D > 0)
                    → Estrés += 0.20/tick
                    → 80% de ingresos al Rey (servidumbre)
                        → W nunca sube
                            → Ciclo infinito sin intervención del Rey
```

### Cascada tipo C — "Colapso del Reino"

```
T_r < 100 oro
    → Salarios no pagados
        → Moral -= 0.30/tick para todos
            → IS cae
                → Orden Público cae
                    → Robos aleatorios
                        → Estrés sube en toda la población
                            → IS < 20: REVUELTA
                                → Producción = 0
                                    → Game Over (o reinicio de fase)
```

---

## 6. Economía Completa

### Precios y Salarios (heredados de v7.0, sin cambio)

| Concepto | Valor | Tipo |
|---|---|---|
| Precio Pan (Retail, Nodo 5) | 0.50 oro | Fijado por Estado |
| Precio Trigo (base) | 0.10 oro | Referencia excedente |
| Venta Mayorista Pan | 0.35 oro | Almacén ← Panadero |
| Salario Campesino | 0.50 oro/día | Paridad con coste de vida |
| Diezmo Real | 10% | Sobre toda transacción |

### Conversiones de Producción

```
Cosecha:     1 tick × factor_eficiencia × 0.10 = trigo producido
             Reparto: 70% Rey | 15% Subsistencia | 15% Excedente privado

Panadería:   2.0 trigo → 1.0 pan
             Distribución del pan:
               0.9 unidades → venta al Almacén Real (0.35 oro/ud)
               0.1 unidades → consumo personal del Panadero

Transporte:
  Ruta corta  (Campo 1 ↔ Molino, dist ≈ 28.3 ud): comisión 0.08 oro
  Ruta larga  (Campo 2/3 ↔ Molino, dist ≈ 42–45 ud): comisión 0.12 oro
```

### Balance Diario Estimado por Gremio

```
CAMPESINO (Sk=1, condiciones normales):
  Producción bruta: 0.10 t/tick × 80 ticks trabajo = 8.0 trigo/día
  Al Rey (70%):                                     = 5.6 trigo
  Subsistencia (15%):                               = 1.2 trigo (≈ consumo propio)
  Excedente vendible (15%):                         = 1.2 trigo × 0.10 = 0.12 oro
  Salario base:                                     = 0.50 oro
  Total ingresos/día:                               = 0.62 oro
  Costo de vida (1 Pan/día):                        = 0.50 oro
  Superávit diario:                                 = 0.12 oro

PANADERO (compra trigo, vende pan):
  Compra trigo (10 kg):                            = 1.00 oro
  Produce panes (10 trigo / 2 = 5 panes):          
  Vende 4.5 panes × 0.35 oro:                      = 1.575 oro
  Consume 0.5 panes:                               (valor 0.25 oro)
  Margen bruto:                                    = 0.575 oro/día
  Diezmo (10%):                                    = -0.158 oro
  Beneficio neto:                                  = 0.417 oro/día

ALMACÉN REAL:
  Compra pan a Panadero × 4 panaderos:             = 4 × 1.575 = 6.30 oro/día salida
  Vende pan en Nodo 5 × 0.50 oro:                  
  Margen por pan: 0.50 - 0.35 = 0.15 oro/pan
  Diezmos recibidos (10% de todo):                 = variable
  Gasto infraestructura/día:                       = -6.50 oro
```

---

## 7. Tabla Maestra de Parámetros

| Stat | Tier | Rango | Inicial | Decay/tick | Recuperación/tick | Umbral crítico |
|---|---|---|---|---|---|---|
| Salud (HP) | 1 | 0–100 | 100 | −0.833 si ayuno>10t | +5 durmiendo (H>50) | 0 = muerte |
| Hambre | 1 | 0–100 | 100 | −0.833 | +30 (pan) | 0 → HP drain |
| Sed | 1 | 0–100 | 100 | −1.200 | +40 (agua) | 0 → HP drain |
| Estamina | 1 | 0–100 | 80 | −0.40 activo | +8 durmiendo | 0 = pausa forzada |
| Fatiga | 1 | 0–100 | 0 | +0.40 activo | −15 durmiendo | 90 = colapso |
| Moral | 2 | 0–100 | 70 | −0.05 a −0.20 | +20 taberna | <30 reino = revuelta |
| Estrés | 2 | 0–100 | 10 | +0.05 a +0.35 | −0.30 taberna | 100 = strike |
| Reputación | 2 | 0–100 | 50 | −0.01 pasivo | +0.5/transacción | <10 = expulsión mercado |
| Riqueza | 3 | −∞/+∞ | por gremio | event-driven | event-driven | <0 → riesgo deuda |
| Deuda | 3 | 0/+∞ | 0 | ×1.05/día | pago directo | >20 = servidumbre |
| Crédito | 3 | D–AAA | B | event-driven | event-driven | D = sin préstamo |
| Habilidad | 4 | 1–10 | 1 | no decae | +1 nivel c/100 XP | — |
| Experiencia | 4 | 0–100 | 0 | no decae | +1 a +5 / acción | 100 = level up |
| Tesorería Real | 5 | 0/+∞ | 3000 | −6.5/día | diezmos + margen | <100 = crisis |
| Estabilidad | 5 | 0–100 | 75 | calculado c/10t | calculado c/10t | <20 = revuelta |
| Infraestructura | 5 | 0–100 | 80 | −0.05/tick | +20 (50 oro) | <20 = nodo offline |
| Orden Público | 5 | 0–100 | 85 | −2 por evento | +0.1/tick (IS>60) | <10 = mercado cerrado |

---

## 8. Pseudocódigo de Tick

```python
def tick(agents, kingdom):
    """Ejecutado cada tick del día solar (120 ticks = 1 día)"""

    # --- TIER 1: Stats Vitales ---
    for agent in agents:

        # Hambre
        agent.hunger = clamp(agent.hunger - 0.833, 0, 100)

        # Sed (con modificador de ruta)
        sed_decay = 1.8 if agent.on_long_route else 1.2
        agent.thirst = clamp(agent.thirst - sed_decay, 0, 100)

        # Estamina con modificadores cruzados
        mod_sed    = {agent.thirst > 40: 1.0, agent.thirst > 20: 1.4}.get(True, 2.0)
        mod_hunger = {agent.hunger > 50: 1.0, agent.hunger > 30: 1.2}.get(True, 1.5)
        if agent.state == "working":
            agent.stamina = clamp(agent.stamina - 0.40 * mod_sed * mod_hunger, 0, 100)
        elif agent.state == "sleeping":
            agent.stamina = clamp(agent.stamina + 8.0, 0, 100)

        # Fatiga
        if agent.state == "sleeping":
            agent.fatigue = clamp(agent.fatigue - 15.0, 0, 100)
        else:
            agent.fatigue = clamp(agent.fatigue + 0.40, 0, 100)

        # HP — inanición
        if agent.hunger == 0:
            agent.t_ayuno += 1
            if agent.t_ayuno > 10:
                agent.hp = clamp(agent.hp - 0.833, 0, 100)
        else:
            agent.t_ayuno = 0
            if agent.state == "sleeping" and agent.hunger > 50:
                agent.hp = clamp(agent.hp + 5, 0, 100)

        # Muerte
        if agent.hp == 0:
            agents.remove(agent)
            continue

    # --- TIER 2: Stats Psicológicos (cada 5 ticks) ---
    if tick_counter % 5 == 0:
        for agent in agents:
            # Moral
            moral_delta = 0
            if agent.wealth < 0.5: moral_delta -= 0.10 * 5
            if agent.hunger < 30:  moral_delta -= 0.05 * 5
            if agent.stress > 70:  moral_delta -= 0.05 * 5
            agent.moral = clamp(agent.moral + moral_delta, 0, 100)

            # Estrés
            stress_delta = 0
            if agent.stamina < 20: stress_delta += 0.15 * 5
            if agent.debt > 0:     stress_delta += 0.20 * 5
            if agent.thirst <= 20: stress_delta += 0.10 * 5
            if agent.fatigue > 70: stress_delta += 0.05 * 5
            agent.stress = clamp(agent.stress + stress_delta, 0, 100)

    # --- TIER 4: Habilidad y XP ---
    for agent in agents:
        if agent.completed_task_this_tick:
            xp_gain = {"harvest": 1.0, "trade": 2.0, "transport": 0.5}.get(agent.role, 1.0)
            agent.xp += xp_gain
            if agent.xp >= 100:
                agent.skill = min(agent.skill + 1, 10)
                agent.xp = 0
                agent.moral = clamp(agent.moral + 10, 0, 100)

    # --- EFICIENCIA PRODUCTIVA ---
    for agent in agents:
        agent.efficiency = (
            (agent.hp / 100)
            * {agent.hunger > 50: 1.0, agent.hunger > 30: 0.85}.get(True, 0.60)
            * {agent.thirst > 40: 1.0, agent.thirst > 20: 0.85}.get(True, 0.50)
            * (agent.stamina / 100)
            * {agent.fatigue < 40: 1.0, agent.fatigue < 90: 0.70}.get(True, 0.30)
            * (0.50 + 0.50 * agent.moral / 100)
            * (1.0 + 0.12 * (agent.skill - 1))
            * kingdom.get_node_infra_factor(agent.current_node)
        )

    # --- TIER 5: Macroestats (cada 10 ticks) ---
    if tick_counter % 10 == 0:
        avg_moral  = sum(a.moral  for a in agents) / len(agents)
        avg_stress = sum(a.stress for a in agents) / len(agents)
        fiscal     = min(1.0, kingdom.treasury / 500)
        kingdom.stability = (
            avg_moral / 100 * 40
            + (1 - avg_stress / 100) * 25
            + fiscal * 20
            + kingdom.public_order / 100 * 15
        )
        if kingdom.stability < 20:
            for agent in agents:
                agent.following_orders = False  # REVUELTA
```

---

> **Nota del Arquitecto**: Este tratado está diseñado para ser implementado por capas. El Tier 1 ya existe (Fase A). Se recomienda incorporar Tier 2 (Moral/Estrés) como segunda prioridad por su alto impacto en narrativa emergente, seguido de Tier 4 (Habilidad) para añadir profundidad de progresión. Los Tiers 3 y 5 pueden implementarse en paralelo como sistema de victoria/derrota del reino.

---

*Fin del Tratado Estadístico Maestro — Proyecto Auren v1.0*
