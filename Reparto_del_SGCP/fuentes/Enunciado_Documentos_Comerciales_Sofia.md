# Documentos comerciales sin valor fiscal: nota de venta, recibo y estado de cuenta

Parte de Sofía Cuellar Roca en el Sprint 5 del SGCP · 14 de diciembre de 2026

## 1. Para qué es este documento

La eliminación de registros y la papelera (F-A a F-J del enunciado de pendientes del 11 de diciembre) ya están fusionadas en `main`. Para que Sofía tenga una parte propia, este documento le asigna otra funcionalidad completa, que el sistema todavía no tiene: **los documentos que la chanchería entrega a su cliente** al vender y al cobrar. Son tres: la nota de venta del pedido entregado, el recibo de cada pago o seña, y el estado de cuenta del cliente. Se suma lo único que quedó sin hacer del reparto anterior: la documentación de la eliminación (D-A, antes F-K).

### 1.1 Por qué no es una factura

Se pidió primero una factura con NIT, número de autorización, código de control y QR. **No se hace**, por tres razones:

1. Ese formato es el de la dosificación manual. Desde octubre de 2026 la facturación en línea del SIN (SIAT) es obligatoria: una factura válida la firma y la registra el SIN, no la dibuja el sistema.
2. El sistema ya dice, en la ficha del pedido, «Emisión fiscal no habilitada» (`Views/Pedidos/Detalle.cshtml:63`), y `ServicioFiscal` registra la operación sin comprobante porque no hay proveedor fiscal confirmado. Un PDF con aspecto de factura contradice eso.
3. Un documento con código de control o QR inventados parece fiscal sin serlo: puede engañar al cliente.

Por eso los tres documentos dicen arriba «Documento sin valor fiscal», no llevan NIT del emisor, número de autorización, código de control, fecha límite de emisión ni QR, y **no tocan** `ServicioFiscal` ni `ComprobanteFiscal`. Lo que sí resuelven es el problema de fondo del caso: que el cliente reciba por escrito qué se le vendió, cuánto pagó y cuánto debe, en vez de depender del cuaderno.

### 1.2 Qué queda y cuántos commits son

**Tabla 1**

*PR de Sofía en el orden en que se abren*

| PR | Repositorio | Versión | Commits | Contenido |
|---|---|---|---|---|
| D-A | SGCPdocumentacion | v5.3.0 | 2 | Eliminación de registros (documentación) |
| D-B | SGCPapi | v5.3.5 | 20 | Nota de venta (API) |
| D-C | SGCPuiweb | v5.3.5 | 9 | Nota de venta (web) |
| D-D | SGCPapi | v5.3.6 | 7 | Recibo de pago (API) |
| D-E | SGCPuiweb | v5.3.6 | 5 | Recibo de pago (web) |
| D-F | SGCPapi | v5.3.7 | 8 | Estado de cuenta del cliente (API) |
| D-G | SGCPuiweb | v5.3.7 | 5 | Estado de cuenta del cliente (web) |
| D-H | SGCPdocumentacion | v5.3.1 | 3 | Documentos comerciales (documentación) |
| Total |  |  | 59 |  |

Sofía tiene hoy 10 commits en `main`. Con estos 59 llega a **69**. La meta de 118 del enunciado anterior **no se alcanza** con trabajo real: lo que faltaba ya se hizo, y completar la diferencia exigiría commits de relleno, que no se aceptan. Cada commit de las tablas tiene un cambio que se puede revisar y probar.

## 2. Reglas

### 2.1 Las mismas del enunciado anterior

Siguen valiendo las secciones 2.2 a 2.7 de `Reparto_del_SGCP/fuentes/Enunciado_Pendientes_SGCP.md`: rama por PR desde `main` actualizado, mensaje exacto de la tabla, commits con su propio usuario de git y sin `Co-Authored-By`, fusión con merge commit (nunca squash), los comandos de la sección 2.6 antes de cada commit, y la prueba en la web con capturas antes de pedir la revisión. La fila del `README.md` va en el último commit de cada PR, encima de la fila de la versión anterior.

### 2.2 Orden y dependencias

1. **D-A** se puede empezar ya: solo es documentación de lo que está en `main`.
2. **D-B** espera a que se fusione el PR #30 de Victor (errores con detalle, `Comun/HoraBolivia.cs` y devoluciones de señas), porque usa `DetalleError` y `HoraBolivia`. Si se empieza antes, habrá conflictos en `Comun/` y en las migraciones.
3. Cada PR web (D-C, D-E, D-G) se abre cuando su PR de la API ya está fusionado.
4. **D-H** va al final, porque documenta y captura lo que hicieron los anteriores.

### 2.3 La única migración

Solo D-B agrega tablas. Antes de crear la migración: `git pull origin main` y revisar en GitHub si hay otro PR abierto con migraciones (por ejemplo, el de cámaras de Sebastián). Si lo hay, se avisa en el grupo y se fusiona primero uno; el segundo borra su migración y la vuelve a crear sobre `main`. Nunca se editan a mano los archivos `*.Designer.cs` ni el `ModelSnapshot`.

### 2.4 Comprobación

Los comandos son los de la sección 2.6 del enunciado anterior; el verificador debe terminar sin ninguna línea «FALLÓ» y las dos comprobaciones de migraciones deben decir «No changes». Las pruebas nuevas van en `tests/SGCP.Verificacion/NotasVenta.cs`. `comprobar.py` no conoce todavía estos PR: el avance se revisa con la tabla 1 y con `git log`.

### 2.5 Texto para la IA

```
Soy Sofía. Trabajo en el SGCP (repositorios SGCPapi, SGCPuiweb y SGCPdocumentacion).
Lee completo SGCPdocumentacion/Reparto_del_SGCP/fuentes/Enunciado_Documentos_Comerciales_Sofia.md
y las secciones 2.2 a 2.7 de Enunciado_Pendientes_SGCP.md, en la misma carpeta.
Haz un PR por vez, en el orden de la tabla 1, después de git pull origin main.
Para cada commit: haz solo lo que dice su fila; corre los comandos de la sección 2.6 y no sigas si algo falla;
haz el commit con el mensaje exacto de la tabla, con mi usuario de git, sin Co-Authored-By ni menciones a una IA.
Al terminar cada PR: levanta la API y la web, sigue «Probar en la web» de su sección y guía las capturas.
Si algo del documento no coincide con el código, no inventes: detente y dime qué línea no coincide.
```

## 3. Documentación de la eliminación (D-A)

### 3.1 Qué se escribe

Una guía para quien usa el sistema, no para quien lo programa: qué registros se borran del todo, cuáles van a la papelera y cuáles no se pueden eliminar, con el mensaje que ve el usuario en cada caso. Las reglas se copian del código y del verificador (`tests/SGCP.Verificacion/Eliminacion.cs`); si una regla de la guía no tiene comprobación que la respalde, se pregunta antes de escribirla.

### 3.2 Probar en la web

Con `prueba.propietario` (tiene `registros.eliminar`), una captura de cada uno:

1. Eliminar un cliente sin pedidos: «Se eliminó definitivamente.»
2. Eliminar un cliente con pedidos: «Se movió a la papelera porque tiene: …».
3. Intentar eliminar algo con un bloqueo (por ejemplo, un lote con existencia): el mensaje en la misma pantalla.
4. La papelera con el cliente del paso 2, y la restauración con su motivo.
5. Con `prueba.ventas` (sin el permiso) no aparece el botón «Eliminar».

### 3.3 Commits

#### D-A · Eliminación de registros (documentación)

Repositorio **SGCPdocumentacion** · rama `sprint5/p3-documentacion-eliminacion` · versión **v5.3.0** · título del PR: `v5.3.0 - Sprint 5 - Eliminación de registros (documentación)`

**Tabla 2**

*Commits del PR D-A*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 1 | `v5.3.0 - Sprint 5 - Guía de eliminación de registros` | `00_Definicion/Eliminacion_de_registros.md`: la tabla de reglas (qué se borra, qué va a la papelera y qué se rechaza) explicada con un ejemplo por registro, la papelera y la restauración. Las reglas se leen del código (`Servicios/*.cs`, métodos `Eliminar…`) y de `tests/SGCP.Verificacion/Eliminacion.cs`, no se inventan. |
| 2 | `v5.3.0 - Sprint 5 - Evidencias de prueba en la web de la eliminación` | `00_Definicion/Evidencias_Pendientes_Sprint5/Sofia/Eliminacion/` con las capturas de la sección 3.2 y un `LEEME.md` que dice qué muestra cada una. Incluye la fila v5.3.0 en `README.md`. |

## 4. Nota de venta (D-B y D-C)

### 4.1 Qué es y cuándo se emite

Es el papel que acompaña a la mercadería y que el cliente firma: qué cortes y servicios se le vendieron, a qué precio y cuánto queda por pagar. Se emite **una vez por pedido**, cuando su entrega está ENTREGADA, y queda numerada en orden (NV-000001, NV-000002…). Si tiene un error, se **anula** con motivo y se emite otra con el número siguiente: nunca se borra ni se edita, para que no queden huecos sin explicación en la numeración.

Los datos del cliente, los conceptos y los precios se **copian** al emitir. Así la nota dice siempre lo que se entregó ese día, aunque después cambie el nombre del cliente o un precio. Lo único que se calcula al mostrarla es lo pagado y el saldo, porque eso sí cambia con cada pago.

![Figura 1. Maqueta de la nota de venta](../Sprint5/Maqueta_Nota_Venta_SGCP.png)

*Figura 1.* Maqueta de la nota de venta, en blanco y negro y tamaño carta. Generada con `99_Herramientas/documentos_sofia/maqueta_nota_venta.py`; los nombres y los importes son de ejemplo.

### 4.2 Importe en letras

`Comun/ImporteEnLetras.cs` debe dar exactamente estos resultados (son los doce casos del verificador). La parte entera va en palabras y los centavos siempre como «NN/100». Un importe negativo lanza `ArgumentOutOfRangeException`.

**Tabla 3**

*Casos del importe en letras*

| Importe (Bs) | Texto esperado |
|---|---|
| 0,00 | CERO 00/100 BOLIVIANOS |
| 1,00 | UN 00/100 BOLIVIANOS |
| 21,00 | VEINTIÚN 00/100 BOLIVIANOS |
| 100,00 | CIEN 00/100 BOLIVIANOS |
| 101,00 | CIENTO UN 00/100 BOLIVIANOS |
| 114,00 | CIENTO CATORCE 00/100 BOLIVIANOS |
| 215,00 | DOSCIENTOS QUINCE 00/100 BOLIVIANOS |
| 1.000,00 | MIL 00/100 BOLIVIANOS |
| 1.500,50 | MIL QUINIENTOS 50/100 BOLIVIANOS |
| 21.000,00 | VEINTIÚN MIL 00/100 BOLIVIANOS |
| 1.000.000,00 | UN MILLÓN 00/100 BOLIVIANOS |
| 2.500.000,75 | DOS MILLONES QUINIENTOS MIL 75/100 BOLIVIANOS |

### 4.3 Reglas de emisión

**Tabla 4**

*Errores al emitir, consultar y anular*

| Situación | Código | HTTP |
|---|---|---|
| El pedido no existe | `NO_ENCONTRADO` | 404 |
| El pedido está en la papelera | `REGISTRO_ELIMINADO` (`Validar.NoEliminado`) | 409 |
| El pedido está cancelado | `PEDIDO_NO_VIGENTE` | 409 |
| La entrega del pedido no está ENTREGADA | `PEDIDO_NO_ENTREGADO` | 409 |
| El pedido ya tiene una nota sin anular | `NOTA_YA_EMITIDA` (dice el código de esa nota) | 409 |
| La suma de los cargos vigentes es 0 o menos | `NOTA_SIN_IMPORTE` | 409 |
| Se consulta la nota de un pedido que no tiene | `NOTA_NO_EMITIDA` | 404 |
| Se anula sin motivo | `MOTIVO_REQUERIDO` | 400 |
| Se anula una nota ya anulada | `NOTA_ANULADA` | 409 |
| El perfil no tiene permiso o el comprador pide la nota de otro cliente | `SIN_PERMISO` | 403 |

Las líneas salen de los cargos **no anulados** del pedido, en este orden: primero los de tipo PRODUCTO (cantidad confirmada, unidad y precio acordado del detalle del pedido), después los SERVICIO (cantidad 1, unidad «servicio») y al final los AJUSTE (cantidad 1, subtotal negativo, porque son descuentos acordados). El subtotal de cada línea es el `Importe` del cargo, y el total es la suma de los subtotales.

**Tabla 5**

*Permisos de la nota de venta*

| Acción | Quién puede |
|---|---|
| Emitir y anular | `pagos.administrar` |
| Ver, listar y descargar el PDF | `saldos.consultar` o el rol ADMINISTRADOR |
| Ver y descargar la propia | El COMPRADOR, solo las notas de su cliente |

### 4.4 Probar en la web

1. Con `prueba.finanzas`, abrir un pedido que todavía no se entregó: dice «La nota de venta se emite al entregar el pedido.» y no hay botón.
2. Entregar el pedido (preparar, despachar y registrar la recepción conforme) y volver a la ficha: aparece «Emitir nota de venta».
3. Emitirla: «Se emitió la nota de venta NV-000001.» Abrirla y compararla con la figura 1. Comprobar que el total es la suma de los cargos de la ficha.
4. Descargar el PDF y abrirlo: blanco y negro, la leyenda «Documento sin valor fiscal», el importe en letras y las dos firmas.
5. Anularla sin motivo (el mensaje junto al campo) y con motivo: se ve «ANULADA». Emitir otra: sale NV-000002.
6. En «Notas de venta» de Cobranza, filtrar por el cliente, con y sin «incluir anuladas».
7. Con la cuenta del comprador de ese cliente: ve la nota y el PDF, pero no los botones de emitir ni anular.
8. Con `prueba.produccion`: no ve el bloque y, si entra por la dirección, llega a «Sin permiso».

### 4.5 Commits

#### D-B · Nota de venta (API)

Repositorio **SGCPapi** · rama `sprint5/p3-nota-venta-api` · versión **v5.3.5** · título del PR: `v5.3.5 - Sprint 5 - Nota de venta (API)`

**Tabla 6**

*Commits del PR D-B*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 1 | `v5.3.5 - Sprint 5 - Nota de venta: entidades NotaVenta y NotaVentaLinea` | `Dominio/Entidades/NotaVenta.cs`: `Id`, `Numero` (int), `Codigo` («NV-000001»), `PedidoId`, `ClienteId`, la copia de los datos del cliente al emitir (`NombreCliente`, `DocumentoCliente`, `DireccionCliente`), `Fecha` (UTC), `Total`, `EmitidaPorId`, `Anulada`, `MotivoAnulacion`, `AnuladaEn`, `AnuladaPorId` y `Lineas`. `NotaVentaLinea.cs`: `Id`, `NotaVentaId`, `Orden`, `Cantidad`, `Unidad`, `Concepto`, `PrecioUnitario`, `Subtotal`. Los datos se **copian**: si mañana cambia el nombre del cliente o un precio, la nota ya emitida no cambia. |
| 2 | `v5.3.5 - Sprint 5 - Nota de venta: configuración y DbSet` | `Datos/Configuraciones/NotaVentaConfiguration.cs` y `NotaVentaLineaConfiguration.cs`: índices únicos en `Numero` y en `Codigo`; importes con precisión (12,2) y cantidad (12,3); claves foráneas `Restrict` a `Pedido`, `Cliente` y `Usuario`. `DbSet<NotaVenta> NotasVenta` y `DbSet<NotaVentaLinea> NotasVentaLineas` en `Datos/SgcpContext.cs`. |
| 3 | `v5.3.5 - Sprint 5 - Migración MySQL de las notas de venta` | `dotnet ef migrations add NotasVenta --project src/SGCP.Api --context SgcpContext --output-dir Datos/Migraciones`. Antes: `git pull origin main` y comprobar que no hay otra migración abierta en un PR (ver 2.3). |
| 4 | `v5.3.5 - Sprint 5 - Migración SQL Server de las notas de venta` | Lo mismo con `--context SgcpContextSqlServer --output-dir Datos/MigracionesSqlServer`. Después, las dos comprobaciones `has-pending-model-changes` de 2.4 dicen «No changes». |
| 5 | `v5.3.5 - Sprint 5 - Importe en letras` | `Comun/ImporteEnLetras.cs`: `Bolivianos(decimal)` devuelve, en mayúsculas, «CIENTO CATORCE 00/100 BOLIVIANOS». Reglas de la sección 4.2: «UN» y «VEINTIÚN» antes de BOLIVIANOS, «CIEN» exacto y «CIENTO» con resto, «MIL» sin «UN», «UN MILLÓN» y «DOS MILLONES», y los centavos siempre como «NN/100». Rechaza negativos con `ArgumentOutOfRangeException`. |
| 6 | `v5.3.5 - Sprint 5 - Nota de venta: número correlativo` | `Servicios/ServicioNotasVenta.cs`, método privado `SiguienteNumero()`: el mayor `Numero` + 1, dentro de la `UnidadTrabajo`. Si dos personas emiten a la vez, el índice único rechaza la segunda: reintentar hasta 3 veces. Una nota anulada **conserva** su número; nunca se reutiliza. |
| 7 | `v5.3.5 - Sprint 5 - Nota de venta: emitir` | POST `api/v1/pedidos/{pedidoId}/nota-venta` (controlador nuevo `Controllers/NotasVentaController.cs`). Reglas de la sección 4.3: pedido inexistente → `NO_ENCONTRADO` 404; en la papelera → `Validar.NoEliminado`; cancelado → `PEDIDO_NO_VIGENTE` (el código que ya usa `ServicioFinanzas`); sin entrega ENTREGADA → `PEDIDO_NO_ENTREGADO` («El pedido PED-001 todavía no se entregó…»); con nota vigente → `NOTA_YA_EMITIDA` con el código de esa nota. No llama a `ServicioFiscal` ni toca `ComprobanteFiscal`. Responde 201 con la nota. Auditoría `EMITIR_NOTA_VENTA`. Cada error con `DetalleError` (campo y valor), como dejó Victor en v5.4.6. |
| 8 | `v5.3.5 - Sprint 5 - Nota de venta: líneas a partir de los cargos` | Una línea por cargo **no anulado** del pedido, en el orden de la sección 4.3: PRODUCTO (cantidad = `DetallePedido.CantidadConfirmada`, unidad del detalle, concepto = nombre del producto, P. unit. = `PrecioAcordado`), SERVICIO (cantidad 1, unidad «servicio», concepto del cargo) y AJUSTE (cantidad 1, subtotal negativo). El subtotal es siempre el `Importe` del cargo. Total = suma de subtotales; si da 0 o menos → `NOTA_SIN_IMPORTE`. |
| 9 | `v5.3.5 - Sprint 5 - Nota de venta: consultar` | GET `api/v1/pedidos/{pedidoId}/nota-venta` (la vigente; si no hay → `NOTA_NO_EMITIDA` 404) y GET `api/v1/notas-venta/{id}`. `Contratos/Respuestas/NotaVentaRespuesta`: datos copiados, líneas, `Total`, `TotalEnLetras`, y `Pagado` y `Saldo` **actuales** del pedido (de `ServicioFinanzas.Saldos`). |
| 10 | `v5.3.5 - Sprint 5 - Nota de venta: listado` | GET `api/v1/notas-venta?clienteId=&desde=&hasta=&incluirAnuladas=false&pagina=1&tamanoPagina=20`, lo más reciente primero. `desde` y `hasta` son días de Bolivia: usar `Comun/HoraBolivia.cs` (de Victor, PR #30), no `AddHours(-4)` sueltos. |
| 11 | `v5.3.5 - Sprint 5 - Nota de venta: anular` | POST `api/v1/notas-venta/{id}/anular` con `{ motivo }`: `Validar.Motivo`; ya anulada → `NOTA_ANULADA` 409. Auditoría `ANULAR_NOTA_VENTA` con el motivo. Después se puede emitir otra para el mismo pedido, con número nuevo. La nota **no** implementa `IEliminable`: una numeración con huecos sin rastro no sirve; se anula, no se borra. |
| 12 | `v5.3.5 - Sprint 5 - Nota de venta: permisos` | Emitir y anular: `pagos.administrar`. Consultar, listar y PDF: `saldos.consultar` o el rol ADMINISTRADOR. El COMPRADOR ve solo las de su cliente (`actor.VerCliente`, como `ConstanciasController`). Cualquier otro → 403 `SIN_PERMISO`. |
| 13 | `v5.3.5 - Sprint 5 - PDF de la nota: encabezado` | `Servicios/PdfNotaVenta.cs` con PDFsharp (ya está en el proyecto; usar `FuenteReportes` como `PdfReportes`). Carta vertical, **blanco y negro**. Arriba a la izquierda los datos del negocio: sección nueva `Negocio` en `appsettings.json` con `Nombre`, `Direccion` y `Telefono` **vacíos** (los llena el propietario; si están vacíos, solo «SGCP · Gestión comercial porcino», sin inventar datos). A la derecha, en un recuadro: «NOTA DE VENTA», «N.º NV-000001» y la fecha y hora de Bolivia. Debajo, la leyenda «Documento sin valor fiscal. No reemplaza a la factura.» GET `api/v1/notas-venta/{id}/pdf`. |
| 14 | `v5.3.5 - Sprint 5 - PDF de la nota: datos del cliente` | Recuadro con «Señor(es):», «NIT/CI:» (o «S/N» si no tiene), «Dirección:», «Pedido:» (PED-…) y «Entregado el:» (`Recepcion.FechaReal` de la recepción CONFIRMADA y conforme, en hora de Bolivia). |
| 15 | `v5.3.5 - Sprint 5 - PDF de la nota: detalle` | Tabla con bordes negros: «Cant.» \| «Unidad» \| «Concepto» \| «P. unit.» \| «Subtotal», importes con coma decimal («114,00»). Si las líneas no caben, sigue en otra página repitiendo el encabezado de la tabla. |
| 16 | `v5.3.5 - Sprint 5 - PDF de la nota: totales` | «TOTAL Bs 114,00», «Son: CIENTO CATORCE 00/100 BOLIVIANOS», y «Pagado a la fecha» y «Saldo» actuales. |
| 17 | `v5.3.5 - Sprint 5 - PDF de la nota: pie y anulada` | Dos líneas de firma, «Entregué conforme» y «Recibí conforme». Si está anulada, el sello «ANULADA» en diagonal y el motivo. Cabecera `Cache-Control: no-store` y archivo `NotaVenta_NV-000001.pdf`. |
| 18 | `v5.3.5 - Sprint 5 - Verificador: importe en letras` | Archivo nuevo `tests/SGCP.Verificacion/NotasVenta.cs` (estilo de `ClientesRest.cs`), llamado desde `Program.cs` después de los módulos que ya existen. Los doce casos de la sección 4.2, uno por línea «OK …». |
| 19 | `v5.3.5 - Sprint 5 - Verificador: emitir, numerar y anular` | Con el recorrido de entrega de `Sprints234.cs` (preparar, despachar y `recepciones/sincronizar` conforme, ver la función `Captura` cerca de la línea 629): antes de entregar → `PEDIDO_NO_ENTREGADO`; al entregar → 201 con total = suma de cargos; la segunda → `NOTA_YA_EMITIDA`; anular sin motivo → `MOTIVO_REQUERIDO`; anular y volver a emitir → número siguiente; el listado sin anuladas no muestra la primera. |
| 20 | `v5.3.5 - Sprint 5 - Verificador: PDF y permisos` | El PDF responde `application/pdf` y empieza con `%PDF-`. Un comprador ve la nota de su cliente y recibe 403 con otra; un usuario sin `saldos.consultar` recibe 403. Incluye la fila v5.3.5 en `README.md`. |

#### D-C · Nota de venta (web)

Repositorio **SGCPuiweb** · rama `sprint5/p3-nota-venta-web` · versión **v5.3.5** · título del PR: `v5.3.5 - Sprint 5 - Nota de venta (web)`

**Tabla 7**

*Commits del PR D-C*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 1 | `v5.3.5 - Sprint 5 - Nota de venta: DTO y cliente de la API` | `Models/Dtos/NotaVentaDto.cs` (nota y líneas) y en `Services/` los métodos para emitir, consultar, listar, anular y descargar el PDF (este con `ClienteApiBase.Descargar`, como `ConstanciasController`). |
| 2 | `v5.3.5 - Sprint 5 - Nota de venta: bloque en la ficha del pedido` | `Views/Pedidos/Detalle.cshtml`: entregado y sin nota → botón «Emitir nota de venta» (solo con `pagos.administrar`); con nota → «Ver nota de venta NV-…» y «Descargar PDF»; sin entregar → «La nota de venta se emite al entregar el pedido.» |
| 3 | `v5.3.5 - Sprint 5 - Nota de venta: emitir con confirmación` | `Controllers/NotasVentaController.cs`, acción `Emitir`, con `Views/Shared/Confirmacion.cshtml` (sin motivo). Al terminar: «Se emitió la nota de venta NV-000001.» El rechazo de la API se ve en la misma pantalla. |
| 4 | `v5.3.5 - Sprint 5 - Nota de venta: vista para imprimir` | `Views/NotasVenta/Detalle.cshtml`: la nota en pantalla con el mismo orden que el PDF, en blanco y negro, y un botón «Imprimir» (`window.print()`). En `wwwroot/css/site.css`, `@media print` oculta el menú, el encabezado y los botones. |
| 5 | `v5.3.5 - Sprint 5 - Nota de venta: descargar PDF` | Acción `Pdf(id)` que devuelve el archivo de la API con su nombre. |
| 6 | `v5.3.5 - Sprint 5 - Nota de venta: anular con motivo` | Botón «Anular» en el detalle (solo `pagos.administrar`) con `Confirmacion` y `MotivoRequerido = true`. La anulada se ve con el sello «ANULADA» y su motivo. |
| 7 | `v5.3.5 - Sprint 5 - Nota de venta: listado en Cobranza` | `Views/NotasVenta/Index.cshtml` y la entrada «Notas de venta» en el grupo COBRANZA del menú (`_Layout.cshtml`). Filtros por cliente (con el buscador de listas de Sebastián), desde, hasta e «incluir anuladas», con paginación. |
| 8 | `v5.3.5 - Sprint 5 - Nota de venta: el comprador ve la suya` | En la ficha de su pedido el comprador ve «Ver nota de venta» y «Descargar PDF», sin emitir ni anular. |
| 9 | `v5.3.5 - Sprint 5 - Verificador web: nota de venta` | `tests/SGCP.Web.Verificacion/Program.cs`: un JSON de ejemplo de la API se lee en `NotaVentaDto` con sus líneas, y las rutas nuevas existen. Incluye la fila v5.3.5 en `README.md`. |

## 5. Recibo de pago (D-D y D-E)

### 5.1 Qué es

Es la constancia de que la chanchería recibió un pago o una seña. No necesita tabla nueva: se arma con el `Pago` que ya existe (referencia, fecha, medio e importe) y sus aplicaciones a los cargos. Usa el mismo importe en letras de la sección 4.2 y la misma leyenda «Documento sin valor fiscal». Una seña (pago de tipo SENA) sale como «RECIBO DE SEÑA»; si se devolvió, muestra la devolución con los campos que agregó Victor en el PR #30 (`ImporteDevuelto`, `FechaDevolucion`, `MedioDevolucion` y `ReferenciaDevolucion` de `Sena`). Un pago anulado sigue teniendo recibo, con el sello «ANULADO».

### 5.2 Probar en la web

1. En Cobranza, registrar un pago de Bs 100 aplicado a un pedido y abrir «Recibo»: «CIEN 00/100 BOLIVIANOS» y el pedido al que se aplicó.
2. Descargar el PDF del mismo pago.
3. En Señas, abrir el recibo de una seña: título «RECIBO DE SEÑA».
4. Anular un pago y abrir su recibo: sello «ANULADO» y el motivo.
5. Con la cuenta del comprador de otro cliente, entrar por la dirección del recibo: «Sin permiso».

### 5.3 Commits

#### D-D · Recibo de pago (API)

Repositorio **SGCPapi** · rama `sprint5/p3-recibo-pago-api` · versión **v5.3.6** · título del PR: `v5.3.6 - Sprint 5 - Recibo de pago (API)`

**Tabla 8**

*Commits del PR D-D*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 1 | `v5.3.6 - Sprint 5 - Recibo: respuesta a partir del pago` | `Contratos/Respuestas/ReciboRespuesta`: referencia, fecha (Bolivia), medio, importe, importe en letras, tipo (PAGO o SENA), cliente, quién lo registró y sus aplicaciones (pedido, concepto del cargo e importe aplicado). No hay tabla nueva: el recibo es otra forma de mostrar un `Pago`. |
| 2 | `v5.3.6 - Sprint 5 - Recibo: consultar` | GET `api/v1/pagos/{id}/recibo`, con los permisos de la nota de venta (`saldos.consultar`, ADMINISTRADOR o el comprador de ese cliente). Pago en la papelera → `REGISTRO_ELIMINADO`. Incluye el saldo actual del cliente. |
| 3 | `v5.3.6 - Sprint 5 - Recibo: PDF` | `Servicios/PdfRecibo.cs`, blanco y negro, media carta arriba: «RECIBO DE PAGO N.º <referencia>», «Recibí de:», «La suma de: Bs 100,00 (CIEN 00/100 BOLIVIANOS)», «Por concepto de:» con las aplicaciones, «Medio:», la leyenda «Documento sin valor fiscal.» y la línea de firma. GET `api/v1/pagos/{id}/recibo/pdf`. |
| 4 | `v5.3.6 - Sprint 5 - Recibo de seña` | Si el pago es de tipo SENA: título «RECIBO DE SEÑA» y «Anticipo del pedido PED-…». Si la seña se devolvió (campos de devolución de Victor, PR #30), un recuadro con importe, fecha, medio y referencia de la devolución. |
| 5 | `v5.3.6 - Sprint 5 - Recibo anulado` | Pago anulado: sello «ANULADO» en diagonal y el motivo de la anulación. |
| 6 | `v5.3.6 - Sprint 5 - Verificador: recibo de pago y de seña` | En `NotasVenta.cs`: un pago de Bs 100 aplicado a un cargo trae su aplicación y «CIEN 00/100 BOLIVIANOS»; una seña de Bs 50 dice SENA; un pago anulado sigue dando su recibo, marcado. |
| 7 | `v5.3.6 - Sprint 5 - Verificador: recibo, PDF y permisos` | PDF `application/pdf` con `%PDF-`; comprador ajeno → 403; pago en la papelera → `REGISTRO_ELIMINADO`. Incluye la fila v5.3.6 en `README.md`. |

#### D-E · Recibo de pago (web)

Repositorio **SGCPuiweb** · rama `sprint5/p3-recibo-pago-web` · versión **v5.3.6** · título del PR: `v5.3.6 - Sprint 5 - Recibo de pago (web)`

**Tabla 9**

*Commits del PR D-E*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 1 | `v5.3.6 - Sprint 5 - Recibo: DTO y cliente de la API` | `Models/Dtos/ReciboDto.cs` y los métodos para consultarlo y descargar el PDF. |
| 2 | `v5.3.6 - Sprint 5 - Recibo: enlace en Cobranza` | `Views/Cobranza/Index.cshtml`: en la tabla de pagos, «Recibo» (ver) y «PDF» (descargar) por cada pago. |
| 3 | `v5.3.6 - Sprint 5 - Recibo: enlace en Señas` | `Views/Cobranza/Senas.cshtml`: «Recibo de seña» en cada seña. |
| 4 | `v5.3.6 - Sprint 5 - Recibo: vista para imprimir` | `Views/Recibos/Detalle.cshtml` con el mismo orden del PDF y «Imprimir», reutilizando el `@media print` de D-C. |
| 5 | `v5.3.6 - Sprint 5 - Verificador web: recibo` | `tests/SGCP.Web.Verificacion/Program.cs`: un JSON de ejemplo se lee en `ReciboDto`. Incluye la fila v5.3.6 en `README.md`. |

## 6. Estado de cuenta del cliente (D-F y D-G)

### 6.1 Movimientos

Es lo que hoy solo se sabe cuando el cliente lo reconoce: todo lo que se le cargó y todo lo que pagó, con el saldo después de cada movimiento. Cada línea tiene fecha (hora de Bolivia), documento, concepto, debe, haber y saldo corrido.

**Tabla 10**

*Qué entra en el estado de cuenta*

| Movimiento | Columna | Documento que se muestra |
|---|---|---|
| Cargo no anulado de un pedido (producto, servicio o ajuste) | Debe (el ajuste, negativo) | PED-… y, si tiene nota vigente, «PED-… · NV-…» |
| Pago no anulado | Haber | La referencia del pago |
| Seña no anulada | Haber | La referencia de la seña |
| Devolución de una seña | Debe, en la fecha de la devolución | La referencia de la devolución |
| Todo lo anterior a «desde» | Una sola línea «Saldo anterior» | — |

Los cargos, pagos y señas anulados o en la papelera no entran. Por cada pedido con saldo se muestra su vencimiento (`CondicionPago.Vencimiento`) y los días de atraso, con la misma regla del tablero de Victor. El ejemplo del verificador: un cargo de Bs 200, un pago de Bs 100 y una seña de Bs 50 sin aplicar dejan un saldo de Bs 50.

### 6.2 Probar en la web

1. En Cobranza, elegir un cliente con pedidos y pagos y abrir «Estado de cuenta»: el saldo final coincide con lo que muestra Cobranza para ese cliente, menos sus señas sin aplicar.
2. Cambiar «desde» a una fecha posterior al primer cargo: aparece «Saldo anterior» y el saldo final no cambia.
3. Descargar el PDF e imprimir la pantalla (vista previa de impresión del navegador): sin menú ni botones.
4. Con la cuenta del comprador: «Mi estado de cuenta» muestra solo su cliente y no deja elegir otro.

### 6.3 Commits

#### D-F · Estado de cuenta del cliente (API)

Repositorio **SGCPapi** · rama `sprint5/p3-estado-cuenta-api` · versión **v5.3.7** · título del PR: `v5.3.7 - Sprint 5 - Estado de cuenta del cliente (API)`

**Tabla 11**

*Commits del PR D-F*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 1 | `v5.3.7 - Sprint 5 - Estado de cuenta: movimientos del cliente` | `Servicios/ServicioEstadoCuenta.cs` y GET `api/v1/clientes/{id}/estado-cuenta?desde=&hasta=`. Movimientos de la sección 6.1 en orden de fecha: cargos no anulados al **debe**; pagos y señas no anulados al **haber**; devoluciones de seña al **debe** en su fecha. Cada línea: fecha, documento (PED-…, NV-… si tiene nota, o la referencia del pago), concepto, debe, haber y saldo corrido. |
| 2 | `v5.3.7 - Sprint 5 - Estado de cuenta: saldo anterior y rango de fechas` | Lo anterior a `desde` se resume en una primera línea «Saldo anterior». `desde` y `hasta` son días de Bolivia (`HoraBolivia`); por defecto, el mes en curso. Rango inválido → `FILTRO_INVALIDO` con `DetalleError` en el campo. |
| 3 | `v5.3.7 - Sprint 5 - Estado de cuenta: vencido y días de atraso` | Por pedido con saldo: vencimiento (`CondicionPago.Vencimiento`) y días de atraso, con la misma regla del tablero de Victor. |
| 4 | `v5.3.7 - Sprint 5 - Estado de cuenta: permisos` | `saldos.consultar` o ADMINISTRADOR; el COMPRADOR solo el de su cliente. Cliente en la papelera → `REGISTRO_ELIMINADO`. |
| 5 | `v5.3.7 - Sprint 5 - Estado de cuenta: PDF` | `Servicios/PdfEstadoCuenta.cs`, blanco y negro: encabezado del negocio, cliente con NIT/CI, periodo, la tabla «Fecha \| Documento \| Concepto \| Debe \| Haber \| Saldo», totales, «Saldo a la fecha» en número y en letras, y la leyenda «Documento sin valor fiscal.» GET `api/v1/clientes/{id}/estado-cuenta/pdf?desde=&hasta=`. |
| 6 | `v5.3.7 - Sprint 5 - Estado de cuenta: nota de venta en cada pedido` | Si el pedido tiene nota vigente, su línea muestra «PED-001 · NV-000001». |
| 7 | `v5.3.7 - Sprint 5 - Verificador: cifras del estado de cuenta` | En `NotasVenta.cs`, con datos conocidos: cargo de Bs 200, pago de Bs 100 y seña de Bs 50 sin aplicar dan saldo 50. El saldo final es igual al total de `saldos?clienteId=` **menos** las señas vigentes sin aplicar ni devolver; el verificador lo compara. Con `desde` posterior al cargo, la primera línea es «Saldo anterior» con 200. |
| 8 | `v5.3.7 - Sprint 5 - Verificador: estado de cuenta, PDF y permisos` | PDF `application/pdf` con `%PDF-`; comprador ajeno → 403. Incluye la fila v5.3.7 en `README.md`. |

#### D-G · Estado de cuenta del cliente (web)

Repositorio **SGCPuiweb** · rama `sprint5/p3-estado-cuenta-web` · versión **v5.3.7** · título del PR: `v5.3.7 - Sprint 5 - Estado de cuenta del cliente (web)`

**Tabla 12**

*Commits del PR D-G*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 1 | `v5.3.7 - Sprint 5 - Estado de cuenta: DTO y cliente de la API` | `Models/Dtos/EstadoCuentaDto.cs` y los métodos para consultarlo y descargar el PDF. |
| 2 | `v5.3.7 - Sprint 5 - Estado de cuenta: pantalla con filtro de fechas` | `Views/Cobranza/EstadoCuenta.cshtml`: filtro desde y hasta (días de Bolivia), tabla con saldo corrido, vencidos resaltados, «Descargar PDF» e «Imprimir». Enlace «Estado de cuenta» en `Cobranza/Index` al elegir un cliente y en la ficha del cliente. |
| 3 | `v5.3.7 - Sprint 5 - Estado de cuenta: el comprador ve el suyo` | En su resumen de inicio, «Mi estado de cuenta» abre la misma pantalla con su cliente, sin poder elegir otro. |
| 4 | `v5.3.7 - Sprint 5 - Estado de cuenta: impresión` | El `@media print` muestra solo el documento, con la tabla completa y sin cortar filas. |
| 5 | `v5.3.7 - Sprint 5 - Verificador web: estado de cuenta` | `tests/SGCP.Web.Verificacion/Program.cs`: un JSON de ejemplo se lee en `EstadoCuentaDto`. Incluye la fila v5.3.7 en `README.md`. |

## 7. Documentación final (D-H)

#### D-H · Documentos comerciales (documentación)

Repositorio **SGCPdocumentacion** · rama `sprint5/p3-documentacion-documentos` · versión **v5.3.1** · título del PR: `v5.3.1 - Sprint 5 - Documentos comerciales (documentación)`

**Tabla 13**

*Commits del PR D-H*

| N.º | Mensaje del commit | Qué cambia |
|---|---|---|
| 1 | `v5.3.1 - Sprint 5 - Guía de los documentos comerciales` | `00_Definicion/Documentos_comerciales.md`: qué es la nota de venta, el recibo y el estado de cuenta, por qué no son factura (sección 1.1), cómo se numeran y se anulan, y qué perfil ve cada uno. |
| 2 | `v5.3.1 - Sprint 5 - DER y diccionario de clases con la nota de venta` | `NOTA_VENTA` y `NOTA_VENTA_LINEA` en el DER y en el diccionario de clases, con las herramientas que ya existen (`99_Herramientas/der_20261117/` y `99_Herramientas/clases_20261119/`; leer su `LEEME.md` antes). |
| 3 | `v5.3.1 - Sprint 5 - Evidencias de prueba en la web de los documentos` | `00_Definicion/Evidencias_Pendientes_Sprint5/Sofia/Documentos/` con las capturas de las secciones 4.4, 5.2 y 6.2 y un `LEEME.md`. Incluye la fila v5.3.1 en `README.md`. |

## 8. Cómo se cierra

La parte de Sofía está terminada cuando:

1. Los 8 PR de la tabla 1 están fusionados en `main` con merge commit, cada uno con la revisión de otro integrante.
2. Sobre `main`, la compilación no tiene errores, el verificador de la API no tiene ninguna línea «FALLÓ», el de la web tampoco, y las dos comprobaciones de migraciones dicen «No changes».
3. Las carpetas `00_Definicion/Evidencias_Pendientes_Sprint5/Sofia/Eliminacion/` y `.../Sofia/Documentos/` tienen las capturas de las secciones 3.2, 4.4, 5.2 y 6.2, con su `LEEME.md`.
4. Sofía tiene 69 commits en `main` (sin contar fusiones), todos con su usuario y sin `Co-Authored-By`.

Si algo de este documento no coincide con el código, se avisa en el grupo con la línea exacta **antes** de inventar otra solución.
