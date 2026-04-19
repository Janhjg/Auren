# Diseño Técnico: Sistema Maestro de 5 Capas

Este documento describe la arquitectura técnica para la remodelación del Músculo en Auren, basándose en el Tratado Estadístico Maestro.

## Arquitectura de Datos

### Tier 1: Vitales (Drenaje Continuo)
- `HP`, `Hunger`, `Thirst`, `Stamina`, `Fatigue`.
- Se actualizan en CADA tick.

### Tier 2: Psicológicos (Drenaje Lento / Multiplicadores)
- `Moral`, `Stress`, `Reputation`.
- Se actualizan cada 5 ticks.
- **Eficiencia Final**: $\prod (\text{factores})$.

### Tier 3: Económicos (Basados en Eventos)
- `Wealth`, `Debt`, `Credit_Score`.
- Se actualizan al final del día o por transacción.

### Tier 4: Habilidades (Persistentes)
- `Skill_Level`, `Experience`.
- Se incrementan por completitud de tareas.

### Tier 5: Macro (Agregados)
- `Treasury`, `Stability_Index`, `Infrastructure`, `Public_Order`.

---

## Flujo de Trabajo (Loop de Tick)

1.  **Drenaje Biológico**: Aplicar $dStats/dt$ según el estado del agente (WORK, MOVE, REST).
2.  **Cálculo de Eficiencia**: Calcular el multiplicador global $E_f$ basado en HP, Moral y Estamina.
3.  **Ejecución de Acción**:
    -   Producción: $W = \rho_{base} \times E_f$.
    -   Consumo: Si $H < 50$, buscar pan en inventario.
4.  **Ajuste Walrasiano**: Actualizar precios en el Mercado basándose en el inventario global y la demanda.
5.  **Actualización Macro**: Recalcular el Índice de Estabilidad cada 120 ticks (1 día).

---

## Componentes a Modificar

### `src/core/agent_stats.py` [NUEVO]
Contendrá la clase `StatManager` que encapsula toda la lógica de decay y recuperación.

### `src/core/systems.py` [MODIFICAR]
-   Actualizar `apply_hunger_decay` $\rightarrow$ `apply_biological_cycle`.
-   Actualizar `regenerate_wheat` para usar el factor de eficiencia y habilidad.
-   Implementar el sistema de Sed y Fuentes de Agua.

### `src/world/generator.py` [MODIFICAR]
-   Zonificación: Añadir coordenadas exactas para Almacén (50,50), Molino (40,40), Mercado (60,60) y Fuentes de Agua.
-   Inicializar inventarios según el perfil del agente (Nobleza empieza con 50 oro).
