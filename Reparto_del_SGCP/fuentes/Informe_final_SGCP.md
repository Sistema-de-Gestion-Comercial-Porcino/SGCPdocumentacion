# Proyecto integrador final: Sistema de Gestión Comercial Porcino (SGCP)

Informe final del proyecto

## Índice

@@INDICE|1|1. Introducción|4
@@INDICE|2|1.1 Problema|4
@@INDICE|2|1.2 Objetivo y condición de diseño|4
@@INDICE|2|1.3 Contenido del informe|5
@@INDICE|1|2. Especificación de requerimientos (Entregable 1)|6
@@INDICE|2|2.1 Interesados|6
@@INDICE|2|2.2 Requerimientos funcionales|7
@@INDICE|2|2.3 Requerimientos no funcionales|8
@@INDICE|2|2.4 Priorización MoSCoW|8
@@INDICE|1|3. Diseño del sistema (Entregable 2)|10
@@INDICE|2|3.1 Arquitectura|10
@@INDICE|2|3.2 Casos de uso general|12
@@INDICE|2|3.3 Flujo del proceso actual (AS-IS)|14
@@INDICE|2|3.4 Flujo del proceso propuesto (TO-BE)|23
@@INDICE|2|3.5 Clases y modelo de datos|32
@@INDICE|2|3.6 Comportamiento: un caso completo|35
@@INDICE|1|4. Patrones de diseño implementados (Entregable 3)|38
@@INDICE|2|4.1 Builder|38
@@INDICE|2|4.2 Factory Method|40
@@INDICE|2|4.3 Strategy|41
@@INDICE|2|4.4 Command|42
@@INDICE|2|4.5 State|43
@@INDICE|2|4.6 Adapter|45
@@INDICE|2|4.7 Facade|46
@@INDICE|1|5. Implementación de la solución|48
@@INDICE|2|5.1 Tecnologías y herramientas|48
@@INDICE|2|5.2 Validaciones|48
@@INDICE|2|5.3 Verificación automática|49
@@INDICE|2|5.4 El sistema funcionando|49
@@INDICE|1|6. Planilla de gestión de sprints (Entregable 4)|53
@@INDICE|2|6.1 Resumen de los sprints|53
@@INDICE|2|6.2 Planificación: Product Backlog repartido en sprints|53
@@INDICE|2|6.3 Sprint Backlog del formato de la materia|54
@@INDICE|2|6.4 Distribución del trabajo|56
@@INDICE|2|6.5 Control del avance|57
@@INDICE|1|7. Coherencia entre el diseño y el software|59
@@INDICE|1|8. Organización y gestión del equipo|61
@@INDICE|1|9. Conclusiones|62
@@INDICE|1|Referencias|63
@@INDICE|1|Anexo A. Documentos entregados en digital|64

## 1. Introducción

Este informe presenta el Sistema de Gestión Comercial Porcino (SGCP), un CRM de ventas para una chanchería de Santa Cruz de la Sierra que compra canales y medias canales, las desposta en cortes y los vende a carnicerías de mercado, chicharronerías, restaurantes, pensiones, revendedores y consumidores finales. Reúne en un solo documento los cuatro entregables del Proyecto integrador: la especificación de requerimientos, el modelo de diseño, los patrones de diseño implementados y la planilla de gestión de los sprints, y muestra que los cuatro corresponden al mismo sistema.

### 1.1 Problema

La venta ocurre dentro del canal personal del dueño, por WhatsApp o por llamada. El precio se acuerda de memoria, separado del costo de reposición del día, y lo despachado se anota en un cuaderno por orden de salida, no por cliente: el saldo de cada cliente solo se conoce cuando el propio cliente lo reconoce. En Santa Cruz el margen entre mayorista y consumidor es de 13,3 Bs/kg, el más alto del país, y el precio en gancho varió cerca de 26 % en seis semanas de 2025: equivocarse en el precio o en el saldo cuesta dinero.

### 1.2 Objetivo y condición de diseño

El objetivo del producto es que cargar un pedido tome menos tiempo que anotarlo en el cuaderno, con el precio ligado al costo del día y el saldo de cada cliente a la vista. La condición central del diseño es la del documento del caso: *si cargar un pedido toma más tiempo que anotarlo, el sistema no se usa*. El riesgo principal es de adopción, no tecnológico, y por eso cada decisión de este informe se mide contra ese criterio.

### 1.3 Contenido del informe

La sección 2 resume la especificación (entregable 1); la 3, el diseño (entregable 2); la 4, los patrones (entregable 3); la 5, la implementación; la 6, la planilla de sprints (entregable 4); la 7, la coherencia entre diseño y software; y la 8, la organización del equipo. Los documentos completos, que suman unas 190 páginas, se entregan en formato digital y se listan en el Anexo A.

## 2. Especificación de requerimientos (Entregable 1)

El documento ASA1 describe qué debe hacer el sistema y con qué restricciones. Sigue el formato de once secciones de la materia y define **21 requerimientos funcionales y 6 no funcionales**, cada uno con prioridad, método de verificación (inspección, análisis, demostración o prueba) y estado. La seguridad (inicio de sesión, contraseña cifrada, bloqueo de cuenta y permisos por rol) se trata como requisito funcional.

### 2.1 Interesados

**Tabla 1**

*Interesados del sistema y requisitos que les importan*

| N.º | Interesado | Necesidad o interés | Influencia / interés | Requisitos |
|---|---|---|---|---|
| 1 | Superadministrador | Controlar todo el sistema: crear cuentas, asignar responsabilidades y permisos, desbloquear cuentas y revisar la auditoría. | Alta / alto | RF12/RF13/RF15; RNF06 |
| 2 | Propietario | Definir costos y precios, validar márgenes y consultar resultados del negocio. | Alta / alto | RF02/RF03/RF13/RF15 |
| 3 | Administrador | Mantener usuarios, clientes, catálogo, transportes y rutas; revisar entregas e incidencias. | Alta / alto | RF04/RF08/RF10/RF13/RF15 |
| 4 | Ventas | Gestionar clientes, cotizaciones, pedidos, preparación y despacho de entregas. | Media / alto | RF01/RF05/RF10/RF19/RF20 |
| 5 | Finanzas | Registrar condición de pago, señas y pagos; controlar costos, saldos y cobranza. | Media / alto | RF02/RF05/RF06/RF11/RF19/RF20 |
| 6 | Producción | Gestionar animales, sanidad, órdenes, cortes y derivados obtenidos. | Media / alto | RF04/RF18/RF20 |
| 7 | Almacén | Confirmar pesajes, recibir productos y gestionar existencias y reservas. | Media / alto | RF04/RF17 |
| 8 | Entrega (repartidor) | Registrar frío y recepción de las entregas asignadas desde Android. | Media / alto | RF07/RF08/RF14/RF17; RNF01 |
| 9 | Comprador | Cotizar, aceptar y consultar productos y operaciones propias. | Baja / alto | RF01/RF10/RF12/RF14/RF15 |
| 10 | Proveedor fiscal externo | Emitir o consultar comprobantes según integración habilitada. | Media / medio | RF11 |

### 2.2 Requerimientos funcionales

**Tabla 2**

*Requerimientos funcionales con su prioridad y verificación*

| ID | Requerimiento | Prioridad | MoSCoW | Verif. | Estado |
|---|---|---|---|---|---|
| RF-01 | Registrar solicitud, cotización y pedido | Crítica | M | D | Hecho |
| RF-02 | Administrar costos y precios vigentes | Crítica | M | D | Hecho |
| RF-03 | Calcular margen estimado por pedido | Crítica | M | T | Hecho |
| RF-04 | Gestionar catálogo, producción, inventario y pesajes | Alta | S | D | Hecho |
| RF-05 | Registrar condición de pago acordada | Alta | S | D | Hecho |
| RF-06 | Consultar saldo por cliente y concepto | Alta | S | T | Hecho |
| RF-07 | Registrar evidencia de entrega | Alta | S | D | Hecho |
| RF-08 | Gestionar transporte y rutas | Media | C | D | Hecho |
| RF-09 | Alertar inactividad de cliente habitual (FUTURO) | Baja / Diferible | W | T | Futuro |
| RF-10 | Gestionar clientes | Crítica | M | I | Hecho |
| RF-11 | Emitir o consultar comprobante fiscal | Crítica | M | D | Hecho |
| RF-12 | Gestionar acceso autenticado | Crítica | M | T | Hecho |
| RF-13 | Administrar usuarios y permisos | Crítica | M | T | Hecho |
| RF-14 | Generar constancia de entrega | Media | C | D | Hecho |
| RF-15 | Gestionar reportes e historial | Media | C | D | Hecho |
| RF-16 | Sugerir volumen de compra (mejora futura) | Baja | W | A | Futuro |
| RF-17 | Registrar control de frío | Media | C | A | Hecho |
| RF-18 | Registrar control sanitario previo al faeneo | Crítica | M | D | Hecho |
| RF-19 | Registrar seña o pago anticipado | Alta | S | D | Hecho |
| RF-20 | Separar cargos de producto y servicio | Alta | S | T | Hecho |
| RF-21 | Priorizar cola de pedidos (pendiente) | Baja | W | A | Futuro |

*Nota.* Verif.: I = inspección, A = análisis, D = demostración, T = prueba. MoSCoW: M = Must, S = Should, C = Could, W = Won't.

### 2.3 Requerimientos no funcionales

**Tabla 3**

*Requerimientos no funcionales (ISO 25010)*

| ID | Característica | Requerimiento | Prioridad | Verif. |
|---|---|---|---|---|
| RNF-01 | Fiabilidad (recepción offline Android) | Solo Android Kotlin capturará sin señal recepciones de entregas asignadas, autorizadas y descargadas online. Room/SQLite y archivos privados conservarán clave única, versión base, autor, fecha real, datos y evidencia. Con app abierta y conexión, o envío manual, el servidor validará sesión, permisos, asignación, estado, versión y evidencia. Confirmará una vez, como ENTREGADA u OBSERVADA según la recepción. El reintento usará la misma clave; sin respuesta seguirá pendiente. Un conflicto requerirá revisión autorizada con traza y evidencia, sin sobrescribir ni forzar una entrega cancelada. No cambia deuda ni inventario. | Alta | T |
| RNF-02 | Eficiencia de desempeño | El registro de una operación frecuente no deberá tomar más tiempo que una anotación manual comparable, medido con usuarios y escenarios acordados. | Crítica | T |
| RNF-03 | Seguridad (confidencialidad y respaldo) | El sistema protegerá credenciales, datos personales, precios, saldos y evidencias con permisos, comunicación HTTPS y respaldos centrales verificables. Android guardará solo entregas autorizadas para el responsable y sus capturas en almacenamiento privado; revalidará permisos al sincronizar. Una captura no sincronizada depende del teléfono: pérdida, desinstalación o borrado de datos puede perderla; no está cubierta por el respaldo central. | Alta | A |
| RNF-04 | Usabilidad | La interfaz priorizará lenguaje del negocio, búsqueda ágil, unidades visibles y confirmación de operaciones; su uso se validará con personal representativo. | Alta | D |
| RNF-05 | Compatibilidad de dispositivos | La web responsiva de gestión y portal funcionará con conexión en navegadores de PC y teléfono acordados. La app de reparto será nativa Android, desarrollada en Kotlin, con almacenamiento Room/SQLite y captura de evidencia local. Ambas usarán la misma API. Se verificará recepción offline, reconexión y envío en los Android seleccionados; no se desarrolla para iOS. | Crítica | D |
| RNF-06 | Seguridad (trazabilidad) | Las operaciones relevantes conservarán usuario, fecha, entidad y referencia; las anulaciones mantendrán historial. En recepción Android se distinguirán fecha física y fecha de confirmación central, dispositivo, versión base y clave de sincronización. Reintentos, conflictos y descartes autorizados conservarán traza y referencia a la evidencia. | Alta | I |

### 2.4 Priorización MoSCoW

La priorización usa MoSCoW (Clegg y Barker, 1994; Agile Business Consortium, 2014), que no forma parte de la bibliografía base de la materia. Resultado: **10 Must, 10 Should, 4 Could y 3 Won't**. Lo Must y Should entra en los sprints; lo Could se hace si el sprint lo permite; lo Won't queda fuera de esta versión con su razón escrita.

**Tabla 4**

*Requerimientos Could y Won't, con su justificación*

| ID | Requerimiento | MoSCoW | Justificación |
|---|---|---|---|
| RF-08 | Gestionar transporte y rutas | C | Ordena despacho y asignación del reparto. |
| RF-09 | Alertar inactividad de cliente habitual (FUTURO) | W | Diferido según el Excel presentado; conservar diseño futuro sin exigirlo en esta versión. |
| RF-14 | Generar constancia de entrega | C | Permite respaldar la recepción confirmada. |
| RF-15 | Gestionar reportes e historial | C | Aprovecha información registrada para atender consultas y reclamos. |
| RF-16 | Sugerir volumen de compra futuro | W | No se reporta pérdida actual por excedente; se mantiene como mejora. |
| RF-17 | Registrar control de frío | C | Permite dejar traza, sujeto a confirmar parámetros y dispositivos. |
| RF-21 | Priorizar pedidos (pendiente) | W | El propietario no ha aprobado regla automática ni tiempos estándar. |

## 3. Diseño del sistema (Entregable 2)

El modelo de diseño está hecho en StarUML: casos de uso, clases, quince casos con secuencia, actividad, colaboración y objetos, dieciocho máquinas de estados, componentes, despliegue, BPMN y el modelo entidad-relación. El juego completo (84 páginas) está en el archivo Diagramas_SGCP_Completo.pdf. En esta sección van los diagramas generales, cada uno con una tabla que detalla su contenido.

### 3.1 Arquitectura

El SGCP tiene una API central y dos clientes. Las reglas de negocio y los permisos están en la API; la web y la aplicación Android la consumen.

**Tabla 5**

*Componentes del sistema*

| Componente | Tecnología | Responsabilidad |
|---|---|---|
| SGCPapi | ASP.NET Core 10, Entity Framework Core; MySQL y SQL Server | Modelo de datos, reglas de negocio, permisos por rol con JWT, auditoría y reportes en PDF y Excel. |
| SGCPuiweb | ASP.NET Core MVC con vistas Razor | Pantallas de los nueve perfiles; cada menú y botón pide el mismo permiso que exige la API. |
| SGCPuimovil | Android en Kotlin con Room (SQLite) | Aplicación del repartidor: descarga sus entregas y registra la recepción con evidencia, aun sin conexión. |
| Integración continua | GitHub Actions | Cada pull request de la API compila y corre el verificador contra MySQL y SQL Server. |

**Figura 1**

*Diagrama de componentes*

![Diagrama de componentes](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F02_componentes.png)

**Figura 2**

*Diagrama de despliegue*

![Diagrama de despliegue](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F03_despliegue.png)

### 3.2 Casos de uso general

El diagrama tiene nueve actores y quince casos de uso, numerados de arriba hacia abajo. Superadministrador, Propietario y Administrador forman una jerarquía: cada nivel hereda los casos del inferior y suma los propios.

\salto

**Figura 3**

*Diagrama de casos de uso general del SGCP*

![Diagrama de casos de uso general del SGCP](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F01_casos_de_uso.png)

*Nota.* Los casos de uso y sus actores se detallan en la tabla siguiente.

**Tabla 6**

*Casos de uso, actores, requisitos y sección del sistema que los implementa*

| CU | Caso de uso | Actores directos | RF | Sección de la web o Android |
|---|---|---|---|---|
| CU01 | Gestionar acceso | Administrador, Finanzas, Ventas, Comprador, Producción, Almacén, Responsable de entrega | RF12 | Iniciar sesión · Registro · Recuperar acceso |
| CU02 | Administrar cuentas de nivel superior | Superadministrador | RF13 | Usuarios › cuentas de Propietario y Superadministrador |
| CU03 | Administrar usuarios | Administrador | RF13 | Usuarios |
| CU04 | Delegar rol de Finanzas | Propietario | RF13 | Usuarios › rol FINANZAS |
| CU05 | Gestionar clientes | Administrador, Ventas, Finanzas | RF10 | Clientes |
| CU06 | Gestionar productos | Administrador, Producción (gestionan); Ventas, Finanzas, Almacén, Comprador (consultan) | RF02, RF04 | Productos · Clasificaciones |
| CU07 | Gestión de costos | Propietario, Finanzas (registran); Administrador, Ventas (consultan) | RF02, RF03 | Gestión de costos |
| CU08 | Gestión de cotizaciones | Propietario, Ventas, Comprador | RF01, RF02 | Cotizaciones |
| CU09 | Gestionar pedidos | Propietario, Administrador, Ventas, Finanzas, Comprador | RF01, RF03, RF05, RF19 | Pedidos |
| CU10 | Gestionar producción | Administrador, Producción, Almacén | RF04, RF18, RF20 | Sanidad · Producción · Incidencias |
| CU11 | Gestionar inventario | Administrador, Producción, Almacén, Responsable de entrega | RF04, RF17 | Existencias · Pesajes y entradas · Pedidos por preparar · Control de frío |
| CU12 | Gestionar pagos y cobranza | Propietario, Finanzas, Ventas | RF05, RF06, RF11, RF19, RF20 | Saldos y pagos · Seguimiento |
| CU13 | Gestionar transporte y entregas | Administrador, Ventas, Comprador, Responsable de entrega | RF07, RF08, RF14, RF17, RNF01 | Entregas · Rutas · Transportes · Conflictos de recepción |
| CU14 | Gestionar reportes | Administrador, Ventas, Finanzas, Comprador, Producción, Almacén, Responsable de entrega | RF15 | Reportes · Mis reportes · Constancia de entrega |
| CU15 | Consultar auditoría | Propietario | RF13 | Auditoría |

### 3.3 Flujo del proceso actual (AS-IS)

El BPMN del proceso actual muestra cómo trabaja hoy la chanchería, sin sistema: todo es tarea manual y el registro es el cuaderno. Tiene ocho tramos, uno por figura; después de ellos, una tabla resume las actividades de cada responsable.

\salto

**Figura 4**

*BPMN del proceso actual (AS-IS), tramo 01: cotización y aceptación*

![BPMN del proceso actual (AS-IS), tramo 01: cotización y aceptación|ancho=5.97](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F04_bpmn_actual_01.png)

*Nota.* Cada tramo ocupa una hoja y algunos van girados. Los tramos más anchos se parten en dos mitades: la segunda continúa la primera y repite los nombres de los carriles.
\nueva_hoja
**Figura 5**

*BPMN del proceso actual (AS-IS), tramo 02: seña, stock y fecha*

![BPMN del proceso actual (AS-IS), tramo 02: seña, stock y fecha|ancho=3.71](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F04_bpmn_actual_02.png)
\nueva_hoja
**Figura 6**

*BPMN del proceso actual (AS-IS), tramo 03: preparación y control*

![BPMN del proceso actual (AS-IS), tramo 03: preparación y control|ancho=5.86](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F04_bpmn_actual_03.png)
\nueva_hoja
**Figura 7**

*BPMN del proceso actual (AS-IS), tramo 04: recepción de stock e incidencias*

![BPMN del proceso actual (AS-IS), tramo 04: recepción de stock e incidencias|ancho=3.39](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F04_bpmn_actual_04.png)
\nueva_hoja
**Figura 8**

*BPMN del proceso actual (AS-IS), tramo 05: liquidación y condición de pago*

![BPMN del proceso actual (AS-IS), tramo 05: liquidación y condición de pago|ancho=6.35](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F04_bpmn_actual_05.png)
\nueva_hoja
**Figura 9**

*BPMN del proceso actual (AS-IS), tramo 06: comprobante y despacho*

![BPMN del proceso actual (AS-IS), tramo 06: comprobante y despacho|ancho=5.67](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F04_bpmn_actual_06.png)
\nueva_hoja
**Figura 10**

*BPMN del proceso actual (AS-IS), tramo 07: entrega y recepción*

![BPMN del proceso actual (AS-IS), tramo 07: entrega y recepción|ancho=6.5](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F04_bpmn_actual_07.png)
\nueva_hoja
**Figura 11**

*BPMN del proceso actual (AS-IS), tramo 08: saldo y cobranza*

![BPMN del proceso actual (AS-IS), tramo 08: saldo y cobranza|ancho=6.5](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F04_bpmn_actual_08.png)
\nueva_hoja

**Tabla 7**

*Actividades del proceso actual por responsable*

| Responsable | Actividades (todas manuales) |
|---|---|
| Ventas / cobranza | 1) Revisar costos y definir precios; 2) Ajustar costo o precio; 3) Anotar lista vigente; 4) Recibir solicitud y ofrecer precio / condiciones; 5) Anotar pedido aceptado y fecha; 6) Anotar rechazo; no crear pedido; 7) Ajustar y volver a cotizar; 8) Anotar seña a cuenta; 9) Proponer fecha viable al cliente; 10) Comunicar incidencia y acordar solución y efecto de seña; 11) Registrar sustitución / fecha y revisar reservas; 12) Cancelar; liberar reservas y resolver seña según acuerdo; 13) Calcular productos; añadir solo servicio acordado y prestado; 14) Recibir saldo al contado, considerando seña; 15) Autorizar crédito y vencimiento; resolver servicio por separado; 16) Anotar dinero recibido por concepto; actualizar saldo; 17) Mantener pendiente; esperar pago o acuerdo autorizado; 18) Emitir comprobante según práctica aplicable; 19) Anotar condición del comprobante; 20) Revisar cargos, seña y pagos aplicados; 21) Registrar pedido y saldo cerrados; 22) Conservar deuda y vencimiento; entrega cerrada; 23) Contactar cliente y anotar gestión; 24) Anotar abono y recalcular saldo; 25) Acordar próxima fecha de seguimiento |
| Almacén | 1) Revisar stock apto del detalle; 2) Separar producto para el pedido; 3) Verificar todos los detalles, cantidades y aptitud; 4) Abastecer y recibir insumos; esperar disponibilidad; 5) Bloquear animal / lote; anotar motivo e incidencia; 6) Verificar producto, tipo de corte / derivado, lote, cantidad y aptitud; 7) Anotar entrada física y existencia; 8) Anotar retraso al vencer la fecha; informar faltante; 9) Retener lote rechazado y registrar incidencia |
| Producción | 1) Revisar preparación o recepción necesaria; 2) Programar preparación y esperar turno acordado; 3) Identificar animal y registrar control sanitario humano; 4) Faenar / despostar; anotar cortes obtenidos y sus pesos; 5) Fabricar el derivado solicitado con insumos disponibles; 6) Identificar derivado obtenido, producto y lote; 7) Registrar fin real; entregar lotes a Almacén |
| Responsable de entrega | 1) Preparar retiro y hoja de despacho; 2) Coordinar ruta, transporte y responsable; 3) Verificar conservación y cadena de frío; 4) Entregar; verificar peso y receptor; 5) Anotar observación y acordar corrección; 6) Anotar entrega y constancia de recepción |

### 3.4 Flujo del proceso propuesto (TO-BE)

El BPMN propuesto muestra el mismo negocio con el SGCP: las tareas de usuario las hace una persona y las tareas de servicio las resuelve el sistema (validar, calcular, guardar y auditar). Indica también dónde actúa cada patrón de diseño (Builder, Strategy, Factory Method y Facade). Tiene siete tramos, del 00 al 06, uno por figura.

\salto

**Figura 12**

*BPMN del proceso propuesto (TO-BE) con el SGCP, tramo 00: acceso, usuarios y parámetros del negocio*

![BPMN del proceso propuesto (TO-BE) con el SGCP, tramo 00: acceso, usuarios y parámetros del negocio|ancho=6.5](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F05_bpmn_propuesto_01.png)

*Nota.* Cada tramo ocupa una hoja y algunos van girados. Los tramos más anchos se parten en dos mitades: la segunda continúa la primera y repite los nombres de los carriles.
\nueva_hoja
**Figura 13**

*BPMN del proceso propuesto (TO-BE) con el SGCP, tramo 01: solicitud, cotización y pedido*

![BPMN del proceso propuesto (TO-BE) con el SGCP, tramo 01: solicitud, cotización y pedido|ancho=4.98](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F05_bpmn_propuesto_02.png)
\nueva_hoja
**Figura 14**

*BPMN del proceso propuesto (TO-BE) con el SGCP, tramo 02: stock, sanidad y producción*

![BPMN del proceso propuesto (TO-BE) con el SGCP, tramo 02: stock, sanidad y producción|ancho=6.15](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F05_bpmn_propuesto_03.png)
\nueva_hoja
**Figura 15**

*BPMN del proceso propuesto (TO-BE) con el SGCP, tramo 03: reserva, condición de pago y seña*

![BPMN del proceso propuesto (TO-BE) con el SGCP, tramo 03: reserva, condición de pago y seña|ancho=5.48](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F05_bpmn_propuesto_04.png)
\nueva_hoja
**Figura 16**

*BPMN del proceso propuesto (TO-BE) con el SGCP, tramo 04: preparación, despacho y recepción*

![BPMN del proceso propuesto (TO-BE) con el SGCP, tramo 04: preparación, despacho y recepción|ancho=6.5](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F05_bpmn_propuesto_05.png)
\nueva_hoja
**Figura 17**

*BPMN del proceso propuesto (TO-BE) con el SGCP, tramo 05: saldo, cobranza y seguimiento*

![BPMN del proceso propuesto (TO-BE) con el SGCP, tramo 05: saldo, cobranza y seguimiento|ancho=6.5](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F05_bpmn_propuesto_06.png)
\nueva_hoja
**Figura 18**

*BPMN del proceso propuesto (TO-BE) con el SGCP, tramo 06: reportes y auditoría*

![BPMN del proceso propuesto (TO-BE) con el SGCP, tramo 06: reportes y auditoría|ancho=6.5](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F05_bpmn_propuesto_07.png)
\nueva_hoja

**Tabla 8**

*Actividades del proceso propuesto: lo que hace la persona y lo que hace el SGCP*

| Responsable | Lo hace la persona | Lo hace el SGCP |
|---|---|---|
| Superadministrador | Iniciar sesión con usuario y contraseña (todos los perfiles ingresan igual) | validar clave cifrada, estado y permisos; bloquear la cuenta al 5.º intento fallido |
| Superadministrador | — | abrir sesión de 8 h y mostrar el menú según el perfil |
| Administrador | Pedir desbloqueo o restablecer la contraseña; no se opera | — |
| Superadministrador | Crear usuarios y asignar sus responsabilidades (perfiles) | guardar el usuario con clave cifrada; los permisos rigen desde su próximo ingreso |
| Administrador | Registrar clientes, clasificaciones, productos y transportes | validar datos y duplicados; código, unidad y presentación por producto |
| Propietario | Definir el costo de referencia y el precio de venta de cada producto | abrir la vigencia, cerrar la anterior y calcular el margen |
| Finanzas | Revisar el costo o el precio de venta con el propietario | — |
| Comprador | Solicitar productos por el portal, WhatsApp o en el local | registrar ACEPTADA (desde el portal o por ventas) |
| Comprador | — | entrega ENTREGADA; habilitar la constancia en PDF |
| Ventas | Elegir o registrar al cliente y armar la cotización | tomar el precio vigente, calcular total y margen; guardar BORRADOR (COT-n) |
| Ventas | Presentar la cotización al cliente | marcar PRESENTADA con su fecha de vigencia |
| Ventas | Registrar el rechazo con su motivo o preparar una nueva versión | — |
| Ventas | Confirmar el pedido con fecha comprometida y condición de pago | crear PED-n desde la cotización (Builder); congelar precio y costo; un cargo por producto |
| Ventas | Registrar el cargo de servicio aparte del de productos | sumar el cargo de servicio al saldo del pedido |
| Ventas | Preparar la entrega: a domicilio (con ruta) o retiro en el local | exigir la reserva completa; una sola entrega por pedido |
| Ventas | Despachar la entrega | autorizar según la condición (Strategy): contado pagado o crédito vigente |
| Ventas | — | descontar stock y consumir reservas; entrega DESPACHADA y ruta EN REPARTO |
| Ventas | Resolver la observación: aceptar, descontar o anular el cargo | entrega OBSERVADA con su resolución registrada |
| Finanzas | Registrar la condición acordada: contado o crédito con monto y vencimiento | validar que el crédito no supere el saldo y venza después de hoy |
| Finanzas | Registrar la seña con su referencia y medio, y aplicarla a un cargo | guardar la seña como pago; baja el saldo solo al aplicarla, una única vez |
| Finanzas | Cobrar el saldo pendiente o ajustar el crédito | — |
| Finanzas | Consultar el saldo por cliente y concepto | saldo = cargos − pagos aplicados no anulados |
| Finanzas | — | cerrar el seguimiento; el pedido queda saldado |
| Finanzas | Registrar la gestión de cobro y la próxima fecha | guardar la gestión en el seguimiento y en la auditoría |
| Finanzas | Registrar el pago y repartirlo entre los cargos | validar referencia única y saldo de cada cargo; recalcular el saldo |
| Propietario | Elegir el reporte y sus filtros (fechas, cliente, producto, estado) | aplicar el alcance del perfil (el comprador solo ve lo suyo) y consultar |
| Superadministrador | — | generar el PDF o el Excel (Facade de reportes) |
| Superadministrador | Revisar la auditoría por usuario, operación y fecha | — |
| Administrador | Resolver la incidencia con lo decidido; el animal sigue bloqueado | — |
| Administrador | Registrar el transporte y planificar la ruta con su responsable | crear RUT-n PLANIFICADA; solo con transportes activos |
| Producción | Planificar la orden (faeneo o fabricación) con sus previsiones | crear OP-n PLANIFICADA; las previsiones no suman stock |
| Producción | Registrar el consumo de insumos aptos del stock | descontar el insumo de su existencia (irreversible) |
| Producción | Registrar el animal y su control sanitario previo al faeneo | guardar el control; si es rechazado, bloquear el animal y abrir una incidencia |
| Producción | Iniciar la orden; faenar y despostar | — |
| Producción | Confirmar la orden con un lote por cada producto obtenido | registrar el fin real y crear los lotes (Factory Method) |
| Almacén | Revisar los pedidos por preparar | calcular disponible = físico APTO − reservado, por producto |
| Almacén | Pesar cada lote: bruto, tara y neto | validar unidad y tara; un solo pesaje por lote |
| Almacén | Confirmar la entrada física con su ubicación | sumar la existencia APTA y registrar el movimiento |
| Almacén | Registrar la temperatura de la cámara y su evaluación | bloquear los lotes desde la hora de la falla y abrir incidencias |
| Almacén | Reservar la cantidad de cada línea del pedido | aceptar solo stock APTO disponible; marcar la línea RESERVADA |
| Repartidor | Descargar la entrega en la app y salir a repartir | — |
| Repartidor | Registrar la temperatura del transporte | — |
| Repartidor | Registrar la recepción: receptor, peso, conformidad y fotos | App: guardar la captura en el teléfono si no hay señal y enviarla al volver |
| Repartidor | — | validar clave única y versión; registrar la recepción una sola vez |

### 3.5 Clases y modelo de datos

El diagrama de clases tiene las entidades del dominio con las mismas propiedades que la API. El modelo entidad-relación, en notación de Chen, está dividido en siete módulos (acceso, comercial, cobranza, producción, inventario y frío, entregas, pesaje) que van completos en digital.

\salto

**Figura 19**

*Diagrama de clases del SGCP*

![Diagrama de clases del SGCP](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F06_clases.png)

**Figura 20**

*Modelo entidad-relación: vista general*

![Modelo entidad-relación: vista general](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F07_der_general.png)

*Nota.* Vista general de los siete módulos; cada módulo tiene su diagrama detallado en digital.

### 3.6 Comportamiento: un caso completo

Del modelo de comportamiento se incluye la secuencia de CU09 Gestionar pedidos y la máquina de estados comercial del pedido. Los diagramas de los otros catorce casos están en Diagramas_SGCP_Completo.pdf.

**Figura 21**

*Diagrama de secuencia de CU09 Gestionar pedidos*

![Diagrama de secuencia de CU09 Gestionar pedidos](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F08_secuencia_cu09.png)

**Figura 22**

*Estados comerciales del pedido*

![Estados comerciales del pedido](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/F09_estados_pedido.png)

## 4. Patrones de diseño implementados (Entregable 3)

El sistema implementa siete patrones. Todos están en el código de `main` y tienen comprobaciones automáticas.

**Tabla 9**

*Patrones de diseño y el problema que resuelve cada uno*

| Patrón | Tipo | Problema del SGCP | Código | Sprint |
|---|---|---|---|---|
| Builder | Creacional | Armar el pedido paso a paso desde la cotización aceptada, conservando el precio y el costo acordados para calcular el margen. | SGCPapi `PedidoBuilder.cs` | 1 |
| Factory Method | Creacional | Crear el resultado de una orden de producción según sea faeneo (cortes frescos) o fabricación de un derivado, sin un if por tipo. | SGCPapi `FabricaResultado.cs` | 2 |
| Strategy | Comportamiento | Autorizar el despacho según la condición comercial: contado pagado o crédito vigente con importe suficiente. | SGCPapi `CondicionesDespacho.cs` | 3 |
| Command | Comportamiento | Guardar cada recepción capturada sin conexión como una orden que se reintenta con la misma clave, sin duplicarse. | SGCPuimovil `ComandoEnvio.kt` | 3 |
| State | Comportamiento | Controlar los estados de envío de cada captura (pendiente, enviando, confirmada, en conflicto, descartada) sin transiciones inválidas. | SGCPuimovil `EstadoEnvio.kt` | 3 |
| Adapter | Estructural | Hablar con un proveedor de facturación en línea sin acoplarse a él; mientras no haya proveedor, el adaptador «no configurado» registra la operación sin comprobante. | SGCPapi `ProveedorFiscalAdapter.cs` | 4 |
| Facade | Estructural | Una sola entrada para los reportes, que cruzan clientes, pedidos, pagos, producción y entregas, y respetan el alcance de cada perfil. | SGCPapi `ReportesFacade.cs` | 4 |

### 4.1 Builder

**Problema.** Armar el pedido paso a paso desde la cotización aceptada, conservando el precio y el costo acordados para calcular el margen. **Solución.** `Construir()` no deja crear un pedido incompleto (sin cliente, cotización, fecha futura o detalles) y calcula el costo y el margen estimados con los valores congelados al confirmar.

**Figura 23**

*Estructura del patrón Builder aplicada al SGCP*

![Estructura del patrón Builder aplicada al SGCP|ancho=4.99](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/P1_builder.png)

*Fragmento de código* (C#, SGCPapi `src/SGCP.Api/Patrones/Comercial/PedidoBuilder.cs`, líneas 42 a 58):

```
    public Pedido Construir()
    {
        if (construido
            || pedido.Detalles.Count == 0
            || pedido.ClienteId == Guid.Empty
            || pedido.CotizacionId == Guid.Empty
            || string.IsNullOrWhiteSpace(pedido.Codigo)
            || pedido.FechaComprometida <= DateTime.UtcNow)
            throw new ReglaException("PEDIDO_INCOMPLETO", "Revisa el cliente, cotización, fecha y detalles.", 400).ConDetalle("FechaComprometida", null, "Pedido " + pedido.Codigo);
        construido = true;
        pedido.Fecha = DateTime.UtcNow;
        pedido.EstadoComercial = EstadoComercial.CONFIRMADO;
        pedido.EstadoPreparacion = EstadoPreparacion.PENDIENTE;
        pedido.CostoEstimadoConfirmado = Consultas.Dinero(pedido.Detalles.Sum(d => d.CantidadConfirmada * d.CostoReferenciaAcordado));
        pedido.MargenEstimadoConfirmado = Consultas.Dinero(pedido.Detalles.Sum(d => d.CantidadConfirmada * (d.PrecioAcordado - d.CostoReferenciaAcordado)));
        return pedido;
    }
```

### 4.2 Factory Method

**Problema.** Crear el resultado de una orden de producción según sea faeneo (cortes frescos) o fabricación de un derivado, sin un if por tipo. **Solución.** Cada fábrica concreta valida que el producto sea de su familia; el selector elige la fábrica por el tipo de orden.

**Figura 24**

*Estructura del patrón Factory Method aplicada al SGCP*

![Estructura del patrón Factory Method aplicada al SGCP|ancho=5.43](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/P2_factory_method.png)

*Fragmento de código* (C#, SGCPapi `src/SGCP.Api/Patrones/Produccion/FabricaResultado.cs`, líneas 55 a 77):

```
public class FabricaFaeneo : FabricaResultado
{
    public override TipoOrdenProduccion Tipo => TipoOrdenProduccion.FAENEO;
    public override (Lote Lote, ResultadoProduccion Resultado) Crear(
        OrdenProduccion orden, Producto producto, string codigo, DateTime vence, string origen) =>
        CrearResultado(orden, producto, codigo, vence, origen, TipoProducto.CARNE_FRESCA);
}

public class FabricaDerivado : FabricaResultado
{
    public override TipoOrdenProduccion Tipo => TipoOrdenProduccion.FABRICACION;
    public override (Lote Lote, ResultadoProduccion Resultado) Crear(
        OrdenProduccion orden, Producto producto, string codigo, DateTime vence, string origen) =>
        CrearResultado(orden, producto, codigo, vence,
            $"Insumos consumidos de la orden {orden.Codigo}", TipoProducto.DERIVADO);
}

public class SelectorFabrica(IEnumerable<FabricaResultado> fabricas)
{
    private readonly IReadOnlyDictionary<TipoOrdenProduccion, FabricaResultado> disponibles = fabricas.ToDictionary(x => x.Tipo);
    public FabricaResultado Para(TipoOrdenProduccion tipo) => disponibles.TryGetValue(tipo, out var fabrica)
        ? fabrica : throw new ReglaException("TIPO_NO_IMPLEMENTADO", $"El tipo de producción {tipo} no está disponible.", 400);
}
```

### 4.3 Strategy

**Problema.** Autorizar el despacho según la condición comercial: contado pagado o crédito vigente con importe suficiente. **Solución.** Agregar una condición nueva es agregar una clase; el despacho no cambia.

**Figura 25**

*Estructura del patrón Strategy aplicada al SGCP*

![Estructura del patrón Strategy aplicada al SGCP|ancho=5.5](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/P3_strategy.png)

*Fragmento de código* (C#, SGCPapi `src/SGCP.Api/Patrones/Comercial/CondicionesDespacho.cs`, líneas 16 a 45):

```
public class CondicionContado : IEstrategiaCondicion
{
    public FormaPago Modalidad => FormaPago.CONTADO;
    public void Validar(CondicionPago condicion, decimal saldo)
    {
        if (saldo > 0)
            throw new ReglaException("PAGO_PENDIENTE", "El despacho al contado requiere el pago completo.").ConDetalle("CondicionPago", saldo, "Condición de pago del pedido seleccionado");
    }
}

public class CondicionCredito : IEstrategiaCondicion
{
    public FormaPago Modalidad => FormaPago.CREDITO_ACORDADO;
    public void Validar(CondicionPago condicion, decimal saldo)
    {
        if (condicion.Vencimiento is null || condicion.Vencimiento <= DateTime.UtcNow)
            throw new ReglaException("CREDITO_NO_AUTORIZADO", "El crédito del pedido no tiene un vencimiento vigente. Acuerda y registra un vencimiento antes de despachar.")
                .ConDetalle("Vencimiento", condicion.Vencimiento, "Condición de pago del pedido seleccionado");
        if (condicion.ImporteAutorizado < saldo)
            throw new ReglaException("CREDITO_NO_AUTORIZADO", $"El saldo del pedido ({saldo:0.00}) supera el crédito autorizado ({condicion.ImporteAutorizado:0.00}). Revisa el acuerdo o registra el pago faltante.")
                .ConDetalle("ImporteAutorizado", condicion.ImporteAutorizado, "Condición de pago del pedido seleccionado");
    }
}

public class SelectorCondicion(IEnumerable<IEstrategiaCondicion> estrategias)
{
    private readonly IReadOnlyDictionary<FormaPago, IEstrategiaCondicion> disponibles = estrategias.ToDictionary(x => x.Modalidad);
    public IEstrategiaCondicion Para(FormaPago forma) => disponibles.TryGetValue(forma, out var estrategia)
        ? estrategia : throw new ReglaException("CONDICION_NO_DISPONIBLE", "La condición de pago no está implementada.").ConDetalle("CondicionPago", null, "Condición de pago del pedido seleccionado");
}
```

### 4.4 Command

**Problema.** Guardar cada recepción capturada sin conexión como una orden que se reintenta con la misma clave, sin duplicarse. **Solución.** La orden lleva todo lo necesario para ejecutarse después; la cola la reintenta hasta que el servidor responda.

**Figura 26**

*Estructura del patrón Command aplicada al SGCP*

![Estructura del patrón Command aplicada al SGCP|ancho=3.41](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/P4_command.png)

*Fragmento de código* (Kotlin, SGCPuimovil `app/src/main/java/bo/edu/univalle/sgcp/ComandoEnvio.kt`, líneas 60 a 75):

```
/** La orden abstracta. */
interface ComandoEnvio {
    val clave: String
    suspend fun ejecutar(): Resultado
}

/** La orden concreta: enviar una recepción capturada. */
class ComandoRecepcion(
    private val datos: RecepcionDto,
    private val receptor: ClienteRecepcionAPI
) : ComandoEnvio {
    override val clave: String get() = datos.claveUnica
    val versionBase: Int get() = datos.versionBase

    override suspend fun ejecutar(): Resultado = receptor.registrar(datos)
}
```

### 4.5 State

**Problema.** Controlar los estados de envío de cada captura (pendiente, enviando, confirmada, en conflicto, descartada) sin transiciones inválidas. **Solución.** Cada estado decide qué eventos acepta; un evento no permitido lanza `TransicionInvalida`.

**Figura 27**

*Estructura del patrón State aplicada al SGCP*

![Estructura del patrón State aplicada al SGCP|ancho=4.84](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/P5_state.png)

*Fragmento de código* (Kotlin, SGCPuimovil `app/src/main/java/bo/edu/univalle/sgcp/EstadoEnvio.kt`, líneas 32 a 62):

```
interface EstadoEnvio {
    val nombre: String
    fun manejar(contexto: SincronizacionRecepcion, evento: Evento)
}

object Pendiente : EstadoEnvio {
    override val nombre = "PENDIENTE"
    override fun manejar(contexto: SincronizacionRecepcion, evento: Evento) {
        when (evento) {
            is Evento.Sincronizar -> contexto.cambiar(Enviando)
            else -> throw TransicionInvalida(nombre, evento)
        }
    }
}

object Enviando : EstadoEnvio {
    override val nombre = "ENVIANDO"
    override fun manejar(contexto: SincronizacionRecepcion, evento: Evento) {
        when (evento) {
            is Evento.RecibirConfirmacion -> {
                contexto.recepcionId = evento.recepcionId
                contexto.fechaSincronizacion = evento.fechaSincronizacion
                contexto.motivo = null
                contexto.cambiar(Confirmada)
            }
            is Evento.RecibirConflicto -> {
                contexto.recepcionId = evento.recepcionId
                contexto.motivo = evento.motivo
                contexto.cambiar(Conflicto)
            }
            is Evento.PerderConexion -> {
```

### 4.6 Adapter

**Problema.** Hablar con un proveedor de facturación en línea sin acoplarse a él; mientras no haya proveedor, el adaptador «no configurado» registra la operación sin comprobante. **Solución.** Cuando se elija un proveedor del SIN, se agrega otro adaptador con la misma interfaz y el resto del sistema no cambia.

**Figura 28**

*Estructura del patrón Adapter aplicada al SGCP*

![Estructura del patrón Adapter aplicada al SGCP|ancho=1.95](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/P6_adapter.png)

*Fragmento de código* (C#, SGCPapi `src/SGCP.Api/Patrones/Fiscal/ProveedorFiscalAdapter.cs`, líneas 1 a 13):

```
namespace SGCP.Api.Patrones.Fiscal;

public record RespuestaFiscal(string Estado, string Numero, string Respuesta);
public interface IProveedorFiscal
{
    Task<RespuestaFiscal> Registrar(string referencia, Guid pedidoId);
}

public sealed class ProveedorFiscalNoConfiguradoAdapter : IProveedorFiscal
{
    public Task<RespuestaFiscal> Registrar(string referencia, Guid pedidoId) => Task.FromResult(
        new RespuestaFiscal("SIN_PROVEEDOR", "", "Operación comercial registrada sin comprobante fiscal. Modalidad y proveedor pendientes de confirmar."));
}
```

### 4.7 Facade

**Problema.** Una sola entrada para los reportes, que cruzan clientes, pedidos, pagos, producción y entregas, y respetan el alcance de cada perfil. **Solución.** La matriz dice qué reportes ve cada perfil; el comprador siempre queda limitado a su propio cliente.

**Figura 29**

*Estructura del patrón Facade aplicada al SGCP*

![Estructura del patrón Facade aplicada al SGCP|ancho=5.5](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/P7_facade.png)

*Fragmento de código* (C#, SGCPapi `src/SGCP.Api/Patrones/Reportes/ReportesFacade.cs`, líneas 20 a 35):

```
public class ReportesFacade(SgcpContext db, ActorActual actor)
{
    private static readonly Dictionary<string, TipoReporte[]> Matriz = new()
    {
        ["SUPERADMIN"] = Enum.GetValues<TipoReporte>(),
        ["PROPIETARIO"] = Enum.GetValues<TipoReporte>(),
        ["ADMINISTRADOR"] = [TipoReporte.CLIENTES, TipoReporte.PEDIDOS, TipoReporte.PRODUCCION, TipoReporte.INVENTARIO, TipoReporte.ENTREGAS],
        ["FINANZAS"] = [TipoReporte.PAGOS, TipoReporte.PEDIDOS],
        ["VENTAS"] = [TipoReporte.CLIENTES, TipoReporte.COTIZACIONES, TipoReporte.PEDIDOS, TipoReporte.PAGOS, TipoReporte.ENTREGAS],
        ["PRODUCCION"] = [TipoReporte.PRODUCCION, TipoReporte.INVENTARIO],
        ["ALMACEN"] = [TipoReporte.PRODUCCION, TipoReporte.INVENTARIO],
        ["ENTREGA"] = [TipoReporte.ENTREGAS],
        ["COMPRADOR"] = [TipoReporte.COTIZACIONES, TipoReporte.PEDIDOS, TipoReporte.PAGOS, TipoReporte.ENTREGAS]
    };
    public TipoReporte[] Disponibles() => actor.Comprador ? Matriz["COMPRADOR"] :
        Matriz.Where(x => actor.Principal.IsInRole(x.Key)).SelectMany(x => x.Value).Distinct().ToArray();
```

## 5. Implementación de la solución

### 5.1 Tecnologías y herramientas

**Tabla 10**

*Tecnologías usadas y para qué*

| Herramienta | Uso en el proyecto |
|---|---|
| C# 14 y ASP.NET Core 10 | API REST (SGCPapi) y web MVC (SGCPuiweb) |
| Entity Framework Core | Acceso a datos y migraciones separadas para MySQL y SQL Server |
| MySQL 8 y SQL Server | Bases de datos; el mismo modelo corre en los dos motores |
| JWT y BCrypt | Sesión con token y contraseñas cifradas; bloqueo al quinto intento fallido |
| PDFsharp y Excel (OpenXML) | Reportes, constancias de entrega y exportaciones |
| Kotlin, Room y Android Studio | Aplicación del repartidor con captura sin conexión |
| Git y GitHub | Cuatro repositorios, ramas por tarea, pull requests con merge commit |
| GitHub Actions | Integración continua de la API contra MySQL y SQL Server |
| StarUML, Balsamiq y Excel | Diagramas, prototipos y gestión de sprints |

### 5.2 Validaciones

Toda regla se valida en la API, no solo en la pantalla. Cada rechazo responde con un código estable y un mensaje que dice qué registro y qué hacer; la web lo muestra junto al campo. Algunos ejemplos:

**Tabla 11**

*Ejemplos de validaciones de negocio*

| Regla | Código de error |
|---|---|
| Una cotización rechazada, vencida o no aceptada no crea pedido | `COTIZACION_NO_ACEPTADA`, `COTIZACION_NO_VIGENTE` |
| Una cotización no genera dos pedidos | `COTIZACION_YA_TIENE_PEDIDO` |
| El despacho al contado exige el pago completo; el crédito, vigencia e importe | `PAGO_PENDIENTE`, `CREDITO_NO_AUTORIZADO` |
| Un pedido incompleto no se construye (Builder) | `PEDIDO_INCOMPLETO`, `DETALLE_INVALIDO` |
| Cinco contraseñas fallidas bloquean la cuenta | Bloqueo de cuenta (RF-12) |
| Un perfil no ve reportes ajenos; el comprador solo los suyos | `REPORTE_NO_PERMITIDO`, `SIN_PERMISO` |
| La recepción sin conexión no se registra dos veces | Clave única y versión base de la captura |
| Un registro con historial no se borra: va a la papelera | `REGISTRO_ELIMINADO` al usarlo de nuevo |

### 5.3 Verificación automática

El proyecto tiene un verificador propio que levanta la API sobre una base real y recorre los casos de uso. El 14 de diciembre de 2026, sobre `main`, la API pasó **418 comprobaciones sin ningún fallo** (acceso, perfiles, cotizaciones, sprints 2 a 4, eliminación y papelera, y clientes REST) y la web **46 comprobaciones** de compatibilidad con la API. La aplicación Android tiene pruebas unitarias de la cola de recepciones y de las transiciones de estado.

### 5.4 El sistema funcionando

Las capturas siguientes son de la web real, levantada con la base de prueba del verificador y datos de ejemplo.

\salto

**Figura 30**

*Resumen del administrador*

![Resumen del administrador|ancho=4.9](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/C1_resumen.png)

**Figura 31**

*Cotizaciones con su estado*

![Cotizaciones con su estado|ancho=4.9](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/C2_cotizaciones.png)

\salto

**Figura 32**

*Pedido con margen estimado y aviso de emisión fiscal no habilitada*

![Pedido con margen estimado y aviso de emisión fiscal no habilitada|ancho=4.9](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/C3_pedido.png)

**Figura 33**

*Saldo del cliente: cargos menos pagos aplicados*

![Saldo del cliente: cargos menos pagos aplicados|ancho=4.9](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/C4_cobranza.png)

\salto

**Figura 34**

*Auditoría de las operaciones*

![Auditoría de las operaciones|ancho=4.9](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/C5_auditoria.png)

## 6. Planilla de gestión de sprints (Entregable 4)

El proyecto se gestionó con Scrum y prácticas técnicas de XP (integración continua, pruebas automáticas y revisión por pull request), según el trabajo «Elección de la mejor metodología ágil». La planilla `Gestion_Sprints_SGCP.xlsx` tiene ocho hojas. Sus cifras son fórmulas sobre los datos de GitHub y git al 14 de diciembre de 2026. Las listas completas de pull requests y commits están en el archivo Excel.

### 6.1 Resumen de los sprints

**Tabla 12**

*Sprints del proyecto con su resultado*

| Sprint | Objetivo | Inicio | Fin | PR | Commits | Revisión cruzada | Estado |
|---|---|---|---|---|---|---|---|
| 1 | El precio queda ligado al costo del día y el pedido al cliente | 05/11/2026 | 14/11/2026 | 3 | 20 | 33 % | Terminado |
| 2 | Saber qué cortes hay y si están aptos antes de comprometerlos | 07/11/2026 | 17/11/2026 | 4 | 5 | 25 % | Terminado |
| 3 | Conocer el saldo de cada cliente y entregar con evidencia aun sin conexión | 11/11/2026 | 17/11/2026 | 4 | 5 | 50 % | Terminado |
| 4 | Que el dueño vea márgenes y cobranza, y el comprador sus pedidos | 11/11/2026 | 23/11/2026 | 26 | 39 | 35 % | Terminado |
| 5 | Cerrar lo observado en la revisión y dejar los accesos por rol definitivos | 23/11/2026 | 14/12/2026 | 57 | 238 | 18 % | Terminado |
| Total |  | 05/11/2026 | 14/12/2026 | 94 | 307 | 24 % |  |

*Nota.* PR: pull requests fusionados. Revisión cruzada: PR fusionados por un integrante distinto de su autor.

### 6.2 Planificación: Product Backlog repartido en sprints

**Tabla 13**

*Planificación de los sprints*

| Sprint | Objetivo | Contenido | RF | RNF | Casos de uso |
|---|---|---|---|---|---|
| 1 | El precio queda ligado al costo del día y el pedido al cliente | Acceso, usuarios, clientes, catálogo, costos, cotizaciones y pedidos | RF-01, RF-02, RF-03, RF-10, RF-12, RF-13 | RNF-02, RNF-04 | CU01, CU03, CU05–CU09 |
| 2 | Saber qué cortes hay y si están aptos antes de comprometerlos | Producción, inventario, reservas, sanidad y frío | RF-04, RF-17, RF-18, RF-20 | RNF-03, RNF-06 | CU10, CU11 |
| 3 | Conocer el saldo de cada cliente y entregar con evidencia aun sin conexión | Pagos, crédito, transporte, rutas, entregas y Android sin conexión | RF-05, RF-06, RF-07, RF-08, RF-19 | RNF-01, RNF-05 | CU12, CU13 |
| 4 | Que el dueño vea márgenes y cobranza, y el comprador sus pedidos | Reportes con exportación, portal del comprador, constancias, integración fiscal condicional y roles jerárquicos | RF-11 (condicional), RF-14, RF-15 | — | CU02, CU04, CU08, CU14 |
| 5 | Cerrar lo observado en la revisión y dejar los accesos por rol definitivos | Reserva: correcciones de la revisión del Sprint 2, accesos por rol, respaldo de MySQL y numeración de casos de uso | Correcciones de RF ya entregados | — | CU01–CU15 |

**Definición de Terminado.** Una tarea está terminada cuando cumple todo esto:

1. Rama propia y pull request revisado por otro integrante.
2. Comprobaciones automáticas en verde en la integración continua, contra MySQL y SQL Server.
3. Criterio de aceptación del Excel validado por la Product Owner con el guion de prueba.
4. La web muestra a cada perfil solo lo que la API le permite.
5. Fila de historial en el README con la versión vSPRINT.PARTE.PARCHE.

### 6.3 Sprint Backlog del formato de la materia

Es la hoja «Requerimientos» del formato de proyecto de la materia, con el parámetro de aceptación y la prioridad de cada requerimiento en su sprint.

**Tabla 14**

*Sprint Backlog: requerimientos por sprint*

| N.º sprint | Código | Requerimiento | Parámetro de aceptación | Prioridad |
|---|---|---|---|---|
| 1 | RF-01 | Registrar solicitud, cotización y pedido | Una cotización rechazada o vencida no crea pedido; una aceptada vigente permite confirmarlo. | Must |
| 1 | RF-02 | Administrar costos y precios vigentes | Propietario registra costo de referencia y precio por unidad; cambio de catálogo no altera pedidos históricos. | Must |
| 1 | RF-03 | Calcular margen estimado por pedido | 4 kg × (Bs 35 - Bs 28) = Bs 28 de margen estimado de productos. No se informa como utilidad real por animal. | Must |
| 1 | RF-10 | Gestionar clientes | Crear, buscar, editar y desactivar conservando historial. Pedidos o deuda pendiente impiden desactivación sin resolución. Cliente presencial no requiere cuenta. | Must |
| 1 | RF-12 | Gestionar acceso autenticado | Todos se autentican. Registro público solo comprador; recuperación verifica token vigente de un uso. Login/cierre/renovación conservan capturas Android. | Must |
| 1 | RF-13 | Administrar usuarios y permisos | Administrar usuarios con permisos auditados. Desactivar revoca sesiones, conserva historial y mantiene al menos un administrador habilitado. | Must |
| 1 | RNF-02 | Eficiencia de desempeño | Medición comparativa se acuerda y no supera la anotación manual comparable. | Must |
| 1 | RNF-04 | Usabilidad | Usuario representativo completa operaciones frecuentes con guion acordado. | Should |
| 2 | RF-04 | Gestionar catálogo, producción, inventario y pesajes | Crear costilla y lomo como cortes y jamón elaborado como derivado. Una orden obtiene costilla y lomo en lotes separados con pesajes propios; otra fabrica jamón. Confirmar resultado no suma stock; recepción física única sí. Una referencia repetida no duplica entrada ni consumo. | Should |
| 2 | RF-18 | Registrar control sanitario previo al faeneo | Animal rechazado no inicia faeneo ni produce lote apto; queda incidencia. | Must |
| 2 | RF-17 | Registrar control de frío | Lectura con valor, unidad, fecha, contexto y responsable; evaluación humana. Sin temperatura corporal ni acciones automáticas no validadas. | Could |
| 2 | RF-20 | Separar cargos de producto y servicio | El estado de cuenta distingue producto/servicio; no crea cargo de servicio no prestado. | Should |
| 2 | RNF-03 | Seguridad (confidencialidad y respaldo) | Restauración central verificable; datos locales privados; pendiente local no se supone respaldado. | Should |
| 2 | RNF-06 | Seguridad (trazabilidad) | Autor, fecha real/central, clave, versión y resolución de conflicto conservados. | Should |
| 3 | RF-05 | Registrar condición de pago acordada | La venta guarda contado/crédito y vencimiento acordados. | Should |
| 3 | RF-06 | Consultar saldo por cliente y concepto | El saldo corresponde a cargos menos pagos aplicados, sin duplicar abonos. | Should |
| 3 | RF-07 | Registrar evidencia de entrega | Captura Android pendiente hasta envío validado. Conforme: ENTREGADA; con observaciones: OBSERVADA. Web retiro online; deuda independiente. | Should |
| 3 | RF-08 | Gestionar transporte y rutas | Transporte identificado se asigna a ruta con responsable. Desactivar conserva historial. Descarga previa online; cierre sin capturas pendientes y sin saldar deuda por sí mismo. | Could |
| 3 | RF-19 | Registrar seña o pago anticipado | La referencia no duplica el pago; cancelación requiere acuerdo registrado. | Should |
| 3 | RNF-01 | Fiabilidad (recepción offline Android) | Envío con app abierta y conexión; reintento sin duplicación. Conserva datos tras timeout/conflicto; sincronizar observación no cierra entrega. | Should |
| 3 | RNF-05 | Compatibilidad de dispositivos | Web online en navegadores acordados; recepción offline y sincronización en Android seleccionados. | Must |
| 4 | RF-11 | Emitir o consultar comprobante fiscal | Sin integración habilitada permanece pendiente. Con proveedor confirmado conserva referencia y respuesta sin doble emisión. | Must |
| 4 | RF-14 | Generar constancia de entrega | Constancia definitiva solo con recepción conforme confirmada; captura pendiente/observada y hoja de despacho no la sustituyen. Deuda independiente. | Could |
| 4 | RF-15 | Gestionar reportes e historial | Filtros por fecha, producto/corte/derivado y estado muestran datos autorizados. Comprador no consulta ni exporta datos ajenos. Exportar no modifica operaciones. | Could |

### 6.4 Distribución del trabajo

**Tabla 15**

*Tarea de cada integrante en cada sprint*

| Código | Integrante | Rol | Tarea asignada | Commits | PR | Estado |
|---|---|---|---|---|---|---|
| S1-P1 | Dario Haziel Tambo Parra | Developer | API: acceso, usuarios, clientes, catálogo, costos, cotizaciones y pedidos | 17 | 0 | Terminado |
| S1-P2 | Angel Sebastian Eguez Mur | Developer | Web del Sprint 1, base de la app Android y prueba del APK en un teléfono real | 1 | 1 | Terminado |
| S1-P3 | Sofia Cuellar Roca | Product Owner | Validación de criterios del Sprint 1 y nota de usabilidad | 2 | 2 | Terminado |
| S1-P4 | Victor Manuel Manrique Arancivia | Scrum Master | Diagramas, medición de RNF-02 y cierre del sprint | 0 | 0 | Terminado |
| S2-P1 | Dario Haziel Tambo Parra | Developer | API de producción e inventario: modelo, migración, reglas y endpoints | 2 | 1 | Terminado |
| S2-P2 | Angel Sebastian Eguez Mur | Developer | Pantallas de sanidad, producción, pesajes, entradas, existencias y frío | 1 | 1 | Terminado |
| S2-P3 | Sofia Cuellar Roca | Product Owner | Criterios y guion de prueba del Sprint 2; validación | 1 | 1 | Terminado |
| S2-P4 | Victor Manuel Manrique Arancivia | Scrum Master | Diagramas, pruebas automáticas, CI, informe de estado y entrega | 1 | 1 | Terminado |
| S3-P1 | Dario Haziel Tambo Parra | Developer | API de pagos, saldos, transporte, rutas, entregas y sincronización | 0 | 0 | Terminado |
| S3-P2 | Angel Sebastian Eguez Mur | Developer | App Android sin conexión con sincronización; web de cobranza y entregas | 3 | 2 | Terminado |
| S3-P3 | Sofia Cuellar Roca | Product Owner | Guion de prueba del Sprint 3 con teléfono y modo avión; validación | 1 | 1 | Terminado |
| S3-P4 | Victor Manuel Manrique Arancivia | Scrum Master | Diagramas de estado, pruebas de duplicados y conflictos, informe de estado | 1 | 1 | Terminado |
| S4-P1 | Dario Haziel Tambo Parra | Developer | Reportes con filtros y exportación, constancia, Adapter fiscal y SQL Server | 18 | 11 | Terminado |
| S4-P2 | Angel Sebastian Eguez Mur | Developer | Pantallas de reportes, portal del comprador y constancia | 5 | 4 | Terminado |
| S4-P3 | Sofia Cuellar Roca | Product Owner | Matriz de reportes por perfil y decisión sobre RF-11 | 6 | 5 | Terminado |
| S4-P4 | Victor Manuel Manrique Arancivia | Scrum Master | Roles jerárquicos, Swagger, pruebas HTTP, interfaz visual y paquete de entrega | 10 | 6 | Terminado |
| S5-P1 | Dario Haziel Tambo Parra | Developer | Correcciones de la revisión del Sprint 2, accesos por rol y casos de uso numerados | 190 | 46 | Terminado |
| S5-P2 | Angel Sebastian Eguez Mur | Developer | Frío por lote o entrega, rechazo y recepción de lotes, anulación de cargos, interfaz de la app | 43 | 6 | Terminado |
| S5-P3 | Sofia Cuellar Roca | Product Owner | Consulta al docente y validación de lo pendiente | 0 | 0 | Terminado |
| S5-P4 | Victor Manuel Manrique Arancivia | Scrum Master | Permisos de Finanzas, seguimiento de cobros, respaldo de MySQL y reportes PDF | 5 | 5 | Terminado |

### 6.5 Control del avance

**Tabla 16**

*Commits por integrante y sprint*

| Integrante | Sprint 1 | Sprint 2 | Sprint 3 | Sprint 4 | Sprint 5 | Total |
|---|---|---|---|---|---|---|
| Dario Haziel Tambo Parra | 17 | 2 | 0 | 18 | 190 | 227 |
| Angel Sebastian Eguez Mur | 1 | 1 | 3 | 5 | 43 | 53 |
| Sofia Cuellar Roca | 2 | 1 | 1 | 6 | 0 | 10 |
| Victor Manuel Manrique Arancivia | 0 | 1 | 1 | 10 | 5 | 17 |
| Total | 20 | 5 | 5 | 39 | 238 | 307 |

**Tabla 17**

*Pull requests fusionados por integrante y sprint*

| Integrante | Sprint 1 | Sprint 2 | Sprint 3 | Sprint 4 | Sprint 5 | Total |
|---|---|---|---|---|---|---|
| Dario Haziel Tambo Parra | 0 | 1 | 0 | 11 | 46 | 58 |
| Angel Sebastian Eguez Mur | 1 | 1 | 2 | 4 | 6 | 14 |
| Sofia Cuellar Roca | 2 | 1 | 1 | 5 | 0 | 9 |
| Victor Manuel Manrique Arancivia | 0 | 1 | 1 | 6 | 5 | 13 |
| Total | 3 | 4 | 4 | 26 | 57 | 94 |

**Figura 35**

*Avance acumulado de commits y pull requests por día*

![Avance acumulado de commits y pull requests por día|ancho=6.0](../../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras/G1_avance.png)

*Nota.* Elaborado con la hoja «5 Control» de la planilla.

**Tabla 18**

*Incidencias detectadas y acciones correctivas*

| Sprint | Incidencia | Cómo se detectó | Acción correctiva | Estado |
|---|---|---|---|---|
| 1 | Con la cultura es-BO la API respondía error 500 a cualquier decimal | Al probar contra el motor real | Cultura invariante en la API y comprobación automática con decimales | Corregido |
| 4 | Se pidió soportar SQL Server además de MySQL (Web III) | Pedido del docente de Web III | Migraciones propias por motor y CI que verifica en los dos motores (SGCPapi PR 3) | Corregido |
| 4 | Una orden ANULADA podía pasar a BLOQUEADA | Al comparar la API con el diagrama de estados | Regla de transición corregida (SGCPapi PR 11) | Corregido |
| 5 | La revisión a mano del Sprint 2 encontró doble rechazo sanitario y frío sin hora de falla | Revisión con la guía de prueba | SGCPapi PR 17 y SGCPuiweb PR 14; la guía pasó a 58 pasos con perfiles reales | Corregido |
| 5 | El docente no encontraba la sección de inventario en la web | Revisión del docente | Menú con «Gestión de producción» y «Gestión de inventario» (SGCPuiweb PR 15) | Corregido |
| 5 | Accesos por rol inconsistentes entre la API y la web | Recorrido de cada perfil | Tabla de accesos aprobada e implementada en API, web y app (PR 19, 15 y 3) | Corregido |
| 5 | Casos de uso numerados fuera del orden del diagrama | Observación del docente de Proyecto de Sistemas | CU01–CU15 de arriba hacia abajo en todo el repositorio (SGCPdocumentacion PR 22 y 23) | Corregido |
| Todos | Muchos PR los fusiona su propio autor | Columna «Revisión cruzada» de la hoja 3 | Regla del equipo: el autor no fusiona su propio PR; se midió en cada sprint | Lección aprendida |

## 7. Coherencia entre el diseño y el software

La tabla sigue cada requerimiento funcional desde la especificación hasta el caso de uso, el sprint en que se construyó, la sección del sistema que lo implementa y cómo se verifica. La justificación de los requerimientos fuera de alcance está en la Tabla 4.

**Tabla 19**

*Del requerimiento al software*

| RF | Requerimiento | Casos de uso | Sprint | Dónde está en el sistema | Verif. | MoSCoW |
|---|---|---|---|---|---|---|
| RF-01 | Registrar solicitud, cotización y pedido | CU08, CU09 | 1 | Cotizaciones; Pedidos | D | M |
| RF-02 | Administrar costos y precios vigentes | CU06, CU07, CU08 | 1 | Cotizaciones; Gestión de costos; Productos · Clasificaciones | D | M |
| RF-03 | Calcular margen estimado por pedido | CU07, CU09 | 1 | Gestión de costos; Pedidos | T | M |
| RF-04 | Gestionar catálogo, producción, inventario y pesajes | CU06, CU10, CU11 | 2 | Existencias · Pesajes y entradas · Pedidos por preparar · Control de frío; Productos · Clasificaciones; Sanidad · Producción · Incidencias | D | S |
| RF-05 | Registrar condición de pago acordada | CU09, CU12 | 3 | Pedidos; Saldos y pagos · Seguimiento | D | S |
| RF-06 | Consultar saldo por cliente y concepto | CU12 | 3 | Saldos y pagos · Seguimiento | T | S |
| RF-07 | Registrar evidencia de entrega | CU13 | 3 | Entregas · Rutas · Transportes · Conflictos de recepción | D | S |
| RF-08 | Gestionar transporte y rutas | CU13 | 3 | Entregas · Rutas · Transportes · Conflictos de recepción | D | C |
| RF-09 | Alertar inactividad de cliente habitual (FUTURO) | — | Fuera | — | T | W |
| RF-10 | Gestionar clientes | CU05 | 1 | Clientes | I | M |
| RF-11 | Emitir o consultar comprobante fiscal | CU12 | 4 | Saldos y pagos · Seguimiento | D | M |
| RF-12 | Gestionar acceso autenticado | CU01 | 1 | Iniciar sesión · Registro · Recuperar acceso | T | M |
| RF-13 | Administrar usuarios y permisos | CU02, CU03, CU04, CU15 | 1 | Auditoría; Usuarios; Usuarios › cuentas de Propietario y Superadministrador; Usuarios › rol FINANZAS | T | M |
| RF-14 | Generar constancia de entrega | CU13 | 4 | Entregas · Rutas · Transportes · Conflictos de recepción | D | C |
| RF-15 | Gestionar reportes e historial | CU14 | 4 | Reportes · Mis reportes · Constancia de entrega | D | C |
| RF-16 | Sugerir volumen de compra (mejora futura) | — | Fuera | — | A | W |
| RF-17 | Registrar control de frío | CU11, CU13 | 2 | Entregas · Rutas · Transportes · Conflictos de recepción; Existencias · Pesajes y entradas · Pedidos por preparar · Control de frío | A | C |
| RF-18 | Registrar control sanitario previo al faeneo | CU10 | 2 | Sanidad · Producción · Incidencias | D | M |
| RF-19 | Registrar seña o pago anticipado | CU09, CU12 | 3 | Pedidos; Saldos y pagos · Seguimiento | D | S |
| RF-20 | Separar cargos de producto y servicio | CU10, CU12 | 2 | Saldos y pagos · Seguimiento; Sanidad · Producción · Incidencias | T | S |
| RF-21 | Priorizar cola de pedidos (pendiente) | — | Fuera | — | A | W |

## 8. Organización y gestión del equipo

**Tabla 20**

*Equipo Scrum según la planificación*

| Parte | Integrante | Rol Scrum | Terreno |
|---|---|---|---|
| P1 | Dario Haziel Tambo Parra | Developer | SGCPapi: modelo de datos, reglas, permisos y endpoints |
| P2 | Angel Sebastian Eguez Mur | Developer | SGCPuiweb y SGCPuimovil: web MVC y app Android |
| P3 | Sofia Cuellar Roca | Product Owner | Backlog, criterios de aceptación, guiones y validación |
| P4 | Victor Manuel Manrique Arancivia | Scrum Master | Planificación, diagramas, pruebas, versión y entrega |

La planificación repartió el trabajo en cuatro partes fijas por sprint. La ejecución real, medida en la planilla, fue distinta: de 307 commits, 227 son de Dario Haziel Tambo Parra, 53 de Angel Sebastian Eguez Mur, 17 de Victor Manuel Manrique Arancivia y 10 de Sofia Cuellar Roca. En el Sprint 5, de corrección, la carga se concentró todavía más. Los commits no miden todo el trabajo (la validación, las reuniones con el cliente y la revisión no dejan commits), pero muestran que el reparto planificado no se sostuvo.

La regla del equipo dice que el autor no fusiona su propio pull request. Solo 23 de 94 pull requests (24 %) los fusionó otro integrante. En la planilla figura como lección aprendida.

**Lo que aprendimos.** Planificar con partes fijas funciona si cada parte avanza al mismo ritmo; cuando una se atrasa, las demás quedan bloqueadas. La API bloqueaba al resto, y por eso convenía que más de un integrante conociera su código. La revisión cruzada tiene que estar en la Definición de Terminado y controlarse en cada pull request, no al final del sprint.

## 9. Conclusiones

1. Los cuatro entregables son vistas del mismo sistema: la especificación dice qué hacer, el diseño cómo se organiza, los patrones resuelven problemas concretos del código y la planilla muestra cómo se gestionó. Cada requerimiento funcional se puede seguir hasta un caso de uso, un sprint y una sección del sistema (Tabla de la sección 7).
2. El sistema ataca la causa del problema: el pedido nace de una cotización aceptada, el precio queda ligado al costo del día, el margen se calcula al confirmar y el saldo de cada cliente es cargos menos pagos aplicados, siempre a la vista.
3. La calidad se sostiene con verificación automática: 418 comprobaciones de la API y 46 de la web, sin fallos, más la integración continua contra dos motores de base de datos.
4. Como trabajo futuro quedan los requerimientos fuera de alcance (RF-09, RF-16 y RF-21) y la conexión con un proveedor de facturación en línea, que se integra por el Adapter sin cambiar el resto del sistema.

## Referencias

Agile Business Consortium. (2014). *The DSDM Agile Project Framework* (2014 ed.). https://www.agilebusiness.org/

Clegg, D., & Barker, R. (1994). *Case method fast-track: A RAD approach*. Addison-Wesley.

Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). *Design patterns: Elements of reusable object-oriented software*. Addison-Wesley.

Pressman, R. S. (2010). *Ingeniería del software: Un enfoque práctico* (7.ª ed.). McGraw-Hill.

Schwaber, K., & Sutherland, J. (2020). *La Guía Scrum*. https://scrumguides.org/

Sommerville, I. (2011). *Ingeniería de software* (9.ª ed.). Pearson Educación.

Tambo Parra, D. H., Eguez Mur, A. S., Cuellar Roca, S., & Manrique Arancivia, V. M. (2026). *Sistema de Gestión Comercial Porcino* [Repositorios de software y documentación]. GitHub, organización Sistema-de-Gestion-Comercial-Porcino.

## Anexo A. Documentos entregados en digital

**Tabla 21**

*Archivos completos de los entregables*

| Entregable | Archivo | Contenido |
|---|---|---|
| 1. ERS | ASA1 - Especificacion de Requerimientos - CRM Chancheria.pdf | 35 páginas: formato completo de la materia, interesados, RF y RNF, MoSCoW, verificación |
| 2. Diseño | Diagramas_SGCP_Completo.pdf | 84 páginas: todos los diagramas en tamaño legible |
| 3. Patrones | Patrones_de_Diseno_SGCP.pdf | 70 páginas: patrones creacionales, estructurales y de comportamiento |
| 4. Sprints | Gestion_Sprints_SGCP.xlsx | Ocho hojas: resumen, planificación, distribución, PR, commits, control, perfil y requerimientos |
| Metodología | Eleccion_metodologia_agil_SGCP.pdf | Comparación de metodologías ágiles y justificación de Scrum con XP |
| Código | Repositorios SGCPapi, SGCPuiweb, SGCPuimovil y SGCPdocumentacion | Organización Sistema-de-Gestion-Comercial-Porcino en GitHub |
