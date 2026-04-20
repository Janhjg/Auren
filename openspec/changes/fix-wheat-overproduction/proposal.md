## Why

La economía Walrasiana de Auren ha alcanzado un límite en el que el ecosistema colapsa porque la cosecha de trigo no sigue pautas lógicas de detención y los industriales asumen deudas ciegamente. Específicamente:
1) El Rey tiene una visualización de hambre errónea (>100%) por una barra inicial desbalanceada.
2) Los Panaderos piden préstamos infinitos al Rey para comprar de manera masiva trigo a los granjeros, estancando su capital y quebrando porque solo pueden hornear una fracción del mismo.
3) Al comprar el trigo infinitamente, incitan al Granjero a jamás detener su producción y acumular oro sin medida que interrumpe la sincronía mercantil.

## What Changes

- Modificaremos la saciedad inicial en `agent.py` de la clase Rey de `500.0` a `80.0`.
- Se implementará un tope estricto de bodegas para los Panaderos (Trade Ceiling de 70 trigos o equivalente a 2 días de producción). Ningún panadero comprará materia prima si ya sobrepasa este umbral.
- Al activarse el umbral del panadero, el granjero retendrá su inventario, lo que a nivel de Intentions generará orgánicamente un "paro de actividades", impidiendo la cosecha infinita.
- Como los Industriales ya no sepultarán su dinero en cientos de trigos, podrán superar los 400M necesarios para comenzar a pagar sus deudas, y pagar dividendos a su `wealth` personal.

## Capabilities

### New Capabilities
- `industrial-inventory-limits`: Define topes físicos de acopio de materias primas para prevenir compras compusilvas y espirales de deuda.

### Modified Capabilities
- `walrasian-b2b-trade`: El sistema base de comercio de la Lonja será actualizado con validaciones de "affordability" mezcladas con "inventory_cap".

## Impact

Se impacta directamente `Game/entities/agent.py` y `Game/systems/economy.py`. Adicionalmente, esto estabilizará el sistema de flujo de `main.py` y las finanzas del Motor Walrasiano, previniendo quiebras sistémicas causadas por mala asignación del dinero en reservas sin procesamiento.
