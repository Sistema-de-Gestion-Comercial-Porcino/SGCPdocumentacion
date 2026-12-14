"""Genera el enunciado de la parte de Sofía (documentos comerciales sin valor fiscal) en Markdown y en Word.

Uso: python3 enunciado.py <salida.md> [<salida.docx>]
El Word se arma con ../pendientes_sgcp/md_a_docx.py, con la portada de este documento.
"""
import sys
from pathlib import Path
from commits import SOFIA, total

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "pendientes_sgcp"))

ACTUAL = 10   # commits de Sofía en origin/main el 14-12-2026, sin contar fusiones (misma regla del Excel)

tablas = [0]
def tabla(titulo, cabecera, filas):
    tablas[0] += 1
    out = [f"**Tabla {tablas[0]}**", "", f"*{titulo}*", "", "| " + " | ".join(cabecera) + " |", "|" + "---|" * len(cabecera)]
    out += ["| " + " | ".join(str(c).replace("|", "\\|") for c in f) + " |" for f in filas]
    return "\n".join(out) + "\n"

def pr(clave): return next(p for p in SOFIA if p["clave"] == clave)

def commits_de(*claves):
    md = []
    for c in claves:
        p = pr(c)
        md.append(f"#### {p['clave']} · {p['titulo']}\n")
        md.append(f"Repositorio **{p['repo']}** · rama `{p['rama']}` · versión **{p['version']}** · título del PR: "
                  f"`{p['version']} - Sprint 5 - {p['titulo']}`\n")
        filas = [(n, f"`{p['version']} - Sprint 5 - {m}`", d) for n, (m, d) in enumerate(p["commits"], 1)]
        md.append(tabla(f"Commits del PR {p['clave']}", ["N.º", "Mensaje del commit", "Qué cambia"], filas))
    return "\n".join(md)

LETRAS = [
    ("0,00", "CERO 00/100 BOLIVIANOS"), ("1,00", "UN 00/100 BOLIVIANOS"), ("21,00", "VEINTIÚN 00/100 BOLIVIANOS"),
    ("100,00", "CIEN 00/100 BOLIVIANOS"), ("101,00", "CIENTO UN 00/100 BOLIVIANOS"),
    ("114,00", "CIENTO CATORCE 00/100 BOLIVIANOS"), ("215,00", "DOSCIENTOS QUINCE 00/100 BOLIVIANOS"),
    ("1.000,00", "MIL 00/100 BOLIVIANOS"), ("1.500,50", "MIL QUINIENTOS 50/100 BOLIVIANOS"),
    ("21.000,00", "VEINTIÚN MIL 00/100 BOLIVIANOS"), ("1.000.000,00", "UN MILLÓN 00/100 BOLIVIANOS"),
    ("2.500.000,75", "DOS MILLONES QUINIENTOS MIL 75/100 BOLIVIANOS"),
]

def documento():
    md = []
    a = md.append
    a("# Documentos comerciales sin valor fiscal: nota de venta, recibo y estado de cuenta\n")
    a("Parte de Sofía Cuellar Roca en el Sprint 5 del SGCP · 14 de diciembre de 2026\n")

    # ------------------------------------------------------------------ 1
    a("## 1. Para qué es este documento\n")
    a("La eliminación de registros y la papelera (F-A a F-J del enunciado de pendientes del 11 de diciembre) ya están "
      "fusionadas en `main`. Para que Sofía tenga una parte propia, este documento le asigna otra funcionalidad completa, "
      "que el sistema todavía no tiene: **los documentos que la chanchería entrega a su cliente** al vender y al cobrar. "
      "Son tres: la nota de venta del pedido entregado, el recibo de cada pago o seña, y el estado de cuenta del cliente. "
      "Se suma lo único que quedó sin hacer del reparto anterior: la documentación de la eliminación (D-A, antes F-K).\n")
    a("### 1.1 Por qué no es una factura\n")
    a("Se pidió primero una factura con NIT, número de autorización, código de control y QR. **No se hace**, por tres razones:\n")
    a("1. Ese formato es el de la dosificación manual. Desde octubre de 2026 la facturación en línea del SIN (SIAT) es "
      "obligatoria: una factura válida la firma y la registra el SIN, no la dibuja el sistema.")
    a("2. El sistema ya dice, en la ficha del pedido, «Emisión fiscal no habilitada» (`Views/Pedidos/Detalle.cshtml:63`), y "
      "`ServicioFiscal` registra la operación sin comprobante porque no hay proveedor fiscal confirmado. Un PDF con aspecto de "
      "factura contradice eso.")
    a("3. Un documento con código de control o QR inventados parece fiscal sin serlo: puede engañar al cliente.\n")
    a("Por eso los tres documentos dicen arriba «Documento sin valor fiscal», no llevan NIT del emisor, número de "
      "autorización, código de control, fecha límite de emisión ni QR, y **no tocan** `ServicioFiscal` ni `ComprobanteFiscal`. "
      "Lo que sí resuelven es el problema de fondo del caso: que el cliente reciba por escrito qué se le vendió, cuánto pagó y "
      "cuánto debe, en vez de depender del cuaderno.\n")
    a("### 1.2 Qué queda y cuántos commits son\n")
    filas = [(p["clave"], p["repo"], p["version"], len(p["commits"]), p["titulo"]) for p in SOFIA]
    filas.append(("Total", "", "", total(), ""))
    a(tabla("PR de Sofía en el orden en que se abren", ["PR", "Repositorio", "Versión", "Commits", "Contenido"], filas))
    a(f"Sofía tiene hoy {ACTUAL} commits en `main`. Con estos {total()} llega a **{ACTUAL + total()}**. La meta de 118 del "
      "enunciado anterior **no se alcanza** con trabajo real: lo que faltaba ya se hizo, y completar la diferencia exigiría "
      "commits de relleno, que no se aceptan. Cada commit de las tablas tiene un cambio que se puede revisar y probar.\n")

    # ------------------------------------------------------------------ 2
    a("## 2. Reglas\n")
    a("### 2.1 Las mismas del enunciado anterior\n")
    a("Siguen valiendo las secciones 2.2 a 2.7 de `Reparto_del_SGCP/fuentes/Enunciado_Pendientes_SGCP.md`: rama por PR "
      "desde `main` actualizado, mensaje exacto de la tabla, commits con su propio usuario de git y sin `Co-Authored-By`, "
      "fusión con merge commit (nunca squash), los comandos de la sección 2.6 antes de cada commit, y la prueba en la web con "
      "capturas antes de pedir la revisión. La fila del `README.md` va en el último commit de cada PR, encima de la fila de la "
      "versión anterior.\n")
    a("### 2.2 Orden y dependencias\n")
    a("1. **D-A** se puede empezar ya: solo es documentación de lo que está en `main`.")
    a("2. **D-B** espera a que se fusione el PR #30 de Victor (errores con detalle, `Comun/HoraBolivia.cs` y devoluciones "
      "de señas), porque usa `DetalleError` y `HoraBolivia`. Si se empieza antes, habrá conflictos en `Comun/` y en las migraciones.")
    a("3. Cada PR web (D-C, D-E, D-G) se abre cuando su PR de la API ya está fusionado.")
    a("4. **D-H** va al final, porque documenta y captura lo que hicieron los anteriores.\n")
    a("### 2.3 La única migración\n")
    a("Solo D-B agrega tablas. Antes de crear la migración: `git pull origin main` y revisar en GitHub si hay otro PR abierto "
      "con migraciones (por ejemplo, el de cámaras de Sebastián). Si lo hay, se avisa en el grupo y se fusiona primero uno; "
      "el segundo borra su migración y la vuelve a crear sobre `main`. Nunca se editan a mano los archivos `*.Designer.cs` "
      "ni el `ModelSnapshot`.\n")
    a("### 2.4 Comprobación\n")
    a("Los comandos son los de la sección 2.6 del enunciado anterior; el verificador debe terminar sin ninguna línea «FALLÓ» "
      "y las dos comprobaciones de migraciones deben decir «No changes». Las pruebas nuevas van en "
      "`tests/SGCP.Verificacion/NotasVenta.cs`. `comprobar.py` no conoce todavía estos PR: el avance se revisa con la tabla 1 "
      "y con `git log`.\n")
    a("### 2.5 Texto para la IA\n")
    a("```")
    a("Soy Sofía. Trabajo en el SGCP (repositorios SGCPapi, SGCPuiweb y SGCPdocumentacion).")
    a("Lee completo SGCPdocumentacion/Reparto_del_SGCP/fuentes/Enunciado_Documentos_Comerciales_Sofia.md")
    a("y las secciones 2.2 a 2.7 de Enunciado_Pendientes_SGCP.md, en la misma carpeta.")
    a("Haz un PR por vez, en el orden de la tabla 1, después de git pull origin main.")
    a("Para cada commit: haz solo lo que dice su fila; corre los comandos de la sección 2.6 y no sigas si algo falla;")
    a("haz el commit con el mensaje exacto de la tabla, con mi usuario de git, sin Co-Authored-By ni menciones a una IA.")
    a("Al terminar cada PR: levanta la API y la web, sigue «Probar en la web» de su sección y guía las capturas.")
    a("Si algo del documento no coincide con el código, no inventes: detente y dime qué línea no coincide.")
    a("```\n")

    # ------------------------------------------------------------------ 3
    a("## 3. Documentación de la eliminación (D-A)\n")
    a("### 3.1 Qué se escribe\n")
    a("Una guía para quien usa el sistema, no para quien lo programa: qué registros se borran del todo, cuáles van a la "
      "papelera y cuáles no se pueden eliminar, con el mensaje que ve el usuario en cada caso. Las reglas se copian del "
      "código y del verificador (`tests/SGCP.Verificacion/Eliminacion.cs`); si una regla de la guía "
      "no tiene comprobación que la respalde, se pregunta antes de escribirla.\n")
    a("### 3.2 Probar en la web\n")
    a("Con `prueba.propietario` (tiene `registros.eliminar`), una captura de cada uno:\n")
    a("1. Eliminar un cliente sin pedidos: «Se eliminó definitivamente.»")
    a("2. Eliminar un cliente con pedidos: «Se movió a la papelera porque tiene: …».")
    a("3. Intentar eliminar algo con un bloqueo (por ejemplo, un lote con existencia): el mensaje en la misma pantalla.")
    a("4. La papelera con el cliente del paso 2, y la restauración con su motivo.")
    a("5. Con `prueba.ventas` (sin el permiso) no aparece el botón «Eliminar».\n")
    a("### 3.3 Commits\n")
    a(commits_de("D-A"))

    # ------------------------------------------------------------------ 4
    a("## 4. Nota de venta (D-B y D-C)\n")
    a("### 4.1 Qué es y cuándo se emite\n")
    a("Es el papel que acompaña a la mercadería y que el cliente firma: qué cortes y servicios se le vendieron, a qué precio y "
      "cuánto queda por pagar. Se emite **una vez por pedido**, cuando su entrega está ENTREGADA, y queda numerada en orden "
      "(NV-000001, NV-000002…). Si tiene un error, se **anula** con motivo y se emite otra con el número siguiente: nunca se "
      "borra ni se edita, para que no queden huecos sin explicación en la numeración.\n")
    a("Los datos del cliente, los conceptos y los precios se **copian** al emitir. Así la nota dice siempre lo que se entregó "
      "ese día, aunque después cambie el nombre del cliente o un precio. Lo único que se calcula al mostrarla es lo pagado y "
      "el saldo, porque eso sí cambia con cada pago.\n")
    a("![Figura 1. Maqueta de la nota de venta](../Sprint5/Maqueta_Nota_Venta_SGCP.png)\n")
    a("*Figura 1.* Maqueta de la nota de venta, en blanco y negro y tamaño carta. Generada con "
      "`99_Herramientas/documentos_sofia/maqueta_nota_venta.py`; los nombres y los importes son de ejemplo.\n")
    a("### 4.2 Importe en letras\n")
    a("`Comun/ImporteEnLetras.cs` debe dar exactamente estos resultados (son los doce casos del verificador). La parte entera "
      "va en palabras y los centavos siempre como «NN/100». Un importe negativo lanza `ArgumentOutOfRangeException`.\n")
    a(tabla("Casos del importe en letras", ["Importe (Bs)", "Texto esperado"], LETRAS))
    a("### 4.3 Reglas de emisión\n")
    a(tabla("Errores al emitir, consultar y anular", ["Situación", "Código", "HTTP"], [
        ("El pedido no existe", "`NO_ENCONTRADO`", "404"),
        ("El pedido está en la papelera", "`REGISTRO_ELIMINADO` (`Validar.NoEliminado`)", "409"),
        ("El pedido está cancelado", "`PEDIDO_NO_VIGENTE`", "409"),
        ("La entrega del pedido no está ENTREGADA", "`PEDIDO_NO_ENTREGADO`", "409"),
        ("El pedido ya tiene una nota sin anular", "`NOTA_YA_EMITIDA` (dice el código de esa nota)", "409"),
        ("La suma de los cargos vigentes es 0 o menos", "`NOTA_SIN_IMPORTE`", "409"),
        ("Se consulta la nota de un pedido que no tiene", "`NOTA_NO_EMITIDA`", "404"),
        ("Se anula sin motivo", "`MOTIVO_REQUERIDO`", "400"),
        ("Se anula una nota ya anulada", "`NOTA_ANULADA`", "409"),
        ("El perfil no tiene permiso o el comprador pide la nota de otro cliente", "`SIN_PERMISO`", "403"),
    ]))
    a("Las líneas salen de los cargos **no anulados** del pedido, en este orden: primero los de tipo PRODUCTO (cantidad "
      "confirmada, unidad y precio acordado del detalle del pedido), después los SERVICIO (cantidad 1, unidad «servicio») "
      "y al final los AJUSTE (cantidad 1, subtotal negativo, porque son descuentos acordados). El subtotal de cada línea es el "
      "`Importe` del cargo, y el total es la suma de los subtotales.\n")
    a(tabla("Permisos de la nota de venta", ["Acción", "Quién puede"], [
        ("Emitir y anular", "`pagos.administrar`"),
        ("Ver, listar y descargar el PDF", "`saldos.consultar` o el rol ADMINISTRADOR"),
        ("Ver y descargar la propia", "El COMPRADOR, solo las notas de su cliente"),
    ]))
    a("### 4.4 Probar en la web\n")
    a("1. Con `prueba.finanzas`, abrir un pedido que todavía no se entregó: dice «La nota de venta se emite al entregar el pedido.» y no hay botón.")
    a("2. Entregar el pedido (preparar, despachar y registrar la recepción conforme) y volver a la ficha: aparece «Emitir nota de venta».")
    a("3. Emitirla: «Se emitió la nota de venta NV-000001.» Abrirla y compararla con la figura 1. Comprobar que el total es la suma de los cargos de la ficha.")
    a("4. Descargar el PDF y abrirlo: blanco y negro, la leyenda «Documento sin valor fiscal», el importe en letras y las dos firmas.")
    a("5. Anularla sin motivo (el mensaje junto al campo) y con motivo: se ve «ANULADA». Emitir otra: sale NV-000002.")
    a("6. En «Notas de venta» de Cobranza, filtrar por el cliente, con y sin «incluir anuladas».")
    a("7. Con la cuenta del comprador de ese cliente: ve la nota y el PDF, pero no los botones de emitir ni anular.")
    a("8. Con `prueba.produccion`: no ve el bloque y, si entra por la dirección, llega a «Sin permiso».\n")
    a("### 4.5 Commits\n")
    a(commits_de("D-B", "D-C"))

    # ------------------------------------------------------------------ 5
    a("## 5. Recibo de pago (D-D y D-E)\n")
    a("### 5.1 Qué es\n")
    a("Es la constancia de que la chanchería recibió un pago o una seña. No necesita tabla nueva: se arma con el `Pago` que "
      "ya existe (referencia, fecha, medio e importe) y sus aplicaciones a los cargos. Usa el mismo importe en letras de la "
      "sección 4.2 y la misma leyenda «Documento sin valor fiscal». Una seña (pago de tipo SENA) sale como «RECIBO DE SEÑA»; "
      "si se devolvió, muestra la devolución con los campos que agregó Victor en el PR #30 (`ImporteDevuelto`, "
      "`FechaDevolucion`, `MedioDevolucion` y `ReferenciaDevolucion` de `Sena`). Un pago anulado sigue teniendo recibo, con el "
      "sello «ANULADO».\n")
    a("### 5.2 Probar en la web\n")
    a("1. En Cobranza, registrar un pago de Bs 100 aplicado a un pedido y abrir «Recibo»: «CIEN 00/100 BOLIVIANOS» y el pedido al que se aplicó.")
    a("2. Descargar el PDF del mismo pago.")
    a("3. En Señas, abrir el recibo de una seña: título «RECIBO DE SEÑA».")
    a("4. Anular un pago y abrir su recibo: sello «ANULADO» y el motivo.")
    a("5. Con la cuenta del comprador de otro cliente, entrar por la dirección del recibo: «Sin permiso».\n")
    a("### 5.3 Commits\n")
    a(commits_de("D-D", "D-E"))

    # ------------------------------------------------------------------ 6
    a("## 6. Estado de cuenta del cliente (D-F y D-G)\n")
    a("### 6.1 Movimientos\n")
    a("Es lo que hoy solo se sabe cuando el cliente lo reconoce: todo lo que se le cargó y todo lo que pagó, con el saldo "
      "después de cada movimiento. Cada línea tiene fecha (hora de Bolivia), documento, concepto, debe, haber y saldo corrido.\n")
    a(tabla("Qué entra en el estado de cuenta", ["Movimiento", "Columna", "Documento que se muestra"], [
        ("Cargo no anulado de un pedido (producto, servicio o ajuste)", "Debe (el ajuste, negativo)", "PED-… y, si tiene nota vigente, «PED-… · NV-…»"),
        ("Pago no anulado", "Haber", "La referencia del pago"),
        ("Seña no anulada", "Haber", "La referencia de la seña"),
        ("Devolución de una seña", "Debe, en la fecha de la devolución", "La referencia de la devolución"),
        ("Todo lo anterior a «desde»", "Una sola línea «Saldo anterior»", "—"),
    ]))
    a("Los cargos, pagos y señas anulados o en la papelera no entran. Por cada pedido con saldo se muestra su vencimiento "
      "(`CondicionPago.Vencimiento`) y los días de atraso, con la misma regla del tablero de Victor. El ejemplo del "
      "verificador: un cargo de Bs 200, un pago de Bs 100 y una seña de Bs 50 sin aplicar dejan un saldo de Bs 50.\n")
    a("### 6.2 Probar en la web\n")
    a("1. En Cobranza, elegir un cliente con pedidos y pagos y abrir «Estado de cuenta»: el saldo final coincide con lo que "
      "muestra Cobranza para ese cliente, menos sus señas sin aplicar.")
    a("2. Cambiar «desde» a una fecha posterior al primer cargo: aparece «Saldo anterior» y el saldo final no cambia.")
    a("3. Descargar el PDF e imprimir la pantalla (vista previa de impresión del navegador): sin menú ni botones.")
    a("4. Con la cuenta del comprador: «Mi estado de cuenta» muestra solo su cliente y no deja elegir otro.\n")
    a("### 6.3 Commits\n")
    a(commits_de("D-F", "D-G"))

    # ------------------------------------------------------------------ 7
    a("## 7. Documentación final (D-H)\n")
    a(commits_de("D-H"))

    # ------------------------------------------------------------------ 8
    a("## 8. Cómo se cierra\n")
    a("La parte de Sofía está terminada cuando:\n")
    a(f"1. Los {len(SOFIA)} PR de la tabla 1 están fusionados en `main` con merge commit, cada uno con la revisión de otro integrante.")
    a("2. Sobre `main`, la compilación no tiene errores, el verificador de la API no tiene ninguna línea «FALLÓ», el de la web "
      "tampoco, y las dos comprobaciones de migraciones dicen «No changes».")
    a("3. Las carpetas `00_Definicion/Evidencias_Pendientes_Sprint5/Sofia/Eliminacion/` y `.../Sofia/Documentos/` tienen las "
      "capturas de las secciones 3.2, 4.4, 5.2 y 6.2, con su `LEEME.md`.")
    a(f"4. Sofía tiene {ACTUAL + total()} commits en `main` (sin contar fusiones), todos con su usuario y sin `Co-Authored-By`.\n")
    a("Si algo de este documento no coincide con el código, se avisa en el grupo con la línea exacta **antes** de inventar otra solución.\n")
    return "\n".join(md)

if __name__ == "__main__":
    salida_md = Path(sys.argv[1])
    salida_md.write_text(documento(), encoding="utf-8")
    print("Enunciado escrito en", salida_md, "·", tablas[0], "tablas ·", total(), "commits")
    if len(sys.argv) > 2:
        import md_a_docx
        md_a_docx.SUBTITULO = "Parte de Sofía Cuellar Roca: documentos comerciales sin valor fiscal del SGCP"
        md_a_docx.FECHA, md_a_docx.FECHA_ISO = "14 de diciembre de 2026", "2026-12-14"
        md_a_docx.TITULO_META = "Enunciado de documentos comerciales del SGCP"
        md_a_docx.PESOS = {"Situación": [52, 36, 12], "Movimiento": [44, 24, 32], "Importe (Bs)": [30, 70]}
        md_a_docx.escribir(str(salida_md), sys.argv[2])
        print("Word escrito en", sys.argv[2])
