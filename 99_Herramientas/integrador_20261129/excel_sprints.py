"""Genera el Excel «Gestión de Sprints del SGCP» (entregable 4 del Proyecto integrador final) con LibreOffice UNO.

Uso: python3 excel_sprints.py <datos.json de datos_sprints.py> <salida.xlsx>
Hojas: Resumen, 1 Planificación, 2 Distribución, 3 Ejecución (PR), 4 Commits, 5 Control.
Las cifras de Resumen, Distribución y Control son fórmulas sobre las hojas de evidencia, no números escritos a mano.
"""
import datetime, json, os, subprocess, sys, time
import uno
from com.sun.star.beans import PropertyValue

DATOS = json.load(open(sys.argv[1], encoding="utf-8")); SALIDA = os.path.abspath(sys.argv[2])
EQUIPO = [("P1", "Dario Haziel Tambo Parra", "Developer", "SGCPapi: modelo de datos, reglas, permisos y endpoints"),
          ("P2", "Angel Sebastian Eguez Mur", "Developer", "SGCPuiweb y SGCPuimovil: web MVC y app Android"),
          ("P3", "Sofia Cuellar Roca", "Product Owner", "Backlog, criterios de aceptación, guiones y validación"),
          ("P4", "Victor Manuel Manrique Arancivia", "Scrum Master", "Planificación, diagramas, pruebas, versión y entrega")]
NOMBRE = {p: n for p, n, _, _ in EQUIPO}
SPRINTS = [
 (1, "El precio queda ligado al costo del día y el pedido al cliente",
  "Acceso, usuarios, clientes, catálogo, costos, cotizaciones y pedidos", "RF-01, RF-02, RF-03, RF-10, RF-12, RF-13", "RNF-02, RNF-04",
  "CU01, CU03, CU05–CU09", "Terminado"),
 (2, "Saber qué cortes hay y si están aptos antes de comprometerlos",
  "Producción, inventario, reservas, sanidad y frío", "RF-04, RF-17, RF-18, RF-20", "RNF-03, RNF-06", "CU10, CU11", "Terminado"),
 (3, "Conocer el saldo de cada cliente y entregar con evidencia aun sin conexión",
  "Pagos, crédito, transporte, rutas, entregas y Android sin conexión", "RF-05, RF-06, RF-07, RF-08, RF-19", "RNF-01, RNF-05",
  "CU12, CU13", "Terminado"),
 (4, "Que el dueño vea márgenes y cobranza, y el comprador sus pedidos",
  "Reportes con exportación, portal del comprador, constancias, integración fiscal condicional y roles jerárquicos",
  "RF-11 (condicional), RF-14, RF-15", "—", "CU02, CU04, CU08, CU14", "Terminado"),
 (5, "Cerrar lo observado en la revisión y dejar los accesos por rol definitivos",
  "Reserva: correcciones de la revisión del Sprint 2, accesos por rol, respaldo de MySQL y numeración de casos de uso",
  "Correcciones de RF ya entregados", "—", "CU01–CU15", "En curso")]
TAREAS = {
 "S1-P1": ("SGCPapi", "API: acceso, usuarios, clientes, catálogo, costos, cotizaciones y pedidos"),
 "S1-P2": ("SGCPuiweb, SGCPuimovil", "Web del Sprint 1, base de la app Android y prueba del APK en un teléfono real"),
 "S1-P3": ("SGCPdocumentacion", "Validación de criterios del Sprint 1 y nota de usabilidad"),
 "S1-P4": ("SGCPdocumentacion", "Diagramas, medición de RNF-02 y cierre del sprint"),
 "S2-P1": ("SGCPapi", "API de producción e inventario: modelo, migración, reglas y endpoints"),
 "S2-P2": ("SGCPuiweb", "Pantallas de sanidad, producción, pesajes, entradas, existencias y frío"),
 "S2-P3": ("SGCPdocumentacion", "Criterios y guion de prueba del Sprint 2; validación"),
 "S2-P4": ("SGCPdocumentacion", "Diagramas, pruebas automáticas, CI, informe de estado y entrega"),
 "S3-P1": ("SGCPapi", "API de pagos, saldos, transporte, rutas, entregas y sincronización"),
 "S3-P2": ("SGCPuimovil, SGCPuiweb", "App Android sin conexión con sincronización; web de cobranza y entregas"),
 "S3-P3": ("SGCPdocumentacion", "Guion de prueba del Sprint 3 con teléfono y modo avión; validación"),
 "S3-P4": ("SGCPdocumentacion", "Diagramas de estado, pruebas de duplicados y conflictos, informe de estado"),
 "S4-P1": ("SGCPapi", "Reportes con filtros y exportación, constancia, Adapter fiscal y SQL Server"),
 "S4-P2": ("SGCPuiweb", "Pantallas de reportes, portal del comprador y constancia"),
 "S4-P3": ("SGCPdocumentacion", "Matriz de reportes por perfil y decisión sobre RF-11"),
 "S4-P4": ("SGCPapi, SGCPuiweb", "Roles jerárquicos, Swagger, pruebas HTTP, interfaz visual y paquete de entrega"),
 "S5-P1": ("SGCPapi, SGCPuiweb, SGCPdocumentacion", "Correcciones de la revisión del Sprint 2, accesos por rol y casos de uso numerados"),
 "S5-P2": ("SGCPuiweb, SGCPuimovil", "Frío por lote o entrega, rechazo y recepción de lotes, anulación de cargos, interfaz de la app"),
 "S5-P3": ("SGCPdocumentacion", "Consulta al docente y validación de lo pendiente"),
 "S5-P4": ("SGCPapi, SGCPuiweb", "Permisos de Finanzas, seguimiento de cobros, respaldo de MySQL y reportes PDF"),
}
INCIDENCIAS = [
 (1, "Con la cultura es-BO la API respondía error 500 a cualquier decimal", "Al probar contra el motor real",
  "Cultura invariante en la API y comprobación automática con decimales", "Corregido"),
 (4, "Se pidió soportar SQL Server además de MySQL (Web III)", "Pedido del docente de Web III",
  "Migraciones propias por motor y CI que verifica en los dos motores (SGCPapi PR 3)", "Corregido"),
 (4, "Una orden ANULADA podía pasar a BLOQUEADA", "Al comparar la API con el diagrama de estados",
  "Regla de transición corregida (SGCPapi PR 11)", "Corregido"),
 (5, "La revisión a mano del Sprint 2 encontró doble rechazo sanitario y frío sin hora de falla", "Revisión con la guía de prueba",
  "SGCPapi PR 17 y SGCPuiweb PR 14; la guía pasó a 58 pasos con perfiles reales", "Corregido"),
 (5, "El docente no encontraba la sección de inventario en la web", "Revisión del docente",
  "Menú con «Gestión de producción» y «Gestión de inventario» (SGCPuiweb PR 15)", "Corregido"),
 (5, "Accesos por rol inconsistentes entre la API y la web", "Recorrido de cada perfil",
  "Tabla de accesos aprobada e implementada en API, web y app (PR 19, 15 y 3)", "Corregido"),
 (5, "Casos de uso numerados fuera del orden del diagrama", "Observación del docente de Proyecto de Sistemas",
  "CU01–CU15 de arriba hacia abajo en todo el repositorio (SGCPdocumentacion PR 22 y 23)", "En revisión"),
 (0, "Muchos PR los fusiona su propio autor", "Columna «Revisión cruzada» de la hoja 3",
  "Regla del equipo: el autor no fusiona su propio PR; se mide aquí cada sprint", "Abierto")]

# ---------------------------------------------------------------- LibreOffice
puerto = "2093"
proc = subprocess.Popen(["soffice", "--headless", "--invisible", "--norestore", "--nologo",
                         f"--accept=socket,host=localhost,port={puerto};urp;"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
local = uno.getComponentContext()
resolver = local.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", local)
for _ in range(60):
    try: ctx = resolver.resolve(f"uno:socket,host=localhost,port={puerto};urp;StarOffice.ComponentContext"); break
    except Exception: time.sleep(0.5)
desktop = ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)
def prop(n, v): p = PropertyValue(); p.Name = n; p.Value = v; return p
doc = desktop.loadComponentFromURL("private:factory/scalc", "_blank", 0, (prop("Hidden", True),))
hojas = doc.Sheets

NEGRO, BLANCO, AZUL, GRIS, VERDE = 0x000000, 0xFFFFFF, 0x1F4E79, 0xD9E2F3, 0xE2EFDA
def borde():
    b = uno.createUnoStruct("com.sun.star.table.BorderLine2"); b.OuterLineWidth = 15; b.Color = 0x7F7F7F; return b
def rango(h, ref): return h.getCellRangeByName(ref)
def escribir(h, fila, col, valores):
    """valores: lista de filas. Cadenas que empiezan con «=» van como fórmula; fechas como número de serie."""
    for i, fila_v in enumerate(valores):
        for j, v in enumerate(fila_v):
            c = h.getCellByPosition(col + j, fila + i)
            if isinstance(v, datetime.date): c.setValue((v - datetime.date(1899, 12, 30)).days); c.NumberFormat = fmt_fecha
            elif isinstance(v, (int, float)): c.setValue(v)
            elif isinstance(v, str) and v.startswith("="): c.setFormula(v)
            else: c.setString(str(v))
def tabla(h, fila, col, cab, filas, anchos=None):
    escribir(h, fila, col, [cab] + filas)
    n = len(cab); ult = fila + len(filas)
    r = h.getCellRangeByPosition(col, fila, col + n - 1, ult)
    r.TopBorder = r.BottomBorder = r.LeftBorder = r.RightBorder = borde()
    tb = uno.createUnoStruct("com.sun.star.table.TableBorder2")
    for k in ("TopLine", "BottomLine", "LeftLine", "RightLine", "HorizontalLine", "VerticalLine"): setattr(tb, k, borde()); setattr(tb, "Is" + k + "Valid", True)
    r.TableBorder2 = tb; r.IsTextWrapped = True; r.VertJustify = 1; r.CharHeight = 10
    c = h.getCellRangeByPosition(col, fila, col + n - 1, fila)
    c.CellBackColor = AZUL; c.CharColor = BLANCO; c.CharWeight = 150; c.VertJustify = 2
    if anchos:
        for j, w in enumerate(anchos): h.Columns.getByIndex(col + j).Width = int(w * 1000)
    return ult
def titulo(h, texto, sub=None):
    c = h.getCellByPosition(0, 0); c.setString(texto); c.CharHeight = 16; c.CharWeight = 150; c.CharColor = AZUL
    if sub: s = h.getCellByPosition(0, 1); s.setString(sub); s.CharPosture = 2; s.CharHeight = 10
def seccion(h, fila, texto):
    c = h.getCellByPosition(0, fila); c.setString(texto); c.CharWeight = 150; c.CharHeight = 12; c.CharColor = AZUL
def grafico(h, nombre, celda, w, alto, rangos, tipo="com.sun.star.chart.BarDiagram", apilado=False, tit=None):
    pos = h.getCellRangeByName(celda).Position  # el gráfico se ancla a una celda, así no tapa ninguna tabla
    rect = uno.createUnoStruct("com.sun.star.awt.Rectangle", pos.X, pos.Y, w, alto)
    h.Charts.addNewByName(nombre, rect, rangos, True, True)
    ch = h.Charts.getByName(nombre).EmbeddedObject
    ch.setDiagram(ch.createInstance(tipo))
    d = ch.Diagram
    if tipo.endswith("BarDiagram"): d.Vertical = False
    if apilado: d.Stacked = True
    if tit: ch.HasMainTitle = True; ch.Title.String = tit
    ch.HasLegend = True
    return ch

nf = doc.NumberFormats; loc = uno.createUnoStruct("com.sun.star.lang.Locale"); loc.Language = "es"; loc.Country = "BO"
def formato(cod):
    k = nf.queryKey(cod, loc, False)
    return k if k != -1 else nf.addNew(cod, loc)
fmt_fecha = formato("DD/MM/YYYY"); fmt_pct = formato("0%")
def fecha(s): return datetime.date.fromisoformat(s)

# Hojas en orden
nombres = ["Resumen", "1 Planificación", "2 Distribución", "3 Ejecución (PR)", "4 Commits", "5 Control"]
hojas.getByIndex(0).Name = nombres[0]
for i, n in enumerate(nombres[1:], 1): hojas.insertNewByName(n, i)
H = {n: hojas.getByName(n) for n in nombres}

# ---------------------------------------------------------------- 3 Ejecución (PR)
h = H["3 Ejecución (PR)"]
titulo(h, "3. Ejecución: pull requests de los cuatro repositorios",
       "Fuente: GitHub, organización Sistema-de-Gestion-Comercial-Porcino. Un PR por cambio; la revisión cruzada indica si lo fusionó otro integrante.")
filas = []
for i, p in enumerate(DATOS["prs"]):
    f = 4 + i + 1  # fila de Excel
    filas.append([p["repo"], p["numero"], p["titulo"], p["sprint"], p["autor"], NOMBRE[p["autor"]], fecha(p["creado"]),
                  fecha(p["fusionado"]) if p["fusionado"] else "", p["fusiono"], p["estado"],
                  f'=IF(I{f}="";"";IF(I{f}<>E{f};"Sí";"No"))'])
NPR = len(filas); UPR = 4 + NPR
tabla(h, 3, 0, ["Repositorio", "PR", "Título", "Sprint", "Parte", "Autor", "Creado", "Fusionado", "Fusionó", "Estado", "Revisión cruzada"],
      filas, [3.6, 1.0, 9.0, 1.4, 1.2, 4.6, 2.3, 2.3, 1.6, 2.2, 2.4])
h.getCellRangeByName(f"G5:H{UPR}").NumberFormat = fmt_fecha

# ---------------------------------------------------------------- 4 Commits
h = H["4 Commits"]
titulo(h, "4. Ejecución: commits en main de los cuatro repositorios", "Fuente: git log de cada repositorio, sin commits de fusión.")
filas = [[c["repo"], c["hash"], fecha(c["fecha"]), c["sprint"], c["autor"], NOMBRE[c["autor"]], c["asunto"]] for c in DATOS["commits"]]
NC = len(filas); UC = 4 + NC
tabla(h, 3, 0, ["Repositorio", "Commit", "Fecha", "Sprint", "Parte", "Autor", "Mensaje"], filas, [3.6, 1.8, 2.3, 1.4, 1.2, 4.6, 12.0])
h.getCellRangeByName(f"C5:C{UC}").NumberFormat = fmt_fecha
RC = lambda col: f"$'4 Commits'.${col}$5:${col}${UC}"
RP = lambda col: f"$'3 Ejecución (PR)'.${col}$5:${col}${UPR}"

# ---------------------------------------------------------------- 1 Planificación
h = H["1 Planificación"]
titulo(h, "1. Planificación: Product Backlog repartido en sprints",
       "Fuente: Product Backlog del perfil de proyecto (Formato Proyecto - SGCC Actualizado.xlsx) y Reparto del SGCP. Casos de uso con la numeración vigente desde el 29 nov 2026.")
tabla(h, 3, 0, ["Sprint", "Objetivo del sprint", "Contenido", "Requerimientos funcionales", "No funcionales", "Casos de uso", "Estado"],
      [[s, o, c, rf, rnf, cu, e] for s, o, c, rf, rnf, cu, e in SPRINTS], [1.4, 6.0, 7.0, 4.6, 2.6, 3.6, 2.2])
seccion(h, 11, "Objetivo del producto")
h.getCellByPosition(0, 12).setString("Que cargar un pedido tome menos tiempo que anotarlo en el cuaderno, con el precio ligado al costo de reposición del día "
                                     "y el saldo de cada cliente conocido sin esperar a que él lo reconozca.")
seccion(h, 14, "Definición de Terminado")
for i, t in enumerate(["1. Rama propia y pull request revisado por otro integrante.",
                       "2. Comprobaciones automáticas en verde en la integración continua, contra MySQL y SQL Server.",
                       "3. Criterio de aceptación del Excel validado por la Product Owner con el guion de prueba.",
                       "4. La web muestra a cada perfil solo lo que la API le permite.",
                       "5. Fila de historial en el README con la versión vSPRINT.PARTE.PARCHE."]):
    h.getCellByPosition(0, 15 + i).setString(t)
seccion(h, 21, "Reglas de planificación")
for i, t in enumerate(["• Cada tarea tiene un código S<sprint>-P<parte>; la parte es siempre la misma persona.",
                       "• P1 arranca primero (la API bloquea al resto); P2 arranca cuando hay endpoints; P3 y P4 abren y cierran el sprint.",
                       "• El Sprint 5 es de reserva: solo lo que se corrió de los anteriores o lo que observe el docente."]):
    h.getCellByPosition(0, 22 + i).setString(t)

# ---------------------------------------------------------------- 2 Distribución
h = H["2 Distribución"]
titulo(h, "2. Distribución: qué hace cada integrante en cada sprint",
       "Las columnas de commits y PR se calculan sobre las hojas 3 y 4.")
filas = []
for i, (cod, (repo, tarea)) in enumerate(TAREAS.items()):
    f = 5 + i; s, p = int(cod[1]), cod[3:]
    rol = next(r for q, _, r, _ in EQUIPO if q == p)
    filas.append([cod, s, p, NOMBRE[p], rol, repo, tarea,
                  f"=COUNTIFS({RC('D')};B{f};{RC('E')};C{f})",
                  f'=COUNTIFS({RP("D")};B{f};{RP("E")};C{f};{RP("J")};"Fusionado")',
                  "Terminado" if s < 5 else "En curso"])
UD = tabla(h, 3, 0, ["Código", "Sprint", "Parte", "Integrante", "Rol", "Repositorio", "Tarea asignada", "Commits", "PR fusionados", "Estado"],
           filas, [1.8, 1.4, 1.2, 4.6, 2.8, 4.4, 9.0, 1.8, 2.2, 2.2]) + 1
escribir(h, UD, 0, [["Total", "", "", "", "", "", "", f"=SUM(H5:H{UD})", f"=SUM(I5:I{UD})", ""]])
rango(h, f"A{UD+1}:J{UD+1}").CharWeight = 150

# ---------------------------------------------------------------- 5 Control
h = H["5 Control"]
titulo(h, "5. Control: avance, reparto del trabajo y acciones correctivas", "Todas las cifras son fórmulas sobre las hojas 3 y 4.")
seccion(h, 3, "5.1 Commits por integrante y sprint")
cab = ["Integrante"] + [f"Sprint {s}" for s in range(1, 6)] + ["Total"]
filas = []
for k, (p, n, _, _) in enumerate(EQUIPO):
    f = 6 + k
    filas.append([n] + [f'=COUNTIFS({RC("E")};"{p}";{RC("D")};{s})' for s in range(1, 6)] + [f"=SUM(B{f}:F{f})"])
filas.append(["Total"] + [f"=SUM({c}6:{c}9)" for c in "BCDEFG"])
tabla(h, 4, 0, cab, filas, [4.6, 2.0, 2.0, 2.0, 2.0, 2.0, 2.0])
rango(h, "A10:G10").CharWeight = 150
seccion(h, 11, "5.2 PR fusionados por integrante y sprint")
filas = []
for k, (p, n, _, _) in enumerate(EQUIPO):
    f = 14 + k
    filas.append([n] + [f'=COUNTIFS({RP("E")};"{p}";{RP("D")};{s};{RP("J")};"Fusionado")' for s in range(1, 6)] + [f"=SUM(B{f}:F{f})"])
filas.append(["Total"] + [f"=SUM({c}14:{c}17)" for c in "BCDEFG"])
tabla(h, 12, 0, cab, filas)
rango(h, "A18:G18").CharWeight = 150
escribir(h, 19, 0, [["PR con revisión cruzada", f'=COUNTIF({RP("K")};"Sí")', "de", f'=COUNTIF({RP("J")};"Fusionado")', "=B20/D20"]])
h.getCellByPosition(4, 19).NumberFormat = fmt_pct; rango(h, "A20:E20").CharWeight = 150

seccion(h, 21, "5.3 Avance acumulado por día")
d0, d1 = fecha(min(c["fecha"] for c in DATOS["commits"])), fecha(max(c["fecha"] for c in DATOS["commits"]))
dias = [d0 + datetime.timedelta(n) for n in range((d1 - d0).days + 1)]
filas = []
for k, d in enumerate(dias):
    f = 24 + k
    filas.append([d, f"=COUNTIF({RC('C')};A{f})", f"=SUM($B$24:B{f})", f"=COUNTIF({RP('H')};A{f})", f"=SUM($D$24:D{f})"])
UA = tabla(h, 22, 0, ["Fecha", "Commits del día", "Commits acumulados", "PR fusionados del día", "PR acumulados"], filas) + 1
h.getCellRangeByName(f"A24:A{UA}").NumberFormat = fmt_fecha

fi = UA + 2
seccion(h, fi - 1, "5.4 Incidencias detectadas y acciones correctivas")
tabla(h, fi, 0, ["Sprint", "Incidencia", "Cómo se detectó", "Acción correctiva", "Estado"],
      [[s if s else "Todos", a, b, c, e] for s, a, b, c, e in INCIDENCIAS])
# La tabla de incidencias usa columnas anchas: B–E se ensanchan sin romper las tablas de arriba.
for j, w in enumerate([4.6, 7.0, 5.0, 8.0, 2.4]): h.Columns.getByIndex(j).Width = int(w * 1000)

def rect_de(h, ref):
    r = h.getCellRangeByName(ref).getRangeAddress()
    return r
grafico(h, "commits", "I4", 16000, 8000, (rect_de(h, "A5:F9"),), "com.sun.star.chart.BarDiagram", True, "Commits por integrante y sprint")
grafico(h, "acumulado", "I22", 16000, 9000, (rect_de(h, f"A23:A{UA}"), rect_de(h, f"C23:C{UA}"), rect_de(h, f"E23:E{UA}")),
        "com.sun.star.chart.LineDiagram", False, "Avance acumulado: commits y PR fusionados")

# ---------------------------------------------------------------- Resumen
h = H["Resumen"]
titulo(h, "Gestión de Sprints · Sistema de Gestión Comercial Porcino (SGCP)",
       "CRM de ventas para una chanchería de Santa Cruz de la Sierra · Ingeniería de Software · Universidad del Valle · Gestión 2/2026 · Metodología: Scrum con prácticas de XP")
seccion(h, 3, "Equipo Scrum")
tabla(h, 4, 0, ["Parte", "Terreno", "Integrante", "Rol Scrum"], [[p, te, n, r] for p, n, r, te in EQUIPO])
seccion(h, 10, "Sprints")
filas = []
for k, s in enumerate(SPRINTS):
    f = 13 + k; n = s[0]
    filas.append([n, s[1], f"=MINIFS({RC('C')};{RC('D')};A{f})", f"=MAXIFS({RC('C')};{RC('D')};A{f})",
                  f'=COUNTIFS({RP("D")};A{f};{RP("J")};"Fusionado")', f"=COUNTIF({RC('D')};A{f})",
                  f'=COUNTIFS({RP("D")};A{f};{RP("K")};"Sí")', f'=IF(E{f}=0;"";G{f}/E{f})', s[6]])
tabla(h, 11, 0, ["Sprint", "Objetivo", "Primera actividad", "Última actividad", "PR fusionados", "Commits", "PR revisados por otro",
                 "% revisión cruzada", "Estado"], filas, [1.4, 9.0, 2.8, 2.8, 2.4, 2.0, 2.8, 2.6, 2.2])
escribir(h, 17, 0, [["Total", "", "=MIN(C13:C17)", "=MAX(D13:D17)", "=SUM(E13:E17)", "=SUM(F13:F17)", "=SUM(G13:G17)", "=G18/E18", ""]])
rango(h, "A18:I18").CharWeight = 150
h.getCellRangeByName("C13:D18").NumberFormat = fmt_fecha; h.getCellRangeByName("H13:H18").NumberFormat = fmt_pct
# columnas B y D del equipo comparten anchos con la tabla de sprints
h.Columns.getByIndex(1).Width = 9000; h.Columns.getByIndex(2).Width = 4400; h.Columns.getByIndex(3).Width = 3200
nota = h.getCellByPosition(0, 19)
nota.setString("Las fechas son las de la primera y la última actividad registrada en git: los sprints 2 a 4 se solaparon porque la API de esos "
               "sprints se entregó junta el 7 nov y la web la alcanzó después. Las cifras se recalculan solas desde las hojas 3 y 4.")
nota.CharPosture = 2; nota.CharHeight = 9
grafico(h, "porsprint", "A22", 17000, 8000, (rect_de(h, "A12:A17"), rect_de(h, "E12:F17")),
        "com.sun.star.chart.BarDiagram", False, "PR fusionados y commits por sprint")
seccion(h, 40, "Hojas")
for i, t in enumerate(["1 Planificación: objetivo del producto, sprints con sus requerimientos y casos de uso, Definición de Terminado.",
                       "2 Distribución: la tarea de cada integrante en cada sprint, con sus commits y PR.",
                       "3 Ejecución (PR) y 4 Commits: la evidencia, tomada de GitHub y de git.",
                       "5 Control: reparto del trabajo, avance acumulado por día e incidencias con su acción correctiva."]):
    h.getCellByPosition(0, 41 + i).setString(t)

# Filtros automáticos en las hojas de evidencia
for n, ref in [("3 Ejecución (PR)", f"A4:K{UPR}"), ("4 Commits", f"A4:G{UC}")]:
    hh = H[n]; r = hh.getCellRangeByName(ref)
    dbs = doc.DatabaseRanges; nom = "f" + n[0]
    dbs.addNewByName(nom, r.getRangeAddress()); dbs.getByName(nom).AutoFilter = True

# Impresión: horizontal y una página de ancho por hoja
estilos = doc.StyleFamilies.getByName("PageStyles")
for n in nombres:
    est = estilos.getByName(H[n].PageStyle)
    if not est.IsLandscape:
        est.IsLandscape = True; w, hh = est.Width, est.Height; est.Width, est.Height = hh, w
    est.ScaleToPagesX = 1; est.ScaleToPagesY = 0
doc.calculateAll()
doc.CurrentController.setActiveSheet(H["Resumen"])
doc.storeToURL(uno.systemPathToFileUrl(SALIDA), (prop("FilterName", "Calc MS Excel 2007 XML"),))
# Comprobación: cifras clave leídas de vuelta
r = H["Resumen"]
print("PR fusionados", r.getCellRangeByName("E18").getValue(), "commits", r.getCellRangeByName("F18").getValue(),
      "revisión cruzada", round(r.getCellRangeByName("H18").getValue() * 100), "%")
print("Distribución commits", H["2 Distribución"].getCellRangeByName(f"H{UD+1}").getValue(),
      "PR", H["2 Distribución"].getCellRangeByName(f"I{UD+1}").getValue())
doc.close(True); 
try: desktop.terminate()
except Exception: pass
proc.wait(timeout=30)
