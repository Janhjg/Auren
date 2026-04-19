## Context

El sistema económico inicial era una cadena de suministro lineal. El Arquitecto solicita ahora una economía circular "verdadera" con inflación y cálculos matemáticos complejos, donde todos los actores (incluidos campesinos) participen en la movilidad del oro y los precios reaccionen dinámicamente a la escasez.

## Goals / Non-Goals

**Goals:**
- Implementar flujo circular de oro (Panaderos pagan a Campesinos).
- Aplicar fórmulas de inflación basadas en Oferta y Demanda local/global.
- Asegurar que la escasez de trigo eleve el costo del pan (inflación de costes).
- Integrar válvulas de seguridad para prevenir colapsos sistémicos.

**Non-Goals:**
- No se implementarán sistemas de crédito, deuda o impuestos complejos en esta fase.
- No se migrará a una arquitectura de alto rendimiento (NumPy) aún.

## Decisions

- **Fórmula de Precio Dinámico**: $Price = P_{base} \times (1 + \alpha \times \frac{Demand - Supply}{Supply + 0.1})$. Donde $\alpha$ es el coeficiente de sensibilidad a la inflación.
- **Transacciones de Doble Vía**: 
    1. El Campesino vende Trigo al Panadero $\rightarrow$ Campesino gana Oro.
    2. El Panadero vende Pan a todos $\rightarrow$ Panadero gana Oro.
- **Homeostasis Económica**: Si el oro total en el sistema decrece, los precios base tienden a bajar (deflación) para mantener el flujo.
- **Inyección de Reserva**: Si el precio del pan supera 15 monedas de oro, se activa un "Evento de Importación" (Mercaderes Extranjeros) para inundar el mercado y bajar el precio.

## Risks / Trade-offs

- **Espiral de Muerte**: Si los campesinos mueren, no hay trigo, el pan sube a infinito y todos mueren. **Mitigación**: La Válvula de Seguridad de Mercaderes es obligatoria.
- **Acumulación de Oro**: Un rol podría absorber todo el capital. **Mitigación**: Los agentes consumen oro en "mantenimiento" o "impuestos" (placeholder para futuro).
