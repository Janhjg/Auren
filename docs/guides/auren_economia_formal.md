# Tratado Económico del Reino de Auren
## Especificación Formal de un Sistema de Economía Feudal Simulada

> **Versión 2.0 — Edición Matemática**
> Este documento formaliza los parámetros deterministas que rigen el sistema económico de Auren. Toda variable está derivada de principios de economía clásica, teoría de agentes y modelos de equilibrio general adaptados a escala de simulación discreta.

---

## 0. Notación y Convenciones

| Símbolo | Significado |
|:---:|:---|
| $t$ | Tick actual (unidad discreta de tiempo) |
| $T$ | Duración de un día solar ($T = 120$ ticks) |
| $\Delta x$ | Variación de $x$ por tick |
| $\mathbb{E}[x]$ | Valor esperado de $x$ |
| $\lfloor x \rfloor$ | Parte entera inferior de $x$ |
| $\mathcal{A}$ | Conjunto de todos los agentes |
| $\mathcal{N}$ | Conjunto de todos los nodos del mapa |

---

## 1. Escala Temporal y Biológica

### 1.1 Calendario Solar

$$T_{dia} = 120 \text{ ticks}$$

$$T_{semana} = 7 \cdot T_{dia} = 840 \text{ ticks}$$

### 1.2 Modelo de Hambre (Bioenergético)

El hambre de un agente $i$ en el tick $t$ sigue una ecuación diferencial discreta:

$$H_i(t+1) = H_i(t) - \alpha \cdot \mu_i(t)$$

Donde:
- $H_i \in [0, 100]$ es el nivel de hambre (saciedad)
- $\alpha = 0.833$ es la tasa de atricción basal $\left(\frac{100}{120} \text{ por tick}\right)$
- $\mu_i(t)$ es el **multiplicador de actividad** definido como:

$$\mu_i(t) = \begin{cases} 1.1 & \text{si el agente se mueve o trabaja} \\ 1.0 & \text{en reposo} \end{cases}$$

**Demostración de calibración:** Un agente inmóvil vacía su hambre en exactamente 1 día:

$$t_{vaciado} = \frac{H_{max}}{\alpha \cdot \mu} = \frac{100}{0.833 \cdot 1.0} = 120.05 \approx 120 \text{ ticks} \checkmark$$

Un agente en movimiento constante lo hace en:

$$t_{vaciado}^{mov} = \frac{100}{0.833 \cdot 1.1} \approx 109 \text{ ticks} \approx 0.91 \text{ días}$$

### 1.3 Modelo de Sueño (Fatiga Acumulada)

$$S_i(t+1) = S_i(t) + \beta_i(t)$$

Donde la tasa de recuperación/drenaje $\beta_i(t)$ es:

$$\beta_i(t) = \begin{cases} +15.0 & \text{si el agente está en su casa (nodo hogar)} \\ -0.40 & \text{si el agente se mueve o trabaja} \\ -0.15 & \text{si el agente espera sin moverse} \end{cases}$$

**Tiempo de recuperación completa desde nivel crítico:**

$$t_{rec} = \frac{S_{max} - S_{critico}}{\beta_{casa}} = \frac{100 - 30}{15.0} \approx 4.67 \text{ ticks}$$

**Tiempo hasta colapso desde estado óptimo:**

$$t_{colapso} = \frac{S_{max} - S_{critico}}{\beta_{trabajo}} = \frac{100 - 30}{0.40} = 175 \text{ ticks} \approx 1.46 \text{ días}$$

Esto garantiza que los agentes duerman **aproximadamente cada día y medio**, creando ciclos biológicos realistas.

### 1.4 Modelo de Estamina (Stamina / SP)

$$SP_i(t+1) = SP_i(t) + \gamma_i(t)$$

$$\gamma_i(t) = \begin{cases} +8.0 & \text{si el agente está en la Taberna y paga} \\ -0.30 & \text{si el agente trabaja} \\ -0.10 & \text{si el agente se mueve} \\ 0 & \text{en espera} \end{cases}$$

La Estamina es un **lujo diferido**: no mata al agente si llega a 0, pero reduce la productividad:

$$\text{Productividad}_i = 1 - 0.3 \cdot \mathbb{1}[SP_i < 20]$$

---

## 2. Geografía y Coste de Movimiento

### 2.1 Métrica del Espacio

El mapa es un espacio cartesiano $\mathcal{M} = [0,100]^2$. La distancia entre dos nodos $a$ y $b$ es la norma Euclidiana:

$$d(a, b) = \sqrt{(x_a - x_b)^2 + (y_a - y_b)^2}$$

### 2.2 Tiempo de Viaje

Con velocidad constante $v = 10 \text{ unidades/tick}$:

$$\tau(a, b) = \left\lceil \frac{d(a, b)}{v} \right\rceil \text{ ticks}$$

### 2.3 Tabla de Distancias Críticas

| Ruta | Origen | Destino | $d$ (u.) | $\tau$ (ticks) | $\tau$ (% día) |
|:---|:---:|:---:|:---:|:---:|:---:|
| Campo 1 → Molino | (20,20) | (40,40) | 28.28 | 3 | 2.5% |
| Campo 2 → Molino | (80,20) | (40,40) | 44.72 | 5 | 4.2% |
| Campo 3 → Molino | (50,85) | (40,40) | 46.10 | 5 | 4.2% |
| Molino → Mercado | (40,40) | (60,60) | 28.28 | 3 | 2.5% |
| Mercado → Almacén | (60,60) | (50,50) | 14.14 | 2 | 1.7% |

### 2.4 Coste Energético del Viaje

El coste de hambre de un viaje de $a$ a $b$ es:

$$\Delta H_{viaje}(a,b) = \alpha \cdot \mu_{mov} \cdot \tau(a,b) = 0.833 \cdot 1.1 \cdot \tau(a,b)$$

**Ejemplo:** Un campesino viajando del Campo 1 al Molino (3 ticks) pierde:

$$\Delta H_{viaje} = 0.833 \cdot 1.1 \cdot 3 = 2.75 \text{ puntos de hambre}$$

---

## 3. Producción y Flujos de Bienes

### 3.1 Función de Producción del Campesino

La producción de trigo del campesino $i$ en el tick $t$ es una función lineal de los ticks efectivos de trabajo:

$$W_i(t) = \rho_w \cdot \text{Productividad}_i \cdot \mathbb{1}[\text{trabajando en campo}]$$

Donde $\rho_w$ es la **tasa de cosecha**:

$$\rho_w = 0.1 \text{ trigo/tick}$$

Producción diaria bruta (asumiendo 70 ticks efectivos de trabajo por día):

$$W_i^{dia} = \rho_w \cdot 70 = 7 \text{ unidades de trigo/día}$$

### 3.2 Reparto Feudal (Esquema Tributario)

La producción del campesino se distribuye según proporciones fijas:

$$W_{señor}^{(i)} = \phi_s \cdot W_i = 0.70 \cdot W_i$$

$$W_{subsistencia}^{(i)} = \phi_b \cdot W_i = 0.15 \cdot W_i$$

$$W_{excedente}^{(i)} = \phi_e \cdot W_i = 0.15 \cdot W_i \quad \text{con } \phi_s + \phi_b + \phi_e = 1$$

**Trigo disponible para venta (excedente privado):**

$$W_{venta}^{(i)} = 0.15 \cdot 7 = 1.05 \text{ trigo/día}$$

**Ingreso monetario diario del campesino:**

$$\text{Ingreso}_{campesino}^{dia} = W_{venta}^{(i)} \cdot P_w = 1.05 \cdot 0.10 = 0.105 \text{ oro/día}$$

### 3.3 Análisis de Subsistencia del Campesino

El trigo de subsistencia ($\phi_b = 15\%$) debe transformarse en pan. Sin acceso directo al Molino, el campesino necesita **comprar pan** en el Mercado.

**Coste de vida diario:**

$$C_{vida}^{dia} = P_{pan} \cdot Q_{pan/dia} = 0.5 \cdot 1 = 0.5 \text{ oro/día}$$

**Déficit estructural del campesino:**

$$\boxed{\Delta_{campesino} = C_{vida}^{dia} - \text{Ingreso}^{dia} = 0.5 - 0.105 = -0.395 \text{ oro/día}}$$

> **Interpretación:** El campesino está en **déficit permanente**. Esto es históricamente correcto del feudalismo: el siervo depende del señor o del crédito para sobrevivir. Este déficit genera tensión dramática en la simulación.

### 3.4 Función de Transformación del Panadero

El panadero opera una función de producción con **rendimientos decrecientes por lote**:

$$B_{out} = \eta \cdot W_{in}$$

Donde:
- $W_{in} = 2$ unidades de trigo por lote
- $\eta = 0.45$ es la **eficiencia de conversión** (rendimiento de masa)
- $B_{out} = 0.9$ pan (venta al Almacén) + $0.1$ pan (autoconsumo)

La eficiencia total es:

$$\eta_{total} = \frac{B_{out,total}}{W_{in}} = \frac{1.0}{2} = 0.50 \text{ pan/trigo}$$

### 3.5 Análisis de Rentabilidad del Panadero

**Ingreso por lote:**

$$\pi_{panadero}^{lote} = P_{mayorista} \cdot B_{out,venta} - P_w \cdot W_{in}$$

$$\pi_{panadero}^{lote} = 0.35 \cdot 0.9 - 0.10 \cdot 2 = 0.315 - 0.20 = 0.115 \text{ oro/lote}$$

**Margen de beneficio:**

$$m_{panadero} = \frac{\pi^{lote}}{P_w \cdot W_{in}} = \frac{0.115}{0.20} = 57.5\%$$

**Tiempo de amortización de la liquidez inicial** ($L_0 = 50$ oro):

Asumiendo 1 lote cada 5 ticks (tiempo de horneado):

$$\text{Lotes/día} = \frac{T_{dia}}{t_{horneado}} = \frac{120}{5} = 24 \text{ lotes/día}$$

$$\text{Días hasta duplicar capital} = \frac{L_0}{\pi^{lote} \cdot \text{Lotes/día}} = \frac{50}{0.115 \cdot 24} \approx 18.1 \text{ días}$$

---

## 4. El Mercado (Nodo 5) — Modelo de Precios

### 4.1 Estructura de Precios

| Bien | Precio Base $P_0$ | Tipo |
|:---|:---:|:---|
| Pan | 0.500 oro | Precio subsidiado (fijado por el Estado) |
| Trigo | 0.100 oro | Precio de referencia feudal |
| Trigo (mayorista, Panadero→Almacén) | 0.350 oro/pan | Precio B2B fijado |

### 4.2 El Diezmo Real (Impuesto sobre Transacciones)

Por cada transacción en el Mercado con valor $V$:

$$T_{diezmo}(V) = \tau_{rey} \cdot V = 0.10 \cdot V$$

El comprador paga $V$, el Almacén Real recibe $\tau_{rey} \cdot V$, y el vendedor recibe:

$$V_{neto} = V \cdot (1 - \tau_{rey}) = 0.90 \cdot V$$

**Recaudación diaria esperada del Almacén:**

Si se venden $Q_{pan}^{dia}$ panes al día:

$$R_{dia} = \tau_{rey} \cdot P_{pan} \cdot Q_{pan}^{dia} = 0.10 \cdot 0.5 \cdot Q_{pan}^{dia} = 0.05 \cdot Q_{pan}^{dia} \text{ oro/día}$$

### 4.3 Modelo de Fluctuación de Precios (Oferta y Demanda)

Para que el mercado sea dinámico, el precio del trigo privado no es fijo. Sigue un modelo de **ajuste walrasiano**:

$$P_w(t+1) = P_w(t) + \lambda \cdot \left[ D_w(t) - S_w(t) \right]$$

Donde:
- $\lambda = 0.005$ es la **velocidad de ajuste de precios** (parámetro de diseño)
- $D_w(t)$ es la demanda de trigo en el tick $t$ (panaderos comprando)
- $S_w(t)$ es la oferta de trigo (excedentes campesinos en venta)

El precio se mantiene acotado para evitar colapso:

$$P_w(t) \in [0.05, 0.30] \text{ oro}$$

---

## 5. Logística y Rentabilidad del Transportista

### 5.1 Comisiones Calibradas

La comisión de un transportista debe ser proporcional al **coste de oportunidad del tiempo** y al **gasto energético del viaje**.

**Coste energético por viaje** (ida y vuelta, ruta Campo 1 ↔ Molino):

$$\Delta H_{ida} = 0.833 \cdot 1.1 \cdot 3 = 2.75 \text{ puntos de hambre}$$

$$\Delta H_{ida+vuelta} = 2 \cdot 2.75 = 5.5 \text{ puntos}$$

**Coste en oro de reponer esa energía:**

$$C_{energia}^{viaje} = \Delta H_{ida+vuelta} \cdot \frac{P_{pan}}{H_{pan}} = 5.5 \cdot \frac{0.5}{100} = 0.0275 \text{ oro}$$

**Comisión mínima viable** (coste energético + salario por tiempo):

$$C_{min}^{viaje} = C_{energia} + \omega \cdot \tau_{viaje} = 0.0275 + 0.007 \cdot 6 \approx 0.07 \text{ oro}$$

**Comisiones propuestas:**

| Ruta | Distancia | $\tau$ (ida+vuelta) | Comisión |
|:---|:---:|:---:|:---:|
| Campo 1 → Molino (Trigo) | 28.28 u. | 6 ticks | **0.08 oro** |
| Campo 2/3 → Molino (Trigo) | ~45 u. | 10 ticks | **0.12 oro** |
| Molino → Mercado (Pan) | 28.28 u. | 6 ticks | **0.10 oro** |

### 5.2 Ingreso Diario del Transportista

Viajes posibles por día (ruta corta, 6 ticks por viaje):

$$V_{dia} = \left\lfloor \frac{T_{trabajo}^{dia}}{\tau_{viaje}} \right\rfloor = \left\lfloor \frac{70}{6} \right\rfloor = 11 \text{ viajes/día}$$

$$\text{Ingreso}_{transportista}^{dia} = V_{dia} \cdot C_{comision} = 11 \cdot 0.08 = 0.88 \text{ oro/día}$$

**Comparativa de ingresos diarios por rol:**

| Rol | Ingreso/día | Múltiplo vs. Campesino |
|:---|:---:|:---:|
| Campesino (feudal) | 0.105 oro | ×1.0 (base) |
| Transportista | 0.880 oro | ×8.4 |
| Panadero | 2.760 oro | ×26.3 |

> **Nota de diseño:** Esta jerarquía de ingresos es históricamente plausible. El campesino siervos es el eslabón más vulnerable; el artesano prospera gracias al valor añadido.

---

## 6. El Almacén Real — Balance Fiscal

### 6.1 Flujos de Entrada

$$\text{Entradas}_{dia} = \underbrace{W_{señor}^{total}}_{\text{tributo en trigo}} + \underbrace{R_{diezmo}^{dia}}_{\text{diezmo de transacciones}} + \underbrace{\pi_{venta\_pan}^{dia}}_{\text{margen sobre pan}}$$

**Margen estatal sobre venta de pan:**

El Almacén compra pan al panadero a 0.35 oro/unidad y lo vende a 0.50 oro/unidad. Pero debe restar el diezmo que retiene del propio mercado:

$$\pi_{pan}^{unidad} = P_{pan} \cdot (1 - \tau_{rey}) - P_{mayorista} = 0.5 \cdot 0.9 - 0.35 = 0.45 - 0.35 = 0.10 \text{ oro/pan}$$

### 6.2 Flujos de Salida (Gastos del Estado)

$$\text{Salidas}_{dia} = G_{guarnicion} + G_{infraestructura} + G_{subsidio}$$

| Gasto | Valor sugerido | Justificación |
|:---|:---:|:---|
| Guarnición (soldados) | 5.0 oro/día | Seguridad del reino |
| Infraestructura (molino, caminos) | 1.5 oro/día | Mantenimiento |
| Subsidio de emergencia | Variable | Activado si $H_{media} > 70$ |

### 6.3 Condición de Equilibrio Fiscal

El estado es fiscalmente sostenible si:

$$\text{Entradas}_{dia} \geq \text{Salidas}_{dia}$$

$$\boxed{\tau_{rey} \cdot P_{pan} \cdot Q_{pan}^{dia} + \pi_{pan}^{unidad} \cdot Q_{pan}^{dia} + W_{señor}^{oro} \geq G_{total}^{dia}}$$

Si esta condición falla durante $K$ días consecutivos, el estado debe **subir el diezmo** o **reducir el subsidio**, generando tensión política.

---

## 7. Jerarquía de Supervivencia — Función de Decisión de Agentes

### 7.1 Árbol de Decisión Formal

Cada agente $i$ evalúa en cada tick la siguiente función de utilidad por prioridades:

$$\text{Acción}_i(t) = \arg\max_{a \in \mathcal{A}} \text{Prioridad}(a, S_i, H_i, SP_i, O_i)$$

Las prioridades, en orden decreciente:

| Prioridad | Condición Disparadora | Acción |
|:---:|:---|:---|
| **1 (Crítica)** | $S_i < 30$ | Ir a casa y dormir |
| **2 (Urgente)** | $H_i < 40$ | Ir al Mercado y comprar pan |
| **3 (Económica)** | $O_i < C_{vida}^{dia}$ y $W_{venta} > 0$ | Ir al Mercado a vender excedente |
| **4 (Laboral)** | $S_i > 50$ y $H_i > 50$ | Ir al puesto de trabajo |
| **5 (Ocio)** | $SP_i < 20$ y $O_i > 0.1$ | Ir a la Taberna |

Donde $O_i$ es el oro disponible del agente $i$.

### 7.2 Modelo de Compra en el Mercado

Cuando un agente $i$ llega al Mercado con $H_i < 40$, compra la cantidad mínima de pan para llegar a $H_{objetivo} = 80$:

$$Q_{compra}^{(i)} = \left\lceil \frac{H_{objetivo} - H_i}{H_{pan}} \right\rceil = \left\lceil \frac{80 - H_i}{100} \right\rceil$$

Para $H_i = 35$: $Q_{compra} = \lceil 0.45 \rceil = 1$ pan. Coste: $0.5$ oro.

**Condición de compra viable:**

$$O_i \geq P_{pan} \cdot Q_{compra}^{(i)}$$

Si el agente no tiene suficiente oro → **estado de indigencia** → el agente no puede comer → $H_i \to 0$ → muerte del agente.

---

## 8. Dinámica Macroeconómica — El Ciclo Completo

### 8.1 Modelo de Flujo Circular

```
 [CAMPOS 1-3]
   Campesinos cosechan W trigo/tick
       │
       ├── 70% → [GRANERO DEL SEÑOR] → vende a Panadero (P_w · W_señor)
       │
       ├── 15% → Autoconsumo directo del campesino
       │
       └── 15% → [MERCADO] → vende a P_w → obtiene oro
                      │
                      ↓ Diezmo 10% → [ALMACÉN REAL]
                      
 [GRANERO DEL SEÑOR]
   Vende trigo al Panadero (0.10 oro/trigo)
       │
       ↓
 [MOLINO - PANADERO]
   Transforma 2W → 0.9B (venta) + 0.1B (autoconsumo)
   Ingreso: P_mayorista · 0.9B = 0.35 · 0.9 = 0.315 oro/lote
       │
       ↓ 0.9 pan/lote
 [ALMACÉN REAL]
   Compra pan a 0.35 oro → revende en Mercado a 0.50 oro
       │
       ↓
 [MERCADO]
   Campesinos compran pan con su oro de ventas de excedente
       │
       └── 10% diezmo → [ALMACÉN REAL]
```

### 8.2 Velocidad de Circulación del Dinero

Usando la Ecuación de Fisher adaptada a la simulación:

$$M \cdot V = P \cdot Q$$

Donde:
- $M$ = Masa monetaria total en circulación entre agentes
- $V$ = Velocidad de circulación (transacciones/día)
- $P$ = Nivel de precios promedio
- $Q$ = Cantidad de bienes transaccionados

El Almacén Real actúa como **banco central**: inyecta oro cuando compra pan a los panaderos y lo absorbe vía diezmo. Si acumula demasiado oro sin gastarlo, la masa monetaria $M$ colapsa y los agentes no pueden comprar → hambruna artificial.

**Condición de liquidez mínima:**

$$M_{circulante} \geq N_{agentes} \cdot C_{vida}^{dia}$$

---

## 9. Parámetros Consolidados de la Simulación

### 9.1 Tabla Maestra de Parámetros

| Parámetro | Símbolo | Valor | Unidad |
|:---|:---:|:---:|:---:|
| Duración del día | $T$ | 120 | ticks |
| Atricción de hambre (reposo) | $\alpha$ | 0.833 | HP/tick |
| Multiplicador de actividad | $\mu_{mov}$ | 1.1 | — |
| Hambre restaurada por pan | $H_{pan}$ | 100 | HP/pan |
| Drenaje de sueño (trabajo) | $\beta_{trabajo}$ | 0.40 | SP/tick |
| Drenaje de sueño (espera) | $\beta_{espera}$ | 0.15 | SP/tick |
| Recuperación de sueño (casa) | $\beta_{casa}$ | 15.0 | SP/tick |
| Drenaje de estamina (trabajo) | $\gamma_{trabajo}$ | 0.30 | EP/tick |
| Recuperación de estamina (taberna) | $\gamma_{taberna}$ | 8.0 | EP/tick |
| Velocidad de movimiento | $v$ | 10 | u/tick |
| Precio del pan (retail) | $P_{pan}$ | 0.50 | oro/pan |
| Precio del trigo (base) | $P_w$ | 0.10 | oro/trigo |
| Precio mayorista pan (B2B) | $P_{mayorista}$ | 0.35 | oro/pan |
| Diezmo real | $\tau_{rey}$ | 0.10 | — |
| Reparto señor/campesino | $\phi_s / \phi_b / \phi_e$ | 0.70/0.15/0.15 | — |
| Tasa de cosecha | $\rho_w$ | 0.10 | trigo/tick |
| Eficiencia de horneado | $\eta$ | 0.50 | pan/trigo |
| Tiempo de horneado | $t_{horno}$ | 5 | ticks/lote |
| Umbral de hambre crítica | $H_{critico}$ | 40 | HP |
| Umbral de sueño crítico | $S_{critico}$ | 30 | SP |
| Coste taberna | $C_{taberna}$ | 0.10 | oro/tick |
| Comisión transporte (ruta corta) | $C_{trans,c}$ | 0.08 | oro/viaje |
| Comisión transporte (ruta larga) | $C_{trans,l}$ | 0.12 | oro/viaje |
| Velocidad de ajuste de precios | $\lambda$ | 0.005 | oro/unidad |
| Capacidad máx. inventario pan | $I_{pan}^{max}$ | 5 | panes/agente |
| Capacidad máx. inventario trigo | $I_w^{max}$ | 10 | trigo/agente |

### 9.2 Condiciones de Victoria y Colapso

**El sistema es estable si se cumplen simultáneamente:**

$$\bar{H}(t) > 50 \quad \text{(hambre media del reino > 50\%)}$$

$$M_{circulante}(t) > N_{agentes} \cdot 0.5 \quad \text{(liquidez mínima)}$$

$$R_{Almacen}(t) > G_{total}^{7 \cdot T} \quad \text{(reservas para 1 semana)}$$

**El sistema colapsa (evento de hambruna) si:**

$$\exists \, i : H_i(t) = 0 \text{ por } \tau_{muerte} = 10 \text{ ticks consecutivos}$$

---

## 10. Notas de Implementación

1. **Orden de evaluación por tick:** Primero aplicar drenajes biológicos → luego evaluar árbol de decisión → luego ejecutar movimiento → luego ejecutar acción laboral/comercial.

2. **Concurrencia en el Mercado:** Si múltiples agentes compran en el mismo tick, el orden de atención es FIFO. Si el stock se agota, los agentes restantes entran en estado de `ESPERA_MERCADO` hasta el próximo tick.

3. **Muerte de agentes:** Un agente con $H_i = 0$ durante $\tau_{muerte}$ ticks consecutivos es eliminado del sistema. Esto reduce $N_{agentes}$ y puede desencadenar un ciclo de escasez de mano de obra.

4. **Logaritmo de utilidad para ocio:** El valor subjetivo de la Taberna sigue una función de utilidad logarítmica (utilidad marginal decreciente):

$$U_{taberna}(SP_i) = \ln\left(1 + \frac{SP_{max} - SP_i}{SP_{max}}\right)$$

Un agente con $SP = 0$ obtiene utilidad máxima de la Taberna; uno con $SP = 100$ prácticamente no la valora.

---

*Fin del Tratado Económico de Auren — v2.0*