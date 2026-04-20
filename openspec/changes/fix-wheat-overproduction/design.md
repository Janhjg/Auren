## Context

El motor económico de Auren opera bajo un ciclo Walrasiano circular: Granjeros cosechan Trigo → Panaderos compran Trigo y hornean Pan → Almacenero vende Pan → Ciudadanos pagan para comer → El oro circula de vuelta. 

El problema está en el **paso B2B (Lonja)**: los Panaderos no tienen límites de inventario, por lo que absorben todo el Trigo disponible acumulando cientos de unidades en su bodega. Esto:
1. Paraliza su capital de inversión hundido en Trigo que no pueden procesar.
2. Impide que paguen sus deudas al Rey (el umbral de pago es `investment_wealth > 400 M`).
3. Incita a los Granjeros a producir infinitamente sin parar, acumulando oro excesivo.
4. El Rey acumula riqueza tributaria pero la redistribuye en préstamos que nunca se saldan.

## Goals / Non-Goals

**Goals:**
- Implementar un tope físico de inventario para el Panadero (`MAX_WHEAT_STOCK = 70`), equivalente a exactamente 2 días de producción máxima (35 panes/día × 2 trigos/pan × 1 día = ~70).
- Garantizar que el Granjero solo vende si e Panadero tiene capacidad, previniendo cosechas innecesarias de manera orgánica.
- Distribuir las ventas de Trigo equitativamente entre **ambos** Panaderos mediante lógica Round-Robin ya existente.
- Corregir la barra de Hunger del Rey (`500.0` → `80.0`) para métricas visuales coherentes.
- Dar salida al capital del Panadero: si tiene trigo suficiente, su siguiente prioridad es hornear y vender, recuperando dinero antes del corte de medianoche.

**Non-Goals:**
- No se modificará la tasa de horneado ni el sistema de producción (ya calibrado a 35 panes/día).
- No se cambiará la estructura de impuestos ni el sistema de deuda del Rey.
- No se alterará el precio del Trigo ni del Pan, que ya está calibrado con la metodología.

## Decisions

### Decisión 1: `MAX_WHEAT_STOCK = 70` como nueva constante global

**Rationale**: 70 unidades = exactamente 2 días de producción al ritmo máximo de 35 panes/día con ratio 2:1 trigo/pan. Es el buffer óptimo: ni escaso (paradas de producción) ni excesivo (el problema actual).

**Alternativa considerada**: Un tope dinámico basado en el precio del trigo. Rechazado por complejidad innecesaria dado que los precios son relativamente estables al inicio.

### Decisión 2: Comprobar capacidad ANTES del préstamo soberano en la Lonja

La lógica actual emite préstamos soberanos *antes* de saber si el Panadero realmente necesita trigo. Si su bodega está llena, el préstamo es inútil y queda como deuda improductiva. El nuevo flujo será:
1. ¿Panadero tiene `< MAX_WHEAT_STOCK`? → Solo entonces comprobar liquidez y pedir préstamo si hace falta.
2. Si `>= MAX_WHEAT_STOCK` → Ignorar completamente, el Panadero ya está surtido.

### Decisión 3: Round-Robin equitativo entre Panaderos

El bug de "venta a un solo panadero" ocurre porque el índice `p_idx` se reinicia con cada llamada al sistema (o se queda pegado). La solución: mantener `p_idx` como **estado persistente** del `EconomySystem` entre ticks de Lonja para que la rotación sea continua y equitativa.

## Risks / Trade-offs

- **[Riesgo] Con bodega llena, el Granjero no puede vender** → Mitigation: El Granjero entra en modo `IDLE` de forma natural, siendo este el comportamiento deseado. El sistema de harvestar del granjero ya detecta que su "trabajo" consiste en vender.
- **[Riesgo] Si ambos Panaderos tienen bodega llena simultáneamente** → Mitigation: El Granjero simplemente no comercia ese día. Al día siguiente, tras hornear, los Panaderos tienen espacio libre nuevamente. Ciclo estabilizado.
- **[Trade-off] Panadero con menos trigo puede tener picos de desabastecimiento** → Aceptable porque la constante de 70 garantiza producción continua por 2 días completos como buffer de seguridad.
