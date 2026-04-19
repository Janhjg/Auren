## Context

La economía de Auren v7.0 es un modelo lineal donde los precios no transmiten información. Esto impide la adaptación del reino ante choques externos (sequías) o internos (muerte de especialistas). El Tratado v2.0 introduce un modelo de mercado libre con leyes de oferta y demanda que permite una autorregulación sistémica real.

## Goals / Non-Goals

**Goals:**
- Implementar la clase `Market` para gestionar curvas de oferta/demanda elásticas.
- Ajustar precios diariamente basándose en el desajuste (gap) entre oferta y demanda acumulada.
- Vincular el salario de reserva de todos los agentes al precio actual del pan (W_res = P_p).
- Implementar el rol del Almacén Real como regulador de masa monetaria y reserva estratégica.

**Non-Goals:**
- Comercio exterior (importaciones/exportaciones de otros reinos).
- Sistema de préstamos entre agentes (solo préstamos del Rey).

## Decisions

- **Cierre Diario (120 Ticks)**: Para evitar ruidos estadísticos, los precios solo se actualizarán al anochecer de Auren. Durante el día, se acumularán las intenciones de compra y venta.
- **Modelo de Walras**: Se usará la fórmula $\Delta P = \alpha \times (Qd - Qs) / Qs$ como motor de corrección de precios.
- **Salario Emergente**: Los campesinos no recibirán un sueldo fijo; su ingreso vendrá de la venta de trigo al Almacén Real y al Mercado a precios dinámicos.
- **Indexación Biológica**: La moral de los agentes se verá afectada negativamente si el nivel general de precios (IPR) sube más del 20% en un día.

## Risks / Trade-offs

- **Hiperinflación**: Un desbalance masivo de oro sin producción de pan puede llevar a precios infinitos. El Rey debe liberar reservas si el IPR supera 1.20.
- **Trampa de Liquidez**: Si los precios suben pero los agentes no tienen oro inicial, la demanda colapsará. El Rey debe inyectar oro vía mantenimiento de infraestructura si la masa monetaria (M) baja de un umbral crítico.
