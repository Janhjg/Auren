## ADDED Requirements

### Requirement: Geografía Determinista de Infraestructura
El generador de mundos debe crear un conjunto fijo de nodos con roles especializados.

#### Scenario: Creación del Reino Estructurado
- **WHEN** Se inicializa la simulación.
- **THEN** Se crean exactamente: 1 Nodo Almacén (Capital), 3 Nodos Campo (Rural), 1 Nodo Molino, 1 Nodo Mercado.

### Requirement: Cadena de Suministro Logística (Transportistas)
El agente 'Transportista' debe automatizar el flujo de recursos entre nodos productivos y comerciales.

#### Scenario: Transporte de Trigo a Molino
- **WHEN** Un 'Transportista' de trigo está en un Campo con stock.
- **THEN** Carga el trigo y se desplaza al Nodo Molino para descargarlo, recibiendo un salario por el flete.

### Requirement: Operación de Procesamiento (Molino)
El Molino debe actuar como el único transformador de materia prima en producto final.

#### Scenario: Procesado Centralizado
- **WHEN** El Nodo Molino tiene trigo y hay Panaderos presentes.
- **THEN** Se genera pan que queda en el stock del Molino para ser recogido por transportistas de pan.

### Requirement: Estabilidad Vital (Metabolismo)
La economía debe garantizar la alimentación de los trabajadores para evitar el colapso.

#### Scenario: Pago de Salarios
- **WHEN** Un trabajador (Campesino/Transportista) completa una tarea.
- **THEN** Recibe oro del Almacén/Molino que le permite comprar pan en el Mercado.
