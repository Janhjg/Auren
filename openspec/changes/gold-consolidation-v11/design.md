## Context

El sistema actual sufre de una dualidad monetaria: parte del oro está en los inventarios de los agentes y otra parte existe como un recurso estático en el Nodo 0 (Castillo). Esto genera una "nube de oro" que no pertenece a nadie y permite la creación/destrucción descontrolada de moneda.

## Goals / Non-Goals

**Goals:**
- Centralizar el Tesoro Real en el inventario físico del agente `Rey`.
- Asegurar que todas las transacciones de tributos y pagos fluyan entre agentes.
- Garantizar la conservación de la masa monetaria total del reino.

**Non-Goals:**
- Implementar comercio exterior o minería de oro.
- Cambiar la lógica de consumo de los agentes.

## Decisions

### Centralización en el Agente Rey
- **Decisión**: El oro del Nodo 0 se transferirá íntegramente al `Rey` en el inicio.
- **Razón**: Los agentes son entidades móviles y sujetas al Ledger físico. Los nodos son contenedores estáticos. Al moverlo al Rey, el oro se vuelve "tangible" y sujeto a las reglas de vida/muerte.

### Eliminación del Gasto Real Destructivo
- **Decisión**: Suprimir `ItemManager.destroy` de oro en las tareas de mantenimiento.
- **Razón**: El usuario solicita que no haya "nube secreta" ni oro que desaparezca.

## Risks / Trade-offs

- **[Riesgo] Muerte del Rey** → Si el Rey muere, el tesoro real queda bloqueado en un inventario muerto. 
- **[Mitigación]** Para este sprint, el Rey tiene prioridad alimentaria absoluta y 500+ de vida inicial, minimizando el riesgo de colapso por muerte súbita del pagador.
