# Reporte Estadístico Integral: Proyecto Auren

Este documento consolida el esquema estadístico del reino tras el hito **Fase A** (eb8e81c), integrando las especificaciones formales del **Tratado Económico v2.0**.

---

## 1. El Escenario (Geografía y Espacio)
- **Extensión del Mapa**: Plano cartesiano de **100 x 100 unidades**.
- **Tipo de Espacio**: Espacio Euclidiano continuo con navegación p-a-p.
- **Zonificación Crítica**:
    - **Nodo 0 (Almacén Real)**: (50, 50). Capital administrativa y tesoro.
    - **Nodos 1, 2, 3 (Campos)**: (20,20), (80,20), (50,85). Producción primaria.
    - **Nodo 4 (Molino)**: (40, 40). Hub B2B de transformación.
    - **Nodo 5 (Mercado)**: (60, 60). Hub B2C de intercambio y retail.
    - **Nodos 6-34 (Residencias)**: Distribuidas en clusters de proximidad a los centros de trabajo.
    - **Nodo 35 (Taberna)**: (55, 52). Centro de recuperación de estamina.

---

## 2. El Factor Humano (Agentes y Roles)
Población total: **29 Agentes**.

| Gremio | Cantidad | Función Principal | Meta-Acción |
| :--- | :---: | :--- | :--- |
| **Campesino** | 19 | Cosecha de Trigo | Trabajar > Vender Excedente > Dormir |
| **Panadero** | 4 | Producción de Pan | Comprar Trigo > Hornear > Vender al Almacén |
| **Transportista** | 4 | Logística B2B | Mover Trigo/Pan entre nodos productivos |
| **Nobleza** | 2 | Gestión y Gasto | Recaudar Diezmo > Paseo Real > Gastar |

---

## 3. Modelo Biológico (Puntos de Atrición)
- **Día Solar ($T$)**: 120 Ticks.
- **Atrición de Hambre ($\alpha$)**: **0.833 / tick**. (Agotamiento total en 24h de ayuno).
- **Recuperación de Sueño ($\beta$)**: **+15.0 / tick** (En casa). Permite jornadas de 16h/laborales.
- **Atrición de Sueño**: **-0.40 / tick** (Durante trabajo/viaje).
- **Muerte por Inanición**: HP llega a 0 tras **10 ticks** con Hambre = 0.

---

## 4. Esquema Económico (Precios y Salarios)
Moneda: **Oro**.

| Concepto | Valor v7.0 | Observación |
| :--- | :---: | :--- |
| **Precio Pan (Retail)** | **0.50 oro** | Fijado por el Estado (Nodo 5). |
| **Precio Trigo (Base)** | **0.10 oro** | Precio de referencia para excedente campesino. |
| **Venta Mayorista (Pan)** | **0.35 oro** | Almacén Real compra a Panaderos a este precio. |
| **Salario Campesino** | **0.50 oro/día** | Paridad 1:1 con el costo de vida (1 pan). |
| **Diezmo Real** | **10%** | Impuesto sobre toda transacción de mercado. |

---

## 5. Producción y Logística (Flujos)
- **Cosecha**: Modelo Lineal. **0.1 Trigo / Tick**. 
- **Reparto Feudal**: 70% Rey / 15% Subsistencia / 15% Excedente Privado.
- **Conversion Pan**: 2 Unidades de Trigo $\rightarrow$ 1.0 Pan (0.9 Venta / 0.1 Consumo).
- **Comisiones de Transporte**: 
    - **0.08 oro** (Ruta Corta: Campo 1 ↔ Molino).
    - **0.12 oro** (Ruta Larga: Campo 2/3 ↔ Molino).

---

## 6. Estado de las Finanzas Soberanas (Almacén Real)
- **Capital Inicial**: 3000.0 oro.
- **Flujos de Salida (Mantenimiento)**: 6.5 oro / día (Guarnición e Infraestructura).
- **Flujos de Entrada**: Diezmos y Margen Comercial (0.15 oro/pan vendido).

---

> [!NOTE]
> **Nota del Sistema**: Este esquema representa el "Músculo" formalizado. Tras el reset a `eb8e81c`, el código actual reside en una lógica de grafos abstractos, pero los parámetros documentados reflejan el diseño maestro listo para ser re-implementado o evolucionado al "Alma".
