# Propuesta: Remodelación Integral — Sistema Músculo (Maestro Stats)

Esta propuesta detalla el salto evolutivo de Auren desde el "Esqueleto" (Fase A) hacia el "Músculo Maestro". Implementaremos el **Tratado Estadístico Maestro**, transformando a los agentes en entidades con profundidad biológica, psicológica y económica.

## Problema y Oportunidad

El sistema actual es excesivamente simple (Hunger/Bread). Para habilitar la "Fase B: El Alma", necesitamos un cuerpo robusto que responda a presiones realistas:
1.  **Sed**: Una presión temporal más agresiva que el hambre.
2.  **Estrés y Moral**: Multiplicadores que castigan la explotación y fomentan el descanso.
3.  **Habilidad (XP)**: Un incentivo para que el Reino cuide a sus súbditos (un Maestro produce el doble).
4.  **Estabilidad Macro**: Un índice que agrega el bienestar individual para determinar el éxito del Estado.

## Cambios Propuestos

### 1. Motor Biomecánico (Tier 1 & 2)
Implementación de las ecuaciones diferenciales constantes para:
-   **Vitales**: Sed (dS/dt = -1.2), Sueño (dF/dt = +0.40), Estamina (dE/dt = -0.40).
-   **Psicológicos**: Moral (multiplicador de productividad) y Estrés (umbral de huelga).

### 2. Economía de 5 Capas (Tier 3, 4 & 5)
-   **Progresión**: Sistema de Experiencia (XP) y Niveles de Habilidad (Sk).
-   **Finanzas**: Deuda con interés compuesto (5%/día) y Tiers de Crédito basados en Reputación.
-   **Macro**: Índice de Estabilidad (IS) y Orden Público (OP).

### 3. Geografía Funcional
-   **Fuentes de Agua**: Nodos estratégicos para mitigar la Sed.
-   **Clústeres Residenciales**: Optimización de proximidad para minimizar el decay en viajes.

## Impacto en el Usuario

> [!IMPORTANT]
> **Dificultad Aumentada**: La simulación será mucho más punitiva. Ignorar la sed o el estrés de los agentes llevará a la muerte masiva o a revueltas (IS < 20).

> [!TIP]
> **Inversión en Humanos**: El usuario ahora tiene el incentivo de "entrenar" maestros, ya que la supervivencia a largo plazo depende de la eficiencia $(\rho_{final} = \rho_{base} \times \text{Sk})$.

## Plan de Verificación

1.  **Auditoría Biológica**: Verificar que un agente solo sobrevive ~83 ticks sin agua.
2.  **Prueba de Crecimiento**: Validar que un agente alcanza el nivel 2 tras 100 cosechas exitosas.
3.  **Stress Test Fiscal**: Validar que el Almacén Real recauda el diezmo y descuenta el mantenimiento diario.
