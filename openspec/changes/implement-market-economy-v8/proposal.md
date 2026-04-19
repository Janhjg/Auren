## Why

La versión actual de Auren (v7.0) utiliza un sistema de precios y salarios fijados por decreto real. Esto genera una economía lineal y predecible que ignora las señales de escasez y superávit. Al implementar el Tratado v2.0, permitimos que el sistema genere comportamientos emergentes complejos como inflación, espirales salariales y ciclos económicos naturales, elevando la fidelidad sistémica del proyecto.

## What Changes

- Sustitución de constantes de precio (0.50 oro por pan, 0.10 por trigo) por una clase `Market` dinámica.
- Implementación de la Dinámica de Walras para el ajuste diario de precios basada en Oferta y Demanda.
- Transición del `State Payroll` (salarios fijos) a Salarios de Reserva emergentes ligados al precio del pan.
- Redefinición del Almacén Real como Banco Central del reino (gestión de stock y masa monetaria).

## Capabilities

### New Capabilities
- `market-economy`: Motor de equilibrio de mercado (Walras) con ajuste diario de precios y salarios.

### Modified Capabilities
- `muscle-core`: Modificación del loop de tick para integrar acumuladores de oferta/demanda y cierres financieros diarios.

## Impact

- `src/core/systems.py`: Refactorización total de las funciones de comercio y producción.
- `src/core/engine.py`: Integración de la clase `Market` y gestión de acumuladores diarios de mercado.
- `src/ui/dashboard.py`: Actualización de la telemetría para mostrar IPR (Índice de Precios) y precios dinámicos.
