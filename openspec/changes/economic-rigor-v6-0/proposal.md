# Propuesta: Rigor Económico v6.0

## Problema
1. **Inflación Descontrolada**: El sistema genera oro de la nada debido a que los préstamos de la Corona no se deducen del Tesoro Real si se omite el argumento del Rey.
2. **Monopolio Industrial**: El primer panadero en interactuar con un campesino acapara el 100% de la cosecha, paralizando al segundo panadero y reduciendo la oferta de pan.

## Solución
Implementar la integridad fiscal absoluta y el reparto equitativo de recursos.

## Requerimientos
1. **Conservación del Oro**: Ajustar `issue_loan` para que SIEMPRE deduzca del Rey. Si el Rey no tiene fondos, el crédito no se emite.
2. **Lonja Equitativa (Round Robin)**: Limitar cada transacción a un lote pequeño (10 unidades) y forzar al campesino a rotar entre panaderos disponibles.
3. **Productividad**: Ajustar el ratio de cosecha para asegurar que hay trigo suficiente para alimentar a toda la población (25 panes diarios).

## Impacto
Estabilización de precios, eliminación de muertes por desabastecimiento industrial y mantenimiento de la masa monetaria constante.
