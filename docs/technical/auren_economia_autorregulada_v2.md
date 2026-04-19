# 📊 Tratado Económico Autorregulado — Proyecto Auren
> **Versión**: 2.0 | **Paradigma**: Economía de Mercado con Intervención Feudal  
> **Principio rector**: Los precios, salarios y cantidades emergen de la interacción entre agentes — no son fijados por decreto.

---

## Índice

1. [El Problema con los Precios Fijos](#1-el-problema-con-los-precios-fijos)
2. [Fundamentos — Teoría del Precio de Equilibrio](#2-fundamentos)
3. [Mercado de Trigo](#3-mercado-de-trigo)
4. [Mercado de Pan](#4-mercado-de-pan)
5. [Mercado Laboral — Salarios Emergentes](#5-mercado-laboral)
6. [Mecanismo de Inflación y Masa Monetaria](#6-inflación-y-masa-monetaria)
7. [El Rol del Rey — Banco Central Feudal](#7-el-rey-como-banco-central)
8. [Ciclos Económicos Emergentes](#8-ciclos-económicos)
9. [Tabla de Parámetros de Mercado](#9-tabla-de-parámetros)
10. [Pseudocódigo del Motor Económico](#10-pseudocódigo)

---

## 1. El Problema con los Precios Fijos

En la versión v7.0, los precios están **fijados por decreto real**:

```
Pan retail:       0.50 oro  (fijo)
Trigo excedente:  0.10 oro  (fijo)
Venta mayorista:  0.35 oro  (fijo)
Salario campesino: 0.50 oro/día  (fijo)
```

### ¿Por qué esto rompe la autoregulación?

| Situación | Con precios fijos | Con mercado libre |
|---|---|---|
| Sequía — menos trigo | Panaderos siguen comprando al mismo precio (sin señal) | Precio trigo sube → panaderos reducen demanda → campesinos buscan más agua |
| Superpoblación (más bocas) | Pan no alcanza pero nadie lo sabe | Precio pan sube → Moral sube el incentivo a hornear más |
| Rey imprime más oro | Todos tienen más oro pero nada cambia | Precios suben proporcionalmente — inflación emergente |
| Panadero que aprende (Sk=10) | Vende al mismo precio que el novato | Vende más barato → gana cuota de mercado → competencia real |

**Conclusión**: Sin precios variables, el sistema es un autómata predecible, no una economía. Los precios son el **lenguaje del sistema** — la señal que coordina decisiones descentralizadas.

---

## 2. Fundamentos

### La Ley de Oferta y Demanda

Para cualquier bien `g` en el sistema, existe una función de **Oferta** `Qs(P)` y una de **Demanda** `Qd(P)` que dependen del precio `P`.

```
Qs(P) crece cuando P sube   → productores ganan más, producen más
Qd(P) cae  cuando P sube   → compradores compran menos (más caro)
```

El **Precio de Equilibrio** `P*` es aquel donde:

```
Qs(P*) = Qd(P*)
```

### Mecanismo de Ajuste de Precio (Dinámica de Walras)

En cada ciclo diario, si el mercado no está en equilibrio, el precio se ajusta:

```
ΔP = α × (Qd − Qs) / Qs

Donde:
  α     = velocidad de ajuste del mercado = 0.10 / día
  Qd    = cantidad demandada al precio actual
  Qs    = cantidad ofertada al precio actual
```

Si `Qd > Qs` (escasez): `ΔP > 0` — el precio sube.  
Si `Qs > Qd` (superávit): `ΔP < 0` — el precio baja.

**Ejemplo numérico:**

```
P_pan_hoy = 0.50 oro
Qd_pan    = 30 unidades/día    (más hambre que oferta)
Qs_pan    = 20 unidades/día

ΔP = 0.10 × (30 − 20) / 20 = 0.10 × 0.50 = +0.05 oro

P_pan_mañana = 0.50 + 0.05 = 0.55 oro
```

Este ajuste se repite cada día hasta que `P` converge a `P*`.

### Forma Funcional General (Potencia)

Para modelar curvas con elasticidad constante:

```
Qd(P) = Qd_ref × (P_ref / P)^ε_d

Qs(P) = Qs_ref × (P / P_ref)^ε_s

Donde:
  Qd_ref, Qs_ref  = cantidades de referencia al precio de referencia P_ref
  ε_d             = elasticidad-precio de la demanda (siempre > 0)
  ε_s             = elasticidad-precio de la oferta  (siempre > 0)
```

### Precio de Equilibrio Analítico

Igualando oferta y demanda:

```
Qd_ref × (P_ref / P*)^ε_d = Qs_ref × (P* / P_ref)^ε_s

Despejando P*:

P* = P_ref × (Qd_ref / Qs_ref)^(1 / (ε_d + ε_s))
```

> Esta fórmula es la más importante del sistema.  
> Si `Qd_ref > Qs_ref` (más demanda que oferta base): `P* > P_ref` — precio sobre la referencia.  
> Si `Qs_ref > Qd_ref`: `P* < P_ref` — precio bajo la referencia.

---

## 3. Mercado de Trigo

### Participantes

- **Vendedores (Oferta)**: 19 Campesinos — venden su excedente (15% de cosecha)
- **Compradores (Demanda)**: 4 Panaderos — compran trigo como input de producción

### Función de Oferta de Trigo

La oferta diaria de trigo excedente depende de cuánto cosechan los campesinos y del precio corriente:

```
Qs_trigo(P_t) = N_c × cosecha_tick × W_ticks × fraccion_excedente × incentivo(P_t)

Donde:
  N_c              = número de campesinos activos
  cosecha_tick     = trigo producido por tick (función de Sk y Eficiencia)
  W_ticks          = ticks de trabajo por día ≈ 80
  fraccion_excedente = 0.15  (15% del reparto feudal)
  incentivo(P_t)   = (P_t / P_t_ref)^0.5    (elasticidad oferta = 0.5)
  P_t_ref          = 0.10 oro   (precio de referencia histórico)
```

**Ejemplo — condiciones base (Sk=1, eficiencia=1.0):**

```
Qs_trigo = 19 × 0.10 × 80 × 0.15 × (0.10/0.10)^0.5
         = 19 × 0.10 × 80 × 0.15 × 1.0
         = 22.8 unidades de trigo / día
```

**Con precio alto P_t = 0.20 oro (doble del referencial):**

```
incentivo = (0.20/0.10)^0.5 = √2 ≈ 1.414

Qs_trigo = 22.8 × 1.414 = 32.2 unidades/día
```

> Los campesinos reservan menos para consumo propio cuando el precio sube — incentivo correcto.

### Función de Demanda de Trigo

Los panaderos compran trigo en proporción a cuánto pan quieren/pueden producir:

```
Qd_trigo(P_t) = N_b × panes_dia × trigo_por_pan × (P_t_ref / P_t)^ε_dt

Donde:
  N_b           = número de panaderos activos
  panes_dia     = capacidad de producción diaria por panadero ≈ 5 panes
  trigo_por_pan = 2.0   (ratio de conversión fijo)
  ε_dt          = 0.7   (elasticidad demanda de insumo)
```

**Ejemplo — condiciones base:**

```
Qd_trigo = 4 × 5 × 2 × (0.10/0.10)^0.7
         = 40 unidades de trigo / día
```

### Precio de Equilibrio del Trigo

```
P_t* = P_t_ref × (Qd_trigo_ref / Qs_trigo_ref)^(1 / (ε_dt + ε_st))

P_t* = 0.10 × (40 / 22.8)^(1 / (0.7 + 0.5))

P_t* = 0.10 × (1.754)^(0.833)

P_t* = 0.10 × 1.613

P_t* ≈ 0.161 oro
```

> **Hallazgo crítico**: Con los parámetros base (19 campesinos, 4 panaderos), el precio de equilibrio del trigo **NO es 0.10 oro** — es ~0.16 oro. El precio fijo de v7.0 estaba artificialmente bajo. Esto explica por qué los campesinos nunca podían enriquecerse vendiendo excedente.

---

## 4. Mercado de Pan

### Coste de Producción Unitario (Precio Mínimo de Oferta)

El panadero no venderá pan por debajo de su coste:

```
C_pan(P_t, W_b) = (2 × P_t + W_b × t_hornear / panes_dia) / rendimiento

Donde:
  P_t        = precio actual del trigo (variable)
  W_b        = salario del panadero por día
  t_hornear  = ticks dedicados a hornear por día ≈ 60 ticks
  panes_dia  = panes producidos ≈ 5
  rendimiento = 0.90   (el panadero consume 10% de su producción)
```

### Función de Oferta de Pan

```
Qs_pan(P_p) = 0                                   si P_p ≤ C_pan
Qs_pan(P_p) = N_b × cap_max × ((P_p / C_pan) - 1)^0.4 × factor_sk

Donde:
  cap_max     = capacidad máxima de producción diaria por panadero = 5 panes
  factor_sk   = 1 + 0.12 × (Sk_panadero - 1)   (habilidad del gremio)
```

### Función de Demanda de Pan

```
Qd_pan(P_p) = N_agentes × d_base(hambre_promedio) × (P_p_ref / P_p)^ε_pan

Donde:
  d_base(H)  = 0.8 + 0.4 × (1 - H/100)      (más hambre → más demanda)
  ε_pan      = 0.55                            (inelástico — es comida)
  P_p_ref    = precio del día anterior o precio de referencia
```

---

## 5. Mercado Laboral

### El Salario de Reserva (Salario Mínimo Emergente)

```
W_res = P_p × consumo_diario_pan + P_agua × consumo_agua
W_res = P_p × 1.0 = P_p
```

### Salario de Equilibrio

```
W* = max(W_res, W_res × (1 + prima_escasez))
prima_escasez = max(0, (Ld - Ls) / Ls)
```

---

## 10. Pseudocódigo del Motor Económico (Resumen)

```python
class Market:
    def adjust_price(self, Qd_actual, Qs_actual):
        gap    = (Qd_actual - Qs_actual) / max(Qs_actual, 0.001)
        self.P = max(0.01, self.P * (1 + self.alpha * gap))
        return self.P
```

*Fin del Tratado Económico Autorregulado — Proyecto Auren v2.0*
