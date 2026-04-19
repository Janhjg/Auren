# Manifiesto de Economía Auren

Este documento detalla la estructura económica, social y logística de la simulación Auren.

## 👥 1. Demografía y Población
Total de habitantes: **25 personas**

*   **Rey**: 1
*   **Nobles**: 2
*   **Campesinos**: 19
*   **Panaderos**: 2
*   **Almacenero**: 1

## ⏱️ 2. Escala Temporal
*   **1 Día**: 550 ticks.
*   **Jornada Laboral**: 8 horas (dentro del ciclo de 550 ticks).
*   **Descanso**: 5 a 6 horas diarias para restablecer energía de 0 a 100.

## 🍞 3. Producción y Consumo
*   **Meta de Producción**: 140% de la necesidad básica (25 panes diarios + 40% de excedente).
*   **Nutrición**: Cada pan restaura el 60% del hambre.
*   **Necesidad**: 1 pan diario por persona.
*   **Stock Personal**: Hasta 3 unidades de pan (compra según disponibilidad de dinero).

## 🗺️ 4. Geografía y Localizaciones (Mapa 100x100)
**Velocidad de movimiento**: 2.5 u/t

| Edificio | Tipo | Ubicación (X, Y) | Función |
| :--- | :--- | :--- | :--- |
| **Almacén / Mercado** | Comercio | (50, 49) | Centro de distribución y comercio. |
| **Campo A** | Rural | (15, 15) | Producción de Trigo (Suroeste). |
| **Campo B** | Rural | (85, 15) | Producción de Trigo (Sureste). |
| **Campo C** | Rural | (50, 90) | Producción de Trigo (Norte). |
| **Molino** | Industrial | (49, 50) | Producción de Panaderos. |
| **Fuente de Agua** | Suministro | (50, 50) | Agua Infinita (Centro Neurálgico). |
| **Taberna** | Ocio | (51, 49) | Alivio de estrés (sin gasto por ahora). |

### 💧 Suministro de Agua
*   **Consumo**: ~2 litros de agua diarios.
*   **Stock Personal**: capacidad de 8L.
*   **Logística**: Necesidad de rellenar en la Fuente cuando el stock baja de 3L.

## 💰 5. Flujo Económico y Tributario

### Producción de Trigo
*   **Rendimiento**: ~25 unidades por campesino al día (~150 unidades por campo).
*   **Total Reino**: ~475 unidades de trigo diarias.
*   **Reparto del Trigo**:
    *   **Impuesto Noble**: 20% del trigo se entrega a los nobles (10% a cada uno).
    *   **Salario Campesino**: Se quedan con el 80% restante de su producción.
    *   **Sueldo Real**: El Rey da 1 de oro diario a cada campesino como paga extra.

### Producción de Pan
*   **Fabricación**: Los panaderos compran el trigo a los campesinos.
*   **Volumen**: Producen lo necesario (25) + 40% de excedente.
*   **Venta Mayorista**: El panadero vende al almacenero al **80%** del precio de mercado.
*   **Impuesto Noble**: Los nobles pagan al Rey el **50%** de sus ganancias.

### Distribución y Ventas
*   **Venta Retail**: El almacenero vende el pan a **100%** (Precio de mercado).
*   **Beneficio Almacenero**: 20% de margen de beneficio.
*   **Impuesto Real**: El almacenero paga el **10%** de su beneficio al Rey.

## 📅 6. Horarios y Operativa Logística
*   **Mañanas**:
    *   Se realizan todas las compras (pan y suministros).
    *   No se permite comprar en medio de la jornada laboral.
    *   El panadero entrega el pan al almacenero.
    *   El almacenero recibe el pan para la venta diaria.
*   **Tardes**:
    *   El panadero recibe el trigo de los campesinos antes de que termine su jornada.
*   **Noches / Fin de Jornada**:
    *   Los campesinos deben vender su trigo antes de terminar para que el panadero pueda procesarlo.
    *   El panadero crea el pan durante el final del ciclo para entregarlo a la mañana siguiente.