"""Sprint 5 · Lleva la numeración nueva de casos de uso (ver renumerar.py) a documentos, mockups y código.

Traduce CUxx de la numeración de 12+3 casos (vigente hasta el 28 nov 2026) a la nueva, en una sola pasada.
Un rango «CUa–CUb» se expande, se traduce y se vuelve a comprimir: «CU01–CU07» pasa a «CU01, CU03, CU05–CU09».
Formatos: .md, .cs, .cshtml, .js, .json (texto), .docx (solo el texto del XML: no toca estilos, portada ni índice)
y .bmpr de Balsamiq (SQLite: solo el texto de los recursos). Un archivo se procesa una sola vez: queda anotado en
.textos_renumerados_20261129 junto a este script.
Uso: python3 renumerar_textos.py <archivo>...
"""
import os, re, sqlite3, sys, zipfile, shutil, tempfile

MAPA = {"01": "01", "13": "02", "02": "03", "14": "04", "03": "05", "07": "06", "04": "07", "05": "08",
        "06": "09", "08": "10", "09": "11", "10": "12", "11": "13", "12": "14", "15": "15"}
TOKEN = re.compile(r"\bCU( ?)(0[1-9]|1[0-5])(?:( ?[–-] ?)CU ?(0[1-9]|1[0-5]))?\b")
PARTIDO = re.compile(r"(C(?:<[^>]+>)+U ?(?:<[^>]+>)*|CU ?(?:<[^>]+>)+|CU ?)(\d)((?:<[^>]+>)*)(\d)(?!\d)")
REGISTRO = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".textos_renumerados_20261129")

def comprimir(nums, sep):
    nums = sorted(set(int(MAPA[f"{n:02d}"]) for n in nums)); grupos = []; ini = prev = nums[0]
    for n in nums[1:] + [None]:
        if n is not None and n == prev + 1: prev = n; continue
        grupos.append(f"CU{ini:02d}" if ini == prev else f"CU{ini:02d}{sep}CU{prev:02d}")
        if n is not None: ini = prev = n
    return ", ".join(grupos)

def traducir(texto):
    def f(m):
        esp, a, sep, b = m.groups()
        if b is None: return f"CU{esp}{MAPA[a]}"
        return comprimir(range(int(a), int(b) + 1), sep or "–")
    return TOKEN.sub(f, texto)

def docx(ruta):
    tmp = tempfile.mktemp(suffix=".docx"); cambios = 0
    with zipfile.ZipFile(ruta) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            datos = zin.read(item.filename)
            if item.filename.startswith("word/") and item.filename.endswith(".xml"):
                xml = datos.decode("utf-8"); plano = re.sub(r"<[^>]+>", "", xml)
                # Si un número quedó partido entre dos fragmentos de texto, no se adivina: se avisa.
                partidos = [m for m in PARTIDO.finditer(xml) if "<" in m.group(0)]
                if len(re.findall(r"CU ?\d\d", plano)) != len(re.findall(r"CU ?\d\d", xml)) + len(partidos):
                    raise ValueError(f"{item.filename} tiene un CU partido que no se reconoce; revisar a mano")
                # Número partido por etiquetas de formato (p. ej. «C» y «U11» en dos fragmentos): se traduce en su lugar.
                nuevo = PARTIDO.sub(lambda m: m.group(1) + MAPA[m.group(2) + m.group(4)][0] + m.group(3) + MAPA[m.group(2) + m.group(4)][1]
                                    if "<" in m.group(0) and m.group(2) + m.group(4) in MAPA else m.group(0), xml)
                nuevo = traducir(nuevo); cambios += nuevo != xml; datos = nuevo.encode("utf-8")
            zout.writestr(item, datos)
    shutil.move(tmp, ruta); return cambios

def bmpr(ruta):
    c = sqlite3.connect(ruta); n = 0
    for rid, branch, data in c.execute("select ID, BRANCHID, DATA from RESOURCES").fetchall():
        nuevo = traducir(data)
        if nuevo != data: c.execute("update RESOURCES set DATA=? where ID=? and BRANCHID=?", (nuevo, rid, branch)); n += 1
    c.commit(); c.close(); return n

hechos = set(open(REGISTRO, encoding="utf-8").read().split("\n")) if os.path.exists(REGISTRO) else set()
for ruta in sys.argv[1:]:
    clave = os.path.abspath(ruta)
    if clave in hechos: print("ya procesado:", ruta); continue
    try:
        if ruta.endswith(".docx"): n = docx(ruta)
        elif ruta.endswith(".bmpr"): n = bmpr(ruta)
        else:
            t = open(ruta, encoding="utf-8").read(); nuevo = traducir(t); n = nuevo != t
            open(ruta, "w", encoding="utf-8").write(nuevo)
    except ValueError as e:
        print("SIN CAMBIOS:", ruta, "·", e); continue
    hechos.add(clave); print(("cambiado:" if n else "sin CU:"), ruta)
    open(REGISTRO, "w", encoding="utf-8").write("\n".join(sorted(x for x in hechos if x)))

