"""Genera el informe final impreso del Proyecto integrador (carta vertical, APA 7): Markdown → Word → PDF.

Uso (desde SGCPdocumentacion, con los otros repositorios como carpetas hermanas):
    python3 99_Herramientas/informe_final_20261214/informe.py
Lee los datos de los entregables, no los copia a mano:
- el Excel de gestión de sprints (exportado a CSV con LibreOffice),
- las tablas del ASA1 (document.xml del Word),
- el catálogo de casos de uso y los modelos BPMN (.mdj),
- el código de los patrones desde origin/main de SGCPapi y SGCPuimovil.
Hace dos pasadas: la segunda escribe en el índice las páginas reales que encontró en el PDF de la primera.
Las figuras las prepara antes preparar_figuras.py.
"""
import csv, json, re, subprocess, sys, tempfile, zipfile
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
REPOS = RAIZ.parent
sys.path.insert(0, str(AQUI.parent / "pendientes_sgcp"))
import md_a_docx

FINALES = RAIZ / "02_Ingenieria_de_Software" / "Tareas_finales"
FIG = "Informe_final_figuras"
SALIDA_MD = RAIZ / "Reparto_del_SGCP" / "fuentes" / "Informe_final_SGCP.md"
SALIDA_DOCX = FINALES / "Proyecto_integrador_final_SGCP.docx"
FECHA = "15 de diciembre de 2026"

# ---------------------------------------------------------------- datos
def hojas_excel():
    t = tempfile.mkdtemp()
    subprocess.run(["soffice", "--headless", "--convert-to",
                    "csv:Text - txt - csv (StarCalc):44,34,76,1,,0,false,true,false,false,false,-1",
                    "--outdir", t, str(FINALES / "Gestion_Sprints_SGCP.xlsx")], check=True, capture_output=True)
    hojas = {}
    for f in Path(t).glob("*.csv"):
        filas = []
        for r in csv.reader(open(f, encoding="utf-8")):
            while r and not r[-1].strip(): r.pop()
            filas.append([c.strip() for c in r])
        hojas[f.stem.split("-", 1)[1]] = filas
    return hojas

def tablas_asa1():
    x = zipfile.ZipFile(FINALES / "ASA1 - Especificacion de Requerimientos - CRM Chancheria.docx").read("word/document.xml").decode()
    txt = lambda s: re.sub(r"\s+", " ", "".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", s.replace("</w:p>", "</w:p> ")))).strip()
    return [[[txt(c) for c in re.findall(r"<w:tc>.*?</w:tc>", r, re.S)] for r in re.findall(r"<w:tr[ >].*?</w:tr>", t, re.S)]
            for t in re.findall(r"<w:tbl>.*?</w:tbl>", x, re.S)]

def catalogo_cu():
    filas = []
    for l in open(RAIZ / "00_Definicion" / "Catalogo_casos_de_uso.md", encoding="utf-8"):
        m = re.match(r"\| (CU\d\d) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|", l)
        if m: filas.append([g.strip() for g in m.groups()])
    return filas

def secciones_web():
    """Sección del menú que implementa cada caso, tal como la escribe el diagrama de casos de uso."""
    t = subprocess.run(["pdftotext", "-raw", str(RAIZ / "02_Ingenieria_de_Software" / "PDFDiagramas" / "01_Casos_de_Uso" / "Casos_de_Uso_SGCP.pdf"), "-"],
                       capture_output=True, text=True).stdout
    t = re.sub(r"\s+", " ", t)
    return {m.group(1): m.group(2).strip() for m in re.finditer(r"(CU\d\d) · [^(]+\(([^)]+)\)", t)}

def pasos_bpmn(nombre):
    d = json.load(open(RAIZ / "02_Ingenieria_de_Software" / "BPMN_Horizontal" / f"{nombre}.mdj", encoding="utf-8"))
    ids, carril, flujos = {}, {}, []
    def recorrer(n, c=None):
        if isinstance(n, dict):
            if "_id" in n: ids[n["_id"]] = n
            t = n.get("_type", "")
            if t == "BPMNLane": c = n.get("name")
            elif t.startswith("BPMN") and not t.endswith("View") and c: carril.setdefault(n["_id"], c)
            if t == "BPMNSequenceFlow": flujos.append((n["source"]["$ref"], n["target"]["$ref"]))
            for k, v in n.items():
                if k != "_parent": recorrer(v, c)
        elif isinstance(n, list):
            for v in n: recorrer(v, c)
    recorrer(d)
    sig = defaultdict(list)
    for a, b in flujos: sig[a].append(b)
    destinos = {b for _, b in flujos}
    cola = [i for i, n in ids.items() if n.get("_type") == "BPMNStartEvent"] or [a for a, _ in flujos if a not in destinos]
    orden, vistos = [], set()
    while cola:
        x = cola.pop(0)
        if x in vistos: continue
        vistos.add(x); orden.append(x); cola += sig[x]
    orden += [i for i, n in ids.items() if n.get("_type", "").endswith("Task") and i not in vistos]
    return [(carril.get(x, "—"), ids[x]["_type"][4:-4], ids[x].get("name", "").strip())
            for x in orden if ids[x].get("_type", "").endswith("Task")]

def codigo(repo, ruta, desde, hasta):
    texto = subprocess.run(["git", "show", f"origin/main:{ruta}"], cwd=REPOS / repo, capture_output=True, text=True, check=True).stdout
    return "\n".join(texto.splitlines()[desde - 1:hasta])

# ---------------------------------------------------------------- formato
tablas, figuras = [0], [0]
def tabla(titulo, cabecera, filas, nota=None):
    tablas[0] += 1
    out = [f"**Tabla {tablas[0]}**", "", f"*{titulo}*", "", "| " + " | ".join(cabecera) + " |", "|" + "---|" * len(cabecera)]
    out += ["| " + " | ".join(str(c).replace("|", "\\|").replace("\n", " ") for c in f) + " |" for f in filas]
    if nota: out += ["", f"*Nota.* {nota}"]
    return "\n".join(out) + "\n"

def figura(titulo, archivo, nota=None, ancho=None, alto=None):
    figuras[0] += 1
    if alto:
        from PIL import Image
        w, h = Image.open(FINALES / FIG / archivo).size
        ancho = round(min(ancho or 6.5, alto * w / h), 2)
    alt = titulo + (f"|ancho={ancho}" if ancho else "")
    out = [f"**Figura {figuras[0]}**", "", f"*{titulo}*", "", f"![{alt}](../../02_Ingenieria_de_Software/Tareas_finales/{FIG}/{archivo})", ""]
    if nota: out.append(f"*Nota.* {nota}\n")
    return "\n".join(out)

def figuras_bpmn(nombre, titulo, archivo):
    """Una figura por tramo del BPMN, con los títulos que dejó preparar_figuras.py en <archivo>.json."""
    tramos = json.load(open(FINALES / FIG / f"{archivo}.json", encoding="utf-8"))
    nota = ("Cada tramo ocupa una hoja y algunos van girados. Los tramos más anchos se parten en dos mitades: la segunda "
            "continúa la primera y repite los nombres de los carriles.")
    out = []
    for i, t in enumerate(tramos, 1):
        num, nom = re.match(r"(\d+)\s*·\s*(.+)", t).groups()
        if i > 1: out.append("\\nueva_hoja\n")     # cada tramo en su hoja
        # Alto máximo para que título de dos líneas, imagen y nota quepan en la misma hoja (9 pulgadas útiles).
        out.append(figura(f"{titulo}, tramo {num}: {nom.lower()}", f"{archivo}_{i:02d}.png", nota if i == 1 else None,
                          alto=7.0 if i == 1 else 7.6))
    out.append("\\nueva_hoja\n")     # la tabla de actividades que sigue empieza en hoja nueva
    return "".join(out)

def pct(x):
    try: return f"{float(x.replace('%', '').replace(',', '.')):.0f} %"
    except ValueError: return x

def rf(x): return re.sub(r"^(RN?F)-?0*(\d+)$", lambda m: f"{m.group(1)}-{int(m.group(2)):02d}", x.strip())

# ---------------------------------------------------------------- documento
def documento(paginas=None):
    tablas[0] = figuras[0] = 0
    H = hojas_excel(); A = tablas_asa1(); CU = catalogo_cu(); WEB = secciones_web()
    md = []; a = md.append
    a("# Proyecto integrador final: Sistema de Gestión Comercial Porcino (SGCP)\n")
    a("Informe final del proyecto\n")

    # Índice
    a("## Índice\n")
    a("@@INDICE_AQUI\n")

    # 1
    a("## 1. Introducción\n")
    a("Este informe presenta el Sistema de Gestión Comercial Porcino (SGCP), que desarrollamos para una chanchería de "
      "Santa Cruz de la Sierra. El negocio compra cerdos ya faenados, enteros o por mitades, los corta en piezas para la "
      "venta y los vende a carnicerías de mercado, chicharronerías, restaurantes, pensiones, revendedores y consumidores "
      "finales. El SGCP ordena esa venta de principio a fin: cotizaciones, pedidos, producción, inventario, entregas y "
      "cobranza.\n")
    a("El informe reúne los cuatro entregables del Proyecto integrador: la especificación de requerimientos, el modelo de "
      "diseño, los patrones de diseño implementados y la planilla de gestión de los sprints. Los cuatro describen el mismo "
      "sistema, y la sección 7 muestra cómo se conectan.\n")
    a("### 1.1 Problema\n")
    a("Hoy el dueño vende por WhatsApp o por teléfono. El precio se acuerda de memoria, sin compararlo con lo que le costó "
      "el producto ese día, y lo que sale se anota en un cuaderno en el orden en que se despacha, no por cliente. Por eso no "
      "se sabe cuánto debe cada cliente hasta que el propio cliente lo confirma.\n")
    a("Equivocarse en el precio o en el saldo cuesta dinero. En Santa Cruz, la diferencia entre el precio mayorista y el "
      "precio al consumidor es de 13,3 Bs/kg, la más alta del país, y el precio en gancho (el precio por kilo del cerdo ya "
      "faenado, que se entrega colgado de un gancho) varió cerca de 26 % en seis semanas de 2025.\n")
    a("### 1.2 Objetivo y condición de diseño\n")
    a("El objetivo es que registrar un pedido en el SGCP tome menos tiempo que anotarlo en el cuaderno, que el dueño vea "
      "cuánto gana con el precio que pone y que el saldo de cada cliente esté siempre a la vista. El documento del caso lo resume "
      "así: *si cargar un pedido toma más tiempo que anotarlo, el sistema no se usa*. El mayor riesgo del proyecto, entonces, "
      "es que el negocio no adopte el sistema, y las decisiones de diseño de este informe se tomaron con ese criterio.\n")
    a("### 1.3 Contenido del informe\n")
    a("La sección 2 resume la especificación de requerimientos (entregable 1); la 3, el diseño (entregable 2); la 4, los "
      "patrones de diseño (entregable 3); la 5, la implementación; la 6, la planilla de sprints (entregable 4); la 7, la "
      "relación entre el diseño y el software; y la 8, cómo se organizó el equipo. Los documentos completos se entregan en "
      "formato digital y se listan en el Anexo A; el Anexo B reúne todos los diagramas del sistema, uno por hoja.\n")

    # 2 ERS
    a("## 2. Especificación de requerimientos (Entregable 1)\n")
    req = {rf(r[0]): r for r in A[4][1:]}
    rnf = {rf(r[0]): r for r in A[5][1:]}
    mos = {rf(r[0]): r for r in A[9][1:]}
    a(f"El documento ASA1 describe qué debe hacer el sistema y con qué restricciones. Sigue el formato de once secciones de la "
      f"materia y define **{len(req)} requerimientos funcionales y {len(rnf)} no funcionales**, cada uno con prioridad, "
      "método de verificación (inspección, análisis, demostración o prueba) y estado. La seguridad (inicio de sesión, "
      "contraseña cifrada, bloqueo de cuenta y permisos por rol) se trata como requisito funcional.\n")
    a("### 2.1 Interesados\n")
    a(tabla("Interesados del sistema y requisitos que les importan", ["N.º", "Interesado", "Necesidad o interés", "Influencia / interés", "Requisitos"],
            [[r[0], r[1], r[2], r[3], r[5]] for r in A[2][1:]]))
    # Estado al cierre: la columna «Esta.» de la hoja 7 de la planilla (Hecho o Futuro), no el del ASA1 al especificar.
    estado_final = {}
    for r in H["7 Requerimientos"]:
        r = [c for c in r if c]
        if r and re.match(r"^RN?F-\d+$", r[0]) and r[-1] in ("Hecho", "Futuro"):
            estado_final.setdefault(rf(r[0]), r[-1])
    a("### 2.2 Requerimientos funcionales\n")
    a(tabla("Requerimientos funcionales con su prioridad y verificación",
            ["ID", "Requerimiento", "Prioridad", "MoSCoW", "Verif.", "Estado"],
            [[k, v[1], v[3], mos.get(k, ["", "", "", "—"])[3], v[4], estado_final.get(k, v[5])] for k, v in req.items()],
            "Verif.: I = inspección, A = análisis, D = demostración, T = prueba. MoSCoW: M = Must, S = Should, C = Could, W = Won't."))
    a("### 2.3 Requerimientos no funcionales\n")
    a(tabla("Requerimientos no funcionales (ISO 25010)", ["ID", "Característica", "Requerimiento", "Prioridad", "Verif."],
            [[k, v[1], v[2], v[3], v[4]] for k, v in rnf.items()]))
    conteo = defaultdict(int)
    for v in mos.values(): conteo[v[3]] += 1
    a("### 2.4 Priorización MoSCoW\n")
    a(f"La priorización usa MoSCoW (Clegg y Barker, 1994; Agile Business Consortium, 2014), que no forma parte de la "
      f"bibliografía base de la materia. Resultado: **{conteo['M']} Must, {conteo['S']} Should, {conteo['C']} Could y "
      f"{conteo['W']} Won't**. Lo Must y Should entra en los sprints; lo Could se hace si el sprint lo permite; lo Won't queda "
      "fuera de esta versión con su razón escrita.\n")
    fuera = [[k, v[2], v[3], v[4]] for k, v in mos.items() if v[3] in ("C", "W")]
    a(tabla("Requerimientos Could y Won't, con su justificación", ["ID", "Requerimiento", "MoSCoW", "Justificación"], fuera))

    # 3 Diseño
    a("## 3. Diseño del sistema (Entregable 2)\n")
    a("El modelo de diseño está hecho en StarUML: casos de uso, clases, quince casos con secuencia, actividad, colaboración y "
      "objetos, dieciocho máquinas de estados, componentes, despliegue, BPMN y el modelo entidad-relación. El juego completo "
      "(84 páginas) está en el archivo Diagramas_SGCP_Completo.pdf. Esta sección incluye los diagramas principales: casos "
      "de uso, arquitectura, el proceso propuesto, clases y un caso de uso completo. Todos los diagramas, uno por hoja, están en el Anexo B.\n")
    a("### 3.1 Casos de uso general\n")
    a("El diagrama tiene nueve actores y quince casos de uso, numerados de arriba hacia abajo. Superadministrador, "
      "Propietario y Administrador forman una jerarquía: cada nivel hereda los casos del inferior y suma los propios.\n")
    a("\\salto\n")
    a(figura("Diagrama de casos de uso general del SGCP", "F01_casos_de_uso.png", "Los casos de uso y sus actores se detallan en la tabla siguiente."))
    a(tabla("Casos de uso, actores, requisitos y sección del sistema que los implementa",
            ["CU", "Caso de uso", "Actores directos", "RF", "Sección de la web o Android"],
            [[c, n, act, rfs, WEB.get(c, "—")] for c, n, act, rfs in CU]))
    a("### 3.2 Arquitectura\n")
    a("El SGCP tiene una API central y dos clientes. Las reglas de negocio y los permisos están en la API; la web y la "
      "aplicación Android la consumen.\n")
    a(tabla("Componentes del sistema", ["Componente", "Tecnología", "Responsabilidad"], [
        ("SGCPapi", "ASP.NET Core 10, Entity Framework Core; MySQL y SQL Server", "Modelo de datos, reglas de negocio, permisos por rol con JWT, auditoría y reportes en PDF y Excel."),
        ("SGCPuiweb", "ASP.NET Core MVC con vistas Razor", "Pantallas de los nueve perfiles; cada menú y botón pide el mismo permiso que exige la API."),
        ("SGCPuimovil", "Android en Kotlin con Room (SQLite)", "Aplicación del repartidor: descarga sus entregas y registra la recepción con evidencia, aun sin conexión.")]))
    a(figura("Diagrama de componentes", "F02_componentes.png"))
    a(figura("Diagrama de despliegue", "F03_despliegue.png"))
    a("### 3.3 Flujo del proceso propuesto (TO-BE)\n")
    a("El BPMN propuesto muestra el negocio de la chanchería con el SGCP: las tareas de usuario las hace una persona y las tareas de "
      "servicio las resuelve el sistema (validar, calcular, guardar y auditar). Indica también dónde actúa cada patrón de "
      "diseño (Builder, Strategy, Factory Method y Facade). Tiene siete tramos, del 00 al 06, uno por figura.\n")
    a("\\salto\n")
    a(figuras_bpmn("BPMN_Propuesto", "BPMN del proceso propuesto (TO-BE) con el SGCP", "F05_bpmn_propuesto"))
    pares, actual = [], None
    for c, tipo, n in pasos_bpmn("BPMN_Propuesto"):
        if tipo == "User" or not pares or pares[-1][0] != c or pares[-1][2]:
            pares.append([c, n if tipo == "User" else "", n if tipo != "User" else ""])
        else:
            pares[-1][2] = n
    a(tabla("Actividades del proceso propuesto: lo que hace la persona y lo que hace el SGCP",
            ["Responsable", "Lo hace la persona", "Lo hace el SGCP"],
            [[c, u or "—", s.replace("En SGCP: ", "").replace("En SGCP (app): ", "App: ") or "—"] for c, u, s in pares]))
    a("### 3.4 Clases\n")
    a("El diagrama de clases tiene las entidades del dominio con las mismas propiedades que la API.\n")
    a("\\salto\n")
    a(figura("Diagrama de clases del SGCP", "F06_clases.png"))
    a("\\salto\n")
    a("### 3.5 Comportamiento: un caso completo\n")
    a("Del modelo de comportamiento se incluye la secuencia de CU09 Gestionar pedidos y la máquina de estados comercial "
      "del pedido. Los diagramas de los otros catorce casos están en Diagramas_SGCP_Completo.pdf.\n")
    a(figura("Diagrama de secuencia de CU09 Gestionar pedidos", "F08_secuencia_cu09.png", alto=6.2))
    a(figura("Estados comerciales del pedido", "F09_estados_pedido.png"))

    # 4 Patrones
    a("## 4. Patrones de diseño implementados (Entregable 3)\n")
    a("El sistema implementa siete patrones. Para cada uno se indica el problema que resuelve, el archivo donde está y un fragmento de su código.\n")
    PATRONES = [
        ("Builder", "Creacional", "Armar el pedido paso a paso desde la cotización aceptada, conservando el precio y el costo acordados para calcular el margen.",
         "SGCPapi", "src/SGCP.Api/Patrones/Comercial/PedidoBuilder.cs", 42, 58, "P1_builder.png", 1,
         "`Construir()` no deja crear un pedido incompleto (sin cliente, cotización, fecha futura o detalles) y calcula el costo y el margen estimados con los valores congelados al confirmar."),
        ("Factory Method", "Creacional", "Crear el resultado de una orden de producción según sea faeneo (cortes frescos) o fabricación de un derivado, sin un if por tipo.",
         "SGCPapi", "src/SGCP.Api/Patrones/Produccion/FabricaResultado.cs", 55, 77, "P2_factory_method.png", 2,
         "Cada fábrica concreta valida que el producto sea de su familia; el selector elige la fábrica por el tipo de orden."),
        ("Strategy", "Comportamiento", "Autorizar el despacho según la condición comercial: contado pagado o crédito vigente con importe suficiente.",
         "SGCPapi", "src/SGCP.Api/Patrones/Comercial/CondicionesDespacho.cs", 16, 45, "P3_strategy.png", 3,
         "Agregar una condición nueva es agregar una clase; el despacho no cambia."),
        ("Command", "Comportamiento", "Guardar cada recepción capturada sin conexión como una orden que se reintenta con la misma clave, sin duplicarse.",
         "SGCPuimovil", "app/src/main/java/bo/edu/univalle/sgcp/ComandoEnvio.kt", 60, 75, "P4_command.png", 3,
         "La orden lleva todo lo necesario para ejecutarse después; la cola la reintenta hasta que el servidor responda."),
        ("State", "Comportamiento", "Controlar los estados de envío de cada captura (pendiente, enviando, confirmada, en conflicto, descartada) sin transiciones inválidas.",
         "SGCPuimovil", "app/src/main/java/bo/edu/univalle/sgcp/EstadoEnvio.kt", 32, 62, "P5_state.png", 3,
         "Cada estado decide qué eventos acepta; un evento no permitido lanza `TransicionInvalida`."),
        ("Adapter", "Estructural", "Hablar con un proveedor de facturación en línea sin acoplarse a él; mientras no haya proveedor, el adaptador «no configurado» registra la operación sin comprobante.",
         "SGCPapi", "src/SGCP.Api/Patrones/Fiscal/ProveedorFiscalAdapter.cs", 1, 13, "P6_adapter.png", 4,
         "Cuando se elija un proveedor del SIN, se agrega otro adaptador con la misma interfaz y el resto del sistema no cambia."),
        ("Facade", "Estructural", "Una sola entrada para los reportes, que cruzan clientes, pedidos, pagos, producción y entregas, y respetan el alcance de cada perfil.",
         "SGCPapi", "src/SGCP.Api/Patrones/Reportes/ReportesFacade.cs", 20, 35, "P7_facade.png", 4,
         "La matriz dice qué reportes ve cada perfil; el comprador siempre queda limitado a su propio cliente."),
    ]
    a(tabla("Patrones de diseño y el problema que resuelve cada uno", ["Patrón", "Tipo", "Problema del SGCP", "Código", "Sprint"],
            [[p[0], p[1], p[2], f"{p[3]} `{Path(p[4]).name}`", p[8]] for p in PATRONES]))
    for i, (nombre, tipo, problema, repo, ruta, d, h, img, sprint, explica) in enumerate(PATRONES, 1):
        a(f"### 4.{i} {nombre}\n")
        a(f"**Problema.** {problema} **Solución.** {explica}\n")
        a(figura(f"Estructura del patrón {nombre} aplicada al SGCP", img, ancho=5.5, alto=3.6))
        lenguaje = "Kotlin" if ruta.endswith(".kt") else "C#"
        a(f"*Fragmento de código* ({lenguaje}, {repo} `{ruta}`, líneas {d} a {h}):\n")
        a("```")
        a(codigo(repo, ruta, d, h))
        a("```\n")

    # 5 Implementación
    a("## 5. Implementación de la solución\n")
    a("### 5.1 Tecnologías y herramientas\n")
    a(tabla("Tecnologías usadas y para qué", ["Herramienta", "Uso en el proyecto"], [
        ("C# 14 y ASP.NET Core 10", "API REST (SGCPapi) y web MVC (SGCPuiweb)"),
        ("Entity Framework Core", "Acceso a datos y migraciones separadas para MySQL y SQL Server"),
        ("MySQL 8 y SQL Server", "Bases de datos; el mismo modelo corre en los dos motores"),
        ("JWT y BCrypt", "Sesión con token y contraseñas cifradas; bloqueo al quinto intento fallido"),
        ("PDFsharp y Excel (OpenXML)", "Reportes, constancias de entrega y exportaciones"),
        ("Kotlin, Room y Android Studio", "Aplicación del repartidor con captura sin conexión"),
        ("Git y GitHub", "Cuatro repositorios, ramas por tarea, pull requests con merge commit"),
        ("StarUML, Balsamiq y Excel", "Diagramas, prototipos y gestión de sprints")]))
    a("### 5.2 Validaciones\n")
    a("Toda regla se valida en la API, no solo en la pantalla. Cada rechazo responde con un código estable y un mensaje que "
      "dice qué registro y qué hacer; la web lo muestra junto al campo. Algunos ejemplos:\n")
    a(tabla("Ejemplos de validaciones de negocio", ["Regla", "Código de error"], [
        ("Una cotización rechazada, vencida o no aceptada no crea pedido", "`COTIZACION_NO_ACEPTADA`, `COTIZACION_NO_VIGENTE`"),
        ("Una cotización no genera dos pedidos", "`COTIZACION_YA_TIENE_PEDIDO`"),
        ("El despacho al contado exige el pago completo; el crédito, vigencia e importe", "`PAGO_PENDIENTE`, `CREDITO_NO_AUTORIZADO`"),
        ("Un pedido incompleto no se construye (Builder)", "`PEDIDO_INCOMPLETO`, `DETALLE_INVALIDO`"),
        ("Cinco contraseñas fallidas bloquean la cuenta", "Bloqueo de cuenta (RF-12)"),
        ("Un perfil no ve reportes ajenos; el comprador solo los suyos", "`REPORTE_NO_PERMITIDO`, `SIN_PERMISO`"),
        ("La recepción sin conexión no se registra dos veces", "Clave única y versión base de la captura"),
        ("Un registro con historial no se borra: va a la papelera", "`REGISTRO_ELIMINADO` al usarlo de nuevo"),
        ("Lo pesado de los lotes de un animal no supera su peso de ingreso", "`PESO_SUPERA_ANIMAL`")]))
    a("La última regla responde a cómo se trabaja el chancho: de un animal de 100 kg nunca salen 100 kg de cortes, porque "
      "hay hueso y merma. El sistema suma lo pesado de los lotes de su orden de faeneo y rechaza el pesaje que pasaría de "
      "ese peso; la diferencia que queda es la merma.\n")
    a("Además, cada producto vendido se puede seguir hasta el chancho del que salió: el pedido reserva existencias de un "
      "lote, el lote nace de una orden de producción y la orden de faeneo registra el animal, que solo entra a faeneo con "
      "su control sanitario aprobado. En Almacén, cada existencia muestra su lote y su orden de origen, y el detalle de la "
      "orden enlaza a la ficha del animal. Para que esto se cumpla también en la cámara, cada lote se guarda en su propia "
      "bandeja con su etiqueta.\n")

    # 6 Planilla
    a("## 6. Planilla de gestión de sprints (Entregable 4)\n")
    a("Gestionamos el proyecto con Scrum, en cinco sprints, como se decidió en el trabajo «Elección de la mejor "
      "metodología ágil». Cada cambio entró al código por un pull request. La planilla `Gestion_Sprints_SGCP.xlsx` tiene "
      f"ocho hojas y sus cifras salen de GitHub y git al {FECHA}; las listas completas de pull requests y commits están "
      "en el archivo Excel.\n")
    R = H["Resumen"]
    i = next(k for k, r in enumerate(R) if r and r[0] == "Sprint")
    sprints = [r for r in R[i + 1:i + 7] if r and r[0]]
    a("### 6.1 Resumen de los sprints\n")
    a(tabla("Sprints del proyecto con su resultado", ["Sprint", "Objetivo", "Inicio", "Fin", "PR", "Commits", "Revisión cruzada", "Estado"],
            [[r[0], r[1], r[2], r[3], r[4], r[5], pct(r[7]) if len(r) > 7 else "", r[8] if len(r) > 8 else ""] for r in sprints],
            "PR: pull requests fusionados. Revisión cruzada: PR fusionados por un integrante distinto de su autor."))
    P = H["1 Planificación"]
    i = next(k for k, r in enumerate(P) if r and r[0] == "Sprint")
    a("### 6.2 Planificación: Product Backlog repartido en sprints\n")
    a(tabla("Planificación de los sprints", ["Sprint", "Objetivo", "Contenido", "RF", "RNF", "Casos de uso"],
            [r[:6] for r in P[i + 1:i + 6]]))
    dod = [r[0] for r in P if r and re.match(r"^\d\. ", r[0]) and "Planificación" not in r[0]]
    a("**Definición de Terminado.** Una tarea está terminada cuando cumple todo esto:\n")
    for d in dod: a(d)
    a("")
    S = H["7 Requerimientos"]
    filas, sprint = [], None
    for r in S:
        r = [c for c in r if c]  # la hoja viene del formato de la materia, con celdas combinadas
        if r and r[0].startswith("SPRINT"): sprint = r[0].title().replace("· Reserva", "(reserva)")
        elif sprint and r and re.match(r"^RN?F-\d+", r[0]) and len(r) >= 5:
            filas.append([sprint.replace("Sprint ", ""), rf(r[0]), r[1], r[3], r[4]])
    a("### 6.3 Sprint Backlog del formato de la materia\n")
    a("Es la hoja «Requerimientos» del formato de proyecto de la materia, con el parámetro de aceptación y la prioridad de "
      "cada requerimiento en su sprint.\n")
    a(tabla("Sprint Backlog: requerimientos por sprint", ["N.º sprint", "Código", "Requerimiento", "Parámetro de aceptación", "Prioridad"], filas))
    D = H["2 Distribución"]
    i = next(k for k, r in enumerate(D) if r and r[0] == "Código")
    a("### 6.4 Distribución del trabajo\n")
    a(tabla("Tarea de cada integrante en cada sprint", ["Código", "Integrante", "Rol", "Tarea asignada", "Commits", "PR", "Estado"],
            [[r[0], r[3], r[4], r[6], r[7], r[8], r[9]] for r in D[i + 1:] if r and re.match(r"S\d-P\d", r[0])]))
    C = H["5 Control"]
    def bloque(titulo):
        k = next(j for j, r in enumerate(C) if r and r[0].startswith(titulo))
        out = []
        for r in C[k + 2:]:
            if not r or not r[0]: break
            out.append(r)
        return C[k + 1], out
    a("### 6.5 Control del avance\n")
    cab, cuerpo = bloque("5.1")
    a(tabla("Commits por integrante y sprint", cab, cuerpo))
    cab, cuerpo = bloque("5.2")
    a(tabla("Pull requests fusionados por integrante y sprint", cab, cuerpo))
    a(figura("Avance acumulado de commits y pull requests por día", "G1_avance.png", "Elaborado con la hoja «5 Control» de la planilla.", ancho=6.0))
    cab, cuerpo = bloque("5.4")
    a(tabla("Incidencias detectadas y acciones correctivas", cab, cuerpo))

    # 7 Coherencia
    a("## 7. Coherencia entre el diseño y el software\n")
    a("La tabla sigue cada requerimiento funcional desde la especificación hasta el caso de uso, el sprint en que se "
      "construyó, la sección del sistema que lo implementa y cómo se verifica. La justificación de los "
      "requerimientos fuera de alcance está en la Tabla 4.\n")
    cu_de = defaultdict(list)
    for c, _, _, rfs in CU:
        for x in re.findall(r"RN?F\d+", rfs): cu_de[rf(x)].append(c)
    sprint_de = {}
    for r in P[next(k for k, r in enumerate(P) if r and r[0] == "Sprint") + 1:][:5]:
        for x in re.findall(r"RN?F-\d+", r[3] + " " + r[4]): sprint_de.setdefault(rf(x), r[0])
    filas = []
    for k, v in req.items():
        cus = cu_de.get(k, [])
        secc = "; ".join(sorted({WEB.get(c, "") for c in cus} - {""})) or "—"
        filas.append([k, v[1], ", ".join(cus) or "—", sprint_de.get(k, "Fuera"), secc, v[4], mos.get(k, ["", "", "", ""])[3]])
    a(tabla("Del requerimiento al software", ["RF", "Requerimiento", "Casos de uso", "Sprint", "Dónde está en el sistema", "Verif.", "MoSCoW"], filas))

    # 8 Equipo
    a("## 8. Organización y gestión del equipo\n")
    E = R[next(k for k, r in enumerate(R) if r and r[0] == "Parte") + 1:][:4]
    a("Nos organizamos en cuatro partes, cada una con un integrante responsable y un rol de Scrum.\n")
    a(tabla("Equipo Scrum según la planificación", ["Parte", "Integrante", "Rol Scrum", "Área de trabajo"], [[r[0], r[2], r[3], r[1]] for r in E]))
    # Commits de cada integrante por repositorio, de la hoja «4 Commits».
    K = H["4 Commits"]
    k0 = next(k for k, r in enumerate(K) if r and r[0] == "Repositorio")
    cuenta = defaultdict(lambda: defaultdict(int))
    for r in K[k0 + 1:]:
        if len(r) > 5 and r[0].startswith("SGCP"): cuenta[r[5]][r[0]] += 1
    aportes = [
        ("Dario Haziel Tambo Parra", "Developer",
         "API de producción, pagos y entregas; SQL Server como segundo motor; accesos por rol definitivos; eliminación de "
         "registros y papelera en la API y la web; reservas e incidencias en la web; acceso del repartidor en la app. "
         "Documentación: especificación, casos de uso, diagramas, DER, tareas finales e informe."),
        ("Angel Sebastian Eguez Mur", "Developer",
         "Pantallas web de producción, inventario, cobranza, transporte, entregas, reportes y portal del comprador; control "
         "de frío y buscador en las listas. App Android con captura sin conexión. En la API: clientes REST, cámaras y "
         "lugares de almacén, pesaje por unidad y mensajes de error de la orden de producción."),
        ("Sofia Cuellar Roca", "Product Owner",
         "Criterios de aceptación y guiones de prueba de los sprints 2 y 3, validación de los sprints 1 a 4 contra la API, matriz de "
         "reportes por perfil y decisión sobre RF-11. En la API: seguimiento de cobros para Finanzas y reglas de órdenes "
         "anuladas e incidencias."),
        ("Victor Manuel Manrique Arancivia", "Scrum Master",
         "Informes de estado de los sprints 2 y 3. En la API: roles jerárquicos y permisos, reportes por perfil y su diseño en "
         "PDF, documentación Swagger, solicitudes de cotización del comprador, respaldo de MySQL, errores con detalle, "
         "tablero comercial y devoluciones de señas. En la web: diseño visual, vistas por perfil, seguimiento de cobros y "
         "tablero.")]
    a("Además de cumplir su rol, cada integrante programó y documentó en los repositorios. La tabla siguiente resume el "
      "aporte de cada uno, con sus commits en cada repositorio.\n")
    a(tabla("Aporte de cada integrante a los repositorios", ["Integrante", "Rol", "Commits (API / web / Android / documentación)", "Aportes principales"],
            [[n, rol, f"{sum(cuenta[n].values())} ({cuenta[n]['SGCPapi']} / {cuenta[n]['SGCPuiweb']} / {cuenta[n]['SGCPuimovil']} / {cuenta[n]['SGCPdocumentacion']})", t]
             for n, rol, t in aportes],
            "Commits en main de los cuatro repositorios, sin commits de fusión. Las reuniones con el cliente, la validación y "
            "la revisión no dejan commits; por eso la Product Owner tiene pocos, aunque preparó y validó los sprints 1 a 4."))
    rev = next(r for r in C if r and r[0].startswith("PR con revisión cruzada"))
    a(f"Acordamos que cada pull request lo fusione un integrante distinto de su autor. Lo cumplimos en {rev[1]} de los "
      f"{rev[3]} pull requests fusionados ({pct(rev[4])}); los demás los fusionó su propio autor. En la planilla quedó "
      "registrado como lección aprendida.\n")
    a("**Lo que aprendimos.** Repartir el trabajo en partes fijas funciona mientras todas avancen al mismo ritmo. La web y "
      "la aplicación dependen de la API, así que cuando la API se atrasaba, las otras partes esperaban; nos ayudó que varios "
      "integrantes trabajaran también en la API. La revisión cruzada conviene controlarla en cada pull request y no al "
      "final del sprint.\n")

    # 9 Conclusiones
    a("## 9. Conclusiones\n")
    a("1. Los cuatro entregables son vistas del mismo sistema: la especificación dice qué hacer, el diseño cómo se organiza, "
      "los patrones resuelven problemas concretos del código y la planilla muestra cómo se gestionó. Cada requerimiento "
      "funcional se puede seguir hasta un caso de uso, un sprint y una sección del sistema (sección 7).")
    a("2. El sistema ataca la causa del problema: el pedido nace de una cotización aceptada, el dueño fija el precio y el "
      "sistema lo compara con el costo registrado para mostrar el margen al confirmar, y el saldo de cada cliente es cargos menos pagos aplicados, siempre a la vista.")
    a("3. Las reglas se validan en la API y no solo en la pantalla: cada rechazo devuelve un código y un mensaje que dicen "
      "qué registro corregir, y la web y la aplicación muestran ese mismo mensaje (sección 5.2).")
    a("4. Como trabajo futuro quedan los requerimientos fuera de alcance (RF-09, RF-16 y RF-21) y la conexión con un "
      "proveedor de facturación en línea, que se integra por el Adapter sin cambiar el resto del sistema. En la entrevista, "
      "el cliente nos dijo que, cuando anota la compra, anota el costo total de cada chancho. Registrar ese costo al dar de "
      "alta el animal es la siguiente mejora: como cada venta ya se puede seguir hasta su animal, el sistema podría mostrar "
      "cuánto se ganó con cada chancho.\n")

    # Referencias
    a("## Referencias\n")
    for r in ["Agile Business Consortium. (2014). *The DSDM Agile Project Framework* (2014 ed.). https://www.agilebusiness.org/",
              "Clegg, D., & Barker, R. (1994). *Case method fast-track: A RAD approach*. Addison-Wesley.",
              "Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). *Design patterns: Elements of reusable object-oriented software*. Addison-Wesley.",
              "Pressman, R. S. (2010). *Ingeniería del software: Un enfoque práctico* (7.ª ed.). McGraw-Hill.",
              "Schwaber, K., & Sutherland, J. (2020). *La Guía Scrum*. https://scrumguides.org/",
              "Sommerville, I. (2011). *Ingeniería de software* (9.ª ed.). Pearson Educación.",
              "Tambo Parra, D. H., Eguez Mur, A. S., Cuellar Roca, S., & Manrique Arancivia, V. M. (2026). *Sistema de Gestión Comercial Porcino* [Repositorios de software y documentación]. GitHub, organización Sistema-de-Gestion-Comercial-Porcino."]:
        a(r + "\n")

    # Anexo
    a("## Anexo A. Documentos entregados en digital\n")
    a(tabla("Archivos completos de los entregables", ["Entregable", "Archivo", "Contenido"], [
        ("1. ERS", "ASA1 - Especificacion de Requerimientos - CRM Chancheria.pdf", "35 páginas: formato completo de la materia, interesados, RF y RNF, MoSCoW, verificación"),
        ("2. Diseño", "Diagramas_SGCP_Completo.pdf", "84 páginas: todos los diagramas en tamaño legible"),
        ("3. Patrones", "Patrones_de_Diseno_SGCP.pdf", "70 páginas: patrones creacionales, estructurales y de comportamiento"),
        ("4. Sprints", "Gestion_Sprints_SGCP.xlsx", "Ocho hojas: resumen, planificación, distribución, PR, commits, control, perfil y requerimientos"),
        ("Metodología", "Eleccion_metodologia_agil_SGCP.pdf", "Comparación de metodologías ágiles y justificación de Scrum con XP"),
        ("Código", "Repositorios SGCPapi, SGCPuiweb, SGCPuimovil y SGCPdocumentacion", "Organización Sistema-de-Gestion-Comercial-Porcino en GitHub")]))

    a("## Anexo B. Diagramas del sistema\n")
    a("Este anexo reúne todos los diagramas del sistema, uno por hoja, en este orden: casos de uso, componentes, "
      "despliegue, los BPMN del proceso actual y del propuesto (en versión horizontal y vertical), clases y, por cada caso "
      "de uso, los diagramas de objetos, secuencia, colaboración y actividades; al final, los diagramas de estados. Los "
      "diagramas más anchos van girados. Los archivos originales, en tamaño completo, se entregan en digital (Anexo A).\n")
    for archivo, titulo in json.load(open(FINALES / FIG / "anexo" / "anexo_b.json", encoding="utf-8")):
        a("\\nueva_hoja\n")
        a(figura(titulo, archivo, alto=7.4))
    texto = "\n".join(md)
    entradas = [(2 if l.startswith("### ") else 1, l.lstrip("# ").strip()) for l in texto.splitlines()
                if l.startswith(("## ", "### ")) and l.strip() != "## Índice"]
    indice = "\n".join(f"@@INDICE|{n}|{t}|{(paginas or {}).get(t, '00')}" for n, t in entradas)
    return texto.replace("@@INDICE_AQUI", indice), entradas

def grafico_avance(H, ruta):
    from PIL import Image, ImageDraw, ImageFont
    C = H["5 Control"]
    k = next(j for j, r in enumerate(C) if r and r[0].startswith("5.3"))
    datos = []
    for r in C[k + 2:]:
        if not r or not re.match(r"\d\d/\d\d/\d{4}", r[0]): break
        datos.append((r[0][:5], int(float(r[2])), int(float(r[4]))))
    W, Hh, m = 1800, 900, (130, 60, 60, 150)
    im = Image.new("RGB", (W, Hh), "white"); d = ImageDraw.Draw(im)
    f = lambda n: ImageFont.truetype("/usr/share/fonts/liberation-sans-fonts/LiberationSans-Regular.ttf", n)
    tope = max(x[1] for x in datos); tope = (tope // 50 + 1) * 50
    x0, y0, x1, y1 = m[0], m[1], W - m[2], Hh - m[3]
    for v in range(0, tope + 1, 50):
        y = y1 - (y1 - y0) * v / tope
        d.line((x0, y, x1, y), fill=(220, 220, 220), width=2); d.text((x0 - 15, y), str(v), fill="black", font=f(30), anchor="rm")
    paso = (x1 - x0) / (len(datos) - 1)
    for serie, color, ancho in ((1, (0, 0, 0), 6), (2, (130, 130, 130), 6)):
        pts = [(x0 + i * paso, y1 - (y1 - y0) * x[serie] / tope) for i, x in enumerate(datos)]
        d.line(pts, fill=color, width=ancho)
        d.text((pts[-1][0] - 10, pts[-1][1] - 30), str(datos[-1][serie]), fill=color, font=f(34), anchor="rb")
    for i, x in enumerate(datos):
        if i % 4 == 0 or i == len(datos) - 1:
            d.text((x0 + i * paso, y1 + 20), x[0], fill="black", font=f(28), anchor="mt")
    d.line((x0, y1, x1, y1), fill="black", width=3); d.line((x0, y0, x0, y1), fill="black", width=3)
    d.line((x0 + 40, Hh - 50, x0 + 120, Hh - 50), fill="black", width=6); d.text((x0 + 135, Hh - 50), "Commits acumulados", fill="black", font=f(32), anchor="lm")
    d.line((x0 + 560, Hh - 50, x0 + 640, Hh - 50), fill=(130, 130, 130), width=6); d.text((x0 + 655, Hh - 50), "Pull requests acumulados", fill="black", font=f(32), anchor="lm")
    im.save(ruta, dpi=(300, 300))

def construir(paginas=None):
    texto, entradas = documento(paginas)
    SALIDA_MD.write_text(texto, encoding="utf-8")
    md_a_docx.SUBTITULO = "Informe final · Ingeniería de Software · Proyecto de Sistemas II"
    md_a_docx.FECHA, md_a_docx.FECHA_ISO = FECHA, "2026-12-14"
    md_a_docx.TITULO_META = "Proyecto integrador final: SGCP"
    md_a_docx.ALTO_MAX, md_a_docx.SALTO_H1 = 8.0, True
    md_a_docx.PESOS = {"N.º/5": [6, 17, 36, 15, 26], "ID/6": [8, 30, 11, 9, 7, 35], "ID/5": [8, 18, 52, 11, 11],
                       "ID/4": [8, 30, 10, 52], "Responsable/3": [18, 41, 41], "Responsable/2": [18, 82],
                       "CU": [7, 20, 30, 12, 31], "RF": [8, 24, 12, 9, 29, 8, 10], "Sprint/8": [8, 26, 12, 12, 6, 9, 11, 16],
                       "Sprint/6": [7, 21, 25, 16, 11, 20], "Sprint/5": [7, 30, 16, 35, 12], "N.º sprint": [8, 9, 25, 46, 12],
                       "Código": [9, 22, 12, 33, 8, 6, 10], "Patrón": [14, 14, 42, 22, 8], "Integrante": [34, 11, 11, 11, 11, 11, 11],
                       "Regla": [62, 38], "Herramienta": [34, 66], "Componente": [17, 33, 50], "Entregable": [14, 40, 46],
                       "Parte": [8, 30, 16, 46], "Interesado": [6, 17, 36, 15, 26]}
    md_a_docx.escribir(str(SALIDA_MD), str(SALIDA_DOCX))
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(FINALES), str(SALIDA_DOCX)], check=True, capture_output=True)
    return entradas

def paginas_reales(entradas):
    pdf = FINALES / "Proyecto_integrador_final_SGCP.pdf"
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout).group(1))
    textos = [re.sub(r"\s+", " ", subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), "-layout", str(pdf), "-"],
                                                  capture_output=True, text=True).stdout) for i in range(1, n + 1)]
    inicio_indice = next(i for i, t in enumerate(textos) if "Índice" in t)
    fin_indice = max(i for i, t in enumerate(textos) if t.count("....") > 3)
    paginas, desde = {}, fin_indice + 1
    for _, titulo in entradas:
        clave = re.sub(r"\s+", " ", titulo)[:45]
        for i in range(desde, n):
            if clave in textos[i]:
                paginas[titulo] = str(i + 1); desde = i; break
    faltan = [t for _, t in entradas if t not in paginas]
    return paginas, faltan, n

if __name__ == "__main__":
    H = hojas_excel()
    grafico_avance(H, FINALES / FIG / "G1_avance.png")
    entradas = construir()
    paginas, faltan, n = paginas_reales(entradas)
    construir(paginas)
    paginas2, faltan, n = paginas_reales(entradas)
    if paginas2 != paginas:
        construir(paginas2)
        paginas2, faltan, n = paginas_reales(entradas)
    print(f"Informe: {n} páginas, {tablas[0]} tablas, {figuras[0]} figuras · índice con {len(paginas2)} de {len(entradas)} títulos")
    if faltan: print("Sin página encontrada:", faltan)
