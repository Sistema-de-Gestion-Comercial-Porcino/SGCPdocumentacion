"""Genera el Word «Proyecto integrador final: SGCP» (APA 7), guía que une los cuatro entregables.

Uso: python3 guia_integrador.py <salida.docx>
Formato y ayudantes copiados de agilidad_20261123/agilidad_en_accion.py (vía metodologia_20261129).
"""
import os, re, subprocess, sys, tempfile
from pathlib import Path
AQUI = Path(__file__).resolve().parent
LOGO = AQUI.parent / "agilidad_20261123" / "logo_univalle.png"
sys.path.insert(0, str(AQUI.parent / "patrones_20261105" / ".deps" / "python"))
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

doc = Document()
for name in ["Normal", "Title", "Heading 1", "Heading 2", "Heading 3", "Header"]:
    st = doc.styles[name]; st.font.name = "Times New Roman"; st.font.size = Pt(12); st.font.color.rgb = RGBColor(0, 0, 0)
    st.font.bold = name in ["Title", "Heading 1", "Heading 2", "Heading 3"]; st.font.italic = name == "Heading 3"
    fonts = st.element.get_or_add_rPr().find(qn("w:rFonts"))
    if fonts is not None:
        for k in ["asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"]: fonts.attrib.pop(qn("w:" + k), None)
        for k in ["ascii", "hAnsi", "cs"]: fonts.set(qn("w:" + k), "Times New Roman")
    f = st.paragraph_format; f.space_before = f.space_after = Pt(0); f.line_spacing = 2; f.widow_control = True
    f.first_line_indent = Inches(0.5) if name == "Normal" else Inches(0)
    if name == "Heading 1": f.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if name.startswith("Heading"): f.keep_with_next = True
lang = OxmlElement("w:lang"); lang.set(qn("w:val"), "es-BO"); doc.styles["Normal"].element.get_or_add_rPr().append(lang)
s = doc.sections[0]
s.page_width, s.page_height = Inches(8.5), Inches(11)
s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = Inches(1)
s.different_first_page_header_footer = False
q = s.header.paragraphs[0]; q.alignment = WD_ALIGN_PARAGRAPH.RIGHT; q.paragraph_format.line_spacing = 1
fld = OxmlElement("w:fldSimple"); fld.set(qn("w:instr"), "PAGE"); r = OxmlElement("w:r"); t = OxmlElement("w:t"); t.text = "1"; r.append(t); fld.append(r); q._p.append(fld)

def p(texto="", sangria=True, negrita=False, cursiva=False, centrado=False, interlineado=None):
    q = doc.add_paragraph(); q.paragraph_format.first_line_indent = Inches(0.5 if sangria else 0)
    if centrado: q.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if interlineado: q.paragraph_format.line_spacing = interlineado
    # **negrita** y `código` dentro del texto
    for parte in re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", texto):
        if not parte: continue
        if parte.startswith("**"): rr = q.add_run(parte[2:-2]); rr.bold = True
        elif parte.startswith("`"): rr = q.add_run(parte[1:-1]); rr.font.name = "Courier New"; rr.font.size = Pt(10.5)
        else: rr = q.add_run(parte); rr.bold = negrita
        rr.italic = cursiva or rr.italic
    return q
def salto():
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
TITULOS = []
def h(texto, nivel=1):
    q = doc.add_heading(texto, nivel); TITULOS.append((nivel, texto)); return q
def vineta(texto):
    q = p(texto, False); q.paragraph_format.left_indent = Inches(0.5); q.paragraph_format.first_line_indent = Inches(-0.25)
    q.runs[0].text = "• " + q.runs[0].text if q.runs else None
    return q
NT = 0
def tabla(titulo, cab, filas, anchos, tam=10, nota=None):
    global NT
    NT += 1
    a = p(f"Tabla {NT}", False, True); a.paragraph_format.keep_with_next = True
    b = p(titulo, False, cursiva=True); b.paragraph_format.keep_with_next = True
    t = doc.add_table(rows=1, cols=len(cab)); t.autofit = False; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    bordes = OxmlElement("w:tblBorders")
    for e in ["top", "bottom", "left", "right", "insideH", "insideV"]:
        x = OxmlElement("w:" + e); x.set(qn("w:val"), "single" if e in ("top", "bottom") else "nil"); x.set(qn("w:sz"), "6"); bordes.append(x)
    t._tbl.tblPr.append(bordes)
    # anchos fijos: LibreOffice usa tblGrid, Word usa tcW; se fijan los dos
    lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); t._tbl.tblPr.append(lay)
    tw = OxmlElement("w:tblW"); tw.set(qn("w:w"), str(int(sum(anchos) * 1440))); tw.set(qn("w:type"), "dxa")
    for viejo in t._tbl.tblPr.findall(qn("w:tblW")): t._tbl.tblPr.remove(viejo)
    t._tbl.tblPr.append(tw)
    for gc, w in zip(t._tbl.tblGrid.findall(qn("w:gridCol")), anchos): gc.set(qn("w:w"), str(int(w * 1440)))
    for ri, vals in enumerate([cab] + filas):
        row = t.rows[0] if ri == 0 else t.add_row()
        pr = row._tr.get_or_add_trPr(); pr.append(OxmlElement("w:cantSplit"))
        if ri == 0: pr.append(OxmlElement("w:tblHeader"))
        for ci, (c, txt) in enumerate(zip(row.cells, vals)):
            c.width = Inches(anchos[ci]); c.text = ""
            if ri == 0:
                bs = OxmlElement("w:tcBorders"); e = OxmlElement("w:bottom"); e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "6"); bs.append(e); c._tc.get_or_add_tcPr().append(bs)
            q = c.paragraphs[0]; q.paragraph_format.first_line_indent = Inches(0); q.paragraph_format.line_spacing = 1
            q.paragraph_format.space_before = q.paragraph_format.space_after = Pt(2)
            for parte in re.split(r"(`[^`]+`)", str(txt)):
                if not parte: continue
                rr = q.add_run(parte.strip("`")); rr.font.size = Pt(tam); rr.bold = ri == 0
                if parte.startswith("`"): rr.font.name = "Courier New"; rr.font.size = Pt(tam - 1)
    if nota:
        q = p("", False); q.paragraph_format.line_spacing = 2; q.add_run("Nota. ").italic = True
        for parte in re.split(r"(`[^`]+`)", nota):
            if not parte: continue
            rr = q.add_run(parte.strip("`"))
            if parte.startswith("`"): rr.font.name = "Courier New"; rr.font.size = Pt(10.5)
    else:
        doc.add_paragraph().paragraph_format.line_spacing = 1
    return t



TITULO_DOC = "Proyecto integrador final: Sistema de Gestión Comercial Porcino (SGCP)"

def lista(items):
    for x in items:
        q = p(x, False); q.paragraph_format.left_indent = Inches(0.5); q.paragraph_format.first_line_indent = Inches(-0.25)
        q.runs[0].text = "• " + q.runs[0].text

# ---------------------------------------------------------------- portada
q = p(TITULO_DOC, False, True, centrado=True, interlineado=1.15)
q.paragraph_format.space_before = Pt(24); q.paragraph_format.space_after = Pt(6); q.runs[0].font.size = Pt(18)
q = p("Del requisito al software: construyendo una solución profesional", False, cursiva=True, centrado=True, interlineado=1.15)
q.paragraph_format.space_after = Pt(18)
q = p("", False, centrado=True, interlineado=1); q.paragraph_format.space_after = Pt(24); q.add_run().add_picture(str(LOGO), width=Inches(1.9))
for txt, neg in [("Integrantes:", True), ("Dario Haziel Tambo Parra", False), ("Angel Sebastian Eguez Mur", False), ("Sofia Cuellar Roca", False),
                 ("Victor Manuel Manrique Arancivia", False), ("", False), ("Materias:", True), ("Ingeniería de Software · Proyecto de Sistemas II", False),
                 ("", False), ("Docente:", True), ("Rolando Lara Sánchez", False), ("", False), ("Universidad del Valle · Bolivia", False), ("", False),
                 ("Fecha:", True), ("29 de noviembre de 2026", False)]:
    p(txt, False, neg, centrado=True, interlineado=1.15)
salto()
p("Índice", False, True, centrado=True)
indice_p = doc.add_paragraph()
salto()

# ---------------------------------------------------------------- 1
h("1. Introducción")
p("Este documento presenta el Proyecto integrador final del grupo: el **Sistema de Gestión Comercial Porcino (SGCP)**, un CRM de ventas "
  "para una chanchería de Santa Cruz de la Sierra. La chanchería compra canales y medias canales, las desposta en cortes y los vende a "
  "carnicerías, chicharronerías, restaurantes, revendedores y consumidores finales.")
p("El problema de fondo es que la venta ocurre en el canal personal del dueño, por WhatsApp o por llamada: el precio se acuerda de "
  "memoria, separado del costo de reposición del día, y lo despachado se anota en un cuaderno por orden de salida, no por cliente. Así, "
  "el saldo de cada cliente solo se conoce cuando el propio cliente lo reconoce. El margen entre mayorista y consumidor en Santa Cruz "
  "es el más alto del país, 13,3 Bs/kg, y el precio en gancho varió cerca de 26 % en seis semanas: equivocarse en el precio cuesta.")
p("La consigna pide cuatro entregables que correspondan al mismo sistema. Este documento dice dónde está cada uno, qué contiene y cómo "
  "se conectan entre sí, del requisito al código.")
tabla("Los cuatro entregables y dónde se encuentran",
      ["Entregable", "Archivo principal", "Complementos"],
      [["1. Especificación de Requerimientos (ERS)", "`02_Ingenieria_de_Software/Tareas_finales/ASA1 - Especificacion de Requerimientos - CRM Chancheria.docx`",
        "`00_Definicion/`: catálogo de casos de uso, matriz de trazabilidad y accesos por rol"],
       ["2. Modelo de diseño del software", "`02_Ingenieria_de_Software/Tareas_finales/Diagramas_SGCC_Completo.pdf`",
        "Modelos StarUML por tipo de diagrama, DER y BPMN en `02_Ingenieria_de_Software/`"],
       ["3. Implementación de patrones de diseño", "`02_Ingenieria_de_Software/Tareas_finales/Patrones_de_Diseno_SGCP.pdf`",
        "Código en SGCPapi (`src/SGCP.Api/Patrones/`) y SGCPuimovil; cada documento por separado en `02_Ingenieria_de_Software/Patrones de diseño/`"],
       ["4. Excel de gestión de sprints", "`02_Ingenieria_de_Software/Tareas_finales/Gestion_Sprints_SGCP.xlsx`",
        "Incluye el perfil y los requerimientos de `Formato Proyecto - SGCC Actualizado.xlsx` (hojas 6 y 7); reparto en `Reparto_del_SGCP/`"]],
      [1.7, 2.6, 2.2], 9.5,
      nota="Las rutas son relativas al repositorio SGCPdocumentacion, salvo el código, que está en los repositorios SGCPapi, SGCPuiweb y SGCPuimovil "
           "de la organización Sistema-de-Gestion-Comercial-Porcino en GitHub.")

# ---------------------------------------------------------------- 2
h("2. Entregable 1: Especificación de Requerimientos")
p("El documento ASA1 describe qué debe hacer el sistema y con qué restricciones. Sigue el formato de once secciones de la materia, con "
  "las preguntas y respuestas literales del levantamiento, y agrega el análisis de interesados, la clasificación MoSCoW y la matriz de "
  "verificación de cada requisito.")
tabla("Contenido de la especificación",
      ["Elemento", "Qué aporta"],
      [["21 requisitos funcionales y 6 no funcionales", "Qué hace el sistema y sus características de calidad: desempeño, disponibilidad sin conexión, seguridad de datos y usabilidad."],
       ["Interesados y roles", "Propietario, administración, ventas, finanzas, producción, almacén, repartidor y comprador, con los requisitos que le importan a cada uno."],
       ["Priorización MoSCoW", "Qué entra en la entrega (Must y Should) y qué queda para después (Could y Won't), con su justificación."],
       ["Condición de diseño central", "«Si cargar un pedido toma más tiempo que anotarlo en el cuaderno, el sistema no se usa»: el riesgo es de adopción, no tecnológico."],
       ["Matriz de verificación", "Cómo se comprueba cada requisito: prueba automática, guion de aceptación o inspección."]],
      [2.2, 4.3], 10)
p("Tres documentos de `00_Definicion/` completan la especificación con el estado actual del sistema. El **catálogo de casos de uso** "
  "describe los quince casos (CU01 a CU15), numerados de arriba hacia abajo como en el diagrama. La **matriz de trazabilidad** une cada "
  "caso con sus requisitos. La tabla de **accesos por rol** fija qué ve y qué gestiona cada uno de los nueve perfiles.")

# ---------------------------------------------------------------- 3
h("3. Entregable 2: Modelo de diseño del software")
h("3.1 Arquitectura", 2)
p("El SGCP tiene una API central y dos clientes. Toda regla de negocio y todo permiso viven en la API; los clientes solo muestran lo que "
  "la API les permite. Así la web y la aplicación no pueden contradecirse.")
tabla("Componentes del sistema",
      ["Componente", "Tecnología", "Responsabilidad"],
      [["SGCPapi", "ASP.NET Core 10, Entity Framework Core; MySQL y SQL Server", "Modelo de datos, reglas de negocio, permisos por rol con JWT y reportes en PDF y Excel."],
       ["SGCPuiweb", "ASP.NET Core MVC con vistas Razor", "Pantallas de todos los perfiles; cada menú y botón pide el mismo permiso que exige la API."],
       ["SGCPuimovil", "Android en Kotlin con Room", "Aplicación del repartidor: descarga sus entregas y registra la recepción con evidencia, aun sin conexión."],
       ["Integración continua", "GitHub Actions", "Cada pull request de la API se verifica contra MySQL y contra SQL Server."]],
      [1.3, 2.3, 2.9], 10)
h("3.2 Diagramas", 2)
p("El modelo de diseño está en StarUML y exportado a un solo PDF de 84 páginas. Cada caso de uso tiene sus diagramas de secuencia, "
  "actividad, colaboración y objetos, con el mismo número que en el diagrama de casos de uso.")
tabla("Diagramas del modelo de diseño",
      ["Diagrama", "Cantidad", "Qué muestra"],
      [["Casos de uso", "1", "Nueve actores y quince casos de uso"],
       ["Clases", "1", "Las entidades del dominio y sus relaciones, alineadas con la API"],
       ["Secuencia", "15", "El intercambio entre pantalla, API y base de datos en cada caso de uso"],
       ["Actividades", "15", "El flujo de trabajo de cada caso de uso con sus decisiones"],
       ["Colaboración", "15", "Los objetos que participan en cada caso y sus mensajes"],
       ["Objetos", "15", "Un ejemplo concreto de datos para cada caso"],
       ["Estados", "18", "El ciclo de vida de pedidos, órdenes, lotes, entregas, capturas sin conexión y otros"],
       ["Componentes y despliegue", "2", "Las piezas del sistema y dónde se ejecuta cada una"],
       ["BPMN", "2", "El proceso de pedido y despacho antes (AS-IS) y después (TO-BE) del sistema"],
       ["Entidad-relación", "1", "El modelo de la base de datos en notación de Chen"]],
      [1.6, 0.9, 4.0], 10)

# ---------------------------------------------------------------- 4
h("4. Entregable 3: Patrones de diseño implementados")
p("Elegimos siete patrones, cada uno para un problema concreto del proyecto y no para cumplir una lista. El entregable es un solo PDF de "
  "70 páginas que reúne, en este orden, los tres documentos de patrones: creacionales, estructurales y de comportamiento. Cada uno explica "
  "sus patrones con su diagrama; la tabla indica dónde está el código que los implementa.")
tabla("Patrones de diseño y el problema que resuelve cada uno",
      ["Patrón", "Tipo", "Problema del SGCP que resuelve", "Código", "Sprint"],
      [["Builder", "Creacional", "Armar el pedido paso a paso desde la cotización aceptada, conservando el precio y el margen acordados",
        "SGCPapi `Patrones/Comercial/PedidoBuilder.cs`", "1"],
       ["Factory Method", "Creacional", "Crear el resultado de una orden según sea faeneo (varios cortes por lote) o fabricación de un derivado",
        "SGCPapi `Patrones/Produccion/FabricaResultado.cs`", "2"],
       ["Strategy", "Comportamiento", "Resolver la condición comercial del despacho: contado o crédito, sin un if por cada caso",
        "SGCPapi `Patrones/Comercial/CondicionesDespacho.cs`", "3"],
       ["Command", "Comportamiento", "Guardar cada recepción capturada sin conexión como una orden que se reintenta sin duplicarse",
        "SGCPuimovil `ComandoEnvio.kt` y `ColaRecepciones.kt`", "3"],
       ["State", "Comportamiento", "Controlar los estados de envío de cada captura: pendiente, enviando, confirmada, en conflicto",
        "SGCPuimovil `EstadoEnvio.kt`", "3"],
       ["Adapter", "Estructural", "Hablar con un proveedor de facturación en línea sin acoplarse a él; hoy queda el adaptador «no configurado»",
        "SGCPapi `Patrones/Fiscal/ProveedorFiscalAdapter.cs`", "4"],
       ["Facade", "Estructural", "Una sola entrada para los reportes, que cruzan clientes, pedidos, pagos, producción y entregas",
        "SGCPapi `Patrones/Reportes/ReportesFacade.cs`", "4"]],
      [1.0, 1.0, 2.4, 1.6, 0.5], 9)
p("Los patrones tienen pruebas: el verificador de la API ejecuta 248 comprobaciones contra la base real, y la aplicación Android tiene "
  "pruebas unitarias de la cola de recepciones y de las transiciones de estado.")

# ---------------------------------------------------------------- 5
h("5. Entregable 4: Excel de gestión de sprints")
p("El Excel evidencia cómo se planificó, distribuyó, ejecutó y controló el proyecto. Las cifras de las hojas Resumen a 5 no están escritas "
  "a mano: son fórmulas sobre la evidencia tomada de GitHub y de git, así que se pueden auditar fila por fila. Las hojas 6 y 7 traen el "
  "formato de proyecto de la materia, del que salió el alcance de cada sprint.")
tabla("Hojas del Excel de gestión de sprints",
      ["Hoja", "Pregunta que responde", "Contenido"],
      [["Resumen", "¿Cómo fue el proyecto?", "Equipo Scrum, los cinco sprints con su objetivo, fechas reales, PR, commits y revisión cruzada, y su gráfico"],
       ["1 Planificación", "¿Qué se planificó?", "Objetivo del producto, requisitos y casos de uso por sprint, Definición de Terminado y reglas de planificación"],
       ["2 Distribución", "¿Quién hizo qué?", "Las veinte tareas S1-P1 a S5-P4, con su responsable, repositorio, commits y PR"],
       ["3 Ejecución (PR)", "¿Qué se entregó?", "Los 62 pull requests de los cuatro repositorios, con autor, fechas y quién los fusionó"],
       ["4 Commits", "¿Cuándo se trabajó?", "Los 100 commits de main con su fecha, autor y mensaje"],
       ["5 Control", "¿Cómo se controló?", "Trabajo por integrante y sprint, avance acumulado por día e incidencias con su acción correctiva"],
       ["6 Perfil", "¿Qué se acordó hacer?", "Perfil del proyecto: justificación, alcances, restricciones, equipo, planificación y herramientas"],
       ["7 Requerimientos", "¿Qué entra en cada sprint?", "Product Backlog: actores, requerimientos funcionales y no funcionales con su parámetro de aceptación, y el Sprint Backlog de cada sprint"]],
      [1.4, 1.7, 3.4], 10)
p("El control mostró algo que reconocemos: solo el 36 % de los PR fusionados lo fusionó otro integrante. La regla del equipo dice que el "
  "autor no fusiona su propio PR, y el apuro de los plazos la rompió. Por eso figura en el Excel como incidencia abierta, con el indicador "
  "que la mide en cada sprint.")

# ---------------------------------------------------------------- 6
h("6. Trazabilidad entre los entregables")
p("La consigna exige que los cuatro entregables correspondan al mismo sistema. La tabla sigue un hilo por sprint, del requisito al código "
  "y a la evidencia de gestión:")
tabla("Del requisito al software, sprint por sprint",
      ["Sprint", "Requisitos (ERS)", "Casos de uso (diseño)", "Patrón (código)", "Evidencia (Excel)"],
      [["1", "RF-01, 02, 03, 10, 12, 13", "CU01, CU03, CU05–CU09", "Builder", "Tareas S1-P1 a S1-P4"],
       ["2", "RF-04, 17, 18, 20", "CU10, CU11", "Factory Method", "Tareas S2-P1 a S2-P4"],
       ["3", "RF-05, 06, 07, 08, 19", "CU12, CU13", "Strategy, Command, State", "Tareas S3-P1 a S3-P4"],
       ["4", "RF-11 (condicional), 14, 15", "CU02, CU04, CU08, CU14", "Adapter, Facade", "Tareas S4-P1 a S4-P4"],
       ["5", "Correcciones de RF entregados", "CU01–CU15", "—", "Tareas S5-P1 a S5-P4 e incidencias"]],
      [0.6, 1.7, 1.6, 1.4, 1.2], 9.5)

# ---------------------------------------------------------------- 7
h("7. Gestión ágil y defensa individual")
p("El proyecto se gestionó con Scrum y prácticas técnicas de XP; la justificación está en el trabajo «Elección de la mejor metodología "
  "ágil», en la misma carpeta. Cada integrante defiende la parte que construyó y la responsabilidad que tuvo:")
tabla("Qué defiende cada integrante",
      ["Integrante", "Rol", "Qué puede defender"],
      [["Dario Haziel Tambo Parra", "Developer (P1)", "La API: modelo de datos, reglas de negocio, permisos por rol, Builder, Factory Method, Strategy, Adapter y Facade."],
       ["Angel Sebastian Eguez Mur", "Developer (P2)", "La web y la aplicación Android: captura sin conexión, sincronización, Command y State."],
       ["Sofia Cuellar Roca", "Product Owner (P3)", "La especificación, la priorización MoSCoW, los criterios de aceptación y la validación de cada sprint."],
       ["Victor Manuel Manrique Arancivia", "Scrum Master (P4)", "La planificación de sprints, el modelo de diseño UML, las pruebas y el Excel de gestión."]],
      [2.0, 1.3, 3.2], 10)

# ---------------------------------------------------------------- 8
h("8. Conclusiones")
p("Los cuatro entregables son vistas del mismo sistema: la especificación dice qué hacer, el modelo de diseño dice cómo se organiza, los "
  "patrones resuelven problemas concretos en el código y el Excel muestra cómo se gestionó. Cada requisito se puede seguir hasta un caso "
  "de uso, un diagrama, un archivo de código y una tarea con responsable.")
p("Lo que queda por cerrar también está a la vista: los dos requisitos pendientes de confirmar con una chanchería real, la facturación en "
  "línea, que depende de un proveedor todavía no elegido, y la revisión cruzada de los pull requests, que el equipo debe mejorar.")

# ---------------------------------------------------------------- referencias
salto()
h("Referencias")
for antes, titulo, despues in [
    ("Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). ", "Design patterns: Elements of reusable object-oriented software", ". Addison-Wesley."),
    ("Pressman, R. S. (2010). ", "Ingeniería del software: Un enfoque práctico", " (7.ª ed.). McGraw-Hill."),
    ("Schwaber, K., & Sutherland, J. (2020). ", "La Guía Scrum", ". https://scrumguides.org/"),
    ("Sommerville, I. (2011). ", "Ingeniería de software", " (9.ª ed.). Pearson Educación."),
    ("Tambo Parra, D. H., Eguez Mur, A. S., Cuellar Roca, S., & Manrique Arancivia, V. M. (2026). ", "Sistema de Gestión Comercial Porcino",
     " [Repositorios de software y documentación]. GitHub, organización Sistema-de-Gestion-Comercial-Porcino.")]:
    q = p("", False); q.paragraph_format.left_indent = Inches(0.5); q.paragraph_format.first_line_indent = Inches(-0.5)
    q.add_run(antes); q.add_run(titulo).italic = True; q.add_run(despues)

# ---------------------------------------------------------------- índice: campo TOC con resultado guardado
def campo_toc(paginas):
    def run_fld(tipo):
        r = OxmlElement("w:r"); f = OxmlElement("w:fldChar"); f.set(qn("w:fldCharType"), tipo); r.append(f); return r
    parrafos = []
    for i, (nivel, texto) in enumerate(TITULOS):
        pp = OxmlElement("w:p"); ppr = OxmlElement("w:pPr")
        tabs = OxmlElement("w:tabs"); tb = OxmlElement("w:tab"); tb.set(qn("w:val"), "right"); tb.set(qn("w:leader"), "dot"); tb.set(qn("w:pos"), "9350"); tabs.append(tb); ppr.append(tabs)
        sp = OxmlElement("w:spacing"); sp.set(qn("w:line"), "360"); sp.set(qn("w:lineRule"), "auto"); sp.set(qn("w:before"), "0"); sp.set(qn("w:after"), "0"); ppr.append(sp)
        ind = OxmlElement("w:ind"); ind.set(qn("w:left"), str(0 if nivel == 1 else 360)); ind.set(qn("w:firstLine"), "0"); ppr.append(ind)
        pp.append(ppr)
        if i == 0:
            pp.append(run_fld("begin"))
            r = OxmlElement("w:r"); it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = ' TOC \\o "1-2" \\h \\z \\u '; r.append(it); pp.append(r)
            pp.append(run_fld("separate"))
        r = OxmlElement("w:r"); t = OxmlElement("w:t"); t.set(qn("xml:space"), "preserve"); t.text = texto; r.append(t); pp.append(r)
        r = OxmlElement("w:r"); r.append(OxmlElement("w:tab")); pp.append(r)
        r = OxmlElement("w:r"); t = OxmlElement("w:t"); t.text = str(paginas.get(texto, "")); r.append(t); pp.append(r)
        if i == len(TITULOS) - 1: pp.append(run_fld("end"))
        parrafos.append(pp)
    return parrafos

def guardar(paginas, ruta):
    padre = indice_p._p.getparent(); pos = padre.index(indice_p._p)
    viejos = getattr(guardar, "previos", [])
    for v in viejos: padre.remove(v)
    nuevos = campo_toc(paginas)
    for k, pp in enumerate(nuevos): padre.insert(pos + 1 + k, pp)
    guardar.previos = nuevos
    doc.core_properties.title = TITULO_DOC
    doc.core_properties.author = "Dario Haziel Tambo Parra; Angel Sebastian Eguez Mur; Sofia Cuellar Roca; Victor Manuel Manrique Arancivia"
    doc.core_properties.language = "es-BO"
    doc.save(ruta)

def paginas_reales(ruta):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", d, ruta], check=True, capture_output=True)
        pdf = os.path.join(d, Path(ruta).stem + ".pdf")
        n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
        txt = [subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), "-layout", pdf, "-"], capture_output=True, text=True).stdout for i in range(1, n + 1)]
    pags = {}
    for nivel, titulo in TITULOS:
        clave = re.sub(r"\s+", " ", titulo)
        for i in range(3, n + 1):        # desde la página 3: 1 es portada, 2 el índice
            if any(re.sub(r"\s+", " ", l).strip() == clave for l in txt[i - 1].splitlines()):
                pags[titulo] = i; break
    return pags, n


salida = os.path.abspath(sys.argv[1])
pags = {t: 0 for _, t in TITULOS}
for vuelta in range(3):
    guardar(pags, salida)
    nuevas, n = paginas_reales(salida)
    faltan = [t for _, t in TITULOS if t not in nuevas]
    assert not faltan, faltan
    if nuevas == pags: break
    pags = nuevas
print(salida, n, "páginas;", len(TITULOS), "títulos en el índice")
