"""Commits de la parte de Sofía: documentos comerciales sin valor fiscal (nota de venta, recibo y estado de cuenta).

Mismo formato que 99_Herramientas/pendientes_sgcp/commits.py: una lista de PR, cada uno con su rama, su versión y sus
commits (mensaje, qué cambia). El mensaje final de cada commit es «<versión> - Sprint 5 - <mensaje>».
Lo leen enunciado.py (el documento) y comprobar.py (el avance).
"""
API, WEB, DOC = "SGCPapi", "SGCPuiweb", "SGCPdocumentacion"

SOFIA = [
    # ------------------------------------------------------------------ 1. lo que quedó de la eliminación
    dict(clave="D-A", repo=DOC, version="v5.3.0", rama="sprint5/p3-documentacion-eliminacion",
         titulo="Eliminación de registros (documentación)", commits=[
        ("Guía de eliminación de registros",
         "`00_Definicion/Eliminacion_de_registros.md`: la tabla de reglas (qué se borra, qué va a la papelera y qué se "
         "rechaza) explicada con un ejemplo por registro, la papelera y la restauración. Las reglas se leen del código "
         "(`Servicios/*.cs`, métodos `Eliminar…`) y de `tests/SGCP.Verificacion/Eliminacion.cs`, no se inventan."),
        ("Evidencias de prueba en la web de la eliminación",
         "`00_Definicion/Evidencias_Pendientes_Sprint5/Sofia/Eliminacion/` con las capturas de la sección 3.2 y un "
         "`LEEME.md` que dice qué muestra cada una. Incluye la fila v5.3.0 en `README.md`."),
    ]),
    # ------------------------------------------------------------------ 2. nota de venta
    dict(clave="D-B", repo=API, version="v5.3.5", rama="sprint5/p3-nota-venta-api", titulo="Nota de venta (API)", commits=[
        ("Nota de venta: entidades NotaVenta y NotaVentaLinea",
         "`Dominio/Entidades/NotaVenta.cs`: `Id`, `Numero` (int), `Codigo` («NV-000001»), `PedidoId`, `ClienteId`, la "
         "copia de los datos del cliente al emitir (`NombreCliente`, `DocumentoCliente`, `DireccionCliente`), `Fecha` "
         "(UTC), `Total`, `EmitidaPorId`, `Anulada`, `MotivoAnulacion`, `AnuladaEn`, `AnuladaPorId` y `Lineas`. "
         "`NotaVentaLinea.cs`: `Id`, `NotaVentaId`, `Orden`, `Cantidad`, `Unidad`, `Concepto`, `PrecioUnitario`, `Subtotal`. "
         "Los datos se **copian**: si mañana cambia el nombre del cliente o un precio, la nota ya emitida no cambia."),
        ("Nota de venta: configuración y DbSet",
         "`Datos/Configuraciones/NotaVentaConfiguration.cs` y `NotaVentaLineaConfiguration.cs`: índices únicos en `Numero` "
         "y en `Codigo`; importes con precisión (12,2) y cantidad (12,3); claves foráneas `Restrict` a `Pedido`, `Cliente` y "
         "`Usuario`. `DbSet<NotaVenta> NotasVenta` y `DbSet<NotaVentaLinea> NotasVentaLineas` en `Datos/SgcpContext.cs`."),
        ("Migración MySQL de las notas de venta",
         "`dotnet ef migrations add NotasVenta --project src/SGCP.Api --context SgcpContext --output-dir Datos/Migraciones`. "
         "Antes: `git pull origin main` y comprobar que no hay otra migración abierta en un PR (ver 2.3)."),
        ("Migración SQL Server de las notas de venta",
         "Lo mismo con `--context SgcpContextSqlServer --output-dir Datos/MigracionesSqlServer`. Después, las dos "
         "comprobaciones `has-pending-model-changes` de 2.4 dicen «No changes»."),
        ("Importe en letras",
         "`Comun/ImporteEnLetras.cs`: `Bolivianos(decimal)` devuelve, en mayúsculas, «CIENTO CATORCE 00/100 BOLIVIANOS». "
         "Reglas de la sección 4.2: «UN» y «VEINTIÚN» antes de BOLIVIANOS, «CIEN» exacto y «CIENTO» con resto, «MIL» sin «UN», "
         "«UN MILLÓN» y «DOS MILLONES», y los centavos siempre como «NN/100». Rechaza negativos con `ArgumentOutOfRangeException`."),
        ("Nota de venta: número correlativo",
         "`Servicios/ServicioNotasVenta.cs`, método privado `SiguienteNumero()`: el mayor `Numero` + 1, dentro de la "
         "`UnidadTrabajo`. Si dos personas emiten a la vez, el índice único rechaza la segunda: reintentar hasta 3 veces. "
         "Una nota anulada **conserva** su número; nunca se reutiliza."),
        ("Nota de venta: emitir",
         "POST `api/v1/pedidos/{pedidoId}/nota-venta` (controlador nuevo `Controllers/NotasVentaController.cs`). Reglas de "
         "la sección 4.3: pedido inexistente → `NO_ENCONTRADO` 404; en la papelera → `Validar.NoEliminado`; cancelado → "
         "`PEDIDO_NO_VIGENTE` (el código que ya usa `ServicioFinanzas`); sin entrega ENTREGADA → `PEDIDO_NO_ENTREGADO` («El pedido PED-001 todavía no se entregó…»); "
         "con nota vigente → `NOTA_YA_EMITIDA` con el código de esa nota. No llama a `ServicioFiscal` ni toca `ComprobanteFiscal`. Responde 201 con la nota. Auditoría "
         "`EMITIR_NOTA_VENTA`. Cada error con `DetalleError` (campo y valor), como dejó Victor en v5.4.6."),
        ("Nota de venta: líneas a partir de los cargos",
         "Una línea por cargo **no anulado** del pedido, en el orden de la sección 4.3: PRODUCTO (cantidad = "
         "`DetallePedido.CantidadConfirmada`, unidad del detalle, concepto = nombre del producto, P. unit. = "
         "`PrecioAcordado`), SERVICIO (cantidad 1, unidad «servicio», concepto del cargo) y AJUSTE (cantidad 1, subtotal "
         "negativo). El subtotal es siempre el `Importe` del cargo. Total = suma de subtotales; si da 0 o menos → `NOTA_SIN_IMPORTE`."),
        ("Nota de venta: consultar",
         "GET `api/v1/pedidos/{pedidoId}/nota-venta` (la vigente; si no hay → `NOTA_NO_EMITIDA` 404) y GET "
         "`api/v1/notas-venta/{id}`. `Contratos/Respuestas/NotaVentaRespuesta`: datos copiados, líneas, `Total`, "
         "`TotalEnLetras`, y `Pagado` y `Saldo` **actuales** del pedido (de `ServicioFinanzas.Saldos`)."),
        ("Nota de venta: listado",
         "GET `api/v1/notas-venta?clienteId=&desde=&hasta=&incluirAnuladas=false&pagina=1&tamanoPagina=20`, lo más "
         "reciente primero. `desde` y `hasta` son días de Bolivia: usar `Comun/HoraBolivia.cs` (de Victor, PR #30), no "
         "`AddHours(-4)` sueltos."),
        ("Nota de venta: anular",
         "POST `api/v1/notas-venta/{id}/anular` con `{ motivo }`: `Validar.Motivo`; ya anulada → `NOTA_ANULADA` 409. "
         "Auditoría `ANULAR_NOTA_VENTA` con el motivo. Después se puede emitir otra para el mismo pedido, con número nuevo. "
         "La nota **no** implementa `IEliminable`: una numeración con huecos sin rastro no sirve; se anula, no se borra."),
        ("Nota de venta: permisos",
         "Emitir y anular: `pagos.administrar`. Consultar, listar y PDF: `saldos.consultar` o el rol ADMINISTRADOR. El "
         "COMPRADOR ve solo las de su cliente (`actor.VerCliente`, como `ConstanciasController`). Cualquier otro → 403 `SIN_PERMISO`."),
        ("PDF de la nota: encabezado",
         "`Servicios/PdfNotaVenta.cs` con PDFsharp (ya está en el proyecto; usar `FuenteReportes` como `PdfReportes`). "
         "Carta vertical, **blanco y negro**. Arriba a la izquierda los datos del negocio: sección nueva `Negocio` en "
         "`appsettings.json` con `Nombre`, `Direccion` y `Telefono` **vacíos** (los llena el propietario; si están vacíos, solo «SGCP · Gestión comercial "
         "porcino», sin inventar datos). A la derecha, en un recuadro: «NOTA DE VENTA», «N.º NV-000001» y la fecha y hora "
         "de Bolivia. Debajo, la leyenda «Documento sin valor fiscal. No reemplaza a la factura.» GET `api/v1/notas-venta/{id}/pdf`."),
        ("PDF de la nota: datos del cliente",
         "Recuadro con «Señor(es):», «NIT/CI:» (o «S/N» si no tiene), «Dirección:», «Pedido:» (PED-…) y «Entregado el:» "
         "(`Recepcion.FechaReal` de la recepción CONFIRMADA y conforme, en hora de Bolivia)."),
        ("PDF de la nota: detalle",
         "Tabla con bordes negros: «Cant.» | «Unidad» | «Concepto» | «P. unit.» | «Subtotal», importes con coma decimal "
         "(«114,00»). Si las líneas no caben, sigue en otra página repitiendo el encabezado de la tabla."),
        ("PDF de la nota: totales",
         "«TOTAL Bs 114,00», «Son: CIENTO CATORCE 00/100 BOLIVIANOS», y «Pagado a la fecha» y «Saldo» actuales."),
        ("PDF de la nota: pie y anulada",
         "Dos líneas de firma, «Entregué conforme» y «Recibí conforme». Si está anulada, el sello «ANULADA» en diagonal "
         "y el motivo. Cabecera `Cache-Control: no-store` y archivo `NotaVenta_NV-000001.pdf`."),
        ("Verificador: importe en letras",
         "Archivo nuevo `tests/SGCP.Verificacion/NotasVenta.cs` (estilo de `ClientesRest.cs`), llamado desde `Program.cs` "
         "después de los módulos que ya existen. Los doce casos de la sección 4.2, uno por línea «OK …»."),
        ("Verificador: emitir, numerar y anular",
         "Con el recorrido de entrega de `Sprints234.cs` (preparar, despachar y `recepciones/sincronizar` conforme, ver la "
         "función `Captura` cerca de la línea 629): antes de entregar → `PEDIDO_NO_ENTREGADO`; al entregar → 201 con "
         "total = suma de cargos; la segunda → `NOTA_YA_EMITIDA`; anular sin motivo → `MOTIVO_REQUERIDO`; anular y volver a "
         "emitir → número siguiente; el listado sin anuladas no muestra la primera."),
        ("Verificador: PDF y permisos",
         "El PDF responde `application/pdf` y empieza con `%PDF-`. Un comprador ve la nota de su cliente y recibe 403 con "
         "otra; un usuario sin `saldos.consultar` recibe 403. Incluye la fila v5.3.5 en `README.md`."),
    ]),
    dict(clave="D-C", repo=WEB, version="v5.3.5", rama="sprint5/p3-nota-venta-web", titulo="Nota de venta (web)", commits=[
        ("Nota de venta: DTO y cliente de la API",
         "`Models/Dtos/NotaVentaDto.cs` (nota y líneas) y en `Services/` los métodos para emitir, consultar, listar, anular "
         "y descargar el PDF (este con `ClienteApiBase.Descargar`, como `ConstanciasController`)."),
        ("Nota de venta: bloque en la ficha del pedido",
         "`Views/Pedidos/Detalle.cshtml`: entregado y sin nota → botón «Emitir nota de venta» (solo con `pagos.administrar`); "
         "con nota → «Ver nota de venta NV-…» y «Descargar PDF»; sin entregar → «La nota de venta se emite al entregar el pedido.»"),
        ("Nota de venta: emitir con confirmación",
         "`Controllers/NotasVentaController.cs`, acción `Emitir`, con `Views/Shared/Confirmacion.cshtml` (sin motivo). "
         "Al terminar: «Se emitió la nota de venta NV-000001.» El rechazo de la API se ve en la misma pantalla."),
        ("Nota de venta: vista para imprimir",
         "`Views/NotasVenta/Detalle.cshtml`: la nota en pantalla con el mismo orden que el PDF, en blanco y negro, y un botón "
         "«Imprimir» (`window.print()`). En `wwwroot/css/site.css`, `@media print` oculta el menú, el encabezado y los botones."),
        ("Nota de venta: descargar PDF", "Acción `Pdf(id)` que devuelve el archivo de la API con su nombre."),
        ("Nota de venta: anular con motivo",
         "Botón «Anular» en el detalle (solo `pagos.administrar`) con `Confirmacion` y `MotivoRequerido = true`. La anulada "
         "se ve con el sello «ANULADA» y su motivo."),
        ("Nota de venta: listado en Cobranza",
         "`Views/NotasVenta/Index.cshtml` y la entrada «Notas de venta» en el grupo COBRANZA del menú (`_Layout.cshtml`). "
         "Filtros por cliente (con el buscador de listas de Sebastián), desde, hasta e «incluir anuladas», con paginación."),
        ("Nota de venta: el comprador ve la suya",
         "En la ficha de su pedido el comprador ve «Ver nota de venta» y «Descargar PDF», sin emitir ni anular."),
        ("Verificador web: nota de venta",
         "`tests/SGCP.Web.Verificacion/Program.cs`: un JSON de ejemplo de la API se lee en `NotaVentaDto` con sus líneas, y "
         "las rutas nuevas existen. Incluye la fila v5.3.5 en `README.md`."),
    ]),
    # ------------------------------------------------------------------ 3. recibo de pago
    dict(clave="D-D", repo=API, version="v5.3.6", rama="sprint5/p3-recibo-pago-api", titulo="Recibo de pago (API)", commits=[
        ("Recibo: respuesta a partir del pago",
         "`Contratos/Respuestas/ReciboRespuesta`: referencia, fecha (Bolivia), medio, importe, importe en letras, tipo (PAGO "
         "o SENA), cliente, quién lo registró y sus aplicaciones (pedido, concepto del cargo e importe aplicado). No hay tabla "
         "nueva: el recibo es otra forma de mostrar un `Pago`."),
        ("Recibo: consultar",
         "GET `api/v1/pagos/{id}/recibo`, con los permisos de la nota de venta (`saldos.consultar`, ADMINISTRADOR o el "
         "comprador de ese cliente). Pago en la papelera → `REGISTRO_ELIMINADO`. Incluye el saldo actual del cliente."),
        ("Recibo: PDF",
         "`Servicios/PdfRecibo.cs`, blanco y negro, media carta arriba: «RECIBO DE PAGO N.º <referencia>», «Recibí de:», "
         "«La suma de: Bs 100,00 (CIEN 00/100 BOLIVIANOS)», «Por concepto de:» con las aplicaciones, «Medio:», la leyenda "
         "«Documento sin valor fiscal.» y la línea de firma. GET `api/v1/pagos/{id}/recibo/pdf`."),
        ("Recibo de seña",
         "Si el pago es de tipo SENA: título «RECIBO DE SEÑA» y «Anticipo del pedido PED-…». Si la seña se devolvió (campos de "
         "devolución de Victor, PR #30), un recuadro con importe, fecha, medio y referencia de la devolución."),
        ("Recibo anulado", "Pago anulado: sello «ANULADO» en diagonal y el motivo de la anulación."),
        ("Verificador: recibo de pago y de seña",
         "En `NotasVenta.cs`: un pago de Bs 100 aplicado a un cargo trae su aplicación y «CIEN 00/100 BOLIVIANOS»; una seña de "
         "Bs 50 dice SENA; un pago anulado sigue dando su recibo, marcado."),
        ("Verificador: recibo, PDF y permisos",
         "PDF `application/pdf` con `%PDF-`; comprador ajeno → 403; pago en la papelera → `REGISTRO_ELIMINADO`. Incluye la "
         "fila v5.3.6 en `README.md`."),
    ]),
    dict(clave="D-E", repo=WEB, version="v5.3.6", rama="sprint5/p3-recibo-pago-web", titulo="Recibo de pago (web)", commits=[
        ("Recibo: DTO y cliente de la API", "`Models/Dtos/ReciboDto.cs` y los métodos para consultarlo y descargar el PDF."),
        ("Recibo: enlace en Cobranza",
         "`Views/Cobranza/Index.cshtml`: en la tabla de pagos, «Recibo» (ver) y «PDF» (descargar) por cada pago."),
        ("Recibo: enlace en Señas", "`Views/Cobranza/Senas.cshtml`: «Recibo de seña» en cada seña."),
        ("Recibo: vista para imprimir",
         "`Views/Recibos/Detalle.cshtml` con el mismo orden del PDF y «Imprimir», reutilizando el `@media print` de D-C."),
        ("Verificador web: recibo",
         "`tests/SGCP.Web.Verificacion/Program.cs`: un JSON de ejemplo se lee en `ReciboDto`. Incluye la fila v5.3.6 en `README.md`."),
    ]),
    # ------------------------------------------------------------------ 4. estado de cuenta
    dict(clave="D-F", repo=API, version="v5.3.7", rama="sprint5/p3-estado-cuenta-api", titulo="Estado de cuenta del cliente (API)", commits=[
        ("Estado de cuenta: movimientos del cliente",
         "`Servicios/ServicioEstadoCuenta.cs` y GET `api/v1/clientes/{id}/estado-cuenta?desde=&hasta=`. Movimientos de la "
         "sección 6.1 en orden de fecha: cargos no anulados al **debe**; pagos y señas no anulados al **haber**; devoluciones de "
         "seña al **debe** en su fecha. Cada línea: fecha, documento (PED-…, NV-… si tiene nota, o la referencia del pago), "
         "concepto, debe, haber y saldo corrido."),
        ("Estado de cuenta: saldo anterior y rango de fechas",
         "Lo anterior a `desde` se resume en una primera línea «Saldo anterior». `desde` y `hasta` son días de Bolivia "
         "(`HoraBolivia`); por defecto, el mes en curso. Rango inválido → `FILTRO_INVALIDO` con `DetalleError` en el campo."),
        ("Estado de cuenta: vencido y días de atraso",
         "Por pedido con saldo: vencimiento (`CondicionPago.Vencimiento`) y días de atraso, con la misma regla del tablero de Victor."),
        ("Estado de cuenta: permisos",
         "`saldos.consultar` o ADMINISTRADOR; el COMPRADOR solo el de su cliente. Cliente en la papelera → `REGISTRO_ELIMINADO`."),
        ("Estado de cuenta: PDF",
         "`Servicios/PdfEstadoCuenta.cs`, blanco y negro: encabezado del negocio, cliente con NIT/CI, periodo, la tabla "
         "«Fecha | Documento | Concepto | Debe | Haber | Saldo», totales, «Saldo a la fecha» en número y en letras, y la "
         "leyenda «Documento sin valor fiscal.» GET `api/v1/clientes/{id}/estado-cuenta/pdf?desde=&hasta=`."),
        ("Estado de cuenta: nota de venta en cada pedido",
         "Si el pedido tiene nota vigente, su línea muestra «PED-001 · NV-000001»."),
        ("Verificador: cifras del estado de cuenta",
         "En `NotasVenta.cs`, con datos conocidos: cargo de Bs 200, pago de Bs 100 y seña de Bs 50 sin aplicar dan saldo 50. "
         "El saldo final es igual al total de `saldos?clienteId=` **menos** las señas vigentes sin aplicar ni devolver; el "
         "verificador lo compara. Con `desde` posterior al cargo, la primera línea es «Saldo anterior» con 200."),
        ("Verificador: estado de cuenta, PDF y permisos",
         "PDF `application/pdf` con `%PDF-`; comprador ajeno → 403. Incluye la fila v5.3.7 en `README.md`."),
    ]),
    dict(clave="D-G", repo=WEB, version="v5.3.7", rama="sprint5/p3-estado-cuenta-web", titulo="Estado de cuenta del cliente (web)", commits=[
        ("Estado de cuenta: DTO y cliente de la API", "`Models/Dtos/EstadoCuentaDto.cs` y los métodos para consultarlo y descargar el PDF."),
        ("Estado de cuenta: pantalla con filtro de fechas",
         "`Views/Cobranza/EstadoCuenta.cshtml`: filtro desde y hasta (días de Bolivia), tabla con saldo corrido, vencidos "
         "resaltados, «Descargar PDF» e «Imprimir». Enlace «Estado de cuenta» en `Cobranza/Index` al elegir un cliente y en la ficha del cliente."),
        ("Estado de cuenta: el comprador ve el suyo",
         "En su resumen de inicio, «Mi estado de cuenta» abre la misma pantalla con su cliente, sin poder elegir otro."),
        ("Estado de cuenta: impresión", "El `@media print` muestra solo el documento, con la tabla completa y sin cortar filas."),
        ("Verificador web: estado de cuenta",
         "`tests/SGCP.Web.Verificacion/Program.cs`: un JSON de ejemplo se lee en `EstadoCuentaDto`. Incluye la fila v5.3.7 en `README.md`."),
    ]),
    # ------------------------------------------------------------------ 5. documentación
    dict(clave="D-H", repo=DOC, version="v5.3.1", rama="sprint5/p3-documentacion-documentos",
         titulo="Documentos comerciales (documentación)", commits=[
        ("Guía de los documentos comerciales",
         "`00_Definicion/Documentos_comerciales.md`: qué es la nota de venta, el recibo y el estado de cuenta, por qué no son "
         "factura (sección 1.1), cómo se numeran y se anulan, y qué perfil ve cada uno."),
        ("DER y diccionario de clases con la nota de venta",
         "`NOTA_VENTA` y `NOTA_VENTA_LINEA` en el DER y en el diccionario de clases, con las herramientas que ya existen "
         "(`99_Herramientas/der_20261117/` y `99_Herramientas/clases_20261119/`; leer su `LEEME.md` antes)."),
        ("Evidencias de prueba en la web de los documentos",
         "`00_Definicion/Evidencias_Pendientes_Sprint5/Sofia/Documentos/` con las capturas de las secciones 4.4, 5.2 y 6.2 "
         "y un `LEEME.md`. Incluye la fila v5.3.1 en `README.md`."),
    ]),
]

def total(prs=SOFIA): return sum(len(p["commits"]) for p in prs)

if __name__ == "__main__":
    for p in SOFIA:
        print(f"{p['clave']} {p['repo']:<18} {p['version']:<7} {len(p['commits']):>2}  {p['titulo']}")
    print("Total:", total(), "commits en", len(SOFIA), "PR")
