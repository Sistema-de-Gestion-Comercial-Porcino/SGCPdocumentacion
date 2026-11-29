# Trazabilidad y equivalencias

| Caso vigente (desde el 29 nov 2026) | Numeración anterior (19–28 nov) | Referencias del Sprint 1 | RF |
|---|---|---|---|
| CU01 Gestionar acceso | CU01 | CU01 | RF12 |
| CU02 Administrar cuentas de nivel superior | CU13 | — | RF13 |
| CU03 Administrar usuarios | CU02 | CU02 | RF13 |
| CU04 Delegar rol de Finanzas | CU14 | — | RF13 |
| CU05 Gestionar clientes | CU03 | CU03 | RF10 |
| CU06 Gestionar productos | CU07 | CU24 | RF02, RF04 |
| CU07 Gestión de costos | CU04 | CU04 | RF02, RF03 |
| CU08 Gestión de cotizaciones | CU05 | CU05, CU25 | RF01, RF02 |
| CU09 Gestionar pedidos | CU06 | CU06, CU13, CU26 | RF01, RF03, RF05, RF19 |
| CU10 Gestionar producción | CU08 | CU08, CU09, CU10, CU11 | RF04, RF18, RF20 |
| CU11 Gestionar inventario | CU09 | CU07, CU12 | RF04, RF17 |
| CU12 Gestionar pagos y cobranza | CU10 | CU14, CU15, CU16, CU17, CU18, CU19 | RF05, RF06, RF11, RF19, RF20 |
| CU13 Gestionar transporte y entregas | CU11 | CU20, CU21, CU22 | RF07, RF08, RF14, RF17, RNF01 |
| CU14 Gestionar reportes | CU12 | — | RF15 |
| CU15 Consultar auditoría | CU15 | — | RF13 |

El 29 nov 2026 los casos se numeraron de arriba hacia abajo, en el orden en que aparecen en el diagrama (recomendación del docente de Proyecto de Sistemas). Los diagramas por caso (`CUxx_Actividad`, `_Colaboracion`, `_Objetos`, `_Secuencia` y sus PDF) se renombraron con el número nuevo. Los documentos fechados antes de esa fecha (estados y revisiones de sprint, guías y entregas ya presentadas) conservan la numeración anterior: se leen con la segunda columna.

Cada CU vigente posee un diagrama de secuencia, actividad, colaboración y objetos. Las máquinas de estados describen entidades con ciclo de vida; no se obliga a crear una por cada menú. Clases, casos de uso, componentes y despliegue son generales.

Los reportes consultan datos de los módulos: producción por producto/corte/derivado, pedidos, clientes, inventario, pagos y entregas. RF15 agrupa las consultas y la exportación; RF04 cubre catálogo y producción. Las exportaciones vuelven a validar permisos.

Los RF mantienen sus identificadores: 21 RF y 6 RNF. No existe correspondencia obligatoria de un RF con un solo CU. CU23 anterior (alertas) no se conserva como caso activo.

| Etapa | Acciones |
|---|---|
| Parametrización | Usuarios, clientes, clasificaciones, productos, costos; animales, ubicaciones y transportes en sus módulos. |
| Operación | Cotización aceptada, pedido, preparación, producción, stock, pagos, transporte y entrega. |
| Reportes | Filtros y exportación de información autorizada; comprador únicamente sus datos. |
