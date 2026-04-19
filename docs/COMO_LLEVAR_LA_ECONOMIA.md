# Guía Maestra: ¿Cómo llevar la economía en Auren? (v6.6)

Esta guía detalla los parámetros deterministas que rigen el "Músculo" del reino. Todo ajuste en estos valores alterará la supervivencia biológica de los agentes.

---

## 1. Escala Temporal y Biológica
El tiempo en Auren es la métrica base del consumo.

- **Ciclo Solar**: 1 Día = **120 Ticks**.
- **Consumo de Alimento**: 1 Pan restablece **100 puntos** de Hambre (1 día completo de vida).
- **Atrición de Hambre**: **-0.83 por tick** (Afectado x1.1 en movimiento/trabajo).
- **Recuperación de Sueño (SLP)**: +15.0 por tick en Casa.
- **Velocidad de Movimiento**: **10 unidades / tick**.

---

## 2. Métricas Espaciales (Geografía)
El mundo es un mapa cartesiano de **100x100**. Las distancias impactan el tiempo de trabajo y el agotamiento.

| Nodo | Nombre | Coordenadas (x, y) | Propósito |
| :--- | :--- | :--- | :--- |
| **0** | Almacén Real | (50, 50) | Reserva de Oro y Trigo estatal. |
| **1-3** | Campos | (20,20), (80,20), (50,85) | Producción de Trigo. |
| **4** | Molino | (40, 40) | Transformación Trigo -> Pan. |
| **5** | Mercado | (60, 60) | Centro de intercambio y retail. |
| **6-34**| Casas | Proximidad a Campos/Industria | Recuperación de Sueño y Salud. |
| **35** | Taberna | (55, 52) | Recuperación de Estamina (SP). |

---

## 3. Roles y Flujos de Trabajo
La economía es circular y depende de la especialización.

### A. Campesinos (Siervos)
- **Trabajo**: Siembran en Nodos 1-3.
- **Reparto (70/15/15)**:
    - 70% Trigo -> Granero del Señor.
    - 15% Trigo -> Buffer de Subsistencia (Consumo propio).
    - 15% Trigo -> Excedente Privado para venta.
- **Salario**: **0.5 oro** por tick de cosecha (Suficiente para 1 pan/día).

### B. Panaderos (Artesanos B2B)
- **Inversión**: Compran Trigo al Molino (0.1 oro).
- **Producción**: Transforman 2 de Trigo en **0.9 Pan** para el Almacén.
- **Retención**: Se quedan con **0.1 de Pan** para autoconsumo.
- **Liquidez Inicial**: 50.0 oro.

### C. Transportistas (Logística)
- **Trigo**: Mueven trigo del Campo (1-3) al Molino (4). Comisión: **2.0 oro/viaje**.
- **Pan**: Mueven pan del Molino (4) al Mercado (5). Comisión: **3.0 oro/viaje**.

---

## 4. El Mercado de Retail (Nodo 5)
Es el punto donde el pueblo recupera su vida.

- **Precio del Pan**: **0.5 oro** (Subsidio estatal para paridad con salarios campesinos).
- **Precio del Trigo**: **0.1 oro**.
- **Diezmo Real**: 10% de cada transacción va al Almacén Real (Nodo 0).

---

## 5. La Jerarquía de Supervivencia
Los agentes deciden su movimiento basándose en estas prioridades:

1.  **Sueño < 30**: El agente abandona todo y viaja a su **Casa**.
2.  **Hambre < 40**: El agente viaja al **Mercado** para comprar pan.
3.  **Descansado (>50 SLP/SP)**: El agente viaja a su **Puesto de Trabajo**.

---

> [!IMPORTANT]
> **El Equilibrio del Músculo**: Si el precio del pan sube por encima del salario diario (0.5), el Campesino morirá en menos de 10 días. La estabilidad depende de la fluidez de los Transportistas.
