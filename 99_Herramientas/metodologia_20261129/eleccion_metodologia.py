"""Genera el Word «Elección de la mejor metodología ágil para el SGCP» (APA 7).

Uso: python3 eleccion_metodologia.py <salida.docx>
Tarea grupal de la Clase XXX (Unidad 5). Formato y ayudantes copiados de agilidad_20261123/agilidad_en_accion.py.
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



TITULO_DOC = "Elección de la mejor metodología ágil para el SGCP"

def lista(items):
    for x in items:
        q = p(x, False); q.paragraph_format.left_indent = Inches(0.5); q.paragraph_format.first_line_indent = Inches(-0.25)
        q.runs[0].text = "• " + q.runs[0].text

# ---------------------------------------------------------------- portada
q = p(TITULO_DOC, False, True, centrado=True, interlineado=1.15)
q.paragraph_format.space_before = Pt(24); q.paragraph_format.space_after = Pt(6); q.runs[0].font.size = Pt(18)
q = p("Trabajo grupal «Elección de la Mejor Metodología Ágil para Desarrollo de Software»", False, cursiva=True, centrado=True, interlineado=1.15)
q.paragraph_format.space_after = Pt(18)
q = p("", False, centrado=True, interlineado=1); q.paragraph_format.space_after = Pt(24); q.add_run().add_picture(str(LOGO), width=Inches(1.9))
for txt, neg in [("Integrantes:", True), ("Dario Haziel Tambo Parra", False), ("Angel Sebastian Eguez Mur", False), ("Sofia Cuellar Roca", False),
                 ("Victor Manuel Manrique Arancivia", False), ("", False), ("Materia:", True), ("Ingeniería de Software", False), ("", False),
                 ("Docente:", True), ("Rolando Lara Sánchez", False), ("", False), ("Universidad del Valle · Bolivia", False), ("", False),
                 ("Fecha:", True), ("29 de noviembre de 2026", False)]:
    p(txt, False, neg, centrado=True, interlineado=1.15)
salto()

p("Índice", False, True, centrado=True)
indice_p = doc.add_paragraph()
salto()

# ---------------------------------------------------------------- 1
h("1. Introducción")
p("Este trabajo elige la metodología ágil más adecuada para nuestro proyecto: el **Sistema de Gestión Comercial Porcino (SGCP)**, "
  "el CRM de ventas de una chanchería de Santa Cruz de la Sierra. La chanchería compra canales, las desposta en cortes y los vende a "
  "carnicerías, chicharronerías, restaurantes y consumidores finales. El sistema tiene una API en ASP.NET Core con MySQL y SQL Server, "
  "una web MVC y una aplicación Android, y lo construimos cuatro estudiantes en sprints desde noviembre de 2026.")
p("Elegir una metodología «en abstracto» no tiene sentido: Pressman (2010) recuerda que nadie está contra la agilidad y que la pregunta "
  "real es cuál es la mejor forma de lograrla en un contexto dado. Por eso primero fijamos el contexto y después comparamos.")
tabla("Contexto del proyecto que condiciona la elección",
      ["Factor", "Situación en el SGCP"],
      [["Equipo", "Cuatro estudiantes con roles fijos: dos desarrolladores (API; web y Android), una Product Owner y un Scrum Master."],
       ["Lugar de trabajo", "No compartimos un espacio diario: coincidimos en clase y el resto del tiempo trabajamos a distancia."],
       ["Cliente", "El propietario de la chanchería no está disponible todos los días; la Product Owner lo representa."],
       ["Requisitos", "Cambian: el tema del proyecto cambió el 7 de octubre y en noviembre se pidió un segundo motor de base de datos."],
       ["Entregas exigidas", "Documento de requerimientos, diseño UML, patrones de diseño y un Excel de gestión de sprints."],
       ["Riesgo principal", "De adopción: si cargar un pedido toma más tiempo que anotarlo en el cuaderno, el sistema no se usa."]],
      [1.6, 4.9], 10)
p("Comparamos tres metodologías. **Scrum** y la **Programación extrema (XP)** son las más difundidas, y XP se desarrolló en la Clase "
  "XXIX. **Crystal Clear** se vio en la Clase XXX y está pensada justamente para equipos pequeños como el nuestro, así que es una "
  "alternativa real y no un relleno. Lean, también vista en la Clase XXX, quedó fuera porque es una filosofía de mejora (eliminar "
  "desperdicio, respetar a las personas) más que un proceso con roles e iteraciones; la tomamos como complemento, no como rival.")

# ---------------------------------------------------------------- 2
h("2. Las tres metodologías")
h("2.1 Scrum", 2)
p("Scrum es un marco de trabajo para equipos pequeños que entregan valor en iteraciones de duración fija llamadas sprints, de un mes o "
  "menos (Schwaber y Sutherland, 2020). Define tres responsabilidades: el **Product Owner**, que ordena el Product Backlog y maximiza el "
  "valor; el **Scrum Master**, que cuida que el equipo aplique Scrum y quita impedimentos; y los **Developers**, que construyen el incremento.")
p("Cada sprint tiene cuatro eventos: Sprint Planning, Daily Scrum de 15 minutos, Sprint Review con los interesados y Sprint "
  "Retrospective. Sus artefactos son el Product Backlog, el Sprint Backlog y el Incremento, cada uno con un compromiso: el objetivo del "
  "producto, el objetivo del sprint y la Definición de Terminado. Scrum no prescribe prácticas técnicas: dice cómo organizar el trabajo, "
  "no cómo programarlo.")
h("2.2 Programación extrema (XP)", 2)
p("XP, propuesta por Kent Beck, se apoya en cinco valores: comunicación, simplicidad, retroalimentación, valentía y respeto (Beck y "
  "Andres, 2004). Organiza el trabajo en cuatro actividades: **planeación** con historias de usuario, **diseño** simple con refactorización, "
  "**codificación** en parejas con las pruebas unitarias escritas antes del código e integración continua, y **pruebas** unitarias y de "
  "aceptación (Pressman, 2010).")
p("Su fuerza está en la excelencia técnica: entregas pequeñas y frecuentes, cada cambio respaldado por pruebas automáticas y un cliente "
  "en el sitio que responde dudas al momento. Pide diseñar solo para la necesidad de hoy y evitar la documentación voluminosa.")
h("2.3 Crystal Clear", 2)
p("Crystal es una familia de metodologías de Alistair Cockburn que pone en el centro a las personas y su comunicación. Cada variante "
  "tiene un «color» según el tamaño del equipo y la criticidad del sistema; Crystal Clear es la más ligera, para equipos de hasta seis "
  "desarrolladores que trabajan en un mismo espacio (Cockburn, 2004).")
p("No fija herramientas ni técnicas al inicio: el equipo las decide según el proyecto. Sus prácticas son el desarrollo iterativo e "
  "incremental, la participación activa del usuario y el cumplimiento de compromisos. Cockburn agrega propiedades como la entrega "
  "frecuente, la mejora reflexiva y la comunicación «osmótica», que surge de compartir el mismo ambiente de trabajo.")

# ---------------------------------------------------------------- 3
h("3. Cuadro comparativo de ventajas y desventajas")
tabla("Características principales de las tres metodologías",
      ["Aspecto", "Scrum", "XP", "Crystal Clear"],
      [["Enfoque", "Gestión del trabajo en iteraciones", "Prácticas técnicas de programación", "Personas y comunicación"],
       ["Iteración", "Sprint fijo de un mes o menos", "Entregas de una a tres semanas", "Iteraciones con límite de tiempo, sin duración fija"],
       ["Roles", "Product Owner, Scrum Master, Developers", "Cliente, programadores, entrenador, rastreador", "Patrocinador, diseñador líder, programadores, usuario experto"],
       ["Prácticas técnicas", "No las prescribe", "Pruebas primero, parejas, refactorización, integración continua", "Las elige el equipo"],
       ["Documentación", "Backlogs e incremento; lo demás lo decide el equipo", "Mínima: el código y las pruebas", "Ligera, según el proyecto"],
       ["Equipo ideal", "Diez personas o menos", "Pequeño, en el mismo lugar", "Hasta seis, en el mismo espacio"]],
      [1.3, 1.75, 1.75, 1.7], 9.5)
tabla("Ventajas y desventajas de cada metodología para el SGCP",
      ["Metodología", "Ventajas", "Desventajas"],
      [["Scrum",
        "Roles fijos que coinciden con los nuestros. Sprints que dan fechas claras y se registran en el Excel que pide el docente. La Sprint "
        "Review fuerza a mostrar software funcionando. La retrospectiva obliga a mejorar el proceso cada sprint.",
        "No dice cómo asegurar la calidad del código: sin prácticas técnicas propias, un sprint puede «terminar» con errores. La Daily "
        "presencial es difícil con horarios de estudiantes. El Product Owner es un estudiante que representa al dueño, no el dueño."],
       ["XP",
        "Las pruebas automáticas y la integración continua detectan errores temprano. El diseño simple evita construir lo que nadie pidió. "
        "Absorbe bien los cambios de requisitos.",
        "La programación en parejas exige coincidir en horario y lugar. Pide un cliente en el sitio, y el propietario no lo está. Su "
        "documentación mínima choca con las entregas exigidas (requerimientos, UML, patrones)."],
       ["Crystal Clear",
        "Pensada para equipos de nuestro tamaño. Flexible: el equipo ajusta el proceso. Da mucha importancia a la reflexión y a la "
        "comunicación.",
        "Supone que el equipo comparte el mismo espacio, y nosotros no. Al no fijar roles ni artefactos, deja poca evidencia formal de la "
        "gestión. Como advierte la Clase XXX, exige experiencia para aplicarla bien."]],
      [1.1, 2.7, 2.7], 9.5)

# ---------------------------------------------------------------- 4
h("4. Reflexión crítica y elección")
p("Para no elegir por costumbre, puntuamos cada metodología de 1 (encaja mal) a 5 (encaja muy bien) en seis criterios que salen del "
  "contexto de la Tabla 1. A cada criterio le asignamos un peso según cuánto pesa en nuestro proyecto; el puntaje final es la suma "
  "de puntaje por peso.")
CRIT = [("Encaje con un equipo de cuatro sin espacio común diario", 20, 4, 3, 2),
        ("Evidencia de gestión que pide la materia (sprints, roles, Excel)", 20, 5, 2, 2),
        ("Manejo de requisitos cambiantes", 15, 4, 5, 4),
        ("Calidad técnica y pruebas", 15, 3, 5, 3),
        ("Participación posible del cliente (no está todos los días)", 15, 4, 2, 3),
        ("Estructura clara para un equipo con poca experiencia", 15, 4, 3, 2)]
tot = [sum(c[1] * c[2 + i] for c in CRIT) / 100 for i in range(3)]
tabla("Matriz de decisión ponderada",
      ["Criterio", "Peso", "Scrum", "XP", "Crystal Clear"],
      [[c[0], f"{c[1]} %", str(c[2]), str(c[3]), str(c[4])] for c in CRIT]
      + [["Puntaje ponderado (sobre 5)", "100 %", f"{tot[0]:.2f}".replace(".", ","), f"{tot[1]:.2f}".replace(".", ","), f"{tot[2]:.2f}".replace(".", ",")]],
      [3.0, 0.7, 0.9, 0.9, 1.0], 10,
      nota="Los puntajes son el juicio del equipo a partir de la Tabla 3. Los pesos se acordaron antes de puntuar, para no ajustarlos al resultado.")
p(f"**Elegimos Scrum**, con {tot[0]:.2f}".replace(".", ",") + " puntos. Las razones son tres:")
lista(["**Encaja con cómo ya está organizado el equipo.** Sofía ordena los requisitos y valida lo construido (Product Owner); Victor "
       "coordina los sprints, los diagramas y las pruebas (Scrum Master); Dario y Angel construyen (Developers). Scrum nombra esos roles; "
       "no hay que inventarlos.",
       "**Deja la evidencia que la materia exige.** El Proyecto integrador final pide un Excel de gestión de sprints; Scrum genera "
       "naturalmente el Product Backlog, el Sprint Backlog y el resultado de cada sprint.",
       "**Responde al riesgo real del proyecto.** El riesgo es de adopción, no tecnológico. La Sprint Review obliga a mostrar al negocio "
       "software que funcione y a medir si cargar un pedido es más rápido que el cuaderno, en vez de descubrirlo al final."])
p("La elección tiene un costo que reconocemos: Scrum no asegura la calidad del código. XP ganó con claridad en ese criterio, así que no "
  "la descartamos del todo: **tomamos de XP sus prácticas técnicas** (pruebas automáticas, integración continua, diseño simple, "
  "entregas pequeñas) y las metemos dentro de la Definición de Terminado de Scrum. Lo que no adoptamos es la programación en parejas, "
  "porque nuestros horarios no coinciden; la reemplaza la revisión de cada pull request por otro integrante.")
p("Crystal Clear quedó última no por ser mala, sino porque su supuesto central, compartir el mismo espacio de trabajo, es justo lo que "
  "no tenemos. De ella y de Lean rescatamos una idea: la retrospectiva debe terminar en una mejora concreta, y el trabajo que no aporta "
  "valor al cliente es desperdicio.")

# ---------------------------------------------------------------- 5
h("5. Cómo implementamos Scrum en el SGCP")
h("5.1 Roles", 2)
tabla("Responsabilidades de Scrum asignadas en el equipo",
      ["Responsabilidad", "Integrante", "Qué hace en el SGCP"],
      [["Product Owner", "Sofia Cuellar Roca", "Ordena el Product Backlog por prioridad MoSCoW, escribe los criterios de aceptación y el guion de "
        "prueba de cada sprint, y valida el incremento. Representa al propietario de la chanchería."],
       ["Scrum Master", "Victor Manuel Manrique Arancivia", "Planifica los sprints, actualiza los diagramas, ejecuta las pruebas, quita "
        "impedimentos y cierra cada sprint con su versión."],
       ["Developer", "Dario Haziel Tambo Parra", "API: modelo de datos, reglas de negocio, permisos y endpoints."],
       ["Developer", "Angel Sebastian Eguez Mur", "Web MVC y aplicación Android del repartidor."]],
      [1.3, 2.0, 3.2], 10)
h("5.2 Artefactos y compromisos", 2)
tabla("Artefactos de Scrum en el proyecto",
      ["Artefacto", "Dónde vive", "Compromiso"],
      [["Product Backlog", "Hoja «Product Backlog» del Excel del proyecto: 21 RF y 6 RNF agrupados en 15 casos de uso",
        "Objetivo del producto: que cargar un pedido tome menos tiempo que anotarlo en el cuaderno, con el precio ligado al costo del día."],
       ["Sprint Backlog", "Hoja de planificación de sprints del Excel y un documento de reparto por sprint e integrante",
        "Objetivo del sprint, por ejemplo: «Producción, inventario y control de frío funcionando» en el Sprint 2."],
       ["Incremento", "Ramas fusionadas en los repositorios de la API, la web, la aplicación y la documentación",
        "Definición de Terminado (sección 5.4)."]],
      [1.3, 2.6, 2.6], 10)
h("5.3 Eventos", 2)
p("Los eventos se adaptan a que no compartimos un espacio diario, sin quitarles su propósito:")
tabla("Eventos de Scrum adaptados al equipo",
      ["Evento", "Cuándo y cuánto", "Cómo lo hacemos"],
      [["Sprint", "Una semana", "Sprint corto porque la materia entrega cada semana; el reparto prevé cinco sprints, el último de reserva."],
       ["Sprint Planning", "Inicio del sprint, 45 min", "La Product Owner presenta los RF del sprint; el equipo los parte en tareas con el código "
        "de parte (S2-P1, S2-P2…) y fija el objetivo del sprint."],
       ["Daily Scrum", "Cada día, 15 min", "En persona los días de clase y por llamada los demás: avance hacia el objetivo, lo que sigue y lo "
        "que bloquea."],
       ["Sprint Review", "Cierre del sprint, 1 h", "Se recorre la guía de prueba del sprint sobre el sistema funcionando, perfil por perfil. "
        "Cuando sea posible, con el propietario de una chanchería real."],
       ["Sprint Retrospective", "Después de la Review, 30 min", "Cada uno dice qué funcionó y qué no; se sale con una sola mejora concreta "
        "para el sprint siguiente."]],
      [1.4, 1.5, 3.6], 10)
h("5.4 Definición de Terminado con prácticas de XP", 2)
p("Una tarea está terminada solo si cumple todo lo siguiente. Aquí es donde entran las prácticas técnicas de XP:")
lista(["Está en una rama propia con pull request, y otro integrante la revisó (reemplaza a la programación en parejas).",
       "Las pruebas automáticas pasan en la integración continua contra MySQL y SQL Server (pruebas e integración continua de XP).",
       "Cumple el criterio de aceptación del Excel y la Product Owner lo validó con el guion de prueba.",
       "La web muestra a cada perfil solo lo que la API le permite.",
       "El README del repositorio tiene su fila de historial con la versión (vSPRINT.PARTE.PARCHE)."])
h("5.5 El SGCP visto como sprints", 2)
p("El orden de los sprints sale del problema del negocio. La causa raíz es que el precio se acuerda de memoria, separado del costo del "
  "día, y que lo despachado se anota en un cuaderno. Por eso el primer sprint ataca precio y pedido, y los siguientes completan la cadena:")
tabla("Sprints del SGCP y su relación con el problema",
      ["Sprint", "Contenido", "Qué resuelve del negocio"],
      [["1", "Acceso, usuarios, clientes, catálogo, costos, cotizaciones y pedidos", "El precio queda ligado al costo del día y el pedido al cliente."],
       ["2", "Producción, inventario, reservas, sanidad y frío", "Se sabe qué cortes hay y si están aptos antes de comprometerlos."],
       ["3", "Pagos, crédito, transporte, rutas, entregas y Android sin conexión", "El saldo de cada cliente se conoce sin esperar a que él lo reconozca."],
       ["4", "Reportes, portal del comprador, constancias y punto de integración fiscal", "El dueño ve márgenes y cobranza; el comprador, sus pedidos."],
       ["5", "Reserva: correcciones de la revisión y accesos por rol", "Lo que se corrió de los sprints anteriores."]],
      [0.7, 2.9, 2.9], 10)

# ---------------------------------------------------------------- 6
h("6. Presentación de resultados")
tabla("Resumen para la exposición",
      ["Lo que se pide", "Nuestra respuesta"],
      [["La metodología que eligieron", "Scrum, con las prácticas técnicas de XP dentro de su Definición de Terminado."],
       ["Las razones de la elección", "Sus roles coinciden con los del equipo; deja la evidencia de gestión que pide la materia; y la Sprint "
        "Review ataca el riesgo de adopción mostrando software que funciona. Obtuvo el mayor puntaje en la matriz ponderada."],
       ["Cómo la implementarían en el caso", "Sofía como Product Owner, Victor como Scrum Master, Dario y Angel como Developers; sprints "
        "semanales ordenados según el problema de la chanchería; Review con la guía de prueba de cada perfil; Definición de Terminado "
        "con pull request revisado e integración continua en dos motores."]],
      [2.0, 4.5], 10)

# ---------------------------------------------------------------- 7
h("7. Conclusiones")
p("No existe una metodología ágil mejor en general; existe la que mejor encaja con un equipo, un cliente y un problema concretos. "
  "Para el SGCP es Scrum, porque organiza a cuatro estudiantes que no comparten espacio y deja la evidencia de gestión que la materia exige.")
p("La reflexión crítica mostró también su punto débil: Scrum no dice cómo programar bien. Por eso la combinamos con las prácticas "
  "técnicas de XP, que fue la mejor en calidad. Y de Crystal Clear y Lean tomamos la idea de que el proceso se ajusta a las personas "
  "(Cockburn y Highsmith, 2001) y que todo lo que no le sirve al dueño de la chanchería es desperdicio.")

# ---------------------------------------------------------------- referencias
salto()
h("Referencias")
for antes, titulo, despues in [
    ("Beck, K., & Andres, C. (2004). ", "Extreme programming explained: Embrace change", " (2.ª ed.). Addison-Wesley."),
    ("Cockburn, A. (2004). ", "Crystal Clear: A human-powered methodology for small teams", ". Addison-Wesley."),
    ("Cockburn, A., & Highsmith, J. (2001). Agile software development: The people factor. ", "Computer, 34", "(11), 131–133. https://doi.org/10.1109/2.963450"),
    ("Poppendieck, M., & Poppendieck, T. (2003). ", "Lean software development: An agile toolkit", ". Addison-Wesley."),
    ("Pressman, R. S. (2010). ", "Ingeniería del software: Un enfoque práctico", " (7.ª ed.). McGraw-Hill."),
    ("Schwaber, K., & Sutherland, J. (2020). ", "La Guía Scrum", ". https://scrumguides.org/"),
    ("Tambo Parra, D. H., Eguez Mur, A. S., Cuellar Roca, S., & Manrique Arancivia, V. M. (2026). ", "Reparto del SGCP por sprint e integrante",
     " [Documento técnico no publicado]. Repositorio SGCPdocumentacion, Universidad del Valle.")]:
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
