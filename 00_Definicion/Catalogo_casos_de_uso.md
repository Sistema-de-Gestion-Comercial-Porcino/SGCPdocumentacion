# Casos de uso del SGCC

Quince casos de uso, numerados de arriba hacia abajo en el orden del diagrama (desde el 29 nov 2026). El CRUD y las alternativas son acciones internas. Todas las cuentas humanas se autentican; los permisos limitan acciones y datos. La equivalencia con la numeración anterior está en `Matriz_trazabilidad.md`.

| CU | Nombre | Actores directos | RF principales |
|---|---|---|---|
| CU01 | Gestionar acceso | Administrador, Finanzas, Ventas, Comprador, Producción, Almacén, Responsable de entrega | RF12 |
| CU02 | Administrar cuentas de nivel superior | Superadministrador | RF13 |
| CU03 | Administrar usuarios | Administrador | RF13 |
| CU04 | Delegar rol de Finanzas | Propietario | RF13 |
| CU05 | Gestionar clientes | Administrador, Ventas, Finanzas | RF10 |
| CU06 | Gestionar productos | Administrador, Producción (gestionan); Ventas, Finanzas, Almacén, Comprador (consultan) | RF02, RF04 |
| CU07 | Gestión de costos | Propietario, Finanzas (registran); Administrador, Ventas (consultan) | RF02, RF03 |
| CU08 | Gestión de cotizaciones | Propietario, Ventas, Comprador | RF01, RF02 |
| CU09 | Gestionar pedidos | Propietario, Administrador, Ventas, Finanzas, Comprador | RF01, RF03, RF05, RF19 |
| CU10 | Gestionar producción | Administrador, Producción, Almacén | RF04, RF18, RF20 |
| CU11 | Gestionar inventario | Administrador, Producción, Almacén, Responsable de entrega | RF04, RF17 |
| CU12 | Gestionar pagos y cobranza | Propietario, Finanzas, Ventas | RF05, RF06, RF11, RF19, RF20 |
| CU13 | Gestionar transporte y entregas | Administrador, Ventas, Comprador, Responsable de entrega | RF07, RF08, RF14, RF17, RNF01 |
| CU14 | Gestionar reportes | Administrador, Ventas, Finanzas, Comprador, Producción, Almacén, Responsable de entrega | RF15 |
| CU15 | Consultar auditoría | Propietario | RF13 |

Superadministrador ▷ Propietario ▷ Administrador: cada nivel hereda los casos del nivel inferior. Los accesos por rol están en `Accesos_por_rol.md`.

## CU01 · Gestionar acceso

Conexión para crear cuenta, autenticar o renovar sesión.

El personal recibe una cuenta de administración. El comprador puede registrarse sin obtener permisos internos. Alta de cuenta no equivale a crear una sesión.

| Acción | Responsable | Condición | Si no se cumple |
|---|---|---|---|
| Crear cuenta de comprador | Comprador | datos completos; identidad no duplicada | Informar duplicado o datos faltantes; no crear cuenta interna |
| Iniciar sesión | Todos | credenciales válidas; cuenta activa | Registrar intento y denegar acceso; conservar capturas locales |
| Recuperar acceso | Todos | identidad verificada; token vigente | No cambiar credenciales con token inválido o vencido |
| Cerrar sesión | Todos | sesión identificada | Conservar recepción pendiente para posterior acceso autorizado |

Numeración anterior (hasta el 28 nov 2026): CU01. Referencias del Sprint 1: CU01.

## CU02 · Administrar cuentas de nivel superior

Solo el Superadministrador (equipo de desarrollo).

Crea y modifica cuentas de Propietario y de otros Superadministradores. Extiende CU03.

| Acción | Responsable | Condición | Si no se cumple |
|---|---|---|---|
| Crear o editar cuenta de Propietario o Superadministrador | Superadministrador | cuenta propia de nivel máximo | Denegar a cualquier otro perfil |
| Desactivar Superadministrador | Superadministrador | queda otro Superadministrador activo | No desactivar al último Superadministrador activo |

Numeración anterior (hasta el 28 nov 2026): CU13.

## CU03 · Administrar usuarios

Propietario autenticado y autorizado.

Crear cuentas, asignar permisos y desactivar sin borrar historial. Una persona puede ejercer varias responsabilidades.

| Acción | Responsable | Condición | Si no se cumple |
|---|---|---|---|
| Consultar usuarios | Propietario / administración | permiso de administración | Denegar consulta no autorizada |
| Crear usuario | Propietario / administración | login único; permisos autorizados | Informar duplicado o datos faltantes |
| Editar usuario | Propietario / administración | usuario existente; cambio autorizado | Rechazar conflicto o escalamiento de permisos |
| Desactivar o habilitar | Propietario / administración | se conserva administración activa | Impedir dejar el sistema sin administrador habilitado |

Numeración anterior (hasta el 28 nov 2026): CU02. Referencias del Sprint 1: CU02.

## CU04 · Delegar rol de Finanzas

Solo el Propietario (o el Superadministrador).

Asignar o retirar el rol FINANZAS a una cuenta. Extiende CU03. El Administrador no puede.

| Acción | Responsable | Condición | Si no se cumple |
|---|---|---|---|
| Asignar o retirar FINANZAS | Propietario | cuenta existente; decisión del dueño | Denegar al Administrador y a los demás perfiles |

Numeración anterior (hasta el 28 nov 2026): CU14.

## CU05 · Gestionar clientes

Sesión y permiso de gestión de clientes.

Cliente y usuario son conceptos distintos: atención presencial no requiere que el cliente tenga cuenta.

| Acción | Responsable | Condición | Si no se cumple |
|---|---|---|---|
| Consultar y buscar | Ventas / cobranza | consulta autorizada | Mostrar sin resultados; no crear cliente automáticamente |
| Crear cliente | Ventas / cobranza | identificación y contacto válidos; sin duplicado | Recuperar coincidencia o solicitar corrección |
| Editar cliente | Ventas / cobranza | cliente existente y versión vigente | Conservar datos anteriores ante conflicto |
| Desactivar cliente | Propietario / administración | sin operaciones que requieran atención activa | Informar pedidos o deuda pendiente; no borrar información |

Numeración anterior (hasta el 28 nov 2026): CU03. Referencias del Sprint 1: CU03.

## CU06 · Gestionar productos

Administrador y Producción gestionan productos y clasificaciones, incluido activar y desactivar; Ventas, Finanzas, Almacén y el comprador consultan.

El catálogo define qué es cada corte o derivado. Crear un producto no crea stock. Catálogo ilustrativo pendiente de validación comercial.

| Acción | Responsable | Condición | Si no se cumple |
|---|---|---|---|
| Administrar clasificaciones | Administrador, Producción | código único; familia válida | Conservar clasificación usada y explicar dependencias |
| Crear producto | Administrador, Producción | clasificación activa; código y unidad válidos | Informar duplicado o clasificación incompatible |
| Editar o desactivar producto | Administrador, Producción | cambio autorizado; historia conservada | Impedir cambiar unidades incompatibles o borrar producto utilizado |
| Consultar catálogo | Comprador | sesión y visibilidad autorizadas | Mostrar sin stock; no reservar ni prometer fecha automáticamente |

Numeración anterior (hasta el 28 nov 2026): CU07. Referencias del Sprint 1: CU24.

## CU07 · Gestión de costos

Producto definido. Propietario y Finanzas registran; Administrador y Ventas consultan sin editar.

Costo de referencia por producto y unidad; precio con vigencia. Margen estimado, sin costeo automático por animal. El histórico del pedido no se recalcula.

| Acción | Responsable | Condición | Si no se cumple |
|---|---|---|---|
| Consultar costos y precios | Propietario, Finanzas, Administrador, Ventas | producto accesible | Informar producto inexistente |
| Definir nueva vigencia | Propietario, Finanzas | costo y precio válidos; margen aceptado | Pedir corregir margen, fechas o unidades; conservar vigencia actual |
| Corregir o finalizar vigencia | Propietario, Finanzas | cambio autorizado; sin alterar acuerdos históricos | Rechazar modificación retroactiva de pedidos confirmados |

Numeración anterior (hasta el 28 nov 2026): CU04. Referencias del Sprint 1: CU04.

## CU08 · Gestión de cotizaciones

Sesión válida; comprador consulta solo sus solicitudes.

Cotización y pedido separados. Rechazar no inicia preparación; cambiar lo cotizado requiere nueva aceptación.

| Acción | Responsable | Condición | Si no se cumple |
|---|---|---|---|
| Solicitar o crear cotización | Comprador | cliente identificado; productos activos | Mostrar producto inactivo o cantidad inválida; no crear pedido |
| Preparar y presentar | Ventas / cobranza | precios vigentes; detalles válidos | Conservar borrador y solicitar datos faltantes |
| Aceptar cotización | Comprador | versión presentada y vigente; aceptación verificable | Solicitar nueva cotización si cambió o venció |
| Modificar o rechazar | Comprador | solicitud propia y respuesta identificada | Mantener pendiente cuando no existe respuesta |
| Consultar cotizaciones | Ventas / cobranza | alcance autorizado; comprador solo propias | Denegar consulta de otro comprador |

Numeración anterior (hasta el 28 nov 2026): CU05. Referencias del Sprint 1: CU05, CU25.

## CU09 · Gestionar pedidos

Autenticación; confirmación exige cotización aceptada.

Reservas y pagos se gestionan en sus módulos con referencia al pedido. Cancelar resuelve seña y reservas por acuerdo; no borra dinero.

| Acción | Responsable | Condición | Si no se cumple |
|---|---|---|---|
| Confirmar pedido | Ventas / cobranza | aceptación vigente; fecha y condiciones acordadas | Mantener solicitud pendiente; no generar pedido sin aceptación |
| Consultar pedidos | Comprador | pedido propio; personal según permiso | Denegar información de otro cliente |
| Gestionar cambio o incidencia | Ventas / cobranza | acuerdo con cliente identificado | Mantener pedido bloqueado para despacho mientras no haya acuerdo |
| Cancelar pedido | Ventas / cobranza | cancelación autorizada; efecto de seña definido | Conservar pendiente de acuerdo; no devolver ni retener automáticamente |

Numeración anterior (hasta el 28 nov 2026): CU06. Referencias del Sprint 1: CU06, CU13, CU26.

## CU10 · Gestionar producción

Personal autorizado; producción online. En la web es la sección «Gestión de producción».

La orden produce varios resultados identificados. Cada resultado se vincula a producto/clasificación y lote. Cantidades previstas no son stock. Almacén captura pesajes manualmente; no hay interfaz automática de balanza.

| Acción | Responsable | Condición | Si no se cumple |
|---|---|---|---|
| Gestionar animales y órdenes | Producción | animal identificado; capacidad y fecha viables | Acordar reprogramación, abastecimiento o incidencia; no duplicar orden |
| Registrar control sanitario | Producción | evaluación humana y animal identificado | Corregir datos faltantes; conservar orden pendiente sin habilitar faeneo |
| Registrar faeneo y desposte | Producción | animales aptos; orden habilitada | No continuar si existe rechazo sanitario o producto incompatible |
| Confirmar resultados y pesajes | Almacén | productos/cortes identificados; peso y unidad válidos | Corregir peso, producto o diferencia; conservar resultado pendiente |
| Fabricar derivados | Producción | insumos aptos libres de reservas; fórmula de referencia | Corregir selección o insumos; no iniciar fabricación |
| Finalizar o reprogramar orden | Producción | orden existente y cambio autorizado | Corregir identificación o permisos; no cerrar la orden |

Numeración anterior (hasta el 28 nov 2026): CU08. Referencias del Sprint 1: CU08, CU09, CU10, CU11.

## CU11 · Gestionar inventario

Almacén autenticado; recepción o movimiento físico verificable. En la web es la sección «Gestión de inventario». Producción consulta Pedidos por preparar para planificar el desposte, sin reservar.

Disponible = físico apto menos reservas activas. Cada movimiento y reserva tiene referencia única. La confirmación de producción no es una entrada.

| Acción | Responsable | Condición | Si no se cumple |
|---|---|---|---|
| Consultar existencias y ubicaciones | Almacén | permiso de inventario | Mostrar faltante; no crear stock previsto |
| Recibir productos | Almacén | origen, producto, corte/derivado, lote y cantidades verificadas | Registrar diferencia o custodia bloqueada; recuperar referencia duplicada |
| Reservar o liberar | Almacén | pedido confirmado; existencia apta libre suficiente | Registrar faltante y consultar preparación; no reservar previsiones |
| Registrar salida o consumo | Almacén | salida física autorizada; referencia nueva | Rechazar stock insuficiente o recuperar movimiento ya aplicado |
| Corregir diferencia | Almacén | ajuste autorizado y justificado | No sustituir ni borrar el saldo sin movimiento justificativo |

Numeración anterior (hasta el 28 nov 2026): CU09. Referencias del Sprint 1: CU07, CU12.

## CU12 · Gestionar pagos y cobranza

Personal autorizado; pagos requieren dinero realmente recibido.

Productos y servicios acordados/prestados separados. Deuda independiente de entrega. Facturación externa solo con integración habilitada y respuesta confirmada.

| Acción | Responsable | Condición | Si no se cumple |
|---|---|---|---|
| Registrar seña, cobro o abono | Ventas / cobranza | importe positivo; referencia nueva y dinero recibido | Recuperar duplicado o corregir aplicación; no registrar un pago supuesto |
| Acordar crédito | Ventas / cobranza | autorización e importe/vencimiento acordados | Mantener pendiente si no hay autorización; acordar otra condición |
| Consultar y seguir deuda | Ventas / cobranza | cliente identificado y alcance permitido | Conservar deuda y reprogramar contacto si no recibe abono |
| Corregir registro de pago | Propietario / administración | error comprobado; corrección autorizada | Cancelación de pedido no anula automáticamente el pago |
| Gestionar comprobante fiscal | Ventas / cobranza | integración habilitada; datos de venta válidos | Dejar pendiente/rechazado según respuesta; no simular factura ni duplicar emisión |

Numeración anterior (hasta el 28 nov 2026): CU10. Referencias del Sprint 1: CU14, CU15, CU16, CU17, CU18, CU19.

## CU13 · Gestionar transporte y entregas

Administrador gestiona rutas y transportes. El repartidor (permiso entregas.repartir) atiende solo sus entregas desde la app; Ventas atiende los retiros en el local. Descarga de reparto requiere conexión y sesión.

Solo recepción de entregas asignadas/autorizadas/descargadas admite captura offline. Confirmación central distingue conforme/observada; no modifica deuda.

| Acción | Responsable | Condición | Si no se cumple |
|---|---|---|---|
| Administrar transporte y ruta | Administrador | datos del transportista y vehículo válidos | Reasignar si no está disponible; conservar entregas existentes |
| Preparar retiro o despacho | Administrador; Ventas en retiro en el local | pedido completo; stock apto; pago o crédito habilitado | Mantener pendiente y comunicar faltante, bloqueo o condición de pago |
| Registrar control de frío | Responsable de entrega | conexión; medición y responsable identificados | Informar incidencia; no inferir diagnóstico ni umbral automático |
| Capturar recepción | Responsable de entrega | entrega autorizada; comprador verifica peso y productos | Sin señal conservar PENDIENTE; no declarar cierre central |
| Sincronizar y resolver | Responsable de entrega | conexión y sesión válidas; app abierta | Conservar conflicto para revisión; no sobrescribir ni perder evidencia |
| Cerrar ruta o corregir entrega | Responsable de entrega | resultados centrales registrados; sin envíos pendientes | Mantener ruta abierta si hay capturas por enviar; observación conserva resolución |

Numeración anterior (hasta el 28 nov 2026): CU11. Referencias del Sprint 1: CU20, CU21, CU22.

## CU14 · Gestionar reportes

Usuario autenticado; filtros y alcance autorizados.

Todos acceden según permiso. Comprador solo sus operaciones; costos y resultados generales quedan restringidos. Son consultas: no crean pedidos, stock ni pagos.

| Acción | Responsable | Condición | Si no se cumple |
|---|---|---|---|
| Seleccionar reporte y filtros | Todos | tipo permitido; fechas coherentes | Denegar datos ajenos o filtros incompatibles |
| Consultar resultados | Todos | consulta autorizada | Mostrar sin resultados sin inventar registros |
| Exportar reporte | Todos | misma autorización y filtros de la consulta | Informar error de exportación y permitir reintento |

Numeración anterior (hasta el 28 nov 2026): CU12. Referencias del Sprint 1: consultas y reportes de los módulos existentes.

## CU15 · Consultar auditoría

Propietario (o Superadministrador); solo lectura.

Registro de quién hizo qué y cuándo, con el nombre de la persona. Extiende CU14.

| Acción | Responsable | Condición | Si no se cumple |
|---|---|---|---|
| Consultar auditoría | Propietario | permiso auditoria.consultar | Denegar a los demás perfiles |

Numeración anterior (hasta el 28 nov 2026): CU15.

Las referencias CUxx de documentos anteriores al 29 nov 2026 usan la numeración anterior: deben leerse con la matriz de equivalencias. RF09, RF16 y RF21 quedan fuera de alcance activo. RF11 es condicional; no se fabrica una respuesta fiscal.
