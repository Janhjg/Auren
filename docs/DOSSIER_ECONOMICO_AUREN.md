# Dossier Técnico para Economistas: Proyecto Auren (v2.1)

Este documento describe la arquitectura sistémica de la economía de Auren, un modelo de economía feudal determinista basado en agentes (Agent-Based Model). El objetivo es proveer al experto los parámetros base para la optimización de las fórmulas de equilibrio y estabilidad fiscal.

---

## 1. El Motor de Atrición (Demanda Biológica)
La economía de Auren no está impulsada por el crecimiento, sino por la **atrición**. Los agentes deben consumir para no morir (HP=0).

### 1.1 El Ciclo Circadiano
- **Unidad de tiempo ($t$)**: 1 Tick.
- **Día solar ($T$)**: 120 Ticks.

### 1.2 Variables de Atrición ($\alpha, \beta, \gamma$)
| Variable | Descripción | Valor Base | Multiplicador |
| :--- | :--- | :--- | :--- |
| **Hambre ($H$)** | Gasto metabólico basal | 0.833 / tick | x1.1 (Movimiento/Trabajo) |
| **Sueño ($S$)** | Fatiga acumulada | 0.40 / tick | +15.0 (Recuperación en Casa) |
| **Estamina ($SP$)** | Energía para productividad | 0.30 / tick | +8.0 (Recuperación en Taberna) |

---

## 2. Los Circuitos de Producción (Supply Chain)

### 2.1 Circuito Primario (Trigo)
1.  **Carga**: El Campesino trabaja en campos periféricos (Nodos 1-3).
2.  **Productividad**: Tasa lineal de **0.1 Trigo / tick**.
3.  **Reparto Feudal**:
    - **70% Diezmo Directo**: Se entrega al granero del Noble (Node 0).
    - **15% Subsistencia**: Trigo para autoconsumo del campesino.
    - **15% Excedente**: Trigo privado que el campesino vende en el mercado.

### 2.2 Circuito Secundario (B2B - Harina y Pan)
1.  **Compra**: El Panadero compra el 70% del trigo del Noble a un precio B2B ($P_{wheat} = 0.1$).
2.  **Transformación**: Proceso de horneado (5 ticks). 
    - Insumo: 2 Trigo.
    - Producto: 0.9 Pan (para el Estado) + 0.1 Pan (para el artesano).
3.  **Venta Mayorista**: El Estado (Almacén Real) compra el 0.9 de Pan a **0.35 oro**.

---

## 3. El Circuito Financiero y Fiscal

### 3.1 El Monopolio del Pan (Retail)
El Estado ejerce un monopolio de distribución en el Mercado (Nodo 5).
- **Precio Compra (B2B)**: 0.35 oro.
- **Precio Venta (B2C)**: 0.50 oro.
- **Margen Estatal**: **0.15 oro** por unidad (Subsidio implícito/recaudación).

### 3.2 El Diezmo Real (Transaction Tax)
- **Tasa $\tau$**: 10% sobre el volumen de cualquier transacción en el Mercado.
- **Recaudación**: Automática al Almacén Real (Nodo 0).

### 3.3 El Déficit Estructural del Campesino
Un campesino promedio produce y vende 1.05 trigo/día, ganando **~0.105 oro**.
El costo de 1 pan/día es **0.50 oro**.
- **Neto**: **-0.395 oro/día**. 
- **Propósito**: Generar dependencia feudal y necesidad de subsidios estatales o crédito.

---

## 4. Geografía y Logística (Fricción Espacial)
El mapa es un plano cartesiano de 100x100. El movimiento consume tiempo y hambre.

- **Velocidad ($v$)**: 10 unidades/tick.
- **Distancia Euclidiana**: $d = \sqrt{\Delta x^2 + \Delta y^2}$.
- **Comisiones de Transporte**: 
    - Ruta Corta: **0.08 oro**.
    - Ruta Larga: **0.12 oro**.

---

## 5. El Almacén Real (Estado / Banco Central)
Gestiona la masa monetaria ($M$) y las reservas de emergencia.

### 5.1 Gastos de Mantenimiento
- **Guarnición**: 5.0 oro/día.
- **Infraestructura**: 1.5 oro/día.

### 5.2 Estabilidad Monetaria
Si el Estado no gasta el oro recolectado vía diezmo y margen, la masa monetaria circulante ($M$) cae, impidiendo que los campesinos compren pan a pesar de haber stock disponible (Trampa de Liquidez).

---

## 6. Resumen de Parámetros para Simulación

| Parámetro | Valor Técnico |
| :--- | :--- |
| **Ticks por Día** | 120 |
| **Precio Pan (Retail)** | 0.50 |
| **Precio Trigo (Base)** | 0.10 |
| **Tasa de Diezmo** | 0.10 |
| **Umbral Crítico Hambre** | 40.0 |
| **Umbral Crítico Sueño** | 30.0 |
| **Población Inicial ($N$)** | 29 agentes |
| **Oro Inicial (Peón)** | 5.0 |
| **Pan Inicial (Buffer)** | 100.0 |

---

> [!NOTE]
> **Nota para el Economista**: Buscamos optimizar el punto de equilibrio donde el Almacén Real sea rentable mientras el campesino sobrevive con el mínimo ahorro posible, evitando el colapso poblacional sistémico.
