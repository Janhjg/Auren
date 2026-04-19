## ADDED Requirements

### Requirement: Bloqueo de Comercio Mañanero (T=46–92)
Las transacciones de compra de pan (retail) solo deben permitirse durante este periodo específico para simular el horario de apertura del mercado.

#### Scenario: Compra fuera de horario
- **WHEN** Un agente intenta comprar pan en T < 46 o T > 92.
- **THEN** El Almacenero rechaza la transacción y el agente continúa con su siguiente tarea (cosecha o descanso).

### Requirement: Sincronización B2B (T=250–275)
El flujo de materia prima (trigo) de campesinos a panaderos debe ocurrir exclusivamente en el cierre de la jornada laboral.

#### Scenario: Entrega de cosecha
- **WHEN** El tick actual está entre 250 y 275.
- **THEN** El sistema valida que el campesino esté en el nodo de la Panadería y ejecuta la transferencia de trigo y pago.

### Requirement: Bloque de Horneado Nocturno (T=300–413)
La transformación de trigo a pan debe ocurrir mientras el resto del reino descansa o está en la taberna.

#### Scenario: Producción de pan
- **WHEN** Tick actual >= 300 y <= 413.
- **THEN** Se activa el motor de producción de los panaderos si tienen stock suficiente.
